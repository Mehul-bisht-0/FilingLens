import re
from typing import List, Dict
from bs4 import BeautifulSoup


class TextProcessor:
    @staticmethod
    def clean_html(html: str) -> str:
        """Clean HTML and extract plain text"""
        soup = BeautifulSoup(html, "lxml")
        
        # Remove script, style, and other non-content elements
        for element in soup(["script", "style", "noscript", "xbrl"]):
            element.decompose()
        
        text = soup.get_text(separator="\n", strip=True)
        
        # Clean up whitespace
        text = re.sub(r"\s+", " ", text)
        text = re.sub(r"\n\s*\n", "\n\n", text)
        return text

    @staticmethod
    def chunk_text(text: str, chunk_size: int = 1000, chunk_overlap: int = 200) -> List[str]:
        """Split text into chunks with overlap"""
        chunks = []
        start = 0
        text_length = len(text)
        
        while start < text_length:
            end = min(start + chunk_size, text_length)
            
            # Try to find a natural break point
            if end < text_length:
                # Look for period, newline, or space
                break_points = [
                    text.rfind(".", start, end),
                    text.rfind("\n", start, end),
                    text.rfind(" ", start, end),
                ]
                valid_breaks = [bp for bp in break_points if bp > start]
                if valid_breaks:
                    end = max(valid_breaks) + 1  # Include the period
            
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
            
            # Move start, accounting for overlap
            start = end - chunk_overlap if end < text_length else end
        
        return chunks

    @staticmethod
    def extract_sections(text: str) -> List[Dict]:
        """Try to extract sections from 10-K/10-Q"""
        # Simple section extraction (placeholder - this can be enhanced)
        sections = []
        # Common section headers
        section_patterns = [
            r"ITEM\s+\d+\.\s+[A-Z][^\n]+",
            r"PART\s+\w+",
        ]
        
        for pattern in section_patterns:
            matches = list(re.finditer(pattern, text, re.IGNORECASE))
        
        return sections


text_processor = TextProcessor()
