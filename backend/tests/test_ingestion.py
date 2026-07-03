"""
Tests for ingestion module
"""
import pytest
from app.ingestion.text_processor import text_processor


def test_text_cleaning():
    """Test HTML cleaning"""
    html = "<html><body><p>Test text.</p><script>alert('bad')</script></body></html>"
    clean = text_processor.clean_html(html)
    assert "alert" not in clean
    assert "Test text" in clean


def test_text_chunking():
    """Test text chunking"""
    long_text = "Hello world. " * 100
    chunks = text_processor.chunk_text(long_text)
    assert len(chunks) > 0
    for chunk in chunks:
        assert len(chunk) > 0
