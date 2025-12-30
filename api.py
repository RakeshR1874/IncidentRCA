from fastapi import FastAPI
from pydantic import BaseModel

from app.incident_analyzer import IncidentAnalyzer

app = FastAPI(
    title="LatentScope Incident Analysis API",
    description="Root Cause Analysis service with confidence scoring and explanations",
    version="1.0.0"
)

analyzer = IncidentAnalyzer()


class AnalyzeRequest(BaseModel):
    case_id: str


@app.post("/analyze")
def analyze_incident(request: AnalyzeRequest):
    result = analyzer.analyze(request.case_id)
    return result
