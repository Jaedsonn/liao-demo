# [Grupo 06] Implementar `eh_primo`

## Contexto
Verificar se um número inteiro é primo.

## Assinatura obrigatória
```python
def eh_primo(n: int) -> bool:
```

## Comportamento esperado
- `0`, `1` e negativos retornam `False` (não levantam erro).
- `2` é primo.
- Se `n` não for `int`, levante `TypeError`.
- Não teste divisores além da raiz quadrada de `n`.

## Exemplos
```python
>>> eh_primo(7)
True
>>> eh_primo(1)
False
```

## Critérios de aceite
- [ ] Função no fim de `utilitarios.py`, com type hints e docstring com doctest
- [ ] `tests/test_eh_primo.py` com no mínimo 3 testes (caso normal, borda, erro)
- [ ] Passo do grupo adicionado em `.github/workflows/ci.yml`
- [ ] `pytest` e `ruff check .` verdes localmente
- [ ] PR aberto para `main` com `Closes #<numero>`

Branch sugerida: `feat/<numero-da-issue>-eh-primo`
