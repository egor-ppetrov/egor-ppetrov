#!/usr/bin/env bash
# Pushes the ready-made README texts in docs/repo-readmes/ into their
# repositories (creating README.md where missing, updating where present).
#
# Run it with your own `gh auth login` (account owner): an integration token
# scoped to this repo cannot write to other repositories.
#
#   ./scripts/apply-readmes.sh            # push
#   ./scripts/apply-readmes.sh --dry-run  # show what would be pushed

set -euo pipefail

LOGIN="egor-ppetrov"
SRC="$(cd "$(dirname "$0")/.." && pwd)/docs/repo-readmes"

DRY_RUN=0
[[ "${1:-}" == "--dry-run" ]] && DRY_RUN=1

push_readme() {
  local repo="$1" file="$2"
  local content sha=""
  content="$(base64 -w0 "$file")"
  sha="$(gh api "repos/$LOGIN/$repo/contents/README.md" --jq '.sha' 2>/dev/null || true)"
  # A missing README makes gh print the 404 JSON body instead of a sha.
  [[ "$sha" =~ ^[0-9a-f]{40}$ ]] || sha=""

  local args=(-X PUT "repos/$LOGIN/$repo/contents/README.md"
              -f "message=docs: add README" -f "content=$content")
  [[ -n "$sha" ]] && args+=(-f "sha=$sha")

  echo "  $repo  <-  $file${sha:+ (updates existing README)}"
  if (( DRY_RUN )); then
    printf '    + gh api %s ...\n' "${args[*]:0:3}"
  else
    gh api "${args[@]}" --silent
  fi
}

echo "Repository READMEs from docs/repo-readmes/"
for f in "$SRC"/*.md; do
  repo="$(basename "$f" .md)"
  push_readme "$repo" "$f"
done
echo
echo "Note: training already has a detailed README — left untouched on purpose."
