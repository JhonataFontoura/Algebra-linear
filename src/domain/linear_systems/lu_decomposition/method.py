
from src.domain.common.models import MethodResult, IterationRow


def decompose(matrix: list[list[float]]) -> tuple[list[list[float]], list[list[float]]]:
    n = len(matrix)
    lower = [[0.0] * n for _ in range(n)]
    upper = [[0.0] * n for _ in range(n)]
    for i in range(n):
        lower[i][i] = 1.0

    for k in range(n):
        for j in range(k, n):
            upper[k][j] = matrix[k][j] - sum(lower[k][s] * upper[s][j] for s in range(k))
        if abs(upper[k][k]) < 1e-15:
            raise ValueError("Pivô zero na decomposição LU sem pivotamento.")
        for i in range(k + 1, n):
            lower[i][k] = (matrix[i][k] - sum(lower[i][s] * upper[s][k] for s in range(k))) / upper[k][k]
    return lower, upper


def forward_substitution(lower: list[list[float]], vector: list[float]) -> list[float]:
    n = len(lower)
    y = [0.0] * n
    for i in range(n):
        y[i] = vector[i] - sum(lower[i][j] * y[j] for j in range(i))
    return y


def backward_substitution(upper: list[list[float]], y: list[float]) -> list[float]:
    n = len(upper)
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - sum(upper[i][j] * x[j] for j in range(i + 1, n))) / upper[i][i]
    return x


def solve(matrix: list[list[float]], vector: list[float]) -> MethodResult:
    try:
        lower, upper = decompose(matrix)
        y = forward_substitution(lower, vector)
        x = backward_substitution(upper, y)
    except ValueError as error:
        return MethodResult("Decomposição LU", None, [], False, str(error))
    rows = [IterationRow(1, {"L": lower, "U": upper, "y": y})]
    return MethodResult("Decomposição LU", x, rows, True, "A = LU, Ly = b e Ux = y resolvidos.")
