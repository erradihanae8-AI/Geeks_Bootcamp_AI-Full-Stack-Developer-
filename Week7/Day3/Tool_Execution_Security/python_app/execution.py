
from dataclasses import dataclass


class DeadlineExceeded(Exception):
    """Raised when a tool execution deadline has expired."""
    pass


@dataclass
class ExecutionContext:
    user_id: str
    permissions: frozenset
    request_id: str
    deadline: float
