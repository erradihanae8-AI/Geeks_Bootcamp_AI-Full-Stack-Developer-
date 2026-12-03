
from types import SimpleNamespace
from unittest.mock import Mock
import json

from agent import run_agent


# Create a fake Groq client
fake_client = Mock()

# Simulate a model response requesting a tool
fake_tool_call = SimpleNamespace(
    id="test_call_1",
    function=SimpleNamespace(
        name="get_order_status",
        arguments=json.dumps({"order_id": "A104"})
    )
)

fake_message = SimpleNamespace(
    content=None,
    tool_calls=[fake_tool_call]
)

fake_response = SimpleNamespace(
    choices=[
        SimpleNamespace(message=fake_message)
    ]
)

# Always return the same scripted response
fake_client.chat.completions.create.return_value = fake_response


# Run the agent with a limit of one model call
result = run_agent(
    client=fake_client,
    model="unused-in-this-check",
    message="Where is A104?",
    max_model_calls=1,
)

print("Status:", result["status"])
print("Stop reason:", result["stop_reason"])
print("Tool calls:", result["tool_calls"])

# Verify the expected behavior
assert result["status"] == "stopped"
assert result["stop_reason"] == "model_call_limit"
assert result["tool_calls"] == 0

print("\nAll assertions passed!")
