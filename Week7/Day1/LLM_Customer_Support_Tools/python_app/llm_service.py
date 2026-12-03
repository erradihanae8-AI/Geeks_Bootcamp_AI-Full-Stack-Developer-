import os
from groq import Groq
from dotenv import load_dotenv
from agent import run_agent

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from .env")

client = Groq(api_key=api_key)
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")


def chat_with_assistant(user_message, history=None):
    result = run_agent(
        client=client,
        model=MODEL,
        message=user_message,
        history=history,
        max_model_calls=5
    )

    return result