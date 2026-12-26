
from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

model = GoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

st.header('summarizer tool')

user_input = st.text_input('enter your prompt')

if st.button('summarize'):
    if user_input:
        with st.spinner("Generating summary..."):
            result = model.invoke(user_input)
            st.write(result)
    else:
        st.warning("Please enter a prompt!")
