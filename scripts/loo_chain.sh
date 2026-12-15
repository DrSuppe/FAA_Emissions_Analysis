#!/bin/zsh
# Leave-one-day-out refits, sequential (T125). Usage:
#   nohup scripts/loo_chain.sh <tag> [max hours per fit, default 4] > /dev/null 2>&1 &     (tag: rmfix | baseline; configs from scripts/make_loo_configs.py)
# Runs scripts/run_calibration_chain.sh for every configs/loo/<tag>_<day>.yaml into data/processed/calibration/loo_<tag>/<day>; skips days with a final holdout.csv;
# a one-start fit cannot satisfy starts_agree, so the chain stops after the fit and this script runs `final` and `readme` itself when that start finished and has no cliff flag.
set -u
cd "$(dirname "$0")/.." || exit 1
[[ -x .venv/bin/python ]] || { echo "run from the main checkout (no .venv/bin/python here)"; exit 1; }
TAG=${1:?tag}; MAXH=${2:-4}
ROOT=data/processed/calibration/loo_$TAG; mkdir -p "$ROOT"; ALL="$ROOT/chain_all.log"
PY=.venv/bin/python
setopt nullglob
for CFG in configs/loo/${TAG}_*.yaml; do
  DAY=${${CFG:t:r}#${TAG}_}; OUT="$ROOT/$DAY"
  if [[ -f $OUT/holdout.csv ]]; then echo "$(date) $DAY: done, skipped" | tee -a "$ALL"; continue; fi
  echo "$(date) $DAY: start ($CFG)" | tee -a "$ALL"
  scripts/run_calibration_chain.sh "$OUT" "$CFG" "$MAXH" >> "$ALL" 2>&1
  if [[ -f $OUT/fit.json && ! -f $OUT/holdout.csv ]]; then
    if $PY -c "import json,sys; f=json.load(open('$OUT/fit.json')); e=f['ends'][0]; sys.exit(0 if e.get('finished') and e.get('converged_xtol_sigma') and not (f.get('cliff') or {}).get('cliff_bounded') else 1)"; then
      echo "$(date) $DAY: single start converged; running final + readme" | tee -a "$ALL"
      caffeinate -i env OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 $PY scripts/run_calibration.py --config "$CFG" --out "$OUT" --stage final >> "$OUT/stage_final.out" 2>&1
      caffeinate -i env OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 $PY scripts/run_calibration.py --config "$CFG" --out "$OUT" --stage readme >> "$OUT/stage_readme.out" 2>&1 || true
    else
      echo "$(date) $DAY: fit not converged (xtol/cliff); no final. Read $OUT/fit.json" | tee -a "$ALL"
    fi
  fi
  echo "$(date) $DAY: end, holdout.csv $([[ -f $OUT/holdout.csv ]] && echo present || echo MISSING)" | tee -a "$ALL"
done
echo "$(date) loo_$TAG chain done" | tee -a "$ALL"
