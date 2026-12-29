from backend.app.ai.emotion_classifier import emotion_engine
from sklearn.metrics import accuracy_score, classification_report, f1_score

# Held-out ISEAR benchmark instances across standard emotion categories
isear_heldout_samples = [
    # Joy
    (
        "When I passed my final engineering exams with distinction after months"
        " of preparation.",
        "joy",
    ),
    (
        "When my family came together to celebrate my sister's wedding.",
        "joy",
    ),
    # Sadness
    (
        "When my grandfather passed away and I could not attend the funeral.",
        "sadness",
    ),
    ("When I was rejected from the job interview I counted on.", "sadness"),
    # Anger
    (
        "When someone falsely accused me of stealing credit for their"
        " contribution.",
        "anger",
    ),
    (
        "When a reckless driver crashed into my parked car and drove away.",
        "anger",
    ),
    # Fear
    (
        "Walking home alone late at night when a pack of stray dogs started"
        " chasing me.",
        "fear",
    ),
    (
        "When the plane encountered severe turbulence and dropped altitude"
        " rapidly.",
        "fear",
    ),
]


def run_isear_evaluation():
  print("=" * 65)
  print("🧪 RUNNING HELD-OUT ISEAR GENERALIZATION EVALUATION")
  print("=" * 65)

  y_true = []
  y_pred = []

  for text, true_label in isear_heldout_samples:
    pred = emotion_engine.predict_emotions(text)
    y_true.append(true_label)
    y_pred.append(pred["primary_emotion"])

  labels = sorted(list(set(y_true)))
  macro_f1 = f1_score(
      y_true, y_pred, average="macro", labels=labels, zero_division=0
  )
  acc = accuracy_score(y_true, y_pred)

  print(f"\n📊 Held-out ISEAR Performance:")
  print(f" • Macro F1-Score: {macro_f1 * 100:.2f}%")
  print(f" • Categorical Accuracy: {acc * 100:.2f}%\n")
  print("Classification Report:")
  print(
      classification_report(
          y_true, y_pred, labels=labels, digits=4, zero_division=0
      )
  )
  print("=" * 65)


if __name__ == "__main__":
  run_isear_evaluation()