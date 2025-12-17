from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from app.vector_store import vector_store

def ingest_pdf(path: str):
    loader = PyPDFLoader(path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(docs)

    vector_store.add_documents(chunks)

def rag_query(query: str):
    docs = vector_store.similarity_search(query, k=3)
    return "\n".join([d.page_content for d in docs])
