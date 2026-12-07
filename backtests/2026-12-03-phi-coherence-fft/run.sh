#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
PY="<brain-root>/.venv-phi/bin/python"
if [[ ! -x "$PY" ]]; then
  PY="$(command -v python3)"
fi
"$PY" fetch_data.py
"$PY" test_coherence.py
