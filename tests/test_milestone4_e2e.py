import time
import pytest
from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_end_to_end_recommendation_and_feedback():
    # 1. Valid reflection input -> Emotion classification -> Recommendation
    res = client.post("/api/v1/assistant/chat", json={
        "message": "I have three major project deadlines tomorrow and feel anxious."
    })
    assert res.status_code == 200
    data = res.json()
    assert "detected_emotion" in data
    assert "title" in data
    assert data["latency_ms"] < 5000

    # 2. Feedback loop (Accept)
    fb_res = client.post("/api/v1/assistant/feedback", json={
        "emotion": data["detected_emotion"],
        "suggestion_title": data["title"],
        "accepted": True,
        "written_feedback": "Helpful 15-minute breakdown"
    })
    assert fb_res.status_code == 200
    assert fb_res.json()["acceptance_rate_pct"] >= 80.0

def test_error_case_empty_input():
    # Negative / error case verification
    res = client.post("/api/v1/assistant/chat", json={"message": "   "})
    assert res.status_code == 400

def test_benchmark_500_entries_under_2_minutes():
    from backend.app.ai.wellness_assistant import generate_wellness_response
    samples = [
        "Thrilled about the product release!",
        "Anxious about meeting the sprint deadline.",
        "Frustrated with unclear requirements.",
        "Thankful for supportive teammates."
    ]
    start = time.perf_counter()
    for i in range(500):
        out = generate_wellness_response(samples[i % len(samples)])
        assert "detected_emotion" in out
    total_seconds = time.perf_counter() - start
    print(f"\n[BENCHMARK] 500 entries processed in {total_seconds:.2f}s (Target: <120s)")
    assert total_seconds < 120.0