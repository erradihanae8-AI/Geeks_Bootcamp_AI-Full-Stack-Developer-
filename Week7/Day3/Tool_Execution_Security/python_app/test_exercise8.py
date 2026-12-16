
from time import monotonic

from execution import ExecutionContext
from tools import execute_tool
from trace import get_events, clear_events


clear_events()

context = ExecutionContext(
    user_id="demo-user-1",
    permissions=frozenset({"orders:read"}),
    request_id="exercise8-check",
    deadline=monotonic() + 30,
)

print("\n--- Successful lookup ---")

success_result = execute_tool(
    name="get_order_status",
    arguments={"order_id": "A104"},
    user_message="Check A104.",
    context=context,
)

print("Result:", success_result)



print("\n--- Unavailable order ---")

unavailable_result = execute_tool(
    name="get_order_status",
    arguments={"order_id": "A407"},
    user_message="Check A407.",
    context=context,
)

print("Result:", unavailable_result)



print("\n--- Execution traces ---")

for event in get_events():
    if event["event"] == "tool_result":
        print(event)



results = [
    event for event in get_events()
    if event["event"] == "tool_result"
]

assert len(results) == 2
assert results[0]["status"] == "success"
assert results[1]["status"] == "failure"
assert results[1]["error_code"] == "order_unavailable"

print("\nExercise 8 passed!")

