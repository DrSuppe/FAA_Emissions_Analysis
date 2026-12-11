#!/bin/zsh
# Dashboard control: start | stop | status | restart. Runs from the main checkout; log in logs/dashboard.log.
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; PORT=8771; LOG="$ROOT/logs/dashboard.log"
pid() { lsof -t -nP -iTCP:$PORT -sTCP:LISTEN 2>/dev/null | head -1; }
# Derived figures the tabs embed are regenerated every REFRESH_S seconds by a loop (user 2026-12-09: keep the board
# current at least hourly). The pages render from the files on every request, so only files a script must rebuild
# are listed in refresh(); add a line when a tab gains a derived figure.
REFRESH_S=3600; RLOG="$ROOT/logs/dashboard_refresh.log"; RPID="$ROOT/logs/dashboard_refresh.pid"
refresh() { cd "$ROOT" && python3 scripts/make_matrix_figure.py >> "$RLOG" 2>&1 && echo "refreshed $(date)" >> "$RLOG"; }
loop_pid() { [[ -f $RPID ]] && kill -0 "$(cat "$RPID")" 2>/dev/null && cat "$RPID"; }
case "$1" in
  start)   mkdir -p "$ROOT/logs"
           [[ -n "$(pid)" ]] && echo "already running, pid $(pid)" || { cd "$ROOT" && nohup python3 scripts/fit_dashboard.py --port $PORT >> "$LOG" 2>&1 & sleep 1; echo "started pid $(pid) on http://127.0.0.1:$PORT  (log: $LOG)"; }
           "$0" refresh-loop;;
  stop)    P="$(pid)"; [[ -n "$P" ]] && kill "$P" && echo "stopped $P" || echo "not running"
           L="$(loop_pid)"; [[ -n "$L" ]] && kill "$L" && rm -f "$RPID" && echo "stopped refresh loop $L";;
  status)  P="$(pid)"; [[ -n "$P" ]] && echo "running pid $P on http://127.0.0.1:$PORT" || echo "not running"
           L="$(loop_pid)"; [[ -n "$L" ]] && echo "refresh loop pid $L, every ${REFRESH_S}s, last: $(tail -1 "$RLOG" 2>/dev/null)" || echo "refresh loop not running";;
  restart) "$0" stop; sleep 1; "$0" start;;
  refresh) refresh; tail -1 "$RLOG";;
  refresh-loop) [[ -n "$(loop_pid)" ]] && { echo "refresh loop already running, pid $(loop_pid)"; exit 0; }
           mkdir -p "$ROOT/logs"; ( while true; do refresh; sleep $REFRESH_S; done ) > /dev/null 2>&1 &
           echo $! > "$RPID"; echo "refresh loop started pid $! (every ${REFRESH_S}s, log $RLOG)";;
  *)       echo "usage: $0 start|stop|status|restart|refresh|refresh-loop"; exit 1;;
esac
