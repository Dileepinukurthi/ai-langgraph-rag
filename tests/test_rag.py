# tests/test_rag.py
from langchain.schema import Document
from app import rag

def test_rag_query_without_ingestion():
    result = rag.rag_query("What is this document about?")
    assert "upload" in result.lower()
