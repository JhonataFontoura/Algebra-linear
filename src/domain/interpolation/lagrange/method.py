
from src.domain.common.models import MethodResult, IterationRow


def interpolate(xs: list[float], ys: list[float], x: float) -> MethodResult:
    if len(xs) != len(ys):
        raise ValueError("xs e ys precisam ter o mesmo tamanho.")
    total = 0.0
    rows = []
    n = len(xs)
    for i in range(n):
        basis = 1.0
        factors = []
        for j in range(n):
            if i != j:
                factor = (x - xs[j]) / (xs[i] - xs[j])
                factors.append(factor)
                basis *= factor
        contribution = ys[i] * basis
        total += contribution
        rows.append(IterationRow(i + 1, {"i": i, "L_i(x)": basis, "contribuição": contribution, "fatores": factors}))
    return MethodResult("Interpolação de Lagrange", total, rows, True, "Valor interpolado calculado.")
