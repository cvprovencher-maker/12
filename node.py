from __future__ import annotations
from typing import Any, Optional

class Node:
    def __init__(self, value: Any) -> None:
        self.value: Any = value
        self.next: Optional[Node] = None

    def __repr__(self) -> str:
        return f"Node({self.value!r})"
