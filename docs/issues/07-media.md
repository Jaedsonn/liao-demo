# [Grupo 07] Implementar `media`

## Contexto
Calcular a média aritmética de uma lista de números.

## Assinatura obrigatória
```python
def media(numeros: list[float]) -> float:
```

## Comportamento esperado
- Retorna sempre `float`, mesmo recebendo inteiros.
- Lista vazia levanta `ValueError`.
- Se algum item não for número (`int` ou `float`), levante `TypeError`.
- Não arredonde o resultado.

## Exemplos
```python
>>> media([2, 4, 6])
4.0
>>> media([10])
10.0
```

## Critérios de aceite
- [ ] Função no fim de `utilitarios.py`, com type hints e docstring com doctest
- [ ] `tests/test_media.py` com no mínimo 3 testes (caso normal, borda, erro)
- [ ] Passo do grupo adicionado em `.github/workflows/ci.yml`
- [ ] `pytest` e `ruff check .` verdes localmente
- [ ] PR aberto para `main` com `Closes #<numero>`

Branch sugerida: `feat/<numero-da-issue>-media`
