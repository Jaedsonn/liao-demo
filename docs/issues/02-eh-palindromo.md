# [Grupo 02] Implementar `eh_palindromo`

## Contexto
Verificar se uma palavra ou frase é um palíndromo (lê-se igual de trás pra frente).

## Assinatura obrigatória
```python
def eh_palindromo(texto: str) -> bool:
```

## Comportamento esperado
- Ignora maiúsculas/minúsculas.
- Ignora espaços e pontuação.
- Texto vazio ou só com espaços levanta `ValueError`.
- Se `texto` não for `str`, levante `TypeError`.

## Exemplos
```python
>>> eh_palindromo("Ame a ema")
True
>>> eh_palindromo("python")
False
```

## Critérios de aceite
- [ ] Função no fim de `utilitarios.py`, com type hints e docstring com doctest
- [ ] `tests/test_eh_palindromo.py` com no mínimo 3 testes (caso normal, borda, erro)
- [ ] Passo do grupo adicionado em `.github/workflows/ci.yml`
- [ ] `pytest` e `ruff check .` verdes localmente
- [ ] PR aberto para `main` com `Closes #<numero>`

Branch sugerida: `feat/<numero-da-issue>-eh-palindromo`
