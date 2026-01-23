from fastapi import FastAPI
from pydantic import BaseModel
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
from sentence_transformers import SentenceTransformer
import uuid, time
#----------------------------
# CONFIG (QDRANT CLOUD)
# ----------------------------
QDRANT_URL = "https://9c23efe3-0566-4977-b850-3239a206d8e6.us-east4-0.gcp.cloud.qdrant.io"
QDRANT_API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.Sj2I3yfQ6TIxW9teKNamabzKD_57-idsd3SY6V13kWY"

COLLECTION = "disaster_scope"
VECTOR_SIZE = 384


# INIT
# ----------------------------
app = FastAPI(title="DisasterScope – Qdrant Cloud Powered")

client = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY
)


# Create collection safely 
try:
    client.create_collection(
        collection_name=COLLECTION,
        vectors_config={
            "size": VECTOR_SIZE,
            "distance": "Cosine"
        }
    )
except Exception:
    pass

model = SentenceTransformer("all-MiniLM-L6-v2")

# ---------- Schemas ----------

class IngestItem(BaseModel):
    text: str
    modality: str
    location: str
    severity: str

class SearchQuery(BaseModel):
    query: str

# ---------- APIs ----------

@app.post("/ingest")
def ingest(item: IngestItem):
    vector = model.encode(item.text).tolist()

    client.upsert(
        collection_name=COLLECTION,
        points=[
            PointStruct(
                id=str(uuid.uuid4()),
                vector=vector,
                payload={
                    "content": item.text,
                    "modality": item.modality,
                    "location": item.location,
                    "severity": item.severity,
                    "timestamp": int(time.time())
                }
            )
        ]
    )
    return {"status": "ingested"}

@app.post("/search")
def search(q: SearchQuery):
    query_vector = model.encode(q.query).tolist()

    results = client.search(
        COLLECTION,
        query_vector,
        limit=5
    )

    return [
        {
            "score": r.score,
            "content": r.payload["content"],
            "severity": r.payload["severity"]
        }
        for r in results
    ]

@app.post("/recommend")
def recommend(q: SearchQuery):
    query_vector = model.encode(q.query).tolist()

    results = client.search(
        COLLECTION,
        query_vector,
        limit=5
    )

    severity_score = sum(
        1 for r in results if r.payload["severity"] in ["high", "critical"]
    )

    decision = (
        "IMMEDIATE RESCUE REQUIRED"
        if severity_score >= 2
        else "MONITOR SITUATION"
    )

    return {
        "decision": decision,
        "evidence": [r.payload["content"] for r in results]
    }
