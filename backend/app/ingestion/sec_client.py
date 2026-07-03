import httpx
from typing import Optional, List, Dict
from datetime import datetime
from app.core.config import settings


class SECAPIClient:
    BASE_URL = "https://www.sec.gov"
    EDGAR_BASE = "https://www.sec.gov/Archives/edgar/data"

    def __init__(self):
        if not settings.SEC_USER_AGENT:
            raise ValueError(
                "SEC_USER_AGENT is required for SEC EDGAR API access. "
                "Set it in your .env file or skip SEC ingestion."
            )
        self.headers = {
            "User-Agent": settings.SEC_USER_AGENT,
            "Accept-Encoding": "gzip, deflate",
            "Host": "www.sec.gov",
        }

    async def get_company_tickers(self) -> Dict[str, Dict]:
        """Get mapping of CIKs to company tickers and names"""
        url = f"{self.BASE_URL}/files/company_tickers.json"
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(url, headers=self.headers)
            response.raise_for_status()
            return response.json()

    async def get_company_submissions(self, cik: str) -> Dict:
        """Get all submissions for a company by CIK"""
        # Ensure CIK is 10 digits with leading zeros
        formatted_cik = cik.zfill(10)
        url = f"{self.BASE_URL}/Archives/edgar/data/{formatted_cik}/submissions.json"
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(url, headers=self.headers)
            response.raise_for_status()
            return response.json()

    async def get_company_facts(self, cik: str) -> Dict:
        """Get XBRL company facts for a company by CIK"""
        formatted_cik = cik.zfill(10)
        url = f"{self.BASE_URL}/api/xbrl/companyfacts/CIK{formatted_cik}.json"
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(url, headers=self.headers)
            response.raise_for_status()
            return response.json()

    def get_filing_url(self, cik: str, accession_number: str, filename: str) -> str:
        """Generate URL for a filing file"""
        formatted_cik = cik.zfill(10)
        formatted_accession = accession_number.replace("-", "")
        return f"{self.EDGAR_BASE}/{formatted_cik}/{formatted_accession}/{filename}"

    async def download_filing_text(self, cik: str, accession_number: str, primary_document: str) -> Optional[str]:
        """Download the primary document of a filing"""
        url = self.get_filing_url(cik, accession_number, primary_document)
        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                response = await client.get(url, headers=self.headers)
                response.raise_for_status()
                return response.text
        except httpx.HTTPError:
            return None


# Singleton instance
sec_client = SECAPIClient()
