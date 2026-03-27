import streamlit as st

st.title("My First Streamlit App")
st.write("Hello! This is running on localhost.")

# Example input
name = st.text_input("Enter your name")
if name:
    st.write(f"Hello, {name}!")