
import os
import re

from groq import Groq
from dotenv import load_dotenv

from retrieval import search_chunks

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

def cited_source_ids(answer):
    """Extract source IDs cited in a generated answer."""
    return set(
        re.findall(r"\[source:([A-Za-z0-9_-]+)\]", answer)
    )

def generate_answer(question, order_context=None):
    chunks = search_chunks(question)

    if chunks:
        context = "\n\n".join(
            f"Source ID: {chunk['source_id']}\n"
            f"Section: {chunk['section']}\n"
            f"Content: {chunk['text']}"
            for chunk in chunks
        )
    else:
        context = "No relevant policy passage was retrieved."

    order_information = (
        order_context
        if order_context is not None
        else "No order information was requested."
    )

    system_prompt = """
You are a customer support assistant.

Rules:
1. Answer using only the retrieved policy passages and supplied order data.
2. Never invent a store policy, date, delivery estimate, or order status.
3. If evidence is missing, say that the available policy documents
   do not specify the answer. Do not turn missing evidence into a
   negative policy.
4. Preserve all relevant eligibility conditions.
5. For every policy statement, cite the exact source ID using:
   [source:SOURCE_ID]
6. Do not invent source IDs.
7. If an order has no estimated delivery date, do not claim that
   the delivery estimate has passed.
8. Clearly distinguish order information from policy information.
9. Never omit eligibility conditions when they appear
   in the retrieved policy passage.
10. For return questions, include all return eligibility
    requirements from the retrieved source.
"""

    user_prompt = f"""
Customer question:
{question}

Retrieved policy passages:
{context}

Order information:
{order_information}

Write a clear and concise answer.
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.1
    )

    answer = response.choices[0].message.content

    return {
        "answer": answer,
        "sources": chunks,
        "cited_source_ids": list(cited_source_ids(answer))
    }