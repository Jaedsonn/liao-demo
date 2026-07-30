# [Grupo 05] Implementar `fatorial`

## Contexto
Calcular o fatorial de um número inteiro não negativo.

## Assinatura obrigatória
```python
def fatorial(n: int) -> int:
```

## Comportamento esperado
- `fatorial(0)` é `1`.
- Números negativos levantam `ValueError`.
- Se `n` não for `int` (inclusive `bool` ou `float`), levante `TypeError`.
- Pode ser iterativo ou recursivo — justifique a escolha no PR.

## Exemplos
```python
>>> fatorial(5)
120
>>> fatorial(0)
1
```

## Critérios de aceite
- [ ] Função no fim de `utilitarios.py`, com type hints e docstring com doctest
- [ ] `tests/test_fatorial.py` com no mínimo 3 testes (caso normal, borda, erro)
- [ ] Passo do grupo adicionado em `.github/workflows/ci.yml`
- [ ] `pytest` e `ruff check .` verdes localmente
- [ ] PR aberto para `main` com `Closes #<numero>`

Branch sugerida: `feat/<numero-da-issue>-fatorial`
