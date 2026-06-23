import os
# import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

# add on Fast API
from fastapi import FastAPI,Body
from pydantic import BaseModel
app = FastAPI()

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

llm = ChatGoogleGenerativeAI(model = 'gemini-2.5-flash', api_key=GEMINI_API_KEY)


# === OPTION 1: HARDCODED INPUT ===
# prompt = ChatPromptTemplate.from_messages(
#     [
#         (
#             "system",
#             "You are a helpful assistant that translates {input_language} to {output_language}. Translate the use sentence"
#         ),
#         (
#             "human",
#             "{input}"
#         ),
#     ]
# )

# # building the chain = prompt + llm
# chain = prompt | llm


# # Sending the input to the chain and getting the response from the LLM API

# ai_msg = chain.invoke(
#     {
#         "input_language": "English",
#         "output_language": "German",
#         "input": "I like programming"
#     }
# )

# print(ai_msg.content)



# === OPTION 2: USER INPUT VIA TERMINAL ===
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful assistant that translates {input_language} to {output_language}. Translate the user's sentence. Keep the answer short and concise."
        ),
        (
            "human",
            "{input}"
        ),
    ]
)

# building the chain = prompt + llm
chain = prompt | llm

user_input_language = input("Enter your input language: ")
user_output_language = input("Enter desired output language: ")
user_input_sentence = input("Enter the text you want to translate: ")

ai_msg = chain.invoke(
    {
        "input_language": user_input_language,
        "output_language": user_output_language,
        "input": user_input_sentence
    }
)
print(ai_msg.content)


# === OPTION 3: USER INPUT VIA FAST API ENDPOINT ===

# create a GET request endpoint for url (http://127.0.0.1:8000/)
# @app.get("/")
# async def read_root():
#     return {"message": "Hello World"}  #this will show in the response body


# # Creating pydantic model for the request body
# class TranslationRequest(BaseModel):
#     input_language: str = "English"  #Keeping English as default value for input language
#     output_language: str = "German"  #Keeping German as default value for output language
#     text_input: str = "I like programming" #Keeping "I like programming" as default value for text input


# create a POST request endpoint for url (http://127.0.0.1:8000/translate)
# @app.post("/translate")
# async def translate(request: TranslationRequest):
#     input_language = request.input_language
#     output_language = request.output_language
#     text_input = request.text_input

#     #Using prompt TEMPLATE for input to API, instead of manual input
#     prompt = ChatPromptTemplate.from_messages(
#         [
#             (
#                 "system",
#                 "You are a helpful assistant that translates {input_language} to {output_language}. Translate the user's sentence. Keep the answer short and concise."
#             ),
#             (
#                 "human",
#                 "{input}"
#             ),
#         ]
#     )


#     chain = prompt | llm

#     ai_msg = chain.invoke(
#         {
#             "input_language": input_language,
#             "output_language": output_language,
#             "input": text_input
#         }
#     )

#     # print to terminal locally
#     # print(ai_msg.content)

#     # Return response (plain string) to FastAPI swagger
#     # return(ai_msg.content)

#     # Return response (JSON format) to FastAPI swagger
#     return{
#         "translated text" : ai_msg.content
#     }