
from dataclasses import dataclass
from typing import Any

@dataclass
class IterationRow:
    iteration: int
    values: dict[str, Any]

@dataclass
class MethodResult:
    method: str
    result: Any
    iterations: list[IterationRow]
    converged: bool
    message: str = ""
