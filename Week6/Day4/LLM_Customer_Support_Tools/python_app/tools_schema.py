
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_order_status",
            "description": (
                "Retrieve the current status and delivery "
                "estimate of a customer order using its order ID."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": (
                            "The order ID, for example A104."
                        )
                    }
                },
                "required": ["order_id"],
                "additionalProperties": False
            }
        }
    }
]