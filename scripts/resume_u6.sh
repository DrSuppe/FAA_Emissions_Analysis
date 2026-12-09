#!/bin/zsh
# Resume the U6 calibration run after an interruption (laptop shutdown): recovers fit.json from fit.log if the fit
# process died before writing it, then runs the stages whose outputs are missing. Safe to re-run.
#   OMP_NUM_THREADS=1 scripts/resume_u6.sh [run folder]        (from the repo or worktree root that holds .venv)
set -u
cd "$(dirname "$0")/.." || exit 1
OUT=${1:-data/processed/calibration/2026-12-08_c1fc4e6}
export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
PY=.venv/bin/python
LOG="$OUT/chain.log"
run() { echo "=== stage $1 start $(date)" | tee -a "$LOG"; $PY scripts/run_calibration.py --out "$OUT" --stage "$1" 2>&1 | tee -a "$OUT/stage_$1.out"; echo "=== stage $1 exit ${pipestatus[1]} $(date)" | tee -a "$LOG"; }
if pgrep -f "run_calibration.py --out $OUT --stage fit" >/dev/null; then echo "fit still running; wait for it (tail -f $OUT/fit.log)"; exit 0; fi
[[ -f $OUT/fit.json ]] || run recover
[[ -f $OUT/profiles_conditional_bands.csv ]] || run profiles
[[ -f $OUT/holdout.csv ]] || run final
run readme
echo "resume done $(date); outputs in $OUT" | tee -a "$LOG"
