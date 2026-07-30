# [Grupo 01] Implementar `contar_palavras`

## Contexto
Precisamos saber quantas palavras existem em um texto qualquer.

## Assinatura obrigatória
```python
def contar_palavras(texto: str) -> int:
```

## Comportamento esperado
- Considera palavra qualquer sequência separada por espaços em branco.
- Espaços extras no meio, no início ou no fim devem ser ignorados.
- Texto vazio ou só com espaços retorna `0`.
- Se `texto` não for `str`, levante `TypeError`.

## Exemplos
```python
>>> contar_palavras("git é muito legal")
4
>>> contar_palavras("   ")
0
```

## Critérios de aceite
- [ ] Função no fim de `utilitarios.py`, com type hints e docstring com doctest
- [ ] `tests/test_contar_palavras.py` com no mínimo 3 testes (caso normal, borda, erro)
- [ ] Passo do grupo adicionado em `.github/workflows/ci.yml`
- [ ] `pytest` e `ruff check .` verdes localmente
- [ ] PR aberto para `main` com `Closes #<numero>`

Branch sugerida: `feat/<numero-da-issue>-contar-palavras`
