#!/usr/bin/env bash
# Publica o repositório no GitHub e cria etiquetas, marcos, issues, tags e o Pull Request.
# Requer o GitHub CLI autenticado:  gh auth login
# Uso:  bash scripts/github/publicar_github.sh <nome-do-repo> [publico|privado]
set -euo pipefail
cd "$(dirname "$0")/../.."
REPO=${1:-sbom-cadeia-suprimentos}
VIS=$([ "${2:-publico}" = "privado" ] && echo --private || echo --public)

gh repo view "$REPO" >/dev/null 2>&1 || gh repo create "$REPO" $VIS --source . --remote origin
git push -u origin main
git push origin --tags
git push -u origin entrega-final || true

for l in "pesquisa:1d76db" "código:0e8a16" "escrita:fbca04"; do
  gh label create "${l%%:*}" --color "${l##*:}" --force
done
for m in sprint-1 sprint-2 sprint-3 sprint-4; do
  gh api "repos/{owner}/{repo}/milestones" -f title="$m" >/dev/null 2>&1 || true
done
tail -n +2 scripts/github/issues.tsv | while IFS=$'\t' read -r titulo labels sprint resp desc; do
  url=$(gh issue create --title "$titulo" --label "$labels" --milestone "$sprint" \
        --body "$desc"$'\n\n'"Responsável: $resp")
  echo "criada: $url"
  # as tarefas já entregues são fechadas (o histórico fica no board)
  gh issue close "$url" --comment "Concluído — ver commit correspondente." >/dev/null
done

gh pr create --base main --head entrega-final --title "Entrega final (itens 1 a 8) para revisão do Product Owner" \
  --body-file docs/github/pull_request.md || true
echo "Pronto. Crie o board (Projects) com as colunas: A fazer, Em andamento, Revisão, Concluído."
