
from time import monotonic

from execution import ExecutionContext
from tools import execute_tool


context = ExecutionContext(
    user_id="demo-user-1",
    permissions=frozenset(),
    request_id="permission-check",
    deadline=monotonic() + 10,
)

result = execute_tool(
    name="get_order_status",
    arguments={"order_id": "A104"},
    user_message="Check A104.",
    context=context,
)

print(result)

assert result["error"] == "permission_denied"
print("Exercise 2 passed!")
