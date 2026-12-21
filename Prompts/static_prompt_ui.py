from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()
model = ChatGoogleGenerativeAI(model = "gemini-3.5-flash")
st.header("Research Paper Summarizer")
user_prompt = st.text_input("Enter your prompt ")
if st.button('Summarize'):
    result = model.invoke(user_prompt)
    st.write(result.content[0]['text'])