import streamlit as st


st.title("My first Streamlit App")

name = st.text_input("Enter your name")


if st.button("Say Hello"):
    if name:
        st.success(f"Hello {name}, Welcome to our App")
    else:
        st.warning("Enter the name")

