import streamlit as st
import pandas as pd

st.title("ETL Pipeline Monitoring")

df = pd.DataFrame({
    "pipeline": ["Orders", "Customers", "Payments", "Inventory"],
    "status": ["SUCCESS", "FAILED", "SUCCESS", "RUNNING"],
    "records": [100000, 5000, 80000, 20000],
    "duration_min": [10, 15, 8, 4]
})

# KPI metrics
c1, c2, c3 = st.columns(3)

c1.metric("Total Pipelines", len(df))
c2.metric("Successful", (df["status"] == "SUCCESS").sum())
c3.metric("Failed", (df["status"] == "FAILED").sum())

# Filtering
status = st.selectbox("Filter Status", ["ALL", "SUCCESS", "FAILED", "RUNNING"])

filtered = df if status == "ALL" else df[df["status"] == status]

# Table
st.subheader("Pipeline Details")
st.dataframe(filtered)

# Chart
st.subheader("Records Processed")
st.bar_chart(df.set_index("pipeline")["records"])