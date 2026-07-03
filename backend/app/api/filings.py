from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.models import schemas, models

router = APIRouter()


@router.get("/{company_id}", response_model=List[schemas.Filing])
def get_filings(company_id: str, db: Session = Depends(get_db)):
    filings = db.query(models.Filing).filter(models.Filing.company_id == company_id).all()
    return filings


@router.get("/{company_id}/{filing_id}", response_model=schemas.Filing)
def get_filing(company_id: str, filing_id: str, db: Session = Depends(get_db)):
    filing = db.query(models.Filing).filter(
        models.Filing.id == filing_id,
        models.Filing.company_id == company_id
    ).first()
    if not filing:
        raise HTTPException(status_code=404, detail="Filing not found")
    return filing
