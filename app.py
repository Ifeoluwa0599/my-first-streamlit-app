import streamlit as st
st.title("Hello! This is my first app! 🎈")
st.write("I am a coding genius.")
name = st.text_input("What is your name?")
if name:
    st.write(f"Welcome to the team, {name}!")
