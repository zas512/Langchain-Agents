import os
from dotenv import load_dotenv

load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")
groq_api_key = os.getenv("GROQ_API_KEY")
gemini_api_key = os.getenv("GEMINI_API_KEY")

if openai_api_key is None:
    raise RuntimeError("OPENAI_API_KEY is not set in environment or .env file")
if groq_api_key is None:
    raise RuntimeError("GROQ_API_KEY is not set in environment or .env file")
if gemini_api_key is None:
    raise RuntimeError("GEMINI_API_KEY is not set in environment or .env file")

os.environ["OPENAI_API_KEY"] = openai_api_key
os.environ["GROQ_API_KEY"] = groq_api_key
os.environ["GEMINI_API_KEY"] = gemini_api_key
