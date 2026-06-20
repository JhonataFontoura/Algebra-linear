
from src.application.use_cases import numerical_methods as app
from src.domain.base_conversion.converter import decimal_to_base, base_to_decimal, convert_base
from src.domain.errors.floating_point import FloatingPointSystem, belongs_to_system
from src.interface.cli.printer import print_result


def read_float(message):
    return float(input(message).replace(',', '.'))


def menu():
    print("
SISTEMA DE MÉTODOS NUMÉRICOS — ARQUITETURA LIMPA")
    print("1 - Bisseção")
    print("2 - Newton-Raphson")
    print("3 - Secantes")
    print("4 - Conversão de bases")
    print("5 - Verificar sistema F(β,t,m,M)")
    print("0 - Sair")
    return input("Escolha: ").strip()


def main():
    while True:
        option = menu()
        if option == '0':
            break
        if option == '1':
            f = input('f(x) = ')
            result = app.solve_bisection(f, read_float('a = '), read_float('b = '), read_float('tolerância = '))
            print_result(result)
        elif option == '2':
            f = input('f(x) = ')
            result = app.solve_newton(f, read_float('x0 = '), read_float('tolerância = '))
            print_result(result)
        elif option == '3':
            f = input('f(x) = ')
            result = app.solve_secant(f, read_float('x0 = '), read_float('x1 = '), read_float('tolerância = '))
            print_result(result)
        elif option == '4':
            value = input('valor = ')
            origin = int(input('base origem (2 a 32) = '))
            target = int(input('base destino (2 a 32) = '))
            print('Resultado:', convert_base(value, origin, target))
            print('Decimal:', base_to_decimal(value, origin))
        elif option == '5':
            system = FloatingPointSystem(int(input('β = ')), int(input('t = ')), int(input('m = ')), int(input('M = ')))
            number = read_float('número decimal = ')
            ok, explanation = belongs_to_system(number, system)
            print('Pertence?' , 'Sim' if ok else 'Não')
            for line in explanation:
                print('-', line)
            print('Limites:', system.limits())
        else:
            print('Opção inválida.')


if __name__ == '__main__':
    main()
