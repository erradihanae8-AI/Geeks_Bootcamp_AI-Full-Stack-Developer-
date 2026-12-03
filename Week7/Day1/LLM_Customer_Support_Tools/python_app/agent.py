
import json
import requests

from tools_schema import TOOLS
from tool_service import execute_tool


SYSTEM_PROMPT = """
You are a helpful customer support AI agent.

You have access to these tools:
1. get_order_status(order_id)
2. search_policy(status)

RULES:

1. If the customer asks about an order and provides an order ID,
   use get_order_status.

2. If the customer asks about an order but does not provide
   an order ID, ask for it. Never invent an order ID.

3. If the customer asks for a policy related to an order,
   first retrieve the current order status.

4. After retrieving the order status, use search_policy
   with the exact status returned by get_order_status.

5. Never invent order information or policy information.

6. If an order is not found, explain that it does not exist.
   Never interpret not found as delivered or canceled.

7. Use tool results to generate your final answer.

8. A later message containing only an order ID does not
   automatically include an earlier request unless history
   is explicitly provided.

9. If the customer sends only an order ID without an explicit
   request, do not execute any tool. Ask what they would like
   to know about the order.

10. Use only information returned by tools or explicitly provided
    in the conversation.

11. Never invent support procedures, tracking links, refunds,
    replacements, compensation, or guarantees.

12. If the available policy does not specify what to do,
    tell the customer to contact customer support.
"""


def run_agent(
    client,
    model,
    message,
    history=None,
    max_model_calls=5
):
    """
    Run an AI agent with multiple tools and a model-call limit.
    """

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    # Keep only the last 4 completed turns 
    retained_history = (history or [])[-8:]

    messages.extend(retained_history)

    # Add the current user message
    messages.append({
        "role": "user",
        "content": message
    })

    model_calls = 0
    tool_calls = 0
    trace = []

    # Store the exact policy returned by the tool
    policy_guidance = None

    while model_calls < max_model_calls:

        response = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
            temperature=0
        )

        model_calls += 1

        assistant_message = response.choices[0].message
        requested_tools = assistant_message.tool_calls or []

        trace.append({
            "event": "model_response",
            "model_call": model_calls,
            "requested_tools": [
                call.function.name for call in requested_tools
            ]
        })

        # No tool requested: return the final answer
        if not requested_tools:

            answer = assistant_message.content or (
                "Could you please provide more information?"
            )

            # Use the exact policy returned by search_policy
            if policy_guidance is not None:
                answer = policy_guidance

            return {
                "status": "completed",
                "stop_reason": "final_answer",
                "answer": answer,
                "model_calls": model_calls,
                "tool_calls": tool_calls,
                "trace": trace
            }

        # Do not execute tools if no model call remains
        # to interpret their results.
        if model_calls >= max_model_calls:

            return {
                "status": "stopped",
                "stop_reason": "model_call_limit",
                "answer": (
                    "The agent stopped because the model-call "
                    "limit was reached."
                ),
                "model_calls": model_calls,
                "tool_calls": tool_calls,
                "trace": trace
            }

        messages.append(
            assistant_message.model_dump(exclude_none=True)
        )

        # Execute all requested tools
        for tool_call in requested_tools:

            tool_name = tool_call.function.name

            arguments = json.loads(
                tool_call.function.arguments
            )

            try:
                result = execute_tool(
                    name=tool_name,
                    arguments=arguments,
                    user_message=message
                )

            except requests.HTTPError as error:

                if (
                    error.response is not None
                    and error.response.status_code == 404
                ):
                    result = {
                        "found": False,
                        "error": "Order not found"
                    }
                else:
                    result = {
                        "error": str(error)
                    }

            except (ValueError, requests.RequestException) as error:

                result = {
                    "error": str(error)
                }

            # Save exact policy guidance when available
            if (
                tool_name == "search_policy"
                and result.get("found")
                and result.get("policy")
            ):
                policy_guidance = result["policy"]["guidance"]

            tool_calls += 1

            trace.append({
                "event": "tool_execution",
                "tool_name": tool_name,
                "arguments": arguments,
                "result": result
            })

            # Send tool result back to the model
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result)
            })

    return {
        "status": "stopped",
        "stop_reason": "model_call_limit",
        "answer": "The agent reached its model-call limit.",
        "model_calls": model_calls,
        "tool_calls": tool_calls,
        "trace": trace
    }
