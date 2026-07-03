from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.models import schemas, models

router = APIRouter()


@router.get("", response_model=List[schemas.Company])
def get_companies(db: Session = Depends(get_db)):
    companies = db.query(models.Company).all()
    return companies


@router.get("/{company_id}", response_model=schemas.Company)
def get_company(company_id: str, db: Session = Depends(get_db)):
    company = db.query(models.Company).filter(models.Company.id == company_id).first()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company
