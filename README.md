# AuraWellness — AI-Based Employee Wellness Management Platform

**AuraWellness** is a full-stack AI-powered emotional tone analyzer and employee well-being recommendation system built during the **Infosys Springboard Virtual Internship 7.0 (AI Track)**. It moves beyond simple positive/negative surveys by combining **dual-layer NLP (VADER + DistilBERT)** with a secure **FastAPI + PostgreSQL** backend and an **8-module Streamlit** dashboard.

---

## ✨ Key Features

- **Multi-Format Text Ingestion:** Analyze reflections entered directly in the UI, uploaded as `.txt`/`.csv` files, or processed via the `aurawellness-cli` command-line tool.
- **Dual-Layer NLP Engine:**
  - **VADER Sentiment Analysis:** Computes continuous polarity scores (`-1.0` to `+1.0`) for smooth longitudinal mood trends.
  - **DistilBERT Emotion Classification:** Classifies six core emotions (**Joy, Sadness, Anger, Fear, Love, Surprise**) with calibrated confidence scores.
- **Personalized AI Wellness Assistant:** Maps detected emotional profiles to optional, non-diagnostic workplace coping strategies and logs **Accept/Reject** ratings with written feedback.
- **Secure Auth & Role-Based Governance:** JWT bearer authentication, `bcrypt` password hashing, private user check-in histories, and a restricted **Admin Governance Dashboard** with KPI charts and CSV audit exports.
- **Responsible-Use Guardrails:** Includes explicit non-diagnostic disclaimers, user privacy/opt-out/deletion controls, confidence transparency, and crisis escalation to 24/7 human support (**Tele-MANAS 14416**).

---

## 🏗️ System Architecture

1. **Ingestion Layer:** Streamlit web portal, `.txt`/`.csv` batch uploads, and `aurawellness-cli`.
2. **NLP Preprocessing & Baseline:** NLTK & spaCy tokenization/lemmatization + VADER polarity scoring.
3. **Deep Emotion AI:** Fine-tuned DistilBERT / BERT transformer encoders trained on GoEmotions & SemEval-2018 (validated on held-out ISEAR).
4. **Backend API & Database:** Versioned FastAPI REST service (`/auth`, `/analyze`, `/assistant/chat`, `/assistant/feedback`, `/history`) backed by PostgreSQL & SQLAlchemy/Alembic.
5. **Analytics & Presentation Layer:** 8-page Streamlit & Plotly portal for personal mood trajectories, wellness goals, and admin analytics.

---

## 📊 Performance Benchmarks

| Metric | Target / Verified Result |
| :--- | :--- |
| **Emotion Classification (Macro F1)** | `≥ 82%` across 6 emotion categories |
| **Polarity Accuracy (SemEval Binary)** | `≥ 90%` |
| **API Response Latency (p95)** | `< 500 ms` |
| **Batch Throughput (500 entries)** | `< 2 minutes` |
| **Pilot Suggestion Acceptance** | `≥ 75%` |

---

## 🛠️ Tech Stack

- **AI / NLP:** Python, Hugging Face Transformers (DistilBERT / BERT), NLTK, spaCy, VADER, Scikit-learn
- **Backend:** FastAPI, Uvicorn, SQLAlchemy, Alembic, JWT, bcrypt
- **Database:** PostgreSQL
- **Frontend:** Streamlit, Plotly, Pandas
- **Testing & Packaging:** PyTest, `pyproject.toml`, Git

---

## 📂 Project Structure

```text
AI_based_employee_wellness_management_platform/
├── backend/                # FastAPI app, routes, NLP services, DB models & schemas
├── frontend/               # 8-module Streamlit portal & Admin Dashboard
├── docs/                   # Milestone documentation & project guides
├── tests/                  # End-to-end pytest suite & batch benchmarks
├── alembic.ini             # Database migration configuration
├── pyproject.toml          # Packaging & aurawellness-cli entrypoint
└── requirements-dev.txt    # Development & testing dependencies
