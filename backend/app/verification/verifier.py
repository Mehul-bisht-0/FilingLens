import re
from typing import List, Dict, Tuple
from sqlalchemy.orm import Session
from app.models.models import CompanyFact
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from app.core.config import settings


class NumericClaim:
    def __init__(self, value: float, unit: str, context: str):
        self.value = value
        self.unit = unit
        self.context = context
        self.verification_status = "Unverified"
        self.evidence: List[str] = []


class NumericVerifier:
    def __init__(self, db: Session):
        self.db = db
        self.llm = ChatOpenAI(
            model="openai/gpt-4o-mini",
            temperature=0.0,
            api_key=settings.OPENROUTER_API_KEY,
            base_url=settings.OPENROUTER_BASE_URL,
        )

    def extract_numeric_claims(self, text: str) -> List[NumericClaim]:
        """Extract numeric claims from text using LLM"""
        prompt = f"""Extract all numeric claims from the following text.
        For each claim, extract:
        - The numeric value (as a float)
        - The unit (dollars, percentage, shares, etc.)
        - A short context snippet

        Format your response as a JSON list with keys: "value", "unit", "context"
        Only return valid JSON. If no numeric claims, return empty list.

        Text: {text}
        """
        
        try:
            response = self.llm.invoke(prompt)
            # Try to parse JSON from response
            import json
            content = response.content.strip()
            # Clean up any markdown
            if content.startswith("```json"):
                content = content[7:]
            if content.endswith("```"):
                content = content[:-3]
            
            claims_data = json.loads(content.strip())
            return [
                NumericClaim(
                    value=float(claim.get("value")),
                    unit=claim.get("unit", ""),
                    context=claim.get("context", ""),
                )
                for claim in claims_data
            ]
        except Exception as e:
            print(f"Error extracting numeric claims: {e}")
            return []

    def verify_claim_against_facts(
        self, 
        claim: NumericClaim, 
        company_id: str
    ) -> Tuple[str, List[str]]:
        """Verify a claim against stored company facts"""
        # Query for relevant facts
        facts = self.db.query(CompanyFact).filter(
            CompanyFact.company_id == company_id,
        ).all()
        
        matching_facts = []
        for fact in facts:
            # Simple matching: check if fact name has keywords from claim context
            context_keywords = set(claim.context.lower().split())
            fact_name_words = set(fact.fact_name.lower().split("_"))
            common = context_keywords.intersection(fact_name_words)
            
            # Also check unit similarity
            unit_match = claim.unit.lower() in fact.unit.lower() or fact.unit.lower() in claim.unit.lower()
            
            if len(common) > 0 and unit_match:
                matching_facts.append(fact)
        
        if not matching_facts:
            claim.verification_status = "Unverified"
            return "Unverified", []
        
        # Check value similarity (allow 10% tolerance)
        verified = False
        evidence = []
        for fact in matching_facts:
            value_tolerance = 0.10 * abs(claim.value)
            if abs(claim.value - float(fact.fact_value)) <= value_tolerance:
                claim.verification_status = "Verified"
                evidence.append(f"Verified against: {fact.fact_name} ({fact.unit}) = {fact.fact_value} (period: {fact.period_end})")
                verified = True
            else:
                claim.verification_status = "Contradicted"
                evidence.append(f"Contradicted by: {fact.fact_name} ({fact.unit}) = {fact.fact_value} (period: {fact.period_end})")
        
        if verified:
            return "Verified", evidence
        else:
            return "Contradicted", evidence

    def verify_response(
        self, 
        response_text: str, 
        company_id: str
    ) -> Dict[str, any]:
        """Verify all numeric claims in a response"""
        claims = self.extract_numeric_claims(response_text)
        
        if not claims:
            return {
                "status": "No Numeric Claims",
                "summary": "No numeric claims to verify",
                "claims": [],
            }
        
        overall_status = "Verified"
        all_evidence = []
        
        for claim in claims:
            status, evidence = self.verify_claim_against_facts(claim, company_id)
            claim.verification_status = status
            claim.evidence = evidence
            all_evidence.extend(evidence)
            
            if status == "Contradicted":
                overall_status = "Contradicted"
            elif status == "Unverified" and overall_status != "Contradicted":
                overall_status = "Partially Verified"
        
        summary_parts = []
        for claim in claims:
            summary_parts.append(
                f"Claim: {claim.value} {claim.unit} ({claim.context[:50]}...) → {claim.verification_status}"
            )
        
        return {
            "status": overall_status,
            "summary": "\n".join(summary_parts),
            "claims": [
                {
                    "value": c.value,
                    "unit": c.unit,
                    "context": c.context,
                    "status": c.verification_status,
                    "evidence": c.evidence,
                }
                for c in claims
            ],
        }


# For backwards compatibility
def create_verifier(db: Session):
    return NumericVerifier(db)
