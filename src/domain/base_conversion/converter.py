
DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUV"


def validate_base(base: int) -> None:
    if base < 2 or base > 32:
        raise ValueError("A base precisa estar entre 2 e 32.")


def decimal_to_base(number: int, base: int) -> str:
    validate_base(base)
    if number == 0:
        return "0"
    sign = "-" if number < 0 else ""
    number = abs(number)
    result = []
    while number > 0:
        number, remainder = divmod(number, base)
        result.append(DIGITS[remainder])
    return sign + "".join(reversed(result))


def base_to_decimal(value: str, base: int) -> int:
    validate_base(base)
    text = value.strip().upper()
    sign = -1 if text.startswith("-") else 1
    if text.startswith("-"):
        text = text[1:]
    result = 0
    for char in text:
        if char not in DIGITS[:base]:
            raise ValueError(f"Dígito '{char}' inválido para base {base}.")
        result = result * base + DIGITS.index(char)
    return sign * result


def convert_base(value: str, origin_base: int, target_base: int) -> str:
    decimal = base_to_decimal(value, origin_base)
    return decimal_to_base(decimal, target_base)


def digits_table() -> list[tuple[int, str]]:
    return [(index, char) for index, char in enumerate(DIGITS)]
