
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables
load_dotenv()

# Read Groq configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL")

def get_llm():
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing in .env file")

    if not GROQ_MODEL:
        raise ValueError("GROQ_MODEL is missing in .env file")

    llm = ChatGroq(
        model=GROQ_MODEL,
        temperature=0.3,
        api_key=GROQ_API_KEY
    )

    return llm