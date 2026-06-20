
def print_result(result):
    print(f"
Método: {result.method}")
    print(f"Convergiu: {'Sim' if result.converged else 'Não'}")
    print(f"Mensagem: {result.message}")
    print(f"Resultado: {result.result}")
    if result.iterations:
        print("
Iterações:")
        for row in result.iterations:
            print(f"{row.iteration}: {row.values}")
