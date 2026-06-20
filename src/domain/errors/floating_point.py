
from dataclasses import dataclass
import math

@dataclass(frozen=True)
class FloatingPointSystem:
    base: int
    digits: int
    min_exponent: int
    max_exponent: int

    def validate(self) -> None:
        if self.base < 2:
            raise ValueError("A base precisa ser maior ou igual a 2.")
        if self.base > 32:
            raise ValueError("Este sistema aceita bases até 32.")
        if self.digits <= 0:
            raise ValueError("A quantidade de dígitos da mantissa precisa ser positiva.")
        if self.min_exponent > self.max_exponent:
            raise ValueError("Expoente mínimo não pode ser maior que o máximo.")

    def limits(self) -> dict[str, float]:
        self.validate()
        major_mantissa = self.base - self.base ** (1 - self.digits)
        return {
            "maior_positivo": major_mantissa * (self.base ** self.max_exponent),
            "menor_positivo": self.base ** self.min_exponent,
            "maior_negativo": -self.base ** self.min_exponent,
            "menor_negativo": -major_mantissa * (self.base ** self.max_exponent),
        }


def normalize_decimal(number: float, base: int = 10) -> tuple[float, int]:
    if number == 0:
        return 0.0, 0
    exponent = math.floor(math.log(abs(number), base))
    mantissa = number / (base ** exponent)
    return mantissa, exponent


def belongs_to_system(number: float, system: FloatingPointSystem) -> tuple[bool, list[str]]:
    system.validate()
    if number == 0:
        return True, ["Zero geralmente é tratado como caso especial representável."]
    mantissa, exponent = normalize_decimal(number, system.base)
    explanation = [f"Mantissa normalizada: {mantissa}", f"Expoente: {exponent}"]
    first_digit_ok = abs(mantissa) >= 1 and abs(mantissa) < system.base
    exponent_ok = system.min_exponent <= exponent <= system.max_exponent
    digits_text = str(abs(mantissa)).replace('.', '').replace('-', '')[:system.digits]
    explanation.append(f"Primeiro dígito diferente de zero: {'OK' if first_digit_ok else 'NÃO'}")
    explanation.append(f"Expoente dentro do intervalo: {'OK' if exponent_ok else 'NÃO'}")
    explanation.append(f"Dígitos considerados na mantissa: {digits_text}")
    return first_digit_ok and exponent_ok, explanation


def truncate_to_digits(number: float, digits: int) -> float:
    if number == 0:
        return 0.0
    exponent = math.floor(math.log10(abs(number)))
    factor = 10 ** (digits - 1 - exponent)
    return math.trunc(number * factor) / factor


def round_to_digits(number: float, digits: int) -> float:
    if number == 0:
        return 0.0
    exponent = math.floor(math.log10(abs(number)))
    factor = 10 ** (digits - 1 - exponent)
    return round(number * factor) / factor
