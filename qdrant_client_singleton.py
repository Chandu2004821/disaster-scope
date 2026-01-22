from qdrant_client import QdrantClient

# Persistent local Qdrant (NO Docker)
client = QdrantClient(path="./qdrant_data")

