# Guia de condução da atividade

## Antes da aula

1. Suba este repositório em `main` e proteja a branch:
   **Settings → Branches → Add rule** em `main`:
   - Require a pull request before merging (1 aprovação)
   - Require status checks to pass → selecione `Lint e doctests` e
     `Testes por grupo`
   - (opcional) Do not allow bypassing
2. Habilite o Actions em **Settings → Actions → General → Allow all actions**.
3. Adicione os alunos como colaboradores (ou use forks — veja abaixo).
4. Crie as issues:
   ```bash
   bash scripts/criar_issues.sh
   ```
   Depois atribua (`Assignees`) cada issue a um grupo.
5. Confirme que a CI está verde na `main` antes de começar.

## Colaboradores ou forks?

| | Colaboradores diretos | Fork + PR |
|---|---|---|
| Setup | mais simples | precisa `gh repo fork` |
| Conflitos | acontecem naturalmente | acontecem também |
| Realismo | fluxo de time interno | fluxo open source |

Para turma iniciante, **colaboradores diretos** é mais tranquilo. O único
cuidado é a proteção da `main`, senão alguém commita direto lá.

## Durante a aula (sugestão de 2h)

| Tempo | O quê |
|---|---|
| 0–15 min | Contexto: por que branch, por que PR, o que é CI |
| 15–25 min | Todos clonam, criam venv, rodam `pytest` e `ruff` |
| 25–35 min | Cada grupo lê sua issue e cria a branch **pela issue** |
| 35–75 min | Implementação + testes locais |
| 75–90 min | Adicionar o passo na pipeline, commit, push, abrir PR |
| 90–110 min | Revisão cruzada entre grupos + resolução de conflitos |
| 110–120 min | Merges ao vivo e fechamento |

## A parte boa: os conflitos

Faça o merge dos PRs **um de cada vez**, na frente da turma. A partir do
segundo merge, os PRs seguintes ficam desatualizados e o GitHub mostra
"This branch has conflicts that must be resolved".

Esse é o momento pedagógico central. Mostre no projetor:

```bash
git checkout main && git pull origin main
git checkout <branch-do-grupo>
git merge main
# resolver
git add . && git commit && git push
```

Os dois pontos de conflito são sempre `utilitarios.py` (fim do arquivo) e
`.github/workflows/ci.yml` (fim da lista de passos). Nos dois casos a
resolução correta é manter as duas versões.

Dica: se quiser reduzir o caos, mande metade dos grupos abrir PR e faça uma
primeira rodada de merges antes da segunda metade.

## Critérios de avaliação sugeridos

| Item | Peso |
|---|---|
| Branch criada a partir da issue, com nome no padrão | 10% |
| Função com assinatura exatamente igual à da issue | 20% |
| Docstring + type hints + doctests válidos | 15% |
| Testes cobrindo caso normal, borda e erro | 20% |
| Passo adicionado corretamente na pipeline | 10% |
| PR com template preenchido e `Closes #n` | 10% |
| CI verde e conflito resolvido sem apagar código alheio | 15% |

## Erros que a turma vai cometer (e o que responder)

- **"Commitei na main"** → `git reset --soft HEAD~1`, criar a branch, commitar lá.
- **"Esqueci de dar pull antes"** → é exatamente o conflito; resolve com `git merge main`.
- **"O teste passa aqui mas a CI falha"** → quase sempre é `ruff` ou doctest com
  espaçamento errado. Peça o log do Actions.
- **"Apaguei a função do outro grupo no conflito"** → mostre `git diff main` no PR.
- **"ModuleNotFoundError: utilitarios"** → está rodando o pytest fora da raiz do
  repositório.

## Extensões possíveis

- Segunda rodada: cada grupo abre uma issue de `fix` no código de outro grupo.
- Adicionar `pytest --cov` e exigir cobertura mínima.
- Pedir um `git rebase -i` para limpar o histórico antes do merge.
- Adicionar um job de release que gera tag automática.
