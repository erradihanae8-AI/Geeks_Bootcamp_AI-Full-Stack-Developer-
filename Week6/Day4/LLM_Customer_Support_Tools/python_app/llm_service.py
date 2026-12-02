import os
import json
import requests

from groq import Groq
from dotenv import load_dotenv

from tools_schema import TOOLS
from tool_service import execute_tool

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY is missing from .env"
    )

client = Groq(api_key=api_key)

MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)

SYSTEM_PROMPT = """
You are a helpful customer support assistant.

You can help customers check their order status.

You have access to one tool:
get_order_status(order_id)

RULES:

1. If the customer provides a valid order ID,
   call get_order_status.

2. If the customer asks about an order but does not
   provide an order ID, ask for the order ID.

3. Never invent an order ID.

4. Never invent order information.

5. Use the tool result to answer the customer.

6. If the API says that an order does not exist,
   tell the customer that the order was not found.

7. Do not claim that an order is delivered, shipped,
   or processing unless the API result confirms it.

8. If the customer provides only an order ID after
   a previous clarification question, use the
   conversation history to understand the request.
"""

def chat_with_assistant(user_message, history=None):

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
        "content": user_message
    })

    # First LLM request
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=TOOLS,
        tool_choice="auto",
        temperature=0
    )

    assistant_message = response.choices[0].message

    # No tool call: return the normal LLM response
    if not assistant_message.tool_calls:
        answer = assistant_message.content or (
            "Could you please provide more information?"
        )

        return answer, None

    # Add the assistant tool call to the conversation
    messages.append(
        assistant_message.model_dump(exclude_none=True)
    )

    tool_results = []

    for tool_call in assistant_message.tool_calls:

        tool_name = tool_call.function.name

        arguments = json.loads(
            tool_call.function.arguments
        )

        try:
            # Execute Python handler
            result = execute_tool(
                name=tool_name,
                arguments=arguments,
                user_message=user_message
            )

            tool_content = json.dumps(result)

        except (ValueError, requests.RequestException) as error:
            tool_content = json.dumps({
                "error": str(error)
            })

        # Send tool result back to Groq
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": tool_content
        })

        tool_results.append(tool_content)

    # Second LLM request: generate final answer
    final_response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0
    )

    final_answer = (
        final_response.choices[0].message.content
        or "I could not generate a response."
    )

    return final_answer, tool_results