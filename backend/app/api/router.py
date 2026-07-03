from fastapi import APIRouter
from app.api import companies, filings, query, ingest

router = APIRouter()
router.include_router(companies.router, prefix="/companies", tags=["companies"])
router.include_router(filings.router, prefix="/filings", tags=["filings"])
router.include_router(query.router, prefix="/query", tags=["query"])
router.include_router(ingest.router, prefix="/ingest", tags=["ingest"])
