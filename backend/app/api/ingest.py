from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.ingestion.ingestion_service import IngestionService
import asyncio

router = APIRouter()


@router.post("/company/{ticker}")
async def ingest_company(ticker: str, db: Session = Depends(get_db)):
    """Ingest a company and its recent filings"""
    try:
        service = IngestionService(db)
        company = await service.ingest_company(ticker)
        filings = await service.ingest_filings(company.id)
        return {
            "message": "Ingestion successful",
            "company": {
                "id": company.id,
                "ticker": company.ticker,
                "name": company.name,
            },
            "filings_count": len(filings),
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
