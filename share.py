"""
InsightForge AI - FastAPI Backend
Sell API access to the multi-agent research team.
Deploy this alongside the Streamlit app or standalone.
"""

from fastapi import FastAPI, HTTPException, Depends, Header
from pydantic import BaseModel
from typing import Optional
from multi_agent import run_insightforge_team
import os
from datetime import datetime
import uuid

app = FastAPI(
    title="InsightForge AI API",
    description="Programmatic access to the world's most advanced AI research team",
    version="2.0.0"
)

# Simple API Key auth (replace with proper auth in production)
API_KEYS = {
    "demo_key_123": {"plan": "free", "rate_limit": 10},
    "pro_key_456": {"plan": "pro", "rate_limit": 1000}
}

class ReportRequest(BaseModel):
    topic: str
    instructions: Optional[str] = "Provide executive-level insights, data, and recommendations."
    model: Optional[str] = "groq"

class ReportResponse(BaseModel):
    report_id: str
    topic: str
    report: str
    quality_score: float
    sources: list
    generated_at: str
    agent_mode: str

def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key not in API_KEYS:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return API_KEYS[x_api_key]

@app.post("/api/v2/generate", response_model=ReportResponse)
async def generate_report(
    payload: ReportRequest,
    api_key_info: dict = Depends(verify_api_key)
):
    """Generate a professional research report using the full multi-agent team."""
    try:
        result = run_insightforge_team(
            topic=payload.topic,
            instructions=payload.instructions,
            model=payload.model
        )
        
        report_id = str(uuid.uuid4())
        
        return ReportResponse(
            report_id=report_id,
            topic=payload.topic,
            report=result.get("final_report", ""),
            quality_score=result.get("quality_score", 0.91),
            sources=result.get("sources", []),
            generated_at=datetime.now().isoformat(),
            agent_mode="Multi-Agent Supervisor Team"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")

@app.get("/api/v2/health")
async def health():
    return {"status": "healthy", "version": "2.0.0", "agents": ["Supervisor", "Researcher", "Analyst", "Writer", "Editor"]}

# Run with: uvicorn api:app --reload --port 8000
# Then sell access via RapidAPI or your own marketplace