# Como contribuir

## Padrão de branch

```
<tipo>/<numero-da-issue>-<descricao-curta-em-kebab-case>
```

Exemplos:

```
feat/12-contar-palavras
fix/27-fatorial-negativo
docs/31-corrige-readme
```

Tipos: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`.

Se a branch for criada pelo botão **Create a branch** da issue, o GitHub já
gera um nome válido — pode manter.

## Padrão de commit (Conventional Commits)

```
<tipo>: <o que foi feito, no imperativo>
```

Bom:

```
feat: adiciona contar_palavras
test: cobre caso de lista vazia em media
fix: trata numero negativo em fatorial
ci: adiciona passo de teste do grupo 03
```

Ruim: `alteracoes`, `update`, `commit final`, `agora vai`.

## Regras de código

- Type hints obrigatórios na assinatura.
- Docstring no formato Google (`Args`, `Returns`, `Raises`, `Examples`).
- Os exemplos da docstring precisam ser doctests válidos — a CI executa eles.
- Nada de `print()` dentro das funções.
- A função valida a entrada e levanta a exceção descrita na issue.
- Máximo de 100 colunas por linha (`ruff` reclama se passar).

## Antes de abrir o PR

```bash
pytest
ruff check .
```

Os dois precisam passar. Se `ruff` reclamar de formatação simples,
`ruff check . --fix` resolve boa parte.

## Pull Request

- Título: mesmo padrão do commit — `feat: adiciona contar_palavras`.
- Corpo: preencha o template e inclua `Closes #<numero-da-issue>`.
- Um PR só toca em uma função. PR que mexe no código de outro grupo é
  devolvido.
- Depois de abrir, acompanhe a aba **Checks**. CI vermelha = PR fechado sem
  revisão.

## Revisão

- Todo PR precisa de pelo menos 1 aprovação antes do merge.
- Revisor: confira se a assinatura bate com a issue, se os testes cobrem os
  casos de erro e se o passo foi mesmo adicionado no `ci.yml`.
- Comentários de revisão são sobre o código, nunca sobre a pessoa.
- Depois do merge, apague a branch.
