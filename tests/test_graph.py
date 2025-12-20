# tests/test_graph.py
from app.graph import router

def test_weather_route():
    state = {"query": "What is the weather in Delhi?"}
    decision = router(state)
    assert decision == "weather"

def test_rag_route():
    state = {"query": "Explain LangGraph"}
    decision = router(state)
    assert decision == "rag"
