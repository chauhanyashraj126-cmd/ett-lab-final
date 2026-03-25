from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.services.rag_engine import RagEngine

app = FastAPI(title="Incident Response Assistant API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # For dev purposes
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

rag_engine = RagEngine()

class AlertPayload(BaseModel):
    alert_text: str

@app.on_event("startup")
async def startup_event():
    # Ingest data or load chroma index on startup
    rag_engine.load_or_create_index()

@app.get("/api/health")
def health_check():
    return {"status": "ok"}

@app.post("/api/alerts/simulate")
def simulate_alert(payload: AlertPayload):
    # Pass the alert text to the RAG engine for analysis
    analysis = rag_engine.analyze_alert(payload.alert_text)
    return analysis
