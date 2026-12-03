
import re
import os
import requests

from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv(
    "API_URL",
    "http://localhost:3000"
)

# Policies database

POLICIES = {
    "processing": {
        "status": "processing",
        "guidance": (
            "Your order is still being processed. "
            "Please wait until it is ready for shipment. "
            "No delivery date is available yet."
        )
    },
    "shipped": {
        "status": "shipped",
        "guidance": (
            "Your order has been shipped. "
            "Check the delivery estimate and monitor your order status. "
            "If the estimated delivery date has passed and the order "
            "has not arrived, contact customer support for assistance. "
            "Do not promise a refund, replacement, or compensation."
        )
    },
    "delivered": {
        "status": "delivered",
        "guidance": (
            "Your order is marked as delivered. "
            "Please check your delivery location. "
            "If you cannot find the package, contact customer support."
        )
    }
}



def search_policy(status):
    """Find the policy relevant to an order status."""

    if not isinstance(status, str):
        raise ValueError("Status must be a string.")

    status = status.lower().strip()

    policy = POLICIES.get(status)

    if not policy:
        return {
            "found": False,
            "status": status,
            "message": "No policy found for this status."
        }

    print(f"\n[POLICY SEARCH] Searching policy for: {status}")

    return {
        "found": True,
        "policy": policy
    }


def execute_tool(name, arguments, user_message=None):
    """Validate and execute the requested tool."""

    if not isinstance(arguments, dict):
        raise ValueError("Arguments must be a dictionary.")

    # Tool 1: Order lookup
    if name == "get_order_status":

        order_id = arguments.get("order_id")

        if not isinstance(order_id, str):
            raise ValueError("order_id must be a string.")

        if not re.fullmatch(r"A\d{3}", order_id):
            raise ValueError(
                "Invalid order ID format. Expected A followed by 3 digits."
            )

        endpoint = f"{API_URL}/orders/{order_id}"

        print("\n[HANDLER] Executing get_order_status")
        print(f"[HANDLER] Arguments: {arguments}")
        print(f"[HTTP] GET {endpoint}")

        response = requests.get(endpoint, timeout=10)
        response.raise_for_status()

        result = response.json()

        print(f"[TOOL RESULT] {result}")

        return result

    # Tool 2: Policy search
    elif name == "search_policy":

        status = arguments.get("status")

        return search_policy(status)

    else:
        raise ValueError(f"Unknown tool: {name}")
