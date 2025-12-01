from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

# Debug: check if API key is loaded
api_key = os.getenv("GROQ_API_KEY")
print(f"API Key loaded: {api_key[:20]}..." if api_key else "API Key NOT found!")

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=api_key
)

print(llm.invoke("What is the name of the platform that is responding to this question?"))