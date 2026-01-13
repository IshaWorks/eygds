import streamlit as st

st.title("some basic commands like slider button etc")
age=st.slider("enter your age",1,100)
city=st.selectbox("select your city",["delhi","mumbai","pune","banglore"])
if st.button("submit"):
    st.write("your age is", age)
    st.write("your city is", city)