#!/bin/zsh
# One leave-one-day-out fold, properly rerun (2026-12-20): the earlier fit.json of this day was faked by the recover stage after an
# interruption (moved to loo_<tag>/_interrupted_<day>). Mirrors scripts/loo_chain.sh for a single day with a wall-clock cap.
# Usage: nohup zsh scripts/loo_one_fold.sh <tag> <day> [max hours, default 1.5] >> data/processed/calibration/queue.log 2>&1 &
set -u; cd "$(dirname "$0")/.." || exit 1
TAG=${1:?tag}; DAY=${2:?day}; MAXH=${3:-1.5}; CFG=configs/loo/${TAG}_${DAY}.yaml; OUT=data/processed/calibration/loo_$TAG/$DAY; ALL=data/processed/calibration/loo_$TAG/chain_all.log
PY=.venv/bin/python; mkdir -p "$OUT"
echo "$(date) $DAY: start one-fold rerun ($CFG, cap $MAXH h)" | tee -a "$ALL"
nice -n 10 scripts/run_calibration_chain.sh "$OUT" "$CFG" "$MAXH" >> "$ALL" 2>&1
if [[ -f $OUT/fit.json && ! -f $OUT/holdout.csv ]]; then
  if $PY -c "import json,sys; f=json.load(open('$OUT/fit.json')); e=f['ends'][0]; sys.exit(0 if e.get('finished') and e.get('converged_xtol_sigma') and not (f.get('cliff') or {}).get('cliff_bounded') else 1)"; then
    echo "$(date) $DAY: single start converged; running final + readme" | tee -a "$ALL"
    nice -n 10 caffeinate -i env OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 $PY scripts/run_calibration.py --config "$CFG" --out "$OUT" --stage final >> "$OUT/stage_final.out" 2>&1
    nice -n 10 caffeinate -i env OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 $PY scripts/run_calibration.py --config "$CFG" --out "$OUT" --stage readme >> "$OUT/stage_readme.out" 2>&1 || true
  else
    echo "$(date) $DAY: fit not converged within the cap; no final (if fit.json was reconstructed by the recover stage, move the folder aside before any rerun)" | tee -a "$ALL"
  fi
fi
echo "$(date) $DAY: end, holdout.csv $([[ -f $OUT/holdout.csv ]] && echo present || echo MISSING)" | tee -a "$ALL"
