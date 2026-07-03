from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date, datetime
from uuid import UUID


class CompanyBase(BaseModel):
    cik: str
    ticker: str
    name: str


class CompanyCreate(CompanyBase):
    pass


class Company(CompanyBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class FilingBase(BaseModel):
    accession_number: str
    filing_type: str
    filing_date: date
    report_date: date
    edgar_url: str


class FilingCreate(FilingBase):
    company_id: UUID


class Filing(FilingBase):
    id: UUID
    company_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


class TextChunkBase(BaseModel):
    chunk_index: int
    content: str
    section: Optional[str] = None
    page_number: Optional[int] = None


class TextChunkCreate(TextChunkBase):
    filing_id: UUID


class TextChunk(TextChunkBase):
    id: UUID
    filing_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


class PageImageBase(BaseModel):
    page_number: int
    image_url: Optional[str] = None
    image_path: Optional[str] = None


class PageImageCreate(PageImageBase):
    filing_id: UUID


class PageImage(PageImageBase):
    id: UUID
    filing_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


class CompanyFactBase(BaseModel):
    fact_name: str
    fact_value: float
    unit: str
    period_start: Optional[date] = None
    period_end: date


class CompanyFactCreate(CompanyFactBase):
    company_id: UUID


class CompanyFact(CompanyFactBase):
    id: UUID
    company_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


class QueryBase(BaseModel):
    query_text: str
    query_type: Optional[str] = None


class QueryCreate(QueryBase):
    filing_id: UUID


class Query(QueryBase):
    id: UUID
    request_id: str
    filing_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


class QueryResultBase(BaseModel):
    answer_text: str
    confidence_score: Optional[float] = None
    verification_status: Optional[str] = None


class QueryResultCreate(QueryResultBase):
    query_id: UUID


class QueryResult(QueryResultBase):
    id: UUID
    query_id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


class EvidenceItem(BaseModel):
    type: str
    content: str
    score: float
    source: Optional[str] = None
    page_number: Optional[int] = None


class QueryRequest(BaseModel):
    query_text: str
    filing_id: UUID


class QueryResponse(BaseModel):
    answer: str
    confidence: float
    verification_status: str
    evidence: List[EvidenceItem]
    citations: List[str]
    trace_id: Optional[str] = None
