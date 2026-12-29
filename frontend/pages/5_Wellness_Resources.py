import streamlit as st

st.set_page_config(page_title="Wellness Resources | Aura", page_icon="📚", layout="wide")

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
    .res-card {
        background: #FFFFFF;
        border: 1px solid #E6DCCD;
        border-top: 4px solid #B46B48;
        border-radius: 14px;
        padding: 1.4rem;
        min-height: 195px;
        box-shadow: 0 3px 12px rgba(44, 30, 22, 0.04);
        margin-bottom: 1.2rem;
    }
    .res-tag {
        background: #F0E6D8;
        color: #7A583E;
        font-size: 0.75rem;
        font-weight: 700;
        padding: 3px 10px;
        border-radius: 12px;
        text-transform: uppercase;
        display: inline-block;
        margin-bottom: 0.6rem;
    }
    .res-title {
        font-size: 1.12rem;
        font-weight: 700;
        color: #2C1E16;
        margin-bottom: 0.4rem;
    }
    .res-desc {
        font-size: 0.9rem;
        color: #5C483B;
        line-height: 1.5;
    }
    .helpline-box {
        background: #2D2018;
        color: #FAF7F2;
        border-radius: 16px;
        padding: 1.8rem 2rem;
        margin-top: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="page-banner">
    <h1>📚 Curated Wellness & Resilience Library</h1>
    <p style="color:#5C483B; margin:0;">
        Evidence-informed workplace recovery practices, focus frameworks, and confidential support channels.
    </p>
</div>
""", unsafe_allow_html=True)

# Filter Pills
category_filter = st.radio(
    "Filter by Focus Area:",
    ["All Resources", "Stress & Burnout", "Deep Focus", "Team Communication"],
    horizontal=True
)

resources = [
    {
        "tag": "Stress & Burnout",
        "title": "The 4-7-8 Physiological Reset",
        "desc": "Inhale quietly through the nose for 4 seconds, hold for 7 seconds, and exhale forcefully through the mouth for 8 seconds to lower acute cortisol spikes before presentations."
    },
    {
        "tag": "Deep Focus",
        "title": "90-Minute Ultradian Work Blocks",
        "desc": "Align heavy analytical or coding sprints with natural 90-minute brain focus cycles, followed by a mandatory 15-minute screen-free recovery break."
    },
    {
        "tag": "Team Communication",
        "title": "Asynchronous Boundary Setting",
        "desc": "Use clear status indicators and scheduled send windows to protect deep-work hours and prevent constant notification fatigue."
    },
    {
        "tag": "Stress & Burnout",
        "title": "Cognitive Offloading Protocol",
        "desc": "At the end of every workday, write down unfinished tasks and tomorrow's top 3 priorities so your mind disengages cleanly after hours."
    },
    {
        "tag": "Deep Focus",
        "title": "Context-Switching Audit",
        "desc": "Batch Slack, email, and administrative reviews into three fixed 20-minute windows daily to preserve uninterrupted engineering flow."
    },
    {
        "tag": "Team Communication",
        "title": "Blameless Retrospective Check-Ins",
        "desc": "Frame project blockers around system processes rather than individual fault to foster psychological safety across engineering teams."
    }
]

filtered = resources if category_filter == "All Resources" else [r for r in resources if r["tag"] == category_filter]

cols = st.columns(3, gap="medium")
for idx, item in enumerate(filtered):
    with cols[idx % 3]:
        st.markdown(f"""
        <div class="res-card">
            <div class="res-tag">{item['tag']}</div>
            <div class="res-title">{item['title']}</div>
            <div class="res-desc">{item['desc']}</div>
        </div>
        """, unsafe_allow_html=True)

# Confidential Support Banner
st.markdown("""
<div class="helpline-box">
    <div style="font-size:0.8rem; text-transform:uppercase; letter-spacing:0.1em; color:#CDB199; font-weight:600; margin-bottom:0.3rem;">
        Responsible-Use Escalation Channel
    </div>
    <h3 style="margin:0 0 0.5rem 0; color:#FAF7F2; font-family:'Playfair Display', serif;">Confidential Human Support</h3>
    <p style="color:#E6DCCD; font-size:0.95rem; line-height:1.55; margin:0;">
        AuraWellness provides non-clinical workplace reflection tools only. If you or a colleague are experiencing severe distress, 
        reach out directly to your HR Wellness Officer or 24/7 confidential support: <strong>Tele-MANAS (14416)</strong> or <strong>Vandrevala Foundation (+91 9999 666 555)</strong>.
    </p>
</div>
""", unsafe_allow_html=True)