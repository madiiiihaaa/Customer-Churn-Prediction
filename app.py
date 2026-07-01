import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Clean
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
df = df.dropna()
df["Churn"] = df["Churn"].astype(str).str.strip().replace({"Yes": 1, "No": 0})

# Title
st.title("📊 Customer Churn Dashboard")

# KPIs
st.subheader("Key Metrics")
col1, col2 = st.columns(2)

col1.metric("Total Customers", len(df))
col2.metric("Churn Rate", round(df["Churn"].mean()*100, 2))

# Chart 1
st.subheader("Churn by Contract")
fig1, ax1 = plt.subplots()
sns.barplot(x="Contract", y="Churn", data=df, ax=ax1)
st.pyplot(fig1)

# Chart 2
st.subheader("Churn by Internet Service")
fig2, ax2 = plt.subplots()
sns.barplot(x="InternetService", y="Churn", data=df, ax=ax2)
st.pyplot(fig2)

# Chart 3
st.subheader("Tenure Distribution")
fig3, ax3 = plt.subplots()
sns.histplot(data=df, x="tenure", hue="Churn", bins=30, ax=ax3)
st.pyplot(fig3)
