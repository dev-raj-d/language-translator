import os
import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

# add on Fast API
# from fastapi import FastAPI,Body
# from pydantic import BaseModel
# app = FastAPI()

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

llm = ChatGoogleGenerativeAI(model = 'gemini-2.5-flash', api_key=GEMINI_API_KEY)

#Using prompt TEMPLATE
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful assistant that translates {input_language} to {output_language}. Translate the use sentence. keep it short and concise."
        ),
        (
            "human",
            "{input}"
        ),
    ]
)

# building the chain = prompt + llm
chain = prompt | llm

# === OPTION 4 = STREAMLIT === 
st.title("🌐 Language Translator")

input_language = st.text_input("Input language", value="English")
output_language = st.text_input("Output language", value="German")
sentence = st.text_area("Sentence to translate", value="I like programming")

# st.button("Translate")

if st.button("Translate"):
    ai_msg = chain.invoke(
        {
            "input_language": input_language,
            "output_language": output_language,
            "input": sentence,
        }
    )
    st.success(ai_msg.content)