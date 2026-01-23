🌍 DisasterScope

Multimodal Disaster Response Agent using Qdrant Cloud & FastAPI

🚨 Problem Statement

During disasters (floods, earthquakes, cyclones), information comes from multiple sources such as satellite images, emergency calls, and field reports.
Emergency responders struggle to search, remember, and act on this rapidly growing, multimodal data in real time.

There is a need for an AI system that can:

Store disaster information persistently

Retrieve relevant evidence semantically

Recommend urgent response actions based on severity

💡 Solution Overview

DisasterScope is a FastAPI-based AI system powered by Qdrant Cloud that enables:

🔍 Semantic Search over disaster-related data

🧠 Long-term Vector Memory for historical disaster information

🚑 Evidence-based Recommendations for emergency response

The system ingests multimodal signals (text descriptions of images, audio logs, and reports), embeds them into vectors, and stores them in Qdrant Cloud for reliable retrieval and decision-making.

🏗️ System Architecture
Client (Browser / Swagger UI)
        |
        v
FastAPI Backend
        |
        v
Qdrant Cloud (Vector Database)
        |
        v
Sentence-Transformers (Embeddings)

🧩 Key Features
1. Multimodal Ingestion

Satellite image descriptions

Emergency audio call summaries

Field text reports
(All converted into embeddings)

2. Semantic Search

Retrieves the most relevant disaster evidence using vector similarity

3. Long-Term Memory

Disaster data persists across sessions using Qdrant Cloud

4. Recommendation Engine

Analyzes retrieved evidence

Outputs actionable decisions such as IMMEDIATE RESCUE REQUIRED

🛠️ Tech Stack
Component	       Technology
API Framework	    FastAPI
Vector Database  	Qdrant Cloud
Embeddings	      Sentence-Transformers
Language	        Python
Deployment	      Local API (No Docker)

🚀 How to Run the Project
1️⃣ Clone Repository
git clone https://github.com/Chandu2004821/disaster-scope
cd disaster-scope

2️⃣ Create & Activate Virtual Environment
python -m venv venv
venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run FastAPI Server
uvicorn app:app --reload

📘 How to Use (Very Important)
🔹 Open Swagger UI

Open this in your browser:

http://127.0.0.1:8000/docs

🔹 Ingest Disaster Data

POST /ingest

{
  "text": "Emergency call reports people trapped on rooftops",
  "modality": "audio",
  "location": "Danapur",
  "severity": "critical"
}

🔹 Search Disaster Evidence

POST /search

{
  "query": "trapped people flooding"
}

🔹 Get Recommendation

POST /recommend

{
  "query": "areas with trapped people and flooding"
}


Example Output:

{
  "decision": "IMMEDIATE RESCUE REQUIRED",
  "evidence": [
    "Emergency call reports people trapped on rooftops",
    "Satellite image shows severe flooding near Danapur"
  ]
}

🔐 Ethics & Responsibility

No personal or sensitive data stored

Evidence-backed recommendations (no hallucinations)

Transparent retrieval and reasoning

Designed for decision support, not autonomous control

⚠️ Limitations

Uses textual representations of multimodal data

Severity logic is rule-based (can be enhanced with ML)

Depends on embedding quality

🌟 Why Qdrant?

Qdrant Cloud enables:

High-performance vector search

Persistent long-term memory

Scalable, production-ready deployment

Reliable retrieval for safety-critical systems
