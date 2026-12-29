import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="Wellness Check-in & History | Aura", layout="wide")

# Warm Ivory / Beige styling
st.markdown("""
<style>
    .stApp {
        background-color: #FDFBF7 !important;
        color: #2C1E16 !important;
    }
    [data-testid="stSidebar"] {
        background-color: #F4EFEB !important;
        border-right: 1px solid #E6DCCD !important;
    }
    [data-testid="stSidebar"] * {
        color: #2C1E16 !important;
    }
    .checkin-card {
        background-color: #FFFFFF;
        border: 1px solid #E6DCCD;
        border-radius: 14px;
        padding: 1.5rem;
        box-shadow: 0 2px 10px rgba(44, 30, 22, 0.04);
        margin-bottom: 1.5rem;
    }
    .stTextArea textarea {
        background-color: #FFFFFF !important;
        color: #2C1E16 !important;
        border: 1.5px solid #D9CDBC !important;
        border-radius: 10px !important;
    }
    .stButton>button {
        background-color: #C26D45 !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.6rem 1.4rem !important;
    }
    .stButton>button:hover {
        background-color: #9C5232 !important;
    }
    [data-testid="stDataFrame"] {
        border-radius: 10px;
        border: 1px solid #E6DCCD;
        background-color: #FFFFFF;
    }
</style>
""", unsafe_allow_html=True)

st.title("🌿 Wellness Check-in & History")
st.write("Submit your daily wellness reflection and review past emotional logs.")

token = st.session_state.get("token")
if not token:
    st.warning("Please sign in from the main app page to record check-ins.")
    st.stop()

headers = {"Authorization": f"Bearer {token}"}

# Section 1: Daily Check-in Form
st.markdown('<div class="checkin-card">', unsafe_allow_html=True)
st.subheader("✍️ Record Daily Reflection")
user_text = st.text_area(
    "How are you feeling about your workload, team, and day today?",
    placeholder="Write your reflection here...",
    height=90,
    key="checkin_input"
)

if st.button("Submit Reflection", key="btn_checkin_submit"):
    if not user_text.strip():
        st.warning("Please enter your reflection before submitting.")
    else:
        try:
            with st.spinner("Analyzing and logging reflection..."):
                res = requests.post(
                    "http://127.0.0.1:8000/api/v1/analytics/sentiment-analysis",
                    json={"text": user_text},
                    headers=headers
                )
            if res.status_code == 200:
                data = res.json()
                detected_emo = data.get("emotion", "neutral")
                st.success(f"Reflection logged successfully! Detected emotion: **{str(detected_emo).capitalize()}**")
                st.rerun()
            else:
                st.error(f"Failed to save check-in (Status {res.status_code})")
        except Exception as e:
            st.error(f"Could not reach backend: {e}")
st.markdown('</div>', unsafe_allow_html=True)

# Section 2: Historical Log Table
st.subheader("🕒 Your Check-in & Sentiment History")

col_btn, _ = st.columns([1, 4])
with col_btn:
    if st.button("🔄 Refresh History", key="btn_refresh"):
        st.rerun()

try:
    hist_res = requests.get("http://127.0.0.1:8000/api/v1/analytics/my-history", headers=headers)
    if hist_res.status_code == 200:
        history_data = hist_res.json()
        if history_data:
            df = pd.DataFrame(history_data)
            display_cols = [c for c in ["Date", "Emotion", "Sentiment", "Score", "Feedback Text"] if c in df.columns]
            st.dataframe(df[display_cols].sort_index(ascending=False), use_container_width=True)
        else:
            st.info("No past check-ins recorded yet. Submit your first reflection above!")
    else:
        st.error(f"Failed to fetch history (Status {hist_res.status_code})")
except Exception as e:
    st.error(f"Backend offline: {e}")