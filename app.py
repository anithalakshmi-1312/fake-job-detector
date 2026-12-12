import os
import subprocess
import sys

import streamlit as st

st.set_page_config(page_title="Fake Job Offer Detector", page_icon="🛡️")


@st.cache_resource(show_spinner="Setting up the model (first start only)...")
def get_model():
    # Build the dataset and train the model on first start
    if not os.path.exists("model.joblib"):
        subprocess.run([sys.executable, "build_data.py"], check=True)
        subprocess.run([sys.executable, "train.py"], check=True)
    from detector import load_model
    return load_model()


model = get_model()
from detector import predict

st.title("🛡️ Fake Job Offer Detector")
st.caption("Paste a WhatsApp / Telegram / Email job message to check if it is a scam.")

SAMPLES = {
    "Pick a sample...": "",
    "Scam: registration fee": "Congratulations! You are selected for Infosys. Pay Rs 2500 registration fee to confirm your joining. Limited seats, reply today only.",
    "Scam: link and earning": "Part time job! Earn Rs 5000 daily. Join Telegram group now: bit.ly/earn5k",
    "Genuine: interview call": "Dear candidate, thank you for applying to Zoho. Your technical interview is on Monday 11 AM on MS Teams. No fee is charged at any stage.",
}
choice = st.selectbox("Try a sample", list(SAMPLES.keys()))
text = st.text_area("Message", value=SAMPLES[choice], height=160, placeholder="Paste the job message here...")

if st.button("Check message", type="primary") and text.strip():
    r = predict(model, text)
    pct = int(r["score"] * 100)

    if r["verdict"] == "SCAM":
        st.error(f"🚨 **SCAM** — scam risk {pct}%")
    elif r["verdict"] == "SUSPICIOUS":
        st.warning(f"⚠️ **SUSPICIOUS** — scam risk {pct}%. Verify before replying.")
    else:
        st.success(f"✅ **Looks genuine** — scam risk {pct}%")
    st.progress(r["score"])

    if r["flags"]:
        st.subheader("Why? Red flags found")
        for name, why in r["flags"]:
            st.markdown(f"- **{name}**: {why}")
    if r["good"]:
        st.subheader("Good signs")
        for g in r["good"]:
            st.markdown(f"- {g}")
    if r["words"] and r["verdict"] != "LOOKS GENUINE":
        st.caption("Words that pushed the model towards scam: " + ", ".join(r["words"]))

    st.info("Tip: A real company never takes money for a job. Verify on the official careers page. "
            "Report fraud at cybercrime.gov.in or call 1930.")

with st.sidebar:
    st.header("About")
    st.write("TF-IDF + Logistic Regression model combined with rule-based red-flag checks, "
             "so every verdict comes with a reason.")
    if os.path.exists("results.csv"):
        import pandas as pd
        st.subheader("Model comparison (held-out)")
        st.dataframe(pd.read_csv("results.csv", index_col=0))
    st.caption("Educational project. Not a guarantee. When in doubt, don't pay.")