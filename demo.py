import streamlit as st

option = st.selectbox(
    "What grade are you picking?",
    ("A", "B", "C", "D"),
)

st.write("Your grade is ", option)