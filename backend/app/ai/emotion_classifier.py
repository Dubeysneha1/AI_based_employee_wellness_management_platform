from transformers import pipeline


class EmotionEngine:

  def __init__(self):
    self.model_name = "bhadresh-savani/distilbert-base-uncased-emotion"
    self._classifier = None

  @property
  def classifier(self):
    if self._classifier is None:
      print("[INFO] Loading DistilBERT emotion model into memory...")
      self._classifier = pipeline(
          "text-classification",
          model=self.model_name,
          top_k=None,
          device=-1,  # CPU execution
      )
      print("[INFO] DistilBERT emotion model ready.")
    return self._classifier

  def predict_emotions(self, text: str):
    if not text or not text.strip():
      return {
          "primary_emotion": "neutral",
          "confidence": 0.0,
          "distribution": {},
      }

    try:
      results = self.classifier(text)[0]
      sorted_results = sorted(results, key=lambda x: x["score"], reverse=True)
      primary = sorted_results[0]
      distribution = {
          item["label"]: round(float(item["score"]), 4)
          for item in sorted_results
      }
      return {
          "primary_emotion": primary["label"],
          "confidence": round(float(primary["score"]), 4),
          "distribution": distribution,
      }
    except Exception as e:
      print(f"[EMOTION CLASSIFIER ERROR]: {e}")
      return {
          "primary_emotion": "error",
          "confidence": 0.0,
          "distribution": {},
          "error": str(e),
      }


emotion_engine = EmotionEngine()