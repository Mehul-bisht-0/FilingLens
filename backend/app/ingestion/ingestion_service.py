from typing import Optional, List
from datetime import datetime
import uuid
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.models.models import Company, Filing, TextChunk, CompanyFact
from app.ingestion.sec_client import sec_client
from app.ingestion.text_processor import text_processor
from app.retrieval import vector_store


class IngestionService:
    def __init__(self, db: Optional[Session] = None):
        self.db = db or SessionLocal()

    async def ingest_company(self, ticker: str) -> Company:
        """Ingest a company by ticker"""
        # Get company tickers
        tickers = await sec_client.get_company_tickers()
        
        # Find company by ticker
        company_data = None
        for cik_str, data in tickers.items():
            if data["ticker"].upper() == ticker.upper():
                company_data = data
                break
        
        if not company_data:
            raise ValueError(f"Company with ticker {ticker} not found")
        
        # Check if company already exists
        existing = self.db.query(Company).filter(
            (Company.cik == str(company_data["cik_str"])) | 
            (Company.ticker == ticker.upper())
        ).first()
        
        if existing:
            return existing
        
        # Create new company
        company = Company(
            id=uuid.uuid4(),
            cik=str(company_data["cik_str"]),
            ticker=ticker.upper(),
            name=company_data["title"],
        )
        self.db.add(company)
        self.db.commit()
        self.db.refresh(company)
        
        # Ingest company facts
        await self.ingest_company_facts(company.id, company.cik)
        
        return company

    async def ingest_company_facts(self, company_id: uuid.UUID, cik: str) -> None:
        """Ingest XBRL company facts"""
        try:
            facts = await sec_client.get_company_facts(cik)
            
            if "facts" in facts and "us-gaap" in facts["facts"]:
                for fact_name, fact_data in facts["facts"]["us-gaap"].items():
                    if "units" in fact_data:
                        for unit, values in fact_data["units"].items():
                            for value in values[-10:]:  # Last 10 values
                                # Check if fact already exists
                                existing = self.db.query(CompanyFact).filter(
                                    CompanyFact.company_id == company_id,
                                    CompanyFact.fact_name == fact_name,
                                    CompanyFact.period_end == value.get("end"),
                                ).first()
                                
                                if not existing:
                                    company_fact = CompanyFact(
                                        id=uuid.uuid4(),
                                        company_id=company_id,
                                        fact_name=fact_name,
                                        fact_value=value.get("val"),
                                        unit=unit,
                                        period_start=value.get("start"),
                                        period_end=value.get("end"),
                                    )
                                    self.db.add(company_fact)
                self.db.commit()
        except Exception as e:
            print(f"Error ingesting company facts: {e}")
            self.db.rollback()

    async def ingest_filings(self, company_id: uuid.UUID, filing_types: List[str] = None) -> List[Filing]:
        """Ingest filings for a company"""
        company = self.db.query(Company).filter(Company.id == company_id).first()
        if not company:
            raise ValueError("Company not found")
        
        if not filing_types:
            filing_types = ["10-K", "10-Q"]
        
        submissions = await sec_client.get_company_submissions(company.cik)
        
        filings = []
        recent = submissions.get("filings", {}).get("recent", {})
        
        for idx in range(len(recent.get("accessionNumber", []))):
            filing_type = recent.get("form", [])[idx]
            if filing_type not in filing_types:
                continue
            
            accession_number = recent.get("accessionNumber", [])[idx]
            
            # Check if filing already exists
            existing = self.db.query(Filing).filter(
                Filing.accession_number == accession_number
            ).first()
            if existing:
                filings.append(existing)
                continue
            
            filing_date_str = recent.get("filingDate", [])[idx]
            report_date_str = recent.get("reportDate", [])[idx]
            primary_doc = recent.get("primaryDocument", [])[idx]
            
            edgar_url = sec_client.get_filing_url(company.cik, accession_number, primary_doc)
            
            try:
                filing_date = datetime.strptime(filing_date_str, "%Y-%m-%d").date()
                report_date = datetime.strptime(report_date_str, "%Y-%m-%d").date()
            except ValueError:
                continue
            
            filing = Filing(
                id=uuid.uuid4(),
                company_id=company.id,
                accession_number=accession_number,
                filing_type=filing_type,
                filing_date=filing_date,
                report_date=report_date,
                edgar_url=edgar_url,
            )
            self.db.add(filing)
            self.db.commit()
            self.db.refresh(filing)
            
            # Download and process filing text
            try:
                filing_text = await sec_client.download_filing_text(
                    company.cik, accession_number, primary_doc
                )
                if filing_text:
                    await self.process_filing_text(filing.id, filing_text)
            except Exception as e:
                print(f"Error processing filing text: {e}")
            
            filings.append(filing)
        
        return filings

    async def process_filing_text(self, filing_id: uuid.UUID, html_text: str) -> List[TextChunk]:
        """Process and chunk filing text"""
        # Clean HTML
        clean_text = text_processor.clean_html(html_text)
        
        # Chunk text
        chunks = text_processor.chunk_text(clean_text)
        
        # Save chunks to DB
        text_chunks = []
        chunk_dicts = []
        for idx, chunk_content in enumerate(chunks):
            text_chunk = TextChunk(
                id=uuid.uuid4(),
                filing_id=filing_id,
                chunk_index=idx,
                content=chunk_content,
            )
            self.db.add(text_chunk)
            text_chunks.append(text_chunk)
            chunk_dicts.append({
                "chunk_index": idx,
                "content": chunk_content,
            })
        
        self.db.commit()
        
        # Add chunks to vector store
        try:
            vector_store.add_text_chunks(chunk_dicts, filing_id)
        except Exception as e:
            print(f"Error adding chunks to vector store: {e}")
        
        return text_chunks

    def close(self):
        self.db.close()


ingestion_service = IngestionService()
