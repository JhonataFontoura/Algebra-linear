
# Guia de Arquitetura

## Camadas

1. **Domain**: matemática pura. Não usa `input`, `print`, HTML ou navegador.
2. **Application**: casos de uso. Recebe dados prontos, chama métodos e devolve resultado.
3. **Interface**: CLI, Web ou futura API.

## Como adicionar um método novo

Exemplo: Método da Falsa Posição.

```text
src/domain/root_finding/false_position/
  __init__.py
  method.py
```

Dentro de `method.py`, crie uma função `solve(...)` que devolve `MethodResult`.
Depois conecte em `src/application/use_cases/numerical_methods.py`.

## Padrão dos métodos

Cada método deve:

- Receber dados por parâmetro.
- Não chamar `input()`.
- Não chamar `print()`.
- Retornar `MethodResult`.
- Guardar iterações como `IterationRow`.
