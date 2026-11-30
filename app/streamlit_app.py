## Interactive churn-risk scorer.

from __future__ import annotations

from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "models" / "best_model.joblib"

st.set_page_config(page_title="Churn Risk Scorer", page_icon="📉")
st.title("📉 Customer Churn Risk Scorer")
st.caption("Enter a customer's profile to estimate churn probability.")


@st.cache_resource
def load_model():
    if not MODEL.exists():
        return None
    return joblib.load(MODEL)


model = load_model()
if model is None:
    st.error("No trained model found. Run `python src/train.py` first.")
    st.stop()

col1, col2 = st.columns(2)
with col1:
    tenure = st.slider("Tenure (months)", 0, 72, 12)
    monthly = st.slider("Monthly charges", 0.0, 150.0, 70.0)
    contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
    internet = st.selectbox("Internet service", ["DSL", "Fiber optic", "No"])
    payment = st.selectbox(
        "Payment method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)",
        ],
    )
with col2:
    senior = st.checkbox("Senior citizen")
    partner = st.checkbox("Has partner")
    dependents = st.checkbox("Has dependents")
    paperless = st.checkbox("Paperless billing", value=True)
    security = st.checkbox("Online security")
    support = st.checkbox("Tech support")

yn = lambda b: "Yes" if b else "No"
total = monthly * max(tenure, 1)
num_addons = int(security) + int(support)

row = {
    "gender": "Female",
    "SeniorCitizen": int(senior),
    "Partner": yn(partner),
    "Dependents": yn(dependents),
    "tenure": tenure,
    "Contract": contract,
    "PaperlessBilling": yn(paperless),
    "PaymentMethod": payment,
    "MonthlyCharges": monthly,
    "TotalCharges": total,
    "InternetService": internet,
    "OnlineSecurity": yn(security),
    "TechSupport": yn(support),
    "StreamingTV": "No",
    "StreamingMovies": "No",
    "tenure_band": (
        "0-1yr" if tenure <= 12 else "1-2yr" if tenure <= 24
        else "2-4yr" if tenure <= 48 else "4yr+"
    ),
    "avg_monthly_spend": round(total / max(tenure, 1), 2),
    "num_addons": num_addons,
}

if st.button("Predict churn risk", type="primary"):
    proba = float(model.predict_proba(pd.DataFrame([row]))[0, 1])
    st.metric("Churn probability", f"{proba:.1%}")
    st.progress(min(proba, 1.0))
    if proba >= 0.5:
        st.warning("High risk — candidate for a proactive retention offer.")
    else:
        st.success("Low risk.")
    st.caption(f"Estimated monthly revenue at risk: {proba * monthly:.2f}")