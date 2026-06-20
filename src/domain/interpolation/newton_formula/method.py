
from src.domain.common.models import MethodResult, IterationRow


def divided_differences(xs: list[float], ys: list[float]) -> list[list[float]]:
    n = len(xs)
    table = [[0.0] * n for _ in range(n)]
    for i in range(n):
        table[i][0] = ys[i]
    for order in range(1, n):
        for i in range(n - order):
            table[i][order] = (table[i + 1][order - 1] - table[i][order - 1]) / (xs[i + order] - xs[i])
    return table


def interpolate(xs: list[float], ys: list[float], x: float) -> MethodResult:
    if len(xs) != len(ys):
        raise ValueError("xs e ys precisam ter o mesmo tamanho.")
    table = divided_differences(xs, ys)
    result = table[0][0]
    product = 1.0
    rows = [IterationRow(1, {"tabela_diferencas_divididas": table})]
    for order in range(1, len(xs)):
        product *= x - xs[order - 1]
        contribution = table[0][order] * product
        result += contribution
        rows.append(IterationRow(order + 1, {"ordem": order, "produto": product, "coeficiente": table[0][order], "contribuição": contribution}))
    return MethodResult("Fórmula de Newton", result, rows, True, "Valor interpolado por diferenças divididas.")
