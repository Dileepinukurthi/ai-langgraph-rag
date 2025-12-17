from langgraph.graph import StateGraph
from typing import TypedDict
from app.weather import get_weather
from app.rag import rag_query
from app.llm import llm

class AgentState(TypedDict):
    query: str
    response: str

def router(state):
    if "weather" in state["query"].lower():
        return "weather"
    return "rag"

def weather_node(state):
    state["response"] = get_weather(state["query"].split()[-1])
    return state

def rag_node(state):
    context = rag_query(state["query"])
    state["response"] = llm.predict(f"Answer using context:\n{context}")
    return state

graph = StateGraph(AgentState)
graph.add_node("weather", weather_node)
graph.add_node("rag", rag_node)

graph.set_conditional_entry_point(router)
graph.add_edge("weather", "__end__")
graph.add_edge("rag", "__end__")

app_graph = graph.compile()
