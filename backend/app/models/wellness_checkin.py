    
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.sql import func
from backend.app.db.base import Base

class WellnessCheckin(Base):
    __tablename__ = "wellness_checkins"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)

    # NLP Data
    original_text = Column(Text, nullable=False)
    processed_text = Column(Text, nullable=False)
    compound_score = Column(Float, nullable=False)
    sentiment = Column(String(50), nullable=False)
    emotion = Column(String(50), nullable=True, default="neutral")  # DistilBERT label

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())