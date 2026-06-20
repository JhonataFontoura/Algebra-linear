
from src.domain.common.function_parser import build_function
from src.domain.root_finding.secant.method import solve


def test_secant_basic():
    result = solve(build_function('x^3 - x - 2'), 1, 2, 1e-6, 1e-6, 50)
    assert result.converged
