import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Wellness Insights | Aura", layout="wide")

# ----------------- WARM LUXE CSS PALETTE -----------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,700;1,400&display=swap');

    .stApp {
        background-color: #FAF7F2;
        color: #3E2723;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* Page Header */
    .dash-header {
        background: linear-gradient(135deg, #F3ECE2 0%, #E8DBC9 100%);
        border: 1px solid #DFCEB7;
        border-radius: 18px;
        padding: 2rem 2.2rem;
        margin-bottom: 2rem;
    }
    .dash-title {
        font-family: 'Playfair Display', serif;
        font-size: 2.3rem;
        color: #3E2723;
        font-weight: 700;
        margin: 0;
    }
    .dash-subtitle {
        color: #7D6B5D;
        font-size: 1rem;
        margin-top: 0.3rem;
    }

    /* Metric Cards in Warm Ivory & Beige */
    .metric-card {
        background-color: #FFFFFF;
        border: 1px solid #E5D9C8;
        border-radius: 16px;
        padding: 1.2rem 1.4rem;
        box-shadow: 0 4px 15px rgba(74, 53, 37, 0.04);
        border-top: 4px solid #B46B48;
    }
    .metric-label {
        font-size: 0.85rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #8D7B6D;
        margin-bottom: 0.3rem;
    }
    .metric-value {
        font-family: 'Playfair Display', serif;
        font-size: 2rem;
        font-weight: 700;
        color: #3E2723;
    }

    /* Chart Section Card */
    .chart-panel {
        background-color: #FFFFFF;
        border: 1px solid #E5D9C8;
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 4px 15px rgba(74, 53, 37, 0.04);
        margin-bottom: 1.5rem;
    }
    .chart-title {
        font-family: 'Playfair Display', serif;
        font-size: 1.25rem;
        color: #4A3525;
        font-weight: 600;
        margin-bottom: 0.8rem;
    }

    /* Dataframe styling */
    [data-testid="stDataFrame"] {
        border-radius: 12px;
        border: 1px solid #E5D9C8;
        background-color: #FFFFFF;
    }
</style>
""", unsafe_allow_html=True)

# ----------------- AUTHENTICATION VERIFICATION -----------------
token = st.session_state.get("token")
if not token:
    st.markdown("""
    <div style="background-color: #F8ECE8; border: 1px solid #E7C2B7; padding: 1.5rem; border-radius: 14px; color: #8A3E2D;">
        <strong>Session Expired or Inactive:</strong> Please sign in from the main landing page to view your wellness timeline.
    </div>
    """, unsafe_allow_html=True)
    st.stop()

headers = {"Authorization": f"Bearer {token}"}
api_url = "http://127.0.0.1:8000/api/v1/analytics/my-history"

try:
    response = requests.get(api_url, headers=headers)
    if response.status_code == 200:
        data = response.json()
    else:
        st.error(f"Unable to load wellness history (HTTP {response.status_code})")
        st.stop()
except Exception as e:
    st.error(f"Cannot reach backend server: {e}")
    st.stop()

if not data:
    st.markdown("""
    <div style="background-color: #F3ECE2; border: 1px solid #DFCEB7; padding: 2rem; border-radius: 16px; text-align: center;">
        <h4 style="color: #4A3525; margin-bottom: 0.5rem;">No Check-In Records Found</h4>
        <p style="color: #7D6B5D;">Head over to <strong>HR Analytics</strong> or <strong>Wellness Checkin</strong> in the sidebar to log your first emotional reflection!</p>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# ----------------- DATA PREPARATION -----------------
df = pd.DataFrame(data)
if "Date" in df.columns:
    df["ParsedDate"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.sort_values(by="ParsedDate", ascending=True)

# ----------------- HEADER & HERO -----------------
st.markdown("""
<div class="dash-header">
    <div class="dash-title">Employee Mind & Sentiment Dashboard</div>
    <div class="dash-subtitle">High-fidelity longitudinal emotion tracking powered by VADER sentiment polarity and DistilBERT multi-label inference.</div>
</div>
""", unsafe_allow_html=True)

# ----------------- METRICS ROW -----------------
total_checkins = len(df)
avg_score = df["Score"].mean() if "Score" in df.columns else 0.0
positive_count = (df["Sentiment"] == "Positive").sum() if "Sentiment" in df.columns else 0
positivity_rate = (positive_count / total_checkins * 100) if total_checkins > 0 else 0
top_emotion = df["Emotion"].mode()[0] if "Emotion" in df.columns and not df["Emotion"].empty else "Neutral"

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Total Reflections</div>
        <div class="metric-value">{total_checkins}</div>
    </div>
    """, unsafe_allow_html=True)

with m2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Mean Polarity</div>
        <div class="metric-value">{avg_score:+.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with m3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">Positivity Ratio</div>
        <div class="metric-value">{positivity_rate:.0f}%</div>
    </div>
    """, unsafe_allow_html=True)

with m4:
    st.markdown(f"""
    <div class="metric-card" style="border-top-color: #8C5338;">
        <div class="metric-label">Dominant Emotion</div>
        <div class="metric-value" style="font-size: 1.7rem;">{str(top_emotion).capitalize()}</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# ----------------- CHARTS ROW -----------------
c1, c2 = st.columns(2)

with c1:
    st.markdown('<div class="chart-panel"><div class="chart-title">📈 Sentiment Polarity Trajectory (VADER)</div>', unsafe_allow_html=True)
    if "Score" in df.columns and "ParsedDate" in df.columns:
        trend_df = df.dropna(subset=["ParsedDate"]).set_index("ParsedDate")[["Score"]]
        st.line_chart(trend_df, color="#B46B48")
    else:
        st.info("Log more entries to view the longitudinal timeline.")
    st.markdown('</div>', unsafe_allow_html=True)

with c2:
    st.markdown('<div class="chart-panel"><div class="chart-title">🎭 Deep Emotion Distribution (DistilBERT)</div>', unsafe_allow_html=True)
    if "Emotion" in df.columns:
        emotion_counts = df["Emotion"].value_counts()
        st.bar_chart(emotion_counts, color="#4A3525")
    else:
        st.info("No deep emotion categorical logs present.")
    st.markdown('</div>', unsafe_allow_html=True)

# ----------------- DETAILED TABLE -----------------
st.markdown('<div class="chart-panel"><div class="chart-title">🕒 Historical Reflections & Classification Log</div>', unsafe_allow_html=True)
display_cols = [c for c in ["Date", "Emotion", "Sentiment", "Score", "Feedback Text"] if c in df.columns]
st.dataframe(df[display_cols].sort_index(ascending=False), use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)