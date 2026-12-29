import time
from typing import Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from backend.app.ai.wellness_assistant import generate_wellness_response

router = APIRouter()

# Tracks accept/reject telemetry for Milestone 3 Mentor Checklist
_FEEDBACK_LOG = []

class AssistantRequest(BaseModel):
    message: str


class SuggestionFeedback(BaseModel):
    emotion: str
    suggestion_title: str
    accepted: bool  # True = Accept, False = Reject
    written_feedback: Optional[str] = ""

@router.post("/chat")
def chat_with_assistant(payload: AssistantRequest):
    if not payload.message or not payload.message.strip():
        raise HTTPException(status_code=400, detail="Reflection text cannot be empty.")

    start_time = time.perf_counter()
    result = generate_wellness_response(payload.message)
    elapsed_ms = round((time.perf_counter() - start_time) * 1000, 2)

    result["latency_ms"] = elapsed_ms
    return result

@router.post("/feedback")
def record_suggestion_feedback(payload: SuggestionFeedback):
    from datetime import datetime
    _FEEDBACK_LOG.append({
        "emotion": payload.emotion,
        "suggestion_title": payload.suggestion_title,
        "status": "Accepted" if payload.accepted else "Rejected",
        "accepted": payload.accepted,
        "written_feedback": (payload.written_feedback or "").strip() or "No written note",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    total = len(_FEEDBACK_LOG)
    accepted_count = sum(1 for item in _FEEDBACK_LOG if item["accepted"])
    acceptance_rate = round((accepted_count / total) * 100, 1) if total > 0 else 0.0

    return {
        "status": "recorded",
        "total_responses": total,
        "accepted_count": accepted_count,
        "acceptance_rate_pct": acceptance_rate
    }
@router.get("/metrics")
def get_recommendation_metrics():
    total = len(_FEEDBACK_LOG)
    accepted_count = sum(1 for item in _FEEDBACK_LOG if item["accepted"])
    acceptance_rate = round((accepted_count / total) * 100, 1) if total > 0 else 0.0
    return {
        "total_responses": total,
        "accepted_count": accepted_count,
        "acceptance_rate_pct": acceptance_rate,
        "target_threshold_pct": 75.0
    }