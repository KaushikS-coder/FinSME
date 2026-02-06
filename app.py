import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from PyPDF2 import PdfReader

st.set_page_config(page_title="FinSME - Financial Health AI")

st.title("💼 FinSME - Financial Health Assistant")

uploaded = st.file_uploader(
    "Upload Financial File (CSV / Excel / PDF)",
    type=["csv","xlsx","pdf"]
)

def analyze_financials(df):

    revenue = df["Revenue"].sum()
    expense = df["Expense"].sum()
    debt = df["Debt"].sum()

    profit = revenue - expense

    score = 0

    if profit > 0:
        score += 40
    if revenue > expense:
        score += 30
    if debt < revenue * 0.5:
        score += 30

    if score >= 70:
        risk = "Low Risk"
    elif score >= 40:
        risk = "Medium Risk"
    else:
        risk = "High Risk"

    return revenue, expense, profit, debt, score, risk


def get_advice(risk, profit, debt):

    if risk == "Low Risk":
        return "Business is financially healthy. Consider expansion."

    if risk == "Medium Risk":
        return "Reduce expenses and improve collections."

    return "High financial risk. Restructure debt urgently."


if uploaded:

    if uploaded.name.endswith(".csv"):
        df = pd.read_csv(uploaded)

    elif uploaded.name.endswith(".xlsx"):
        df = pd.read_excel(uploaded)

    elif uploaded.name.endswith(".pdf"):
        reader = PdfReader(uploaded)
        text = ""
        for page in reader.pages:
            text += page.extract_text()

        st.subheader("PDF Text")
        st.text(text[:3000])
        st.stop()

    st.subheader("📊 Data Preview")
    st.dataframe(df.head())

    revenue, expense, profit, debt, score, risk = analyze_financials(df)

    st.subheader("📈 Financial Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric("Revenue", f"₹{revenue}")
    col2.metric("Expense", f"₹{expense}")
    col3.metric("Profit", f"₹{profit}")

    st.metric("Total Debt", f"₹{debt}")

    st.subheader("💡 Risk Assessment")

    st.write("Health Score:", score, "/100")
    st.write("Risk Level:", risk)

    advice = get_advice(risk, profit, debt)

    st.subheader("🤖 AI Recommendation")
    st.info(advice)

    st.subheader("📉 Financial Chart")

    fig, ax = plt.subplots()

    ax.bar(
        ["Revenue","Expense","Debt","Profit"],
        [revenue,expense,debt,profit]
    )

    st.pyplot(fig)
