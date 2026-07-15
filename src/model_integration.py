import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from openai import RateLimitError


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

open_ai_model = init_chat_model(model="gpt-4o")
gemini_model = init_chat_model(model="google_genai:gemini-3.1-flash-lite")

try:
    open_ai_res = open_ai_model.invoke("hello, how are you")
    print(open_ai_res.content)
except RateLimitError:
    print("OpenAI quota exceeded.")

gemini_res = gemini_model.invoke("why do parrots talk")
print(gemini_res.content)
