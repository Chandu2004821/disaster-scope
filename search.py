from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

COLLECTION_NAME = "disaster_scope"

client = QdrantClient(":memory:")
model = SentenceTransformer("all-MiniLM-L6-v2")

def search(query):
    vector = model.encode(query).tolist()
    return client.search(
        collection_name=COLLECTION_NAME,
        query_vector=vector,
        limit=5
    )
