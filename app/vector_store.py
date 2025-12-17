from qdrant_client import QdrantClient
from langchain.vectorstores import Qdrant
from app.embeddings import embeddings

client = QdrantClient(":memory:")

vector_store = Qdrant(
    client=client,
    collection_name="docs",
    embedding=embeddings
)
