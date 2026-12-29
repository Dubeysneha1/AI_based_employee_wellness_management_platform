import streamlit as st
import requests

st.set_page_config(page_title="Wellness Goals | Aura", page_icon="🎯", layout="wide")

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
        margin-bottom: 1.8rem;
    }
    .page-banner h1 {
        font-family: 'Playfair Display', serif;
        color: #2C1E16;
        font-size: 2.1rem;
        margin: 0 0 0.3rem 0;
    }
    .goal-card {
        background: #FFFFFF;
        border: 1px solid #E6DCCD;
        border-top: 4px solid #B46B48;
        border-radius: 14px;
        padding: 1.3rem 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 3px 12px rgba(44, 30, 22, 0.04);
    }
    .goal-badge {
        background: #F0E6D8;
        color: #7A583E;
        font-size: 0.75rem;
        font-weight: 700;
        padding: 3px 10px;
        border-radius: 12px;
        text-transform: uppercase;
    }
    .stTextInput input, .stSelectbox div[data-baseweb="select"] {
        background-color: #FFFFFF !important;
        color: #2C1E16 !important;
        border-radius: 10px !important;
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

st.markdown("""
<div class="page-banner">
    <h1>🎯 Personal Wellness Goals</h1>
    <p style="color:#5C483B; margin:0;">
        Build sustainable daily micro-habits to maintain emotional balance and prevent workplace burnout.
    </p>
</div>
""", unsafe_allow_html=True)

API_BASE = "http://127.0.0.1:8000/api/v1/goals"

col_form, col_list = st.columns([1.0, 1.4], gap="large")

# Left Column: Create New Goal
with col_form:
    st.subheader("Create a New Goal")
    title = st.text_input("Goal Title", placeholder="e.g., 15-min midday screen break")
    category = st.selectbox("Focus Area", ["Mindfulness", "Work-Life Balance", "Physical Reset", "Deep Focus", "Sleep Hygiene"])
    target_days = st.slider("Target Streak (Days)", min_value=3, max_value=30, value=7)

    if st.button("Add Wellness Goal", use_container_width=True):
        if not title.strip():
            st.warning("Please enter a goal title.")
        else:
            try:
                res = requests.post(
                    f"{API_BASE}/",
                    json={"title": title.strip(), "category": category, "target_days": target_days}
                )
                if res.status_code == 200:
                    st.success("Goal added to your tracker!")
                    st.rerun()
                else:
                    st.error(f"Could not create goal: {res.text}")
            except Exception as e:
                st.error(f"Backend offline: {e}")

# Right Column: Active Goals & Progress
with col_list:
    st.subheader("Your Active Habits")
    try:
        res = requests.get(f"{API_BASE}/")
        goals = res.json() if res.status_code == 200 else []
    except Exception:
        goals = []
        st.error("Could not connect to Goals API.")

    if not goals:
        st.info("No wellness goals set yet. Add your first habit on the left!")
    else:
        for g in goals:
            pct = min(1.0, g["completed_days"] / max(1, g["target_days"]))
            status_color = "#2E7D32" if g["status"] == "Completed" else "#B46B48"

            st.markdown(f"""
            <div class="goal-card">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.4rem;">
                    <span class="goal-badge">{g['category']}</span>
                    <span style="font-size:0.82rem; font-weight:700; color:{status_color};">{g['status']}</span>
                </div>
                <div style="font-size:1.15rem; font-weight:700; color:#2C1E16; margin-bottom:0.3rem;">{g['title']}</div>
                <div style="font-size:0.88rem; color:#5C483B;">
                    Progress: <strong>{g['completed_days']} / {g['target_days']} days</strong> ({int(pct * 100)}%)
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.progress(pct)
            b1, b2, _ = st.columns([1.2, 1.0, 2.0])
            with b1:
                if g["status"] != "Completed":
                    if st.button("✓ Log Today", key=f"prog_{g['id']}", use_container_width=True):
                        requests.patch(f"{API_BASE}/{g['id']}/progress")
                        st.rerun()
            with b2:
                if st.button("Remove", key=f"del_{g['id']}", use_container_width=True):
                    requests.delete(f"{API_BASE}/{g['id']}")
                    st.rerun()
            st.write("")