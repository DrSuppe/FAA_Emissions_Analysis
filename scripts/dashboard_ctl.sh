#!/bin/zsh
# FAA dashboard control since 2026-12-11: the unified research-dashboard scaffold
# (/Users/timkayser/Documents/ProgrammSupport/PyCharm/research-dashboard, installed editable into .venv) with the FAA
# config docs/dashboard.toml (port 8771). Same commands as before: start|stop|status|restart|refresh|refresh-loop.
# The pre-scaffold server stays available as scripts/dashboard_ctl_legacy.sh (scripts/fit_dashboard.py) as a fallback.
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SCAFFOLD="${RD_SCAFFOLD:-/Users/timkayser/Documents/ProgrammSupport/PyCharm/research-dashboard}"
RD_PYTHON="$ROOT/.venv/bin/python" exec "$SCAFFOLD/bin/dashboard_ctl.sh" "${1:-status}" --config "$ROOT/docs/dashboard.toml"
