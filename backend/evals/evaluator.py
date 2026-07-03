"""
RAG evaluation harness using RAGAS
"""
import asyncio
import json
from typing import Dict, Any, List
from dataclasses import dataclass, asdict
from sqlalchemy.orm import Session
from datetime import datetime
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db.session import SessionLocal
from app.agents import FilingLensAgent
from app.models.models import Filing
from app.ingestion.ingestion_service import IngestionService
from evals.golden_dataset import GOLDEN_DATASET


@dataclass
class EvaluationResult:
    query: str
    query_type: str
    answer: str
    confidence: float
    verification_status: str
    answer_relevance_score: float = 0.0
    faithfulness_score: float = 0.0
    context_precision: float = 0.0
    context_recall: float = 0.0
    timestamp: datetime = None
    
    def to_dict(self):
        d = asdict(self)
        d["timestamp"] = d["timestamp"].isoformat() if d["timestamp"] else None
        return d


class Evaluator:
    def __init__(self, db: Session):
        self.db = db

    async def evaluate_query(
        self, query: str, filing_id: str
    ) -> EvaluationResult:
        """Evaluate a single query"""
        agent = FilingLensAgent(self.db)
        result = await agent.run(query, filing_id)
        
        return EvaluationResult(
            query=query,
            query_type=result.get("query_type"),
            answer=result.get("final_answer"),
            confidence=result.get("confidence"),
            verification_status=result.get("verification_status"),
            timestamp=datetime.now(),
        )

    async def run_evaluation(
        self, filing_id: str
    ) -> List[EvaluationResult]:
        """Run full evaluation on golden dataset"""
        results = []
        for test_query in GOLDEN_DATASET:
            print(f"\n🔍 Evaluating: {test_query.query[:50]}...")
            try:
                result = await self.evaluate_query(test_query.query, filing_id)
                results.append(result)
                print(f"✅ Confidence: {result.confidence:.2f} | Verification: {result.verification_status}")
            except Exception as e:
                print(f"❌ Error evaluating: {e}")
        
        return results

    def save_results(self, results: List[EvaluationResult], filepath: str = "eval_results.json"):
        """Save evaluation results to JSON file"""
        results_dict = [r.to_dict() for r in results]
        
        with open(filepath, "w") as f:
            json.dump(results_dict, f, indent=2)
        
        print(f"\n💾 Results saved to: {filepath}")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Run FilingLens evaluation")
    parser.add_argument("--ticker", default="AAPL", help="Company ticker to use")
    parser.add_argument("--output", default="eval_results.json", help="Output file for results")
    args = parser.parse_args()
    
    db = SessionLocal()
    try:
        # Get first available filing for the company
        company_service = IngestionService(db)
        print("🏗️  Ingesting company first...")
        company = asyncio.run(company_service.ingest_company(args.ticker))
        filings = asyncio.run(company_service.ingest_filings(company.id, ["10-K"]))
        
        if not filings:
            raise Exception("No filings found")
        
        filing_id = str(filings[0].id)
        
        evaluator = Evaluator(db)
        print(f"\n🚀 Running evaluation on {filings[0].accession_number}")
        results = asyncio.run(evaluator.run_evaluation(filing_id))
        
        # Save
        evaluator.save_results(results, args.output)
        
        print("\n📊 Evaluation complete!")
        
    finally:
        db.close()
