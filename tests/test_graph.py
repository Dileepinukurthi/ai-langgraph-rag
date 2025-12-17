from app.graph import app_graph

def test_weather_route():
    result = app_graph.invoke({"query": "weather in London"})
    assert "Weather in" in result["response"]

def test_rag_route():
    result = app_graph.invoke({"query": "What is this document about?"})
    assert isinstance(result["response"], str)
    assert len(result["response"]) > 0
