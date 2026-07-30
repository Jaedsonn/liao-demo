# [Grupo 04] Implementar `contar_vogais`

## Contexto
Contar quantas vogais existem em um texto.

## Assinatura obrigatória
```python
def contar_vogais(texto: str) -> int:
```

## Comportamento esperado
- Conta `a`, `e`, `i`, `o`, `u`, maiúsculas ou minúsculas.
- Vogais acentuadas (á, é, ã, ô...) também contam.
- Texto vazio retorna `0`.
- Se `texto` não for `str`, levante `TypeError`.

## Exemplos
```python
>>> contar_vogais("programação")
5
>>> contar_vogais("xyz")
0
```

## Critérios de aceite
- [ ] Função no fim de `utilitarios.py`, com type hints e docstring com doctest
- [ ] `tests/test_contar_vogais.py` com no mínimo 3 testes (caso normal, borda, erro)
- [ ] Passo do grupo adicionado em `.github/workflows/ci.yml`
- [ ] `pytest` e `ruff check .` verdes localmente
- [ ] PR aberto para `main` com `Closes #<numero>`

Branch sugerida: `feat/<numero-da-issue>-contar-vogais`
