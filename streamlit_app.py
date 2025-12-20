import streamlit as st
import tempfile
import os

from app.graph import app_graph
from app.rag import ingest_pdf

st.set_page_config(page_title="LangGraph RAG Demo", layout="centered")
st.title("AI Weather Forecast")

uploaded_file = st.file_uploader(
    "Upload a PDF document",
    type=["pdf"]
)

if uploaded_file is not None:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.read())
        temp_pdf_path = tmp_file.name

    if st.button("Ingest Uploaded PDF"):
        try:
            ingest_pdf(temp_pdf_path)
            st.success("✅ PDF ingested successfully! You can now ask questions.")
        except Exception as e:
            st.error(str(e))

st.divider()

# ---- Chat Interface ----
query = st.text_input("Ask a question")

if query:
    result = app_graph.invoke({"query": query})
    st.write("### 🤖 Response")
    st.write(result["response"])
