from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Qdrant
from app.embeddings import embeddings
from app.vector_store import client, COLLECTION_NAME

vector_store = None  # global store

def ingest_pdf(path: str):
    global vector_store

    loader = PyPDFLoader(path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(docs)

    vector_store = Qdrant.from_documents(
        documents=chunks,
        embedding=embeddings,
        client=client,
        collection_name=COLLECTION_NAME
    )

def rag_query(query: str):
    if vector_store is None:
        return "Please ingest the PDF first."

    docs = vector_store.similarity_search(query, k=3)
    return "\n".join([d.page_content for d in docs])
