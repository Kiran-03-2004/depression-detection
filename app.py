import streamlit as st
from model_predict import analyze_text

st.title("🧠 Depression Detection Chat Assistant")

user_input = st.text_area("Enter your thoughts:")

if st.button("Analyze"):
    prediction, gpt_response = analyze_text(user_input)
    st.subheader("ML Model Prediction:")
    st.write(prediction)
    st.subheader("ChatGPT Analysis:")
    st.write(gpt_response)
