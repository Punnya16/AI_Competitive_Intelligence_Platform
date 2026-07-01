"""
Gemini Client

Creates the Google Gemini model
used by LangChain.
"""

import os

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI

# Load .env file for local development
load_dotenv()

# -------------------------------------------------
# Get API Key
# -------------------------------------------------

try:

    import streamlit as st

    api_key = st.secrets.get("GOOGLE_API_KEY")

except Exception:

    api_key = None


# If not running on Streamlit Cloud,
# use the local .env file.
if not api_key:

    api_key = os.getenv("GOOGLE_API_KEY")


# -------------------------------------------------
# Create Gemini LLM
# -------------------------------------------------

llm = ChatGoogleGenerativeAI(

    model="gemini-2.5-flash",

    google_api_key=api_key,

    temperature=0

)