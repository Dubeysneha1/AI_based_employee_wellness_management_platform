import streamlit as st
import pandas as pd
import plotly.express as px
import requests

st.set_page_config(page_title="Admin Dashboard & Audit | Aura", page_icon="🛡️", layout="wide")

ADMIN_EMAIL = "snehadubey1608200@gmail.com"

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
    .kpi-card {
        background: #FFFFFF;
        border: 1px solid #E6DCCD;
        border-top: 4px solid #B46B48;
        border-radius: 12px;
        padding: 1.1rem 1.2rem;
        box-shadow: 0 3px 10px rgba(44, 30, 22, 0.04);
    }
    .kpi-label {
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        color: #7D6B5D;
        margin-bottom: 0.3rem;
    }
    .kpi-value {
        font-size: 1.55rem;
        font-weight: 700;
        color: #2C1E16;
    }
    .stButton>button {
        background-color: #2C1E16 !important;
        color: #FDFBF7 !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        border: none !important;
    }
    .stButton>button:hover {
        background-color: #B46B48 !important;
    }
</style>
""", unsafe_allow_html=True)

# 1. Verify Authentication & Admin Email
token = st.session_state.get("access_token") or st.session_state.get("token")
user_email = st.session_state.get("user_email") or st.session_state.get("email", "")

# Fetch user email from /auth/me if token exists but email isn't cached in session_state
if token and not user_email:
    try:
        me_res = requests.get(
            "http://127.0.0.1:8000/api/v1/auth/me",
            headers={"Authorization": f"Bearer {token}"},
            timeout=5
        )
        if me_res.status_code == 200:
            me_data = me_res.json()
            user_email = me_data.get("email", "")
            st.session_state["user_email"] = user_email
            st.session_state["full_name"] = me_data.get("full_name", "Sneha Dubey")
    except Exception:
        pass

if not token:
    st.warning("🔒 Please sign in on the Home page (`app`) to access the Admin Dashboard.")
    st.stop()

if user_email.lower() != ADMIN_EMAIL.lower():
    st.error("⛔ Access Denied: Administrator privileges are restricted strictly to `snehadubey1608200@gmail.com`.")
    st.stop()

auth_headers = {"Authorization": f"Bearer {token}"}

st.markdown(f"""
<div class="page-banner">
    <h1>🛡️ Admin Governance, Analytics & Audit Dashboard</h1>
    <p style="color:#5C483B; margin:0;">
        Authenticated Admin: <strong>{user_email}</strong> &bull; Platform-wide KPIs, emotion distribution, acceptance telemetry, and audit logs.
    </p>
</div>
""", unsafe_allow_html=True)

# Fetch live Admin Analytics from FastAPI
try:
    res = requests.get("http://127.0.0.1:8000/api/v1/admin/overview", headers=auth_headers, timeout=5)
    if res.status_code == 403:
        st.error("⛔ Backend Authorization Rejected: Admin access is restricted to snehadubey1608200@gmail.com.")
        st.stop()
    data = res.json() if res.status_code == 200 else {}
except Exception as e:
    st.error(f"Could not connect to Admin API: {e}")
    st.stop()

kpis = data.get("kpis", {})

# Row 1: Platform & API Performance KPIs
c1, c2, c3, c4, c5 = st.columns(5)
with c1:
    st.markdown(f'<div class="kpi-card"><div class="kpi-label">Registered / Active Users</div><div class="kpi-value">{kpis.get("total_registered_users", 0)} / {kpis.get("active_users", 0)}</div></div>', unsafe_allow_html=True)
with c2:
    st.markdown(f'<div class="kpi-card"><div class="kpi-label">Most Frequent Emotion</div><div class="kpi-value">{kpis.get("most_frequent_emotion", "Joy")}</div></div>', unsafe_allow_html=True)
with c3:
    st.markdown(f'<div class="kpi-card"><div class="kpi-label">Recommendations Generated</div><div class="kpi-value">{kpis.get("total_recommendations", 0)}</div></div>', unsafe_allow_html=True)
with c4:
    st.markdown(f'<div class="kpi-card"><div class="kpi-label">Acceptance Rate</div><div class="kpi-value">{kpis.get("acceptance_rate_pct", 0)}%</div></div>', unsafe_allow_html=True)
with c5:
    st.markdown(f'<div class="kpi-card"><div class="kpi-label">API Latency / Error Rate</div><div class="kpi-value">{kpis.get("avg_response_time_ms", 0)}ms / {kpis.get("error_rate_pct", 0)}%</div></div>', unsafe_allow_html=True)

st.write("")

# Row 2: Plotly Pie Chart (Emotion Distribution) + Weekly/Monthly Trends
chart_left, chart_right = st.columns(2, gap="large")

with chart_left:
    st.subheader("📊 Emotion Distribution")
    emo_df = pd.DataFrame(data.get("emotion_distribution", []))
    if not emo_df.empty:
        fig_pie = px.pie(
            emo_df,
            names="Emotions",
            values="Count",
            hole=0.38,
            color_discrete_sequence=["#B46B48", "#2C1E16", "#D9A05B", "#7D6B5D", "#A3B18A", "#588157"]
        )
        fig_pie.update_layout(
            paper_bgcolor="#FFFFFF",
            plot_bgcolor="#FFFFFF",
            font_color="#2C1E16",
            margin=dict(t=20, b=20, l=20, r=20)
        )
        st.plotly_chart(fig_pie, use_container_width=True)

with chart_right:
    st.subheader("📈 Weekly / Monthly Emotion Trends")
    trend_df = pd.DataFrame(data.get("weekly_trends", []))
    if not trend_df.empty:
        fig_line = px.line(
            trend_df,
            x="Period",
            y=["Joy", "Sadness", "Anxiety", "Anger"],
            markers=True,
            color_discrete_sequence=["#588157", "#7D6B5D", "#B46B48", "#B83A2D"]
        )
        fig_line.update_layout(
            paper_bgcolor="#FFFFFF",
            plot_bgcolor="#FFFFFF",
            font_color="#2C1E16",
            margin=dict(t=20, b=20, l=20, r=20)
        )
        st.plotly_chart(fig_line, use_container_width=True)

st.divider()

# Row 3: Database Records & Audit Trails Tabs
tab_users, tab_journals, tab_audit, tab_feedback, tab_reports = st.tabs([
    "👤 Users Info",
    "📓 Recent Journal History",
    "🔍 Audit Trails",
    "👍 Feedback Summary",
    "📄 Generated Reports"
])

with tab_users:
    st.dataframe(pd.DataFrame(data.get("users", [])), use_container_width=True, hide_index=True)

with tab_journals:
    journals = data.get("journal_history", [])
    if journals:
        st.dataframe(pd.DataFrame(journals), use_container_width=True, hide_index=True)
    else:
        st.info("No journal entries recorded yet. Submit a reflection in Wellness Check-in to populate.")

with tab_audit:
    st.dataframe(pd.DataFrame(data.get("audit_trails", [])), use_container_width=True, hide_index=True)

with tab_feedback:
    fb = data.get("feedback_summary", {})
    f1, f2 = st.columns(2)
    f1.metric("Accepted Recommendations", fb.get("accepted", 0))
    f2.metric("Rejected Recommendations", fb.get("rejected", 0))
    if fb.get("logs"):
        st.dataframe(pd.DataFrame(fb["logs"]), use_container_width=True, hide_index=True)

with tab_reports:
    col_btn, _ = st.columns([1.5, 4])
    with col_btn:
        if st.button("➕ Generate New Audit Report", use_container_width=True):
            requests.post(
                "http://127.0.0.1:8000/api/v1/admin/reports/generate",
                headers=auth_headers,
                params={"username": st.session_state.get("full_name", "Sneha Dubey"), "user_id": 1}
            )
            st.rerun()
    reports_df = pd.DataFrame(data.get("reports", []))
    st.dataframe(reports_df, use_container_width=True, hide_index=True)
    if not reports_df.empty:
        st.download_button(
            "⬇️ Export Reports CSV",
            data=reports_df.to_csv(index=False).encode("utf-8"),
            file_name="aurawellness_audit_reports.csv",
            mime="text/csv"
        )