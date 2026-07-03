from sqlalchemy import Column, String, Integer, Date, DateTime, Text, Float, ForeignKey, Numeric
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.session import Base
import uuid


class Company(Base):
    __tablename__ = "companies"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    cik = Column(String(20), unique=True, nullable=False, index=True)
    ticker = Column(String(10), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())


class Filing(Base):
    __tablename__ = "filings"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id"), nullable=False)
    accession_number = Column(String(50), unique=True, nullable=False)
    filing_type = Column(String(10), nullable=False)
    filing_date = Column(Date, nullable=False)
    report_date = Column(Date, nullable=False)
    edgar_url = Column(String(500), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class TextChunk(Base):
    __tablename__ = "text_chunks"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    filing_id = Column(UUID(as_uuid=True), ForeignKey("filings.id"), nullable=False)
    chunk_index = Column(Integer, nullable=False)
    content = Column(Text, nullable=False)
    section = Column(String(255))
    page_number = Column(Integer)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class PageImage(Base):
    __tablename__ = "page_images"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    filing_id = Column(UUID(as_uuid=True), ForeignKey("filings.id"), nullable=False)
    page_number = Column(Integer, nullable=False)
    image_url = Column(String(500))
    image_path = Column(String(500))
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class CompanyFact(Base):
    __tablename__ = "company_facts"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    company_id = Column(UUID(as_uuid=True), ForeignKey("companies.id"), nullable=False)
    fact_name = Column(String(255), nullable=False)
    fact_value = Column(Numeric, nullable=False)
    unit = Column(String(50), nullable=False)
    period_start = Column(Date)
    period_end = Column(Date, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Query(Base):
    __tablename__ = "queries"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    request_id = Column(String(100), unique=True, nullable=False)
    filing_id = Column(UUID(as_uuid=True), ForeignKey("filings.id"), nullable=False)
    query_text = Column(Text, nullable=False)
    query_type = Column(String(50))
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class QueryResult(Base):
    __tablename__ = "query_results"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    query_id = Column(UUID(as_uuid=True), ForeignKey("queries.id"), nullable=False)
    answer_text = Column(Text, nullable=False)
    confidence_score = Column(Float)
    verification_status = Column(String(50))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
