---
name: Nova função
about: Template para criar a tarefa de implementação de uma função
title: "[Grupo XX] Implementar `nome_da_funcao`"
labels: atividade
assignees: ''
---

## Contexto

Descreva em uma frase para que serve a função.

## Assinatura obrigatória

```python
def nome_da_funcao(param: tipo) -> tipo:
    ...
```

## Comportamento esperado

- ...
- ...

## Exemplos

```python
>>> nome_da_funcao(entrada)
saida
```

## Erros

| Situação | Exceção |
|---|---|
| ... | `ValueError` |

## Critérios de aceite

- [ ] Função adicionada no fim de `utilitarios.py`
- [ ] Type hints na assinatura
- [ ] Docstring com `Args`, `Returns`, `Raises` e `Examples` (doctest)
- [ ] Arquivo `tests/test_nome_da_funcao.py` com pelo menos 3 testes
- [ ] Passo do grupo adicionado em `.github/workflows/ci.yml`
- [ ] `pytest` e `ruff check .` passando localmente
- [ ] PR aberto apontando para `main` e referenciando esta issue
