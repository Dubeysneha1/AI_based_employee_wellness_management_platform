import streamlit as st
import requests

st.set_page_config(
    page_title="AuraWellness | Enterprise Employee Resilience",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ----------------- MODERN LUXE EDITORIAL STYLING -----------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700&family=Playfair+Display:ital,wght@0,600;0,700;1,400&display=swap');

    /* Global Base */
    html, body, [class*="css"], .stApp {
        background-color: #FAF7F2 !important;
        color: #2D2018 !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }

    /* Top Navigation Bar */
    .top-nav {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.6rem 0rem 1.8rem 0rem;
        border-bottom: 1px solid #EADBCC;
        margin-bottom: 2rem;
    }
    .nav-logo {
        font-family: 'Playfair Display', serif;
        font-size: 1.6rem;
        font-weight: 700;
        color: #2D2018;
        letter-spacing: -0.02em;
    }
    .nav-badge {
        background: #F0E6D8;
        color: #7A583E;
        font-size: 0.8rem;
        font-weight: 600;
        padding: 6px 14px;
        border-radius: 20px;
        border: 1px solid #DFCEB9;
    }

    /* Hero Section (Ivory canvas) */
    .hero-title {
        font-family: 'Playfair Display', serif;
        font-size: 3.2rem;
        line-height: 1.15;
        font-weight: 700;
        color: #2D2018;
        margin-bottom: 1rem;
        letter-spacing: -0.03em;
    }
    .hero-lead {
        font-size: 1.15rem;
        line-height: 1.65;
        color: #634F40;
        margin-bottom: 1.5rem;
    }

    /* Auth & Portal Card */
    .auth-box {
        background: #FFFFFF;
        border: 1px solid #EADBCC;
        border-radius: 18px;
        padding: 2.2rem;
        box-shadow: 0 10px 30px rgba(45, 32, 24, 0.06);
    }
    .auth-box-title {
        font-family: 'Playfair Display', serif;
        font-size: 1.7rem;
        font-weight: 700;
        color: #2D2018;
        margin-bottom: 0.4rem;
    }
    .auth-box-sub {
        color: #7D6B5D;
        font-size: 0.95rem;
        margin-bottom: 1.2rem;
    }

    /* High-Contrast Section (Warm Espresso / Deep Brown from Wireframe) */
    .contrast-section {
        background: #2D2018;
        border-radius: 22px;
        padding: 3.5rem 2.5rem;
        margin-top: 3.5rem;
        margin-bottom: 2.5rem;
        color: #FAF7F2;
        box-shadow: 0 16px 36px rgba(45, 32, 24, 0.16);
    }
    .section-eyebrow {
        text-align: center;
        text-transform: uppercase;
        font-size: 0.82rem;
        letter-spacing: 0.14em;
        color: #CDB199;
        font-weight: 600;
        margin-bottom: 0.4rem;
    }
    .section-title {
        font-family: 'Playfair Display', serif;
        font-size: 2.3rem;
        text-align: center;
        color: #FAF7F2;
        font-weight: 700;
        margin-bottom: 2.5rem;
    }

    /* Floating Feature Cards (Ivory on Dark Brown) */
    .feature-card {
        background: #FAF7F2;
        border-radius: 14px;
        padding: 1.8rem;
        color: #2D2018;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.12);
        min-height: 220px;
        display: flex;
        flex-direction: column;
        justify-content: flex-start;
        border: 1px solid #EADBCC;
    }
    .feature-num {
        font-family: 'Playfair Display', serif;
        font-size: 1.25rem;
        font-weight: 700;
        color: #B46B48;
        border-bottom: 2px solid #EADBCC;
        padding-bottom: 0.4rem;
        margin-bottom: 0.8rem;
    }
    .feature-heading {
        font-size: 1.15rem;
        font-weight: 700;
        color: #2D2018;
        margin-bottom: 0.4rem;
    }
    .feature-text {
        font-size: 0.92rem;
        line-height: 1.55;
        color: #634F40;
    }

    /* Newsletter / Mini-Bar inside Dark Section */
    .newsletter-strip {
        background: rgba(250, 247, 242, 0.08);
        border: 1px solid rgba(250, 247, 242, 0.15);
        border-radius: 12px;
        padding: 1.2rem 1.6rem;
        margin-top: 2.5rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }

    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        background-color: #F0E6D8 !important;
        padding: 4px !important;
        border-radius: 10px !important;
        gap: 6px !important;
    }
    .stTabs [data-baseweb="tab"] {
        color: #5C483B !important;
        font-weight: 600 !important;
        padding: 8px 20px !important;
        border-radius: 8px !important;
        border: none !important;
    }
    .stTabs [aria-selected="true"] {
        background-color: #FFFFFF !important;
        color: #2D2018 !important;
        box-shadow: 0 2px 8px rgba(45, 32, 24, 0.1) !important;
    }

    /* Input styling */
    .stTextInput input {
        background-color: #FFFFFF !important;
        color: #2D2018 !important;
        border: 1.5px solid #D9CDBC !important;
        border-radius: 10px !important;
        padding: 10px 14px !important;
    }
    .stTextInput input:focus {
        border-color: #B46B48 !important;
        box-shadow: 0 0 0 2px rgba(180, 107, 72, 0.2) !important;
    }

    /* Button Styling */
    .stButton>button {
        background-color: #B46B48 !important;
        color: #FFFFFF !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        border: none !important;
        padding: 0.65rem 1.5rem !important;
        box-shadow: 0 4px 14px rgba(180, 107, 72, 0.25) !important;
        transition: all 0.2s ease !important;
    }
    .stButton>button:hover {
        background-color: #965333 !important;
        transform: translateY(-1px);
    }
</style>
""", unsafe_allow_html=True)

# ----------------- 1. TOP NAVBAR -----------------
st.markdown("""
<div class="top-nav">
    <div class="nav-logo">🌿 AuraWellness</div>
    <div class="nav-badge"> DistilBERT Active</div>
</div>
""", unsafe_allow_html=True)

# ----------------- 2. HERO & AUTH ROW -----------------
col_hero, col_auth = st.columns([1.25, 1.0], gap="large")

with col_hero:
    st.markdown("""
    <div class="hero-title">Empathetic Intelligence For Thriving Workplaces</div>
    <div class="hero-lead">
        A next-generation employee wellbeing architecture designed to detect nuanced emotional states, 
        uncover burnout risks early, and deliver actionable, non-clinical psychological resilience.
    </div>
    """, unsafe_allow_html=True)

    c_b1, c_b2 = st.columns([1, 1.2])
    with c_b1:
        st.markdown("""
        <div style="background: #F0E6D8; border-radius: 12px; padding: 1rem 1.2rem; border: 1px solid #DFCEB9;">
            <div style="font-size: 0.8rem; text-transform: uppercase; color: #7A583E; font-weight: 600;">Accuracy Goal</div>
            <div style="font-size: 1.5rem; font-weight: 700; color: #2D2018;">100%</div>
            <div style="font-size: 0.8rem; color: #634F40;">SemEval Polarity</div>
        </div>
        """, unsafe_allow_html=True)
    with c_b2:
        st.markdown("""
        <div style="background: #F0E6D8; border-radius: 12px; padding: 1rem 1.2rem; border: 1px solid #DFCEB9;">
            <div style="font-size: 0.8rem; text-transform: uppercase; color: #7A583E; font-weight: 600;">Macro F1 Score</div>
            <div style="font-size: 1.5rem; font-weight: 700; color: #2D2018;">87.67%</div>
            <div style="font-size: 0.8rem; color: #634F40;">GoEmotions 6-Class</div>
        </div>
        """, unsafe_allow_html=True)

with col_auth:
    current_token = st.session_state.get("token")
    if current_token:
        st.markdown(f"""
        <div class="auth-box">
            <div class="auth-box-title">Active Session</div>
            <div class="auth-box-sub">Authenticated as <strong>{st.session_state.get('user_email', 'Employee')}</strong></div>
            <p style="color: #634F40; font-size: 0.95rem; line-height: 1.5;">
                Your workspace profile is currently active. Open the sidebar navigation to review 
                <strong>Employee Dashboard</strong>, submit daily check-ins, or inspect <strong>HR Analytics</strong>.
            </p>
        </div>
        """, unsafe_allow_html=True)
        st.write("")
        if st.button("Log Out of Session", use_container_width=True):
            st.session_state.clear()
            st.rerun()
    else:
        st.markdown("""
        <div class="auth-box">
            <div class="auth-box-title">Access Portal</div>
            <div class="auth-box-sub">Sign in or register your organization profile</div>
        """, unsafe_allow_html=True)

        tab_login, tab_signup = st.tabs(["Sign In", "Create Account"])

        with tab_login:
            st.write("")
            login_email = st.text_input("Work Email", placeholder="name@company.com", key="auth_email")
            login_pass = st.text_input("Password", type="password", key="auth_pwd")

            if st.button("Continue to Dashboard →", use_container_width=True, key="btn_login_submit"):
                if not login_email.strip() or not login_pass.strip():
                    st.warning("Please provide both your email and password.")
                else:
                    try:
                        res = requests.post(
                            "http://127.0.0.1:8000/api/v1/auth/login",
                            data={"username": login_email.strip(), "password": login_pass.strip()}
                        )
                        if res.status_code == 422:
                            res = requests.post(
                                "http://127.0.0.1:8000/api/v1/auth/login",
                                json={"email": login_email.strip(), "password": login_pass.strip()}
                            )
                        if res.status_code == 200:
                            data = res.json()
                            st.session_state["token"] = data.get("access_token")
                            st.session_state["user_email"] = login_email.strip()
                            st.success("Authenticated successfully!")
                            st.rerun()
                        else:
                            st.error("Invalid credentials. Try creating an account first if new.")
                    except Exception as e:
                        st.error("Backend offline: Make sure Uvicorn is running on port 8000.")

        with tab_signup:
            st.write("")
            reg_name = st.text_input("Full Name", placeholder="Sneha Dubey", key="reg_name")
            reg_email = st.text_input("Corporate Email", placeholder="sneha@company.com", key="reg_email")
            reg_pwd = st.text_input("Choose Password", type="password", key="reg_pwd")

            if st.button("Create My Account", use_container_width=True, key="btn_register_submit"):
                if not reg_name.strip() or not reg_email.strip() or not reg_pwd.strip():
                    st.warning("Please complete all registration fields.")
                else:
                    try:
                        res = requests.post(
                            "http://127.0.0.1:8000/api/v1/auth/register",
                            json={"email": reg_email.strip(), "password": reg_pwd.strip(), "full_name": reg_name.strip()}
                        )
                        if res.status_code in [200, 201]:
                            st.success("Account created! Switch to the 'Sign In' tab above.")
                        else:
                            st.error(f"Registration error: {res.text}")
                    except Exception as e:
                        st.error(f"Cannot connect to backend: {e}")

        st.markdown("</div>", unsafe_allow_html=True)

# ----------------- 3. CONTRAST ADVANTAGES SECTION (ESPRESSO WIREFRAME) -----------------
st.markdown("""
<div class="contrast-section">
    <div class="section-eyebrow">Enterprise Core Capabilities</div>
    <div class="section-title">Built For Human-Centric Resilience</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-num">01 / DEEP NLP</div>
        <div class="feature-heading">6-Class Emotion Transformer</div>
        <div class="feature-text">
            Goes beyond surface polarity to classify Joy, Sadness, Love, Anger, Fear, and Surprise 
            using Hugging Face DistilBERT fine-tuned for high precision.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-num">02 / LONGITUDINAL</div>
        <div class="feature-heading">Longitudinal Burnout Tracking</div>
        <div class="feature-text">
            Correlates daily reflection vectors over weeks to spot emotional exhaustion trends 
            before employee disengagement becomes acute.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-num">03 / GOVERNANCE</div>
        <div class="feature-heading">Responsible-Use Guardrails</div>
        <div class="feature-text">
            Strict non-clinical boundaries, automated distress escalation triggers, and 
            user-isolated encrypted records in PostgreSQL.
        </div>
    </div>
    """, unsafe_allow_html=True)

# Bottom subscription/action strip from wireframe
st.markdown("""
    <div class="newsletter-strip">
        <div style="font-size: 0.95rem; font-weight: 500; color: #FAF7F2;">
            Ready to review architecture or evaluate live models?
        </div>
        <div style="font-size: 0.85rem; color: #CDB199;">
            Open sidebar navigation to access <strong>HR Analytics</strong> or <strong>Employee Dashboard</strong>.
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ----------------- 4. FOOTER -----------------
st.markdown("""
<div style="text-align: center; color: #8D7B6D; font-size: 0.85rem; padding: 1.5rem 0 0.5rem 0;">
    AuraWellness Platform · FastAPI Backend · PostgreSQL Relational Core · Streamlit Interface
</div>
""", unsafe_allow_html=True)