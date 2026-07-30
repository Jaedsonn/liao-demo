# [Grupo 08] Implementar `celsius_para_fahrenheit`

## Contexto
Converter uma temperatura de Celsius para Fahrenheit.

## Assinatura obrigatória
```python
def celsius_para_fahrenheit(celsius: float) -> float:
```

## Comportamento esperado
- Fórmula: `F = C * 9/5 + 32`.
- Aceita `int` e `float`, retorna sempre `float`.
- Abaixo do zero absoluto (`-273.15`) levanta `ValueError`.
- Se o valor não for número, levante `TypeError`.

## Exemplos
```python
>>> celsius_para_fahrenheit(0)
32.0
>>> celsius_para_fahrenheit(100)
212.0
```

## Critérios de aceite
- [ ] Função no fim de `utilitarios.py`, com type hints e docstring com doctest
- [ ] `tests/test_celsius_para_fahrenheit.py` com no mínimo 3 testes (caso normal, borda, erro)
- [ ] Passo do grupo adicionado em `.github/workflows/ci.yml`
- [ ] `pytest` e `ruff check .` verdes localmente
- [ ] PR aberto para `main` com `Closes #<numero>`

Branch sugerida: `feat/<numero-da-issue>-celsius-para-fahrenheit`
