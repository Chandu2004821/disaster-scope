from qdrant_client import QdrantClient
from qdrant_client_singleton import client
from qdrant_client.models import VectorParams, Distance

COLLECTION_NAME = "disaster_scope"
VECTOR_SIZE = 384

client = QdrantClient(":memory:")

def setup_collection():
    client.recreate_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=VECTOR_SIZE,
            distance=Distance.COSINE
        )
    )
    print("Qdrant collection created:", COLLECTION_NAME)


