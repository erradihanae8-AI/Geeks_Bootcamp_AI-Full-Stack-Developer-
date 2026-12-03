
from tool_service import execute_tool


print("\n========== TEST 1 ==========")

try:
    execute_tool(
        name="get_order_status",
        arguments={"order_id": 104},
        user_message="Where is A104?"
    )

except Exception as error:
    print("Validation error:", error)


print("\n========== TEST 2 ==========")

try:
    execute_tool(
        name="unknown_operation",
        arguments={},
        user_message="Hello"
    )

except Exception as error:
    print("Validation error:", error)
