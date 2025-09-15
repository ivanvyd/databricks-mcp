#!/usr/bin/env sh
set -e
SCRIPT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
REPO_ROOT="$SCRIPT_DIR/.."

cd "$REPO_ROOT"

VENVPY="$REPO_ROOT/.venv/bin/python"
if [ -x "$VENVPY" ]; then
  exec "$VENVPY" -u "$REPO_ROOT/mcp_server.py"
fi

if command -v python3 >/dev/null 2>&1; then
  exec python3 -u "$REPO_ROOT/mcp_server.py"
fi

exec python -u "$REPO_ROOT/mcp_server.py"
