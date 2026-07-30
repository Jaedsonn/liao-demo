# [Grupo 03] Implementar `inverter_texto`

## Contexto
Inverter a ordem dos caracteres de um texto.

## Assinatura obrigatória
```python
def inverter_texto(texto: str) -> str:
```

## Comportamento esperado
- Retorna o texto de trás pra frente, preservando maiúsculas e acentos.
- Texto vazio retorna string vazia (não é erro).
- Se `texto` não for `str`, levante `TypeError`.

## Exemplos
```python
>>> inverter_texto("Git")
'tiG'
>>> inverter_texto("")
''
```

## Critérios de aceite
- [ ] Função no fim de `utilitarios.py`, com type hints e docstring com doctest
- [ ] `tests/test_inverter_texto.py` com no mínimo 3 testes (caso normal, borda, erro)
- [ ] Passo do grupo adicionado em `.github/workflows/ci.yml`
- [ ] `pytest` e `ruff check .` verdes localmente
- [ ] PR aberto para `main` com `Closes #<numero>`

Branch sugerida: `feat/<numero-da-issue>-inverter-texto`
