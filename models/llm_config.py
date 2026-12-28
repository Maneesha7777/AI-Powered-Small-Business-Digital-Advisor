
import os
import streamlit as st

from dotenv import load_dotenv
from langchain_groq import ChatGroq


# Load local .env variables
load_dotenv()


def get_llm():

    # Read local environment variables first
    api_key = os.getenv("GROQ_API_KEY")
    model_name = os.getenv("GROQ_MODEL")

    # Read Streamlit Cloud Secrets if local values are unavailable
    try:
        cloud_secrets = st.secrets

        if not api_key:
            api_key = cloud_secrets.get("GROQ_API_KEY")

        if not model_name:
            model_name = cloud_secrets.get("GROQ_MODEL")

    except Exception:
        pass

    # Validate configuration
    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing. "
            "Please configure it in Streamlit Cloud Secrets."
        )

    if not model_name:
        raise ValueError(
            "GROQ_MODEL is missing. "
            "Please configure it in Streamlit Cloud Secrets."
        )

    # Initialize Groq model
    llm = ChatGroq(
        model=model_name,
        temperature=0.3,
        max_tokens=8192,
        reasoning_effort="low",
        api_key=api_key
    )

    return llm

