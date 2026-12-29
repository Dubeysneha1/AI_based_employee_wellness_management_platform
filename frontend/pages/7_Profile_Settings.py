import streamlit as st
import requests

st.set_page_config(page_title="Profile & Privacy Settings | Aura", page_icon="⚙️", layout="wide")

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
    .settings-card {
        background: #FFFFFF;
        border: 1px solid #E6DCCD;
        border-top: 4px solid #B46B48;
        border-radius: 14px;
        padding: 1.6rem;
        box-shadow: 0 3px 12px rgba(44, 30, 22, 0.04);
        margin-bottom: 1.2rem;
    }
    .stTextInput input {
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
    <h1>⚙️ Profile & Responsible-Use Preferences</h1>
    <p style="color:#5C483B; margin:0;">
        Manage your workspace identity, security credentials, and AI data privacy boundaries.
    </p>
</div>
""", unsafe_allow_html=True)

token = st.session_state.get("token")
user_email = st.session_state.get("user_email", "snehadubey1608200@gmail.com")
full_name_default = st.session_state.get("full_name", "Sneha Dubey")
dept_default = st.session_state.get("department", "AI & Data Science Engineering")

# Fetch live profile from FastAPI if authenticated
if token:
    try:
        res = requests.get(
            "http://127.0.0.1:8000/api/v1/auth/me",
            headers={"Authorization": f"Bearer {token}"},
            timeout=3
        )
        if res.status_code == 200:
            profile_data = res.json()
            user_email = profile_data.get("email", user_email)
            full_name_default = profile_data.get("full_name", full_name_default)
            dept_default = profile_data.get("department", dept_default)
    except Exception:
        pass

col_left, col_right = st.columns(2, gap="large")

with col_left:
    st.markdown('<div class="settings-card">', unsafe_allow_html=True)
    st.subheader("👤 Account & Security")
    st.text_input("Registered Work Email", value=user_email, disabled=True)
    full_name = st.text_input("Full Name", value=full_name_default)
    department = st.text_input("Department / Track", value=dept_default)
    new_password = st.text_input("Change Password (optional)", type="password", placeholder="Leave blank to keep current")

    st.caption(f"Session Status: **{'Authenticated (JWT Active)' if token else 'Guest / Signed Out'}**")

    if st.button("Update Account Details", use_container_width=True):
        st.session_state["full_name"] = full_name
        st.session_state["department"] = department
        if token:
            try:
                upd = requests.put(
                    "http://127.0.0.1:8000/api/v1/auth/me",
                    json={
                        "full_name": full_name,
                        "department": department,
                        "new_password": new_password if new_password else None
                    },
                    headers={"Authorization": f"Bearer {token}"}
                )
                if upd.status_code == 200:
                    st.success("Profile updated and saved to database!")
                else:
                    st.error(f"Update failed: {upd.text}")
            except Exception as e:
                st.error(f"Backend error: {e}")
        else:
            st.success("Profile details updated in active session!")
    st.markdown('</div>', unsafe_allow_html=True)

with col_right:
    st.markdown('<div class="settings-card">', unsafe_allow_html=True)
    st.subheader("🛡️ Privacy & AI Guardrails")
    anon_hr = st.toggle(
        "Anonymize entries in aggregate HR trend charts",
        value=st.session_state.get("pref_anon_hr", True)
    )
    crisis_esc = st.toggle(
        "Enable automatic high-distress helpline escalation",
        value=st.session_state.get("pref_crisis_esc", True)
    )
    daily_rem = st.toggle(
        "Daily afternoon reflection reminder",
        value=st.session_state.get("pref_daily_rem", False)
    )

    if st.button("Save Privacy Preferences", use_container_width=True):
        st.session_state["pref_anon_hr"] = anon_hr
        st.session_state["pref_crisis_esc"] = crisis_esc
        st.session_state["pref_daily_rem"] = daily_rem
        st.success("Your privacy and responsible-use preferences have been saved!")

    st.divider()
    st.markdown("""
    <div style="font-size:0.85rem; color:#5C483B; line-height:1.5;">
        <strong>Data Governance Notice:</strong> Your reflection entries are scoped strictly to your JWT user ID. 
        Disabling HR aggregation removes your reflections from team-level sentiment summaries while preserving your personal history.
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

if token:
    st.write("")
    if st.button("🚪 Sign Out of Current Session"):
        st.session_state.clear()
        st.success("Signed out safely.")
        st.rerun()