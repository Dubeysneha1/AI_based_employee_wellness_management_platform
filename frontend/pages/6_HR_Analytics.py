import streamlit as st
import requests

st.set_page_config(page_title="HR Emotion Analytics", layout="wide")
st.title("🧠 Deep Emotion Classification & Validation")
st.write("Compare Baseline Polarity (VADER) with Transformer Multi-Label Emotion Understanding (DistilBERT).")

# Check Auth
token = st.session_state.get("token")
if not token:
    st.warning("Please log in from the main app page.")
    st.stop()

headers = {"Authorization": f"Bearer {token}"}
api_url = "http://127.0.0.1:8000/api/v1/analytics/sentiment-analysis"

text_input = st.text_area("Enter feedback / reflection statement:", height=100)

if st.button("Analyze & Save Sentiment", type="primary"):
    if not text_input.strip():
        st.warning("Please enter text to analyze.")
        st.stop()

    with st.spinner("Classifying emotions via DistilBERT..."):
        try:
            response = requests.post(api_url, headers=headers, json={"text": text_input.strip()})
            if response.status_code == 200:
                data = response.json()
                st.success("Analysis complete and recorded to history!")

                col_base, col_trans = st.columns(2)

                # Column 1: Baseline VADER
                with col_base:
                    st.subheader("1. Lexicon Baseline (VADER)")
                    base = data.get("baseline_sentiment", {})
                    s_label = base.get("label", "Unknown")
                    color = "green" if s_label == "Positive" else "red" if s_label == "Negative" else "gray"
                    st.markdown(f"**Polarity:** :{color}[{s_label}]")
                    st.metric("Compound Score", base.get("compound_score", 0.0))
                    st.json(base.get("details", {}))

                # Column 2: DistilBERT Deep Emotion
                with col_trans:
                    st.subheader("2. Deep Emotion (DistilBERT)")
                    trans = data.get("transformer_emotion", {})
                    primary = trans.get("primary", "unknown").capitalize()
                    conf = trans.get("confidence", 0.0)
                    st.markdown(f"**Primary Emotion:** :blue[{primary}]")
                    st.metric("Confidence", f"{conf * 100:.1f}%")

                    dist = trans.get("distribution", {})
                    if dist:
                        st.write("**Confidence Distribution:**")
                        st.bar_chart(dist)

            else:
                st.error(f"Error {response.status_code}: {response.text}")
        except Exception as e:
            st.error(f"Connection failed: {e}")