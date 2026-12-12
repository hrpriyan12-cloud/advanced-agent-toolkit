"""Small, dependency-free agent workflow primitives."""
from dataclasses import dataclass
from typing import Callable
import json

@dataclass(frozen=True)
class Tool:
    handler: Callable
    requires_approval: bool = True

class Registry:
    def __init__(self):
        self._tools = {}

    def register(self, name, handler, *, requires_approval=True):
        if not name or name in self._tools:
            raise ValueError("Invalid or duplicate tool name")
        self._tools[name] = Tool(handler, requires_approval)

    def invoke(self, name, arguments, *, approved=False):
        tool = self._tools[name]
        if tool.requires_approval and approved is not True:
            raise PermissionError("Human approval required")
        if not isinstance(arguments, dict):
            raise TypeError("Arguments must be a dictionary")
        return tool.handler(**arguments)

class Memory:
    """Explicit, in-process JSON-compatible memory; not persistent."""
    def __init__(self):
        self._data = {}

    def remember(self, key, value):
        self._data[key] = json.dumps(value, allow_nan=False)

    def recall(self, key):
        return json.loads(self._data[key])

    def forget(self, key):
        self._data.pop(key, None)

def evaluate(cases, candidate):
    """Run (input, expected) pairs and report exact-match outcomes."""
    results = []
    for value, expected in cases:
        try:
            results.append({"passed": candidate(value) == expected})
        except Exception as exc:
            results.append({"passed": False, "error": type(exc).__name__})
    return results
