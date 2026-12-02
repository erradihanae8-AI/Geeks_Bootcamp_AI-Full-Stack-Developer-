import os

from groq import Groq
from dotenv import load_dotenv

from schemas import SupportExtraction
from prompts import SYSTEM_PROMPT

load_dotenv()

# Get API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY is missing. Please check your .env file."
    )

client = Groq(api_key=api_key)

MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)

def extract_information(message, history=None):

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    if history:
        messages.extend(history)

    messages.append({
        "role": "user",
        "content": message
    })

   
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0,
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "support_extraction",
                "strict": True,
                "schema": SupportExtraction.model_json_schema()
            }
        }
    )

    # Get model response
    content = response.choices[0].message.content

    if not content:
        raise ValueError("Groq returned an empty response.")

    # Validate JSON using Pydantic
    result = SupportExtraction.model_validate_json(content)

    return result