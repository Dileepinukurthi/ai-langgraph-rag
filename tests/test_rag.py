from app.rag import rag_query

def test_rag():
    assert isinstance(rag_query("test"), str)
