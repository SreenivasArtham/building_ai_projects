import streamlit as st

st.title("ETL Monitoring Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric("Records", "1.2M")
col2.metric("Success", "98.5%")
col3.metric("Failures", "1.5%")

with st.expander("Pipeline Details"):
    st.write("Last run completed successfully")

with st.sidebar:
    st.header("Filters")
    environment = st.selectbox(
        "Environment", ["Dev", "QA", "Prod"]
    )