
from src.domain.common.function_parser import derivative
from src.domain.common.models import IterationRow, MethodResult


def solve(g_function, initial_x: float, tolerance_error: float = 1e-6, max_iterations: int = 100) -> MethodResult:
    rows = []
    x = initial_x
    previous_error = None
    for i in range(1, max_iterations + 1):
        new_x = g_function(x)
        error = abs(new_x - x)
        try:
            derivative_abs = abs(derivative(g_function, new_x))
        except Exception:
            derivative_abs = None
        tendency = "inicial" if previous_error is None else ("convergindo" if error < previous_error else "divergindo")
        rows.append(IterationRow(i, {"x": x, "x_novo": new_x, "erro": error, "|g'(x)|": derivative_abs, "tendência": tendency}))
        if error <= tolerance_error:
            return MethodResult("Ponto Fixo", new_x, rows, True, "Critério de parada atingido.")
        previous_error = error
        x = new_x
    return MethodResult("Ponto Fixo", x, rows, False, "Máximo de iterações atingido.")
