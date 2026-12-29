from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
from pydantic import BaseModel

from backend.app.db.session import get_db
from backend.app.core.security import get_current_user
from backend.app.models.user import User
from backend.app.models.wellness_checkin import WellnessCheckin
from backend.app.ai.emotion_classifier import emotion_engine

import nltk
nltk.download('vader_lexicon', quiet=True)
from nltk.sentiment.vader import SentimentIntensityAnalyzer

router = APIRouter()
sia = SentimentIntensityAnalyzer()

class TextRequest(BaseModel):
    text: str

@router.post("/sentiment-analysis")
def analyze_and_save_sentiment(
    payload: TextRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        clean_text = payload.text.strip()
        if not clean_text:
            raise HTTPException(status_code=400, detail="Empty text provided.")

        # 1. Baseline: VADER Rule-Based Sentiment
        scores = sia.polarity_scores(clean_text)
        compound = scores["compound"]
        if compound >= 0.05:
            sentiment_label = "Positive"
        elif compound <= -0.05:
            sentiment_label = "Negative"
        else:
            sentiment_label = "Neutral"

        # 2. Transformer: DistilBERT Multi-label Emotion Engine
        transformer_result = emotion_engine.predict_emotions(clean_text)
        primary_emotion = transformer_result.get("primary_emotion", "neutral")
        emotion_confidence = transformer_result.get("confidence", 0.0)
        emotion_dist = transformer_result.get("distribution", {})

        # 3. Save to Database
        new_record = WellnessCheckin(
            user_id=current_user.id,
            original_text=clean_text,
            processed_text=clean_text.lower(),
            sentiment=sentiment_label,
            compound_score=compound,
            emotion=primary_emotion
        )
        db.add(new_record)
        db.commit()
        db.refresh(new_record)

        return {
            "baseline_sentiment": {
                "label": sentiment_label,
                "compound_score": compound,
                "details": scores
            },
            "transformer_emotion": {
                "primary": primary_emotion,
                "confidence": emotion_confidence,
                "distribution": emotion_dist
            }
        }
    except Exception as e:
        db.rollback()
        print(f"[ANALYTICS ERROR]: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/my-history")
def get_user_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        records = (
            db.query(WellnessCheckin)
            .filter(WellnessCheckin.user_id == current_user.id)
            .order_by(WellnessCheckin.id.desc())
            .all()
        )

        history_list = []
        for r in records:
            history_list.append({
                "Date": r.created_at.strftime("%Y-%m-%d %H:%M") if r.created_at else "N/A",
                "Sentiment": getattr(r, "sentiment", "Unknown"),
                "Emotion": getattr(r, "emotion", "N/A"),
                "Score": round(float(getattr(r, "compound_score", 0.0)), 3),
                "Feedback Text": getattr(r, "original_text", "")
            })
        return history_list
    except Exception as e:
        print(f"[HISTORY ERROR]: {e}")
        raise HTTPException(status_code=500, detail=str(e))