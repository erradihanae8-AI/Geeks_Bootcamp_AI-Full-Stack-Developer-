
from time import monotonic

from execution import ExecutionContext, DeadlineExceeded
from tools import execute_tool
from trace import get_events, clear_events


clear_events()

expired_context = ExecutionContext(
    user_id="demo-user-1",
    permissions=frozenset({"orders:read"}),
    request_id="deadline-check",
    deadline=monotonic() - 1,
)

try:
    execute_tool(
        name="get_order_status",
        arguments={"order_id": "A104"},
        user_message="Check A104.",
        context=expired_context,
    )

    raise AssertionError("Expected DeadlineExceeded")

except DeadlineExceeded:
    print("Stopped before the tool handler ran.")

print("\nTool events:")
for event in get_events():
    print(event)

assert not any(
    event["event"] == "tool_call"
    for event in get_events()
)

print("\nExercise 6 passed!")
