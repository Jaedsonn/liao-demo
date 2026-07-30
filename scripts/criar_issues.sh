#!/usr/bin/env bash
# Cria no GitHub uma issue para cada arquivo em docs/issues/.
#
# Pré-requisitos:
#   - GitHub CLI instalado: https://cli.github.com
#   - autenticado: gh auth login
#   - executar na raiz do repositório
#
# Uso:
#   bash scripts/criar_issues.sh

set -euo pipefail

LABEL="atividade"

if ! command -v gh >/dev/null 2>&1; then
  echo "Erro: GitHub CLI (gh) não encontrado." >&2
  exit 1
fi

gh label create "$LABEL" --color "0E8A16" --description "Atividade de Git" 2>/dev/null || true

for arquivo in docs/issues/*.md; do
  titulo=$(head -n 1 "$arquivo" | sed 's/^#\s*//')
  corpo=$(tail -n +2 "$arquivo")

  echo "Criando issue: $titulo"
  gh issue create \
    --title "$titulo" \
    --body "$corpo" \
    --label "$LABEL"
done

echo "Pronto. Issues criadas."
