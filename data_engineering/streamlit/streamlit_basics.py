import streamlit as st
name = st.text_input('Enter Your Name')
age = st.slider('Select Age',18,80,30)
department = st.selectbox(
    'Department',
    ['Engg','Finance','HR']
)
skills = st.multiselect(
    'Select Skills',
    ['Python','Java','SQL','AWS']
)

if st.button('Submit'):
    st.write(name,age,department,skills)

