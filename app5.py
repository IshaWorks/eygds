import streamlit as st
import google.generativeai as genai

st.title("AI-Powered Text Generator")
user_input = st.text_input("ASK ME ANYTHING")

genai.configure(api_key="AIzaSyA1jcCA8NyARNFwRaXL3u77qikJFDtw6Jc")
model=genai.GenerativeModel("models/gemini-2.5-flash")
if user_input:
    response=model.generate_content(user_input)
    st.write("AI Response:", response.text)
    