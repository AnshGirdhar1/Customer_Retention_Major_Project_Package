import streamlit as st
import pandas as pd, numpy as np, joblib, json
from pathlib import Path
ROOT=Path(__file__).parent
st.set_page_config(page_title="Customer Intelligence & Retention",layout="wide")
st.title("AI-Powered Customer Intelligence & Retention Platform")
st.caption("Academic prototype using a clearly labelled synthetic telecom customer dataset.")
df=pd.read_csv(ROOT/"data/customer_churn_synthetic.csv")
model=joblib.load(ROOT/"models/churn_model.joblib")
classifier = model.named_steps["clf"]
if not hasattr(classifier, "multi_class"):
    classifier.multi_class = "auto"
with open(ROOT/"outputs/metrics.json") as f: metrics=json.load(f)
total=len(df); churned=(df.Churn=="Yes").sum(); rate=churned/total*100
a,b,c,d=st.columns(4)
a.metric("Total customers",f"{total:,}")
b.metric("Churned customers",f"{churned:,}")
c.metric("Overall churn rate",f"{rate:.1f}%")
d.metric("Model F1-score",f"{metrics['f1']:.3f}")
st.subheader("Business analytics")
left,right=st.columns(2)
with left:
    st.write("Churn rate by contract")
    st.bar_chart(df.assign(ChurnFlag=(df.Churn=="Yes").astype(int)).groupby("Contract").ChurnFlag.mean()*100)
with right:
    st.write("Churn rate by internet service")
    st.bar_chart(df.assign(ChurnFlag=(df.Churn=="Yes").astype(int)).groupby("InternetService").ChurnFlag.mean()*100)
st.subheader("Customer explorer")
filtered=df.copy()
contract_filter=st.multiselect("Contract type",sorted(df.Contract.unique()),default=sorted(df.Contract.unique()))
filtered=filtered[filtered.Contract.isin(contract_filter)]
st.dataframe(filtered.head(100),use_container_width=True)
st.caption("Showing up to 100 matching records.")
st.subheader("Predict churn risk for a customer")
with st.form("predict"):
    col1,col2,col3=st.columns(3)
    with col1:
        tenure=st.slider("Tenure (months)",0,72,12)
        contract=st.selectbox("Contract",["Month-to-month","One year","Two year"])
        internet=st.selectbox("Internet service",["DSL","Fiber optic","No"])
        monthly=st.number_input("Monthly charges",18.0,125.0,75.0)
    with col2:
        payment=st.selectbox("Payment method",["Electronic check","Mailed check","Bank transfer (automatic)","Credit card (automatic)"])
        support=st.selectbox("Tech support",["Yes","No","No internet service"])
        security=st.selectbox("Online security",["Yes","No","No internet service"])
        senior=st.selectbox("Senior citizen",[0,1])
    with col3:
        partner=st.selectbox("Partner",["Yes","No"])
        dependents=st.selectbox("Dependents",["Yes","No"])
        paperless=st.selectbox("Paperless billing",["Yes","No"])
        gender=st.selectbox("Gender",["Female","Male"])
    submitted=st.form_submit_button("Predict churn risk")
if submitted:
    row=pd.DataFrame([{
    "gender":gender,"SeniorCitizen":senior,"Partner":partner,"Dependents":dependents,"tenure":tenure,
    "PhoneService":"Yes","MultipleLines":"No","InternetService":internet,
    "OnlineSecurity":security,"OnlineBackup":"No internet service" if internet=="No" else "No",
    "DeviceProtection":"No internet service" if internet=="No" else "No","TechSupport":support,
    "StreamingTV":"No internet service" if internet=="No" else "No","StreamingMovies":"No internet service" if internet=="No" else "No",
    "Contract":contract,"PaperlessBilling":paperless,"PaymentMethod":payment,
    "MonthlyCharges":monthly,"TotalCharges":monthly*tenure
    }])
    risk=float(model.predict_proba(row)[0,1])
    st.metric("Estimated churn probability",f"{risk*100:.1f}%")
    level="High" if risk>=.65 else ("Medium" if risk>=.35 else "Low")
    st.write(f"Risk category: **{level}**")
    if level=="High":
        st.warning("Suggested action: prioritise a human-reviewed retention contact, review contract fit and offer relevant support.")
    elif level=="Medium":
        st.info("Suggested action: send a service check-in and review support/security adoption.")
    else:
        st.success("Suggested action: maintain normal engagement and monitor future changes.")
st.subheader("Model evaluation")
st.json(metrics)
st.info("Predictions are decision-support estimates, not guarantees. The dataset is synthetic; findings cannot be treated as real customer or causal evidence.")
