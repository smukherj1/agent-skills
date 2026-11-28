#!/usr/bin/env bash
# Usage: scripts/install.sh [--force] [skill ...]
# Thin wrapper around main.py; see it for details.
set -euo pipefail
repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
exec uv run --quiet --project "$repo" "$repo/scripts/main.py" install "$@"
