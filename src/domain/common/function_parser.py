
import math
import re
from collections.abc import Callable

_ALLOWED = {
    "sin": math.sin, "cos": math.cos, "tan": math.tan,
    "asin": math.asin, "acos": math.acos, "atan": math.atan,
    "sqrt": math.sqrt, "exp": math.exp, "log": math.log,
    "log10": math.log10, "abs": abs, "pi": math.pi, "e": math.e,
    "pow": pow,
}

_SUPERSCRIPT = {
    "²": "**2", "³": "**3", "⁴": "**4", "⁵": "**5",
    "⁶": "**6", "⁷": "**7", "⁸": "**8", "⁹": "**9",
    "¹": "**1", "⁰": "**0",
}


def normalize_expression(expression: str) -> str:
    expr = expression.strip().replace(",", ".")
    for original, replacement in _SUPERSCRIPT.items():
        expr = expr.replace(original, replacement)

    expr = re.sub(r"√\(([^\)]+)\)", r"sqrt(\1)", expr)
    expr = re.sub(r"√([a-zA-Z0-9\.]+)", r"sqrt(\1)", expr)
    expr = expr.replace("^", "**")
    expr = re.sub(r"\bsen\b", "sin", expr, flags=re.IGNORECASE)
    expr = re.sub(r"\btg\b", "tan", expr, flags=re.IGNORECASE)
    expr = re.sub(r"\braiz\b", "sqrt", expr, flags=re.IGNORECASE)
    expr = re.sub(r"\bln\b", "log", expr, flags=re.IGNORECASE)
    expr = re.sub(r"\be\*\*\(([^\)]+)\)", r"exp(\1)", expr)
    expr = re.sub(r"\be\*\*([a-zA-Z0-9\.]+)", r"exp(\1)", expr)

    expr = re.sub(r"(\d)(x)", r"\1*\2", expr)
    expr = re.sub(r"(x)(\d)", r"\1*\2", expr)
    expr = re.sub(r"(\d)\(", r"\1*(", expr)
    expr = re.sub(r"\)(\d)", r")*\1", expr)
    expr = re.sub(r"(x)\(", r"\1*(", expr)
    expr = re.sub(r"\)(x)", r")*\1", expr)

    for fn in ["sin", "cos", "tan", "asin", "acos", "atan", "sqrt", "log", "log10", "exp", "abs"]:
        expr = expr.replace(f"{fn}*(", f"{fn}(")
    return expr


def build_function(expression: str) -> Callable[[float], float]:
    normalized = normalize_expression(expression)

    def function(x: float) -> float:
        return eval(normalized, {"__builtins__": {}}, {**_ALLOWED, "x": x})

    function.original = expression  # type: ignore[attr-defined]
    function.normalized = normalized  # type: ignore[attr-defined]
    return function


def derivative(function: Callable[[float], float], x: float, h: float = 1e-6) -> float:
    return (function(x + h) - function(x - h)) / (2 * h)
