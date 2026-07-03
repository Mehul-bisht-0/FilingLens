from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import uuid
from app.db.session import get_db
from app.models import schemas, models
from app.agents import FilingLensAgent

router = APIRouter()


@router.post("", response_model=schemas.QueryResponse)
async def submit_query(request: schemas.QueryRequest, db: Session = Depends(get_db)):
    # Check that filing exists
    filing = db.query(models.Filing).filter(
        models.Filing.id == request.filing_id
    ).first()
    
    if not filing:
        raise HTTPException(status_code=404, detail="Filing not found")
    
    try:
        # Run agent workflow
        agent = FilingLensAgent(db)
        result = await agent.run(request.query_text, str(request.filing_id))
        
        # Save query and result to DB
        query_id = uuid.uuid4()
        trace_id = str(uuid.uuid4())
        db_query = models.Query(
            id=query_id,
            request_id=trace_id,
            filing_id=request.filing_id,
            query_text=request.query_text,
            query_type=result.get("query_type"),
        )
        db.add(db_query)
        
        db_result = models.QueryResult(
            id=uuid.uuid4(),
            query_id=query_id,
            answer_text=result.get("final_answer", ""),
            confidence_score=result.get("confidence", 0.0),
            verification_status=result.get("verification_status", "Unverified"),
        )
        db.add(db_result)
        db.commit()
        
        # Format evidence
        evidence = [
            schemas.EvidenceItem(
                type=ev.get("type", "text"),
                content=ev.get("content", ""),
                score=ev.get("score", 0.0),
                source=ev.get("section"),
                page_number=ev.get("page_number"),
            )
            for ev in result.get("evidence", [])
        ]
        
        return schemas.QueryResponse(
            answer=result.get("final_answer", ""),
            confidence=result.get("confidence", 0.0),
            verification_status=result.get("verification_status", "Unverified"),
            evidence=evidence,
            citations=result.get("citations", []),
            trace_id=trace_id,
        )
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")
