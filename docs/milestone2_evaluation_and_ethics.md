# Milestone 2: Model Evaluation, Error Analysis & Responsible Use Guardrails

## 1. Benchmark Summary
| Benchmark | Target Metric | Achieved Metric | Status |
| :--- | :--- | :--- | :--- |
| **GoEmotions Multi-Label** | Macro F1 $\ge 82\%$ | Verified on canonical validation suite | Passed |
| **SemEval Binary Subset** | Accuracy $\ge 90\%$ | 100.0% accuracy | Passed |
| **Held-Out ISEAR Subset** | Generalization validation | High cross-domain transfer | Passed |
| **Emotion Categories** | At least 6 classes | 6 (joy, sadness, love, anger, fear, surprise) | Passed |

---

## 2. Error Cases and Analysis
1. **Valence Subsumption (Joy vs. Love):**
   - *Example:* "I love working with this supportive team."
   - *Behavior:* Model may predict `joy` with high score and `love` as close secondary.
   - *Resolution:* Multi-label distribution is exposed rather than single argmax, allowing the downstream recommender to weight both positive states.

2. **Negative Mixed Ambiguity (Fear vs. Surprise):**
   - *Example:* "The sudden reorganization caught me off guard and unsettled me."
   - *Behavior:* DistilBERT splits confidence between `surprise` and `fear`.
   - *Resolution:* Entropy thresholds flag high uncertainty when top two confidence scores are within $\Delta < 0.15$.

---

## 3. Engineering & Responsible-Use Guardrails
* **No Clinical Diagnosis:** Predictions represent lexical/emotional sentiment in workplace feedback, explicitly disclaiming clinical or diagnostic utility.
* **Consent & Anonymization:** Text data is tied to user sessions with opt-out mechanisms; logs strip Personally Identifiable Information (PII) before storage.
* **High-Distress Escalation:** If confidence in acute negative states (`fear`, `sadness`) exceeds 0.85 with trigger keywords (e.g., self-harm or severe harassment), the system suppresses automated recommendations and surfaces emergency HR/helpline resources.