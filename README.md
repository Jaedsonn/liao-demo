# LIAO — Demo de Git & GitHub 🐙

Repositório de atividade prática. O objetivo **não é** escrever Python difícil:
é treinar o fluxo real de trabalho com Git — issue → branch → commit → Pull
Request → CI → merge.

Todos os grupos trabalham no **mesmo arquivo** (`utilitarios.py`), então
conflitos vão acontecer. Isso é proposital: resolver conflito faz parte da
atividade.

---

## O que cada grupo tem que entregar

1. Uma função implementada em `utilitarios.py` (a da sua issue).
2. Um arquivo de teste em `tests/test_<nome_da_funcao>.py`.
3. Um passo novo no pipeline em `.github/workflows/ci.yml`.
4. Um Pull Request (MR) aberto para a `main`, com a CI verde.

---

## Passo a passo

### 0. Pegue o código

```bash
git clone https://github.com/Jaedsonn/liao-demo.git
cd liao-demo
```

Se você já clonou antes, atualize:

```bash
git checkout main
git pull origin main
```

### 1. Prepare o ambiente

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Confirme que está tudo funcionando:

```bash
pytest
ruff check .
```

### 2. Pegue sua issue

Abra a aba **Issues** do repositório e encontre a issue do seu grupo.
Leia com atenção: **a assinatura da função é obrigatória** (nome, parâmetros
e tipo de retorno). Se o nome estiver diferente, o teste e a CI quebram.

### 3. Crie a branch **a partir da issue**

Na página da issue, no menu lateral direito, clique em
**Create a branch for this issue** → *Checkout locally*. Depois:

```bash
git fetch origin
git checkout <nome-da-branch-criada>
```

Ou, se você tem o [GitHub CLI](https://cli.github.com):

```bash
gh issue develop <numero-da-issue> --checkout
```

Ou, na mão (padrão de nome em `CONTRIBUTING.md`):

```bash
git checkout main && git pull origin main
git checkout -b feat/12-contar-palavras
```

### 4. Implemente

- Adicione a função **no fim** de `utilitarios.py`, logo acima do marcador
  `# === FIM DAS FUNÇÕES ===`.
- Use `saudacao()` como modelo: type hints, docstring com `Args`, `Returns`,
  `Raises` e `Examples`.
- **Não mexa** na função de nenhum outro grupo.

### 5. Escreva os testes

Crie `tests/test_<nome_da_funcao>.py` usando `tests/test_saudacao.py` como
modelo. Mínimo de 3 testes: um caso normal, um caso de borda e um de erro.

Rode localmente até ficar verde:

```bash
pytest tests/test_contar_palavras.py
pytest                    # todos
ruff check .              # lint
ruff check . --fix        # corrige o que dá pra corrigir sozinho
```

### 6. Adicione seu passo na pipeline

Em `.github/workflows/ci.yml`, no job `testes`, **no fim da lista de passos**:

```yaml
      - name: "Grupo 01 — contar_palavras"
        run: pytest tests/test_contar_palavras.py
```

Se você não fizer isso, seu teste não roda na CI e o PR não é aceito.

### 7. Commit e push

```bash
git add utilitarios.py tests/test_contar_palavras.py .github/workflows/ci.yml
git commit -m "feat: adiciona contar_palavras"
git push -u origin feat/12-contar-palavras
```

### 8. Abra o Pull Request

No GitHub, clique em **Compare & pull request**. O template abre sozinho:
preencha o checklist e escreva `Closes #12` (o número da sua issue) para a
issue fechar automaticamente quando o PR for aceito.

Depois, **acompanhe a aba Checks**. PR com CI vermelha não é revisado.

---

## Quando der conflito

Vai dar. Como vários grupos editam `utilitarios.py` e `ci.yml`, quem abre o PR
depois precisa atualizar a branch:

```bash
git checkout main
git pull origin main
git checkout feat/12-contar-palavras
git merge main
```

O Git vai marcar os trechos conflitantes assim:

```
<<<<<<< HEAD
    sua versão
=======
    versão que já está na main
>>>>>>> main
```

Aqui quase sempre a resolução é **manter as duas coisas**: a função do outro
grupo *e* a sua. Apague só as linhas de marcação (`<<<<<<<`, `=======`,
`>>>>>>>`), rode `pytest` de novo e:

```bash
git add utilitarios.py
git commit
git push
```

---

## Estrutura do repositório

```
liao-demo/
├── utilitarios.py              # arquivo principal — todo mundo edita aqui
├── conftest.py                 # faz o pytest enxergar utilitarios.py
├── pyproject.toml              # config do pytest e do ruff
├── requirements.txt
├── tests/
│   └── test_saudacao.py        # teste de referência
├── docs/
│   ├── issues/                 # texto pronto das issues
│   └── GUIA_PROFESSOR.md       # roteiro de condução da atividade
├── scripts/
│   └── criar_issues.sh         # cria todas as issues via gh CLI
└── .github/
    ├── workflows/ci.yml        # pipeline
    ├── ISSUE_TEMPLATE/
    └── PULL_REQUEST_TEMPLATE.md
```

---

## Regras

- Uma função por grupo. Uma branch por issue. Um PR por branch.
- Nunca commite direto na `main`.
- Nunca altere o código de outro grupo.
- PR só é aceito com a CI verde e o checklist preenchido.

Dúvidas sobre padrão de branch, commit e revisão: veja
[`CONTRIBUTING.md`](CONTRIBUTING.md).
