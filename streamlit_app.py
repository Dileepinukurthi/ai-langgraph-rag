import streamlit as st
from app.graph import app_graph
from app.rag import ingest_pdf

st.title("AI LangGraph RAG Demo")

if st.button("Ingest PDF"):
    ingest_pdf("data/sample.pdf")
    st.success("PDF ingested!")

query = st.text_input("Ask a question")

if query:
    result = app_graph.invoke({"query": query})
    st.write(result["response"])
