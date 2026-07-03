"""
Tests for models
"""
from app.models import models
from app.db.session import Base, engine


def test_db_schema_exists():
    """Test that DB schema is properly defined"""
    # Check that tables exist in metadata
    assert "companies" in Base.metadata.tables
    assert "filings" in Base.metadata.tables
    assert "text_chunks" in Base.metadata.tables
    assert "company_facts" in Base.metadata.tables
    assert "queries" in Base.metadata.tables
    assert "query_results" in Base.metadata.tables
