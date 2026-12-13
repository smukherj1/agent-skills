#!/usr/bin/env bash
# Usage: scripts/md.sh [--check] [path ...]
# Lint and format Markdown files using rumdl (configured in pyproject.toml).
set -euo pipefail

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

check_only=false
paths=()

for arg in "$@"; do
  case "$arg" in
    --check)
      check_only=true
      ;;
    -h|--help)
      cat <<'EOF'
Usage: scripts/md.sh [--check] [path ...]

Lint and format Markdown files in the repository.

Options:
  --check   Check formatting and lint without modifying files
  -h, --help  Show this help message
EOF
      exit 0
      ;;
    *)
      paths+=("$arg")
      ;;
  esac
done

if [[ ${#paths[@]} -eq 0 ]]; then
  paths=("$repo")
fi

if [[ "$check_only" == true ]]; then
  uv run --quiet --project "$repo" rumdl fmt --check "${paths[@]}"
  uv run --quiet --project "$repo" rumdl check "${paths[@]}"
else
  uv run --quiet --project "$repo" rumdl fmt "${paths[@]}"
  uv run --quiet --project "$repo" rumdl check "${paths[@]}"
fi
