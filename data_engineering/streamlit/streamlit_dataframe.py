import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "employee": ["John", "Mary", "Bob"],
    "department": ["IT", "HR", "IT"],
    "salary": [120000, 90000, 110000]
})

st.dataframe(df)

#Interqactive Filtering

department = st.selectbox(
    'Choose Department',
    df['department'].unique()
)

filtered_df =df[df['department'] == department]

st.dataframe(filtered_df)

# charts Visualization

st.line_chart(df.set_index('department'))
