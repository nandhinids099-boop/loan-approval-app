import streamlit as st

st.title("Loan Approval Prediction System")
st.write("Enter applicant details to check loan approval status with reason")

# Inputs
age = st.number_input("Age", min_value=18, max_value=100)
income = st.number_input("Monthly Income", min_value=0)
loan_amount = st.number_input("Loan Amount", min_value=0)
credit_score = st.number_input("Credit Score", min_value=300, max_value=900)

employment = st.selectbox(
    "Employment Status",
    ["Salaried", "Self-Employed", "Unemployed"]
)

# Prediction logic with reason
if st.button("Predict Loan Status"):

    reasons = []

    if credit_score < 600:
        reasons.append("Low credit score")

    if income < loan_amount / 2:
        reasons.append("Income is insufficient for the requested loan amount")

    if employment == "Unemployed":
        reasons.append("Applicant is unemployed")

    if len(reasons) == 0:
        st.success("✅ Loan Approved")
        st.info("Reason: Applicant meets all eligibility criteria")
    else:
        st.error("❌ Loan Rejected")
        st.write("### Reasons for Rejection:")
        for r in reasons:
            st.write("•", r)