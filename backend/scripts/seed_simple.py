import sys
import os
from datetime import datetime

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db.session import SessionLocal, engine
from app.models.models import Base, Company, Filing


def init_db():
    """Initialize the database schema"""
    print("🗄️  Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created!")


def seed_sample_data():
    """Seed the database with sample data"""
    print("🌱 Seeding sample data...")
    db = SessionLocal()
    try:
        # Check if data already exists
        if db.query(Company).count() > 0:
            print("⚠️  Data already exists, skipping seed")
            return

        # Create sample company
        company = Company(
            ticker="AAPL",
            cik="0000320193",
            name="Apple Inc.",
            exchange="NASDAQ",
        )
        db.add(company)
        db.flush()
        print(f"✅ Added company: {company.name} ({company.ticker})")

        # Create sample filings
        filing1 = Filing(
            company_id=company.id,
            filing_type="10-K",
            filing_date=datetime(2024, 9, 30),
            accession_number="0000320193-24-000123",
            form_name="10-K",
            primary_document="aapl-20240930.htm",
            source_url="https://www.sec.gov/Archives/edgar/data/320193/000032019324000123/aapl-20240930.htm",
        )
        db.add(filing1)

        filing2 = Filing(
            company_id=company.id,
            filing_type="10-Q",
            filing_date=datetime(2024, 6, 30),
            accession_number="0000320193-24-000045",
            form_name="10-Q",
            primary_document="aapl-20240630.htm",
            source_url="https://www.sec.gov/Archives/edgar/data/320193/000032019324000045/aapl-20240630.htm",
        )
        db.add(filing2)

        db.commit()
        print(f"✅ Added {len([filing1, filing2])} sample filings")

    except Exception as e:
        print(f"❌ Error during seeding: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    init_db()
    seed_sample_data()
    print("🎉 Seeding complete!")
