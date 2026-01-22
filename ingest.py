from qdrant_client_singleton import client
from qdrant_client.models import PointStruct
from sentence_transformers import SentenceTransformer
import uuid, time

COLLECTION_NAME = "disaster_scope"
model = SentenceTransformer("all-MiniLM-L6-v2")

def ingest_sample_data():
    data = [
        ("Satellite image shows severe flooding near Danapur", "image", "Danapur", "high"),
        ("Emergency call reports people trapped on rooftops", "audio", "Danapur", "critical"),
        ("Field report confirms road blockage and rising water", "text", "Danapur", "high"),
    ]

    for text, modality, location, severity in data:
        vector = model.encode(text).tolist()
        point = PointStruct(
            id=str(uuid.uuid4()),
            vector=vector,
            payload={
                "modality": modality,
                "location": location,
                "severity": severity,
                "timestamp": int(time.time()),
                "content": text
            }
        )
        client.upsert(collection_name=COLLECTION_NAME, points=[point])

    print("Sample disaster data ingested")
