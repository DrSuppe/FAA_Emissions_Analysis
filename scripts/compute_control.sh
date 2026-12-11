#!/bin/zsh
# Pause, resume or list the project's compute jobs (ported from the LNG project's compute_control.sh, 2026-12-07).
#
#   scripts/compute_control.sh status     list compute jobs: pid, running/PAUSED, process count, label, elapsed
#   scripts/compute_control.sh pause      freeze every job (SIGSTOP on the whole process tree; memory kept, zero
#                                         CPU) and drop any caffeinate wake lock so the laptop may sleep
#   scripts/compute_control.sh resume     continue every job (SIGCONT) and re-arm caffeinate on it
#   scripts/compute_control.sh auto       loop: pause on battery, resume on AC power; Ctrl-C leaves the jobs as they are
#
# Pausing is lossless: a frozen process continues exactly where it was. Killing is a different operation.
# A job paused while it holds a file open on a network volume (kaysert, crank) will fail if that volume
# disconnects in the meantime; the TDMS pass and the PRN reduction read from kaysert.
#
# Jobs are found by their script name in the python command line; the whole process tree (worker pool,
# caffeinate child) is paused together. Add new long-running scripts to PATTERNS.
set -u
PATTERNS='stageb_smoothness_study|zone_no_budget|build_cases|run_crn_cases|run_calibration|run_profiles|run_folds|scan_stage_a|reduce_emissions|run_morris|run_sampler|film_balance_check'
LOG="${TMPDIR:-/tmp}/faa_compute_control.log"

roots() {  # python main processes of our jobs (not shell wrappers, not caffeinate)
  ps -axo pid,command | grep -E "[Pp]ython[^ ]* [^ ]*scripts/($PATTERNS)\.py" | grep -v grep | awk '{print $1}'
}
descendants() { local p; for p in $(pgrep -P "$1" 2>/dev/null); do echo "$p"; descendants "$p"; done; }
tree() { echo "$1"; descendants "$1"; }
label() { ps -o command= -p "$1" | sed -E 's/.*scripts\/([a-z_0-9]+)\.py/\1/' | cut -c1-110; }
state() { ps -o stat= -p "$1" | cut -c1; }   # T = stopped
elapsed() { ps -o etime= -p "$1" | tr -d ' '; }

do_status() {
  local r n
  for r in $(roots); do
    n=$(tree "$r" | wc -l | tr -d ' ')
    printf "%-6s %-9s %s procs  %-10s %s\n" "$r" "$([ "$(state "$r")" = T ] && echo PAUSED || echo running)" "$n" "$(elapsed "$r")" "$(label "$r")"
  done
  [ -z "$(roots)" ] && echo "no compute jobs"
  return 0
}
do_pause() {
  local r p
  for r in $(roots); do
    [ "$(state "$r")" = T ] && continue
    for p in $(tree "$r"); do
      if [ "$(ps -o comm= -p "$p")" = caffeinate ]; then kill -TERM "$p" 2>/dev/null; else kill -STOP "$p" 2>/dev/null; fi
    done
    echo "$(date '+%F %T') paused $r $(label "$r")" | tee -a "$LOG"
  done
  return 0
}
do_resume() {
  local r p
  for r in $(roots); do
    [ "$(state "$r")" != T ] && continue
    for p in $(tree "$r"); do kill -CONT "$p" 2>/dev/null; done
    nohup caffeinate -i -w "$r" >/dev/null 2>&1 &
    echo "$(date '+%F %T') resumed $r $(label "$r") (caffeinate re-armed)" | tee -a "$LOG"
  done
  return 0
}
on_ac() { pmset -g batt | head -1 | grep -q "AC Power"; }
do_auto() {
  echo "auto mode: pause on battery, resume on AC; log $LOG"
  while true; do if on_ac; then do_resume; else do_pause; fi; sleep 20; done
}
case "${1:-}" in
  status) do_status ;;
  pause) do_pause ;;
  resume) do_resume ;;
  auto) do_auto ;;
  *) sed -n '2,15p' "$0"; exit 1 ;;
esac
