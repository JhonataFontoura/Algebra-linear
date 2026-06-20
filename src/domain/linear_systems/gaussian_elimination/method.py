
from src.domain.common.models import MethodResult, IterationRow


def solve(matrix: list[list[float]], vector: list[float]) -> MethodResult:
    n = len(matrix)
    augmented = [matrix[i][:] + [vector[i]] for i in range(n)]
    rows = []

    for pivot_index in range(n - 1):
        if abs(augmented[pivot_index][pivot_index]) < 1e-15:
            swap = next((r for r in range(pivot_index + 1, n) if abs(augmented[r][pivot_index]) > 1e-15), None)
            if swap is None:
                return MethodResult("Eliminação de Gauss", None, rows, False, "Pivô zero sem linha para troca.")
            augmented[pivot_index], augmented[swap] = augmented[swap], augmented[pivot_index]
        for row in range(pivot_index + 1, n):
            multiplier = augmented[row][pivot_index] / augmented[pivot_index][pivot_index]
            for col in range(pivot_index, n + 1):
                augmented[row][col] -= multiplier * augmented[pivot_index][col]
            rows.append(IterationRow(len(rows) + 1, {"pivô": pivot_index + 1, "linha": row + 1, "multiplicador": multiplier, "matriz": [r[:] for r in augmented]}))

    solution = [0.0] * n
    for i in range(n - 1, -1, -1):
        partial_sum = sum(augmented[i][j] * solution[j] for j in range(i + 1, n))
        if abs(augmented[i][i]) < 1e-15:
            return MethodResult("Eliminação de Gauss", None, rows, False, "Sistema sem solução única.")
        solution[i] = (augmented[i][n] - partial_sum) / augmented[i][i]
    return MethodResult("Eliminação de Gauss", solution, rows, True, "Sistema resolvido por retrosubstituição.")
