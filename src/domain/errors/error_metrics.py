
def absolute_error(exact: float, approximate: float) -> float:
    return abs(exact - approximate)


def relative_error(exact: float, approximate: float) -> float:
    if exact == 0:
        raise ValueError("Erro relativo indefinido quando o valor exato é zero.")
    return absolute_error(exact, approximate) / abs(exact)


def max_rounding_relative_error(base: int, mantissa_digits: int) -> float:
    if base <= 1 or mantissa_digits <= 0:
        raise ValueError("Base deve ser maior que 1 e mantissa deve ser positiva.")
    return (base / 2) * (base ** (-mantissa_digits))
