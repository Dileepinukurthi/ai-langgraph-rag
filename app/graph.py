from langgraph.graph import StateGraph
from typing import TypedDict
from app.weather import get_weather
from app.rag import rag_query
from app.llm import llm

class AgentState(TypedDict):
    query: str
    response: str

def extract_city(query: str) -> str:
    prompt = f"""
    Extract the city name from the query.
    Query: "{query}"
    Only return the city name, nothing else.
    """
    return llm.invoke(prompt).content.strip()

def router(state: AgentState):
    prompt = f"""
    Classify the query into one category:
    - weather
    - document

    Query: "{state['query']}"
    Respond with only one word.
    """
    decision = llm.invoke(prompt).content.strip().lower()
    return "weather" if "weather" in decision else "rag"

def weather_node(state: AgentState):
    city = extract_city(state["query"])
    state["response"] = get_weather(city)
    return state

def rag_node(state: AgentState):
    context = rag_query(state["query"])
    prompt = f"""
    Answer the question using the context below.

    Context:
    {context}

    Question:
    {state['query']}
    """
    state["response"] = llm.invoke(prompt).content
    return state

graph = StateGraph(AgentState)
graph.add_node("weather", weather_node)
graph.add_node("rag", rag_node)

graph.set_conditional_entry_point(router)
graph.add_edge("weather", "__end__")
graph.add_edge("rag", "__end__")

app_graph = graph.compile()
