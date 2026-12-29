#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"

if [[ ! -f "$PROJECT_DIR/pyproject.toml" ]]; then
    printf 'Error: pyproject.toml not found in %s\n' "$PROJECT_DIR" >&2
    exit 1
fi

CLI="$PROJECT_DIR/.venv/bin/downbot"
if [[ ! -x "$CLI" ]]; then
    printf 'Downbot is not installed in the project virtual environment.\n' >&2
    printf 'Install it with: cd "%s" && source .venv/bin/activate && python -m pip install -r requirements-dev.txt\n' \
        "$PROJECT_DIR" >&2
    exit 127
fi

exec "$CLI" "$@"
