import io
import streamlit as st
import pandas as pd

uploaded_file = st.file_uploader('Upload CSV',type=['csv'])

@st.cache_data
def load_data(file_bytes: bytes) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(file_bytes))

if uploaded_file:
    df = load_data(uploaded_file.getvalue())

    st.subheader('Preview')
    st.dataframe(df.head())

    st.subheader("Data Quality")
    st.write("Rows:", len(df))
    st.write("Missing values:", df.isnull().sum())

    cleaned_df = df.drop_duplicates()

    st.download_button(
        "Download Cleaned CSV",
        data=cleaned_df.to_csv(index=False),
        file_name="cleaned_data.csv",
        mime="text/csv"
    )

