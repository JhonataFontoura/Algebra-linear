
from src.domain.common.function_parser import derivative
from src.domain.common.models import IterationRow, MethodResult


def solve(function, initial_x: float, derivative_function=None, tolerance_fx: float = 1e-6, tolerance_error: float = 1e-6, max_iterations: int = 100) -> MethodResult:
    rows = []
    x = initial_x
    df = derivative_function or (lambda value: derivative(function, value))

    for i in range(1, max_iterations + 1):
        fx = function(x)
        dfx = df(x)
        if dfx == 0:
            return MethodResult("Newton-Raphson", x, rows, False, "Derivada zero. Método interrompido.")
        new_x = x - fx / dfx
        error = abs(new_x - x)
        rows.append(IterationRow(i, {"x": x, "f(x)": fx, "f'(x)": dfx, "x_novo": new_x, "erro": error}))
        if abs(function(new_x)) <= tolerance_fx or error <= tolerance_error:
            return MethodResult("Newton-Raphson", new_x, rows, True, "Critério de parada atingido.")
        x = new_x
    return MethodResult("Newton-Raphson", x, rows, False, "Máximo de iterações atingido.")
