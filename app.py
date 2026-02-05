import streamlit as st

st.title("Operations Consulting Agent")

problem = st.text_area("Describe the client's problem")

if st.button("Analyze"):
    st.write("Analyzing problem...")
    st.write(problem)
