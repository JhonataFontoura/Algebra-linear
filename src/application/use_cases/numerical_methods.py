
from src.domain.common.function_parser import build_function
from src.domain.root_finding.bisection.method import solve as bisection_solve
from src.domain.root_finding.newton_raphson.method import solve as newton_solve
from src.domain.root_finding.secant.method import solve as secant_solve
from src.domain.root_finding.fixed_point.method import solve as fixed_point_solve
from src.domain.linear_systems.gaussian_elimination.method import solve as gauss_solve
from src.domain.linear_systems.lu_decomposition.method import solve as lu_solve
from src.domain.interpolation.lagrange.method import interpolate as lagrange_interpolate
from src.domain.interpolation.newton_formula.method import interpolate as newton_interpolate


def solve_bisection(expression: str, a: float, b: float, tolerance: float = 1e-6):
    return bisection_solve(build_function(expression), a, b, tolerance, tolerance)


def solve_newton(expression: str, x0: float, tolerance: float = 1e-6):
    return newton_solve(build_function(expression), x0, tolerance_fx=tolerance, tolerance_error=tolerance)


def solve_secant(expression: str, x0: float, x1: float, tolerance: float = 1e-6):
    return secant_solve(build_function(expression), x0, x1, tolerance, tolerance)


def solve_fixed_point(g_expression: str, x0: float, tolerance: float = 1e-6):
    return fixed_point_solve(build_function(g_expression), x0, tolerance)


def solve_gauss(matrix, vector):
    return gauss_solve(matrix, vector)


def solve_lu(matrix, vector):
    return lu_solve(matrix, vector)


def interpolate_lagrange(xs, ys, x):
    return lagrange_interpolate(xs, ys, x)


def interpolate_newton(xs, ys, x):
    return newton_interpolate(xs, ys, x)
