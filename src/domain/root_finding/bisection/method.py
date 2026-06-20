
from src.domain.common.models import IterationRow, MethodResult


def solve(function, a: float, b: float, tolerance_fx: float = 1e-6, tolerance_interval: float = 1e-6, max_iterations: int = 100) -> MethodResult:
    fa, fb = function(a), function(b)
    if fa * fb > 0:
        return MethodResult("Bisseção", None, [], False, "f(a) e f(b) possuem o mesmo sinal. Não há garantia de raiz.")

    rows = []
    root = None
    for i in range(1, max_iterations + 1):
        midpoint = (a + b) / 2
        fmid = function(midpoint)
        rows.append(IterationRow(i, {"a": a, "b": b, "xm": midpoint, "f(xm)": fmid, "erro_intervalo": abs(b - a)}))
        root = midpoint
        if abs(fmid) <= tolerance_fx or abs(b - a) <= tolerance_interval:
            return MethodResult("Bisseção", root, rows, True, "Critério de parada atingido.")
        if function(a) * fmid < 0:
            b = midpoint
        else:
            a = midpoint
    return MethodResult("Bisseção", root, rows, False, "Máximo de iterações atingido.")
