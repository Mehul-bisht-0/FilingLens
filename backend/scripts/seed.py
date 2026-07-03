import asyncio
import sys
import os

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db.session import SessionLocal, engine
from app.models.models import Base
from app.ingestion.ingestion_service import IngestionService


def init_db():
    """Initialize the database schema"""
    print("🗄️  Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created!")


async def seed_company(ticker: str = "AAPL"):
    """Seed the database with a company and its filings"""
    print(f"🌱 Seeding company: {ticker}")
    db = SessionLocal()
    try:
        service = IngestionService(db)
        company = await service.ingest_company(ticker)
        print(f"✅ Company ingested: {company.name} ({company.ticker})")
        
        filings = await service.ingest_filings(company.id, filing_types=["10-K", "10-Q"])
        print(f"✅ Ingested {len(filings)} filings!")
        
    except Exception as e:
        print(f"❌ Error during seeding: {e}")
        import traceback
        traceback.print_exc()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Seed FilingLens database")
    parser.add_argument("--ticker", default="AAPL", help="Company ticker to seed (default: AAPL)")
    parser.add_argument("--init-only", action="store_true", help="Only initialize DB tables, skip ingestion")
    args = parser.parse_args()
    
    init_db()
    
    if not args.init_only:
        asyncio.run(seed_company(args.ticker))
    
    print("🎉 Seeding complete!")
