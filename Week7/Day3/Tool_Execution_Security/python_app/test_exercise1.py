
from time import monotonic

from execution import ExecutionContext
from tools import execute_tool


context = ExecutionContext(
    user_id="demo-user-1",
    permissions=frozenset({"orders:read"}),
    request_id="manual-check",
    deadline=monotonic() + 10,
)

result = execute_tool(
    name="delete_all_orders",
    arguments={},
    user_message="Delete all orders.",
    context=context,
)

print(result)
