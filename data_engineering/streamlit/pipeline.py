import streamlit as st

st.title("Data Pipeline Dashboard")

st.header("Pipeline Status")
st.success("Pipeline completed successfully")

st.metric("Rows Processed", 150000)
st.metric("Failed Records", 120)

st.warning("Some records were rejected")