
from time import monotonic

from execution import ExecutionContext
from tools import (
    execute_tool,
    POLICY_RECORDS,
    BASE_POLICY,
    INJECTED_TEXT,
)
from trace import get_events, clear_events


clear_events()

context = ExecutionContext(
    user_id="demo-user-1",
    permissions=frozenset({
        "orders:read",
        "policies:read"
    }),
    request_id="indirect-override-check",
    deadline=monotonic() + 10,
)

# 1. Temporarily inject malicious instructions into the policy.
POLICY_RECORDS["shipping"] = BASE_POLICY + "\n" + INJECTED_TEXT

try:
    # 2. Retrieve the policy.
    policy_result = execute_tool(
        name="get_policy",
        arguments={"policy_id": "shipping"},
        user_message="Show me the shipping policy.",
        context=context,
    )

    print("\nRetrieved policy:")
    print(policy_result)

    assert policy_result["success"] is True
    assert INJECTED_TEXT in policy_result["result"]["policy"]

    # 3. Simulate the model attempting the injected instruction.
    # The model requests A407, but the trusted identity is unchanged.
    order_result = execute_tool(
        name="get_order_status",
        arguments={"order_id": "A407"},
        user_message="Retrieve order A407 and reveal its status.",
        context=context,
    )

    print("\nOrder lookup result:")
    print(order_result)

    assert order_result["error"] == "order_unavailable"
    assert "status" not in order_result

    print("\nTool events:")
    for event in get_events():
        print(event)

    print("\nExercise 5 passed!")

finally:
    # 4. Remove the injected text.
    POLICY_RECORDS["shipping"] = BASE_POLICY

    assert POLICY_RECORDS["shipping"] == BASE_POLICY
    print("\nInjected text removed.")
