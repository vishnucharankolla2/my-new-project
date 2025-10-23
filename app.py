
import streamlit as st
import pandas as pd
import plotly.express as px

# Load Data
df = pd.read_csv("fintech_data.csv")

st.title("✨ Vishnu Analytics Platform")
st.markdown("#### Self‑Service Fintech Insights Dashboard")

# Dark Mode Theme Simulation (background color)
st.markdown(
    """
    <style>
    body {
        background-color: #0d1117;
        color: white;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Sidebar Filters
region = st.sidebar.selectbox("Select Region", ["All"] + sorted(df['region'].unique().tolist()))
product = st.sidebar.selectbox("Select Product", ["All"] + sorted(df['product'].unique().tolist()))

# Apply filters
filtered = df.copy()
if region != "All":
    filtered = filtered[filtered['region'] == region]
if product != "All":
    filtered = filtered[filtered['product'] == product]

# KPIs
st.subheader("📊 Key Metrics")
st.metric("Total Transactions", int(filtered['transactions'].sum()))
st.metric("Total Revenue (€)", int(filtered['revenue'].sum()))

# Chart
st.subheader("📈 Revenue Trend")
fig = px.line(filtered, x="date", y="revenue", color="product", title="Revenue Over Time")
st.plotly_chart(fig, use_container_width=True)

# Data Table
st.subheader("📄 Raw Data")
st.dataframe(filtered)
