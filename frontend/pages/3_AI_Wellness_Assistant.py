import streamlit as st
import requests

st.set_page_config(page_title="AI Wellness Assistant | Aura", page_icon="🌿", layout="wide")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

    html, body, [class*="css"], .stApp {
        background-color: #FDFBF7 !important;
        color: #2C1E16 !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }
    [data-testid="stSidebar"] {
        background-color: #F4EFEB !important;
        border-right: 1px solid #E6DCCD !important;
    }
    [data-testid="stSidebar"] * {
        color: #2C1E16 !important;
    }
    .page-banner {
        background: #F4EFEB;
        border: 1px solid #E2D7C5;
        border-radius: 16px;
        padding: 1.8rem 2rem;
        margin-bottom: 1.5rem;
    }
    .page-banner h1 {
        font-family: 'Playfair Display', serif;
        color: #2C1E16;
        font-size: 2.1rem;
        margin: 0 0 0.3rem 0;
    }
    .guide-card {
        background: #FFFFFF;
        border: 1px solid #E6DCCD;
        border-left: 5px solid #B46B48;
        border-radius: 14px;
        padding: 1.6rem;
        margin-top: 1rem;
        box-shadow: 0 4px 14px rgba(44, 30, 22, 0.05);
    }
    .crisis-card {
        background: #FFF6F4;
        border: 1.5px solid #D97A6C;
        border-left: 6px solid #B83A2D;
        border-radius: 14px;
        padding: 1.6rem;
        margin-top: 1rem;
    }
    .kpi-pill {
        background: #FFFFFF;
        border: 1px solid #E6DCCD;
        border-top: 3px solid #B46B48;
        border-radius: 12px;
        padding: 1rem 1.2rem;
    }
    .stTextArea textarea {
        background-color: #FFFFFF !important;
        color: #2C1E16 !important;
        border: 1.5px solid #D9CDBC !important;
        border-radius: 10px !important;
    }
    .stButton>button {
        background-color: #2C1E16 !important;
        color: #FDFBF7 !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        border: none !important;
        padding: 0.6rem 1.4rem !important;
    }
    .stButton>button:hover {
        background-color: #B46B48 !important;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="page-banner">
    <h1>🌿 AI Wellness Companion & Recommendations</h1>
    <p style="color:#5C483B; margin:0;">
        Translates DistilBERT emotion predictions into optional, non-diagnostic support actions with real-time acceptance telemetry.
    </p>
</div>
""", unsafe_allow_html=True)

# Top Live Telemetry Bar (Mentor Checklist: Latency < 500ms & >=75% Acceptance Target)
try:
    m_res = requests.get("http://127.0.0.1:8000/api/v1/assistant/metrics", timeout=2)
    metrics = m_res.json() if m_res.status_code == 200 else {}
except Exception:
    metrics = {}

last_latency = st.session_state.get("last_latency_ms", 0.0)
acc_rate = metrics.get("acceptance_rate_pct", 100.0 if metrics.get("total_responses", 0) == 0 else 0.0)
total_fb = metrics.get("total_responses", 0)

k1, k2, k3 = st.columns(3)
with k1:
    lat_display = f"{last_latency:.1f} ms" if last_latency > 0 else "Ready (<500 ms)"
    st.markdown(f'<div class="kpi-pill"><div style="font-size:0.78rem;color:#7D6B5D;font-weight:700;">API RESPONSE LATENCY (p95 TARGET &lt;500ms)</div><div style="font-size:1.5rem;font-weight:700;color:#2C1E16;">{lat_display}</div></div>', unsafe_allow_html=True)
with k2:
    st.markdown(f'<div class="kpi-pill"><div style="font-size:0.78rem;color:#7D6B5D;font-weight:700;">SUGGESTION ACCEPTANCE (TARGET ≥75%)</div><div style="font-size:1.5rem;font-weight:700;color:#2C1E16;">{acc_rate:.1f}%</div></div>', unsafe_allow_html=True)
with k3:
    st.markdown(f'<div class="kpi-pill"><div style="font-size:0.78rem;color:#7D6B5D;font-weight:700;">FEEDBACK RESPONSES LOGGED</div><div style="font-size:1.5rem;font-weight:700;color:#2C1E16;">{total_fb}</div></div>', unsafe_allow_html=True)

st.write("")

# Input Section
user_prompt = st.text_area(
    "How are you feeling right now?",
    placeholder="e.g., I have three deadlines tomorrow and I'm feeling overwhelmed...",
    height=105
)

if st.button("Analyze & Generate Recommendation"):
    if not user_prompt.strip():
        # Recovery Path for Empty Input Error Case (Milestone 3 Demo Requirement)
        st.error("⚠️ Input Validation Error: Reflection text cannot be empty. Recovery: Please type at least one sentence describing your current state or select a sample prompt below.")
    else:
        try:
            with st.spinner("Running DistilBERT emotion inference..."):
                res = requests.post(
                    "http://127.0.0.1:8000/api/v1/assistant/chat",
                    json={"message": user_prompt.strip()},
                    timeout=10
                )
            if res.status_code == 200:
                data = res.json()
                st.session_state["active_rec"] = data
                st.session_state["last_latency_ms"] = data.get("latency_ms", 0.0)
                st.session_state["fb_submitted"] = False
                st.rerun()
            else:
                st.error(f"API Error ({res.status_code}): {res.text}. Recovery: Verify FastAPI backend is running.")
        except requests.exceptions.ConnectionError:
            st.error("🔌 Connection Error: Backend server unreachable at port 8000. Recovery: Ensure `uvicorn backend.app.main:app` is active.")

# Display Active Recommendation Card + Accept / Reject Feedback Actions
rec = st.session_state.get("active_rec")
if rec:
    card_class = "crisis-card" if rec.get("escalated") else "guide-card"
    emo_label = str(rec.get("detected_emotion", "neutral")).capitalize()
    conf_pct = rec.get("confidence", 0.0) * 100
    lat_ms = rec.get("latency_ms", 0.0)

    actions_html = "".join([f"<li style='margin-bottom:0.4rem;'>{item}</li>" for item in rec.get("action_items", [])])

    st.markdown(f"""
    <div class="{card_class}">
        <div style="display:flex; justify-content:space-between; font-size:0.82rem; font-weight:700; text-transform:uppercase; color:#B46B48; margin-bottom:0.3rem;">
            <span>Detected State: {emo_label} ({conf_pct:.1f}% confidence)</span>
            <span>Latency: {lat_ms} ms</span>
        </div>
        <h3 style="margin:0 0 0.6rem 0; color:#2C1E16;">{rec.get('title')}</h3>
        <p style="color:#4A382C; line-height:1.6;">{rec.get('advice')}</p>
        <div style="font-weight:600; color:#2C1E16; margin-top:1rem; margin-bottom:0.4rem;">Optional Support Actions:</div>
        <ul style="color:#4A382C; padding-left:1.2rem;">{actions_html}</ul>
        <div style="font-size:0.8rem; color:#7D6B5D; margin-top:1rem; border-top:1px solid #EADBCC; padding-top:0.6rem;">
            🛡️ {rec.get('disclaimer')}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    if not st.session_state.get("fb_submitted"):
        st.markdown("**Was this recommendation helpful?** *(Optional feedback improves pilot relevance)*")
        fb1, fb2, _ = st.columns([1.2, 1.2, 3.0])
        with fb1:
            if st.button("👍 Accept Suggestion", use_container_width=True):
                requests.post("http://127.0.0.1:8000/api/v1/assistant/feedback", json={
                    "emotion": emo_label,
                    "suggestion_title": rec.get("title", ""),
                    "accepted": True
                })
                st.session_state["fb_submitted"] = True
                st.rerun()
        with fb2:
            if st.button("👎 Reject Suggestion", use_container_width=True):
                requests.post("http://127.0.0.1:8000/api/v1/assistant/feedback", json={
                    "emotion": emo_label,
                    "suggestion_title": rec.get("title", ""),
                    "accepted": False
                })
                st.session_state["fb_submitted"] = True
                st.rerun()
    else:
        st.success("✅ Thank you! Your Accept/Reject feedback has been recorded in the pilot analytics.")