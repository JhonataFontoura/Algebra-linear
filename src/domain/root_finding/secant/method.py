
from src.domain.common.models import IterationRow, MethodResult


def solve(function, x0: float, x1: float, tolerance_fx: float = 1e-6, tolerance_error: float = 1e-6, max_iterations: int = 100) -> MethodResult:
    rows = []
    for i in range(1, max_iterations + 1):
        fx0, fx1 = function(x0), function(x1)
        denominator = fx1 - fx0
        if denominator == 0:
            return MethodResult("Secantes", x1, rows, False, "Divisão por zero na fórmula das secantes.")
        x2 = (x0 * fx1 - x1 * fx0) / denominator
        fx2 = function(x2)
        error = abs(x2 - x1)
        rows.append(IterationRow(i, {"x0": x0, "x1": x1, "x2": x2, "f(x2)": fx2, "erro": error}))
        if abs(fx2) <= tolerance_fx or error <= tolerance_error:
            return MethodResult("Secantes", x2, rows, True, "Critério de parada atingido.")
        x0, x1 = x1, x2
    return MethodResult("Secantes", x1, rows, False, "Máximo de iterações atingido.")
