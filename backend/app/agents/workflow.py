from typing import List, Dict, Any, Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from sqlalchemy.orm import Session
from app.core import settings, langfuse, observe
from app.retrieval import vector_store
from app.models.models import CompanyFact, Filing
from app.verification import NumericVerifier


# Define the state
class AgentState(TypedDict):
    query: str
    filing_id: str
    query_type: str
    evidence: List[Dict]
    analyst_response: str
    verification_summary: str
    confidence: float
    final_answer: str
    citations: List[str]
    verification_status: str


class FilingLensAgent:
    def __init__(self, db: Session):
        self.db = db
        self.llm = ChatOpenAI(
            model="openai/gpt-4o-mini",
            temperature=0.0,
            api_key=settings.OPENROUTER_API_KEY,
            base_url=settings.OPENROUTER_BASE_URL,
        )
        self.verifier = NumericVerifier(db)

    def router_node(self, state: AgentState) -> Dict[str, Any]:
        """Classify the query type"""
        prompt = """Classify this query into one of: narrative, numeric, comparative, forecasting, unsupported.
        Only respond with the category.
        Query: {query}
        """
        
        response = self.llm.invoke(prompt.format(query=state["query"]))
        query_type = response.content.strip().lower()
        
        if query_type not in ["narrative", "numeric", "comparative", "forecasting"]:
            query_type = "unsupported"
        
        return {"query_type": query_type}

    def retrieval_node(self, state: AgentState) -> Dict[str, Any]:
        """Retrieve relevant evidence"""
        evidence = []
        
        # Retrieve text chunks
        text_evidence = vector_store.search_text_chunks(
            query=state["query"],
            filing_id=state["filing_id"],
            top_k=5,
        )
        evidence.extend(text_evidence)
        
        # Retrieve page images (placeholder)
        image_evidence = vector_store.search_page_images(
            query=state["query"],
            filing_id=state["filing_id"],
            top_k=2,
        )
        evidence.extend(image_evidence)
        
        return {"evidence": evidence}

    def analyst_node(self, state: AgentState) -> Dict[str, Any]:
        """Synthesize answer from evidence"""
        evidence_text = "\n\n".join([
            f"Evidence {i+1}:\n{ev['content'][:1000]}"
            for i, ev in enumerate(state["evidence"])
        ])
        
        prompt = f"""Answer the user's question based ONLY on the provided evidence.
        Cite sources when possible.
        If you can't answer based on evidence, say so.

        Evidence:
        {evidence_text}
        
        Question: {state['query']}
        """
        
        response = self.llm.invoke(prompt)
        return {"analyst_response": response.content}

    def verification_node(self, state: AgentState) -> Dict[str, Any]:
        """Verify claims against structured data"""
        # Get company_id from filing
        filing = self.db.query(Filing).filter(
            Filing.id == state["filing_id"]
        ).first()
        
        if not filing:
            return {
                "verification_summary": "Filing not found for verification",
                "verification_status": "Unverified",
            }
        
        # Run verification
        verification_result = self.verifier.verify_response(
            state["analyst_response"],
            str(filing.company_id),
        )
        
        return {
            "verification_summary": verification_result["summary"],
            "verification_status": verification_result["status"],
        }

    def synthesizer_node(self, state: AgentState) -> Dict[str, Any]:
        """Combine everything into a final answer"""
        citations = [
            f"Chunk {i+1} (score: {ev['score']:.2f})"
            for i, ev in enumerate(state["evidence"])
        ]
        
        # Calculate confidence based on verification and evidence scores
        base_confidence = 0.5
        if state["verification_status"] == "Verified":
            base_confidence += 0.3
        elif state["verification_status"] == "Partially Verified":
            base_confidence += 0.15
        
        # Average evidence scores
        avg_evidence_score = sum(ev.get("score", 0) for ev in state["evidence"]) / max(len(state["evidence"]), 1)
        confidence = min(base_confidence + avg_evidence_score * 0.2, 1.0)
        
        final_text = f"Based on the evidence:\n\n{state['analyst_response']}\n\nVerification: {state.get('verification_status')}"
        if state["verification_summary"]:
            final_text += f"\n\nVerification Details:\n{state['verification_summary']}"
        
        return {
            "final_answer": final_text,
            "confidence": confidence,
            "citations": citations,
        }

    def build_graph(self) -> StateGraph:
        """Build the LangGraph workflow"""
        graph = StateGraph(AgentState)
        
        # Add nodes
        graph.add_node("router", self.router_node)
        graph.add_node("retrieval", self.retrieval_node)
        graph.add_node("analyst", self.analyst_node)
        graph.add_node("verification", self.verification_node)
        graph.add_node("synthesizer", self.synthesizer_node)
        
        # Add edges
        graph.add_edge(START, "router")
        graph.add_edge("router", "retrieval")
        graph.add_edge("retrieval", "analyst")
        graph.add_edge("analyst", "verification")
        graph.add_edge("verification", "synthesizer")
        graph.add_edge("synthesizer", END)
        
        return graph.compile()

    async def run(self, query: str, filing_id: str) -> Dict[str, Any]:
        """Run the full workflow"""
        # Start Langfuse trace if available
        trace = None
        if langfuse:
            trace = langfuse.trace(
                name="filinglens-query",
                input={"query": query, "filing_id": filing_id},
                user_id="system",
            )
        
        graph = self.build_graph()
        initial_state: AgentState = {
            "query": query,
            "filing_id": filing_id,
            "query_type": "",
            "evidence": [],
            "analyst_response": "",
            "verification_summary": "",
            "confidence": 0.0,
            "final_answer": "",
            "citations": [],
            "verification_status": "Unverified",
        }
        
        try:
            result = await graph.ainvoke(initial_state)
            if trace:
                trace.update(
                    output={
                        "answer": result.get("final_answer"),
                        "confidence": result.get("confidence"),
                        "verification_status": result.get("verification_status"),
                    }
                )
        except Exception as e:
            if trace:
                trace.update(status="ERROR", metadata={"error": str(e)})
            raise
        finally:
            if trace:
                trace.save()
        
        return result


# For backwards compatibility
def create_workflow(db: Session):
    return FilingLensAgent(db)
