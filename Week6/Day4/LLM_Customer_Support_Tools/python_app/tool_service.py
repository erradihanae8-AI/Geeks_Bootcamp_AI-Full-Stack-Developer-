
import re
import os
import requests

from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv(
    "API_URL",
    "http://localhost:3000"
)

def execute_tool(name, arguments, user_message):
    """
    Validate the tool call and execute the corresponding handler.
    """

    # Step 1: Validate the tool name
    if name != "get_order_status":
        raise ValueError(f"Unknown tool: {name}")

    # Step 2: Validate arguments
    if not isinstance(arguments, dict):
        raise ValueError("Arguments must be a dictionary.")

    order_id = arguments.get("order_id")

    # Step 3: Check the order ID type
    if not isinstance(order_id, str):
        raise ValueError(
            "order_id must be a string."
        )

    # Step 4: Check the order ID format
    if not re.fullmatch(r"A\d{3}", order_id):
        raise ValueError(
            "Invalid order ID format. Expected A followed by 3 digits."
        )

    # Step 5: Only now make the HTTP request
    endpoint = f"{API_URL}/orders/{order_id}"

    print(f"\n[HANDLER] Executing get_order_status")
    print(f"[HANDLER] Arguments: {arguments}")
    print(f"[HTTP] GET {endpoint}")

    response = requests.get(
        endpoint,
        timeout=10
    )

    # Handle API errors
    response.raise_for_status()

    result = response.json()

    print(f"[TOOL RESULT] {result}")

    return result