#!/bin/zsh
# Run the calibration stages in order, skipping the ones whose outputs exist (safe to re-run after an interruption;
# spec docs/specs/calibration.md 2b, 2c, 3b). Every stage gets the SAME --config, because make_context falls back to
# configs/calibration.yaml when none is given (the D21 run must not silently use the default weights or sets).
#   nohup scripts/run_calibration_chain.sh <run folder> <config> [max hours for the fit, default 12] > /dev/null 2>&1 &
#   e.g. nohup scripts/run_calibration_chain.sh data/processed/calibration/2026-12-09_d21 configs/calibration_d21.yaml 12 &
# Pause/resume: scripts/compute_control.sh pause|resume. Progress: tail -f <run folder>/fit.log and chain.log.
set -u
cd "$(dirname "$0")/.." || exit 1
OUT=${1:?run folder}; CFG=${2:?config yaml}; MAXH=${3:-12}
export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
PY=.venv/bin/python
mkdir -p "$OUT"; LOG="$OUT/chain.log"
caffeinate -i -w $$ &   # keep the laptop awake while this script runs; ends with it
run() { echo "=== stage $1 start $(date)" | tee -a "$LOG"; $PY scripts/run_calibration.py --config "$CFG" --out "$OUT" --stage "$1" "${@:2}" 2>&1 | tee -a "$OUT/stage_$1.out"; echo "=== stage $1 exit ${pipestatus[1]} $(date)" | tee -a "$LOG"; }
if pgrep -f "run_calibration.py --config $CFG --out $OUT --stage fit" >/dev/null; then echo "fit still running (tail -f $OUT/fit.log)" | tee -a "$LOG"; exit 0; fi
# Stage B: a-priori identifiability (spec crn_stage_b.md 3) when the config asks for it; a condition number above cond_max stops the chain
if grep -q "jacobian_check: true" "$CFG" && [[ ! -f $OUT/identify.json ]]; then
  run identify
  [[ -f $OUT/identify.json ]] || { echo "identify failed (condition number above the limit?); stopping before the fit" | tee -a "$LOG"; exit 1; }
fi
if [[ -f $OUT/identify.json ]] && grep -q '"pass": false' "$OUT/identify.json"; then echo "identify.json: condition number or collinearity index above the limit; stopping" | tee -a "$LOG"; exit 1; fi
if [[ ! -f $OUT/fit.json ]]; then
  if [[ -f $OUT/fit.log ]]; then run recover; else run fit --max-hours "$MAXH"; fi
fi
[[ -f $OUT/fit.json ]] || { echo "no fit.json after the fit stage; stopping" | tee -a "$LOG"; exit 1; }
LSQ=0; grep -q "kind: least_squares" "$CFG" && LSQ=1
if (( LSQ )); then
  # Stage B: go on to final/readme only if the fit converged, all starts agree and there is no cliff flag; profiles are NOT part of the chain
  $PY -c "import json,sys; f=json.load(open('$OUT/fit.json')); sys.exit(0 if f.get('converged') and f.get('starts_agree') and not (f.get('cliff') or {}).get('cliff_bounded') else 1)" \
    || { echo "fit.json: not converged / starts disagree / cliff flag; stopping before final (read $OUT/fit.json, decide, then run the stages by hand)" | tee -a "$LOG"; exit 1; }
else
  [[ -f $OUT/profiles_conditional_bands.csv ]] || run profiles
fi
[[ -f $OUT/holdout.csv ]] || run final
run readme
(( LSQ )) && echo "profiles are a separate stage (full re-optimised, ~7 points x params): nohup .venv/bin/python scripts/run_calibration.py --config $CFG --out $OUT --stage profiles > /dev/null 2>&1 &" | tee -a "$LOG"
echo "chain done $(date); outputs in $OUT" | tee -a "$LOG"
