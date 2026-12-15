#!/bin/zsh
# T93 (1b): S_589 profile for run 2026-12-13_stageb_e1_lowS, 7 points over [0.002, 0.6]; theta* = 0.014 sits at point 0, so
# the points run outward 0..6, each starting from its neighbour (run_profiles.py picks the done neighbour nearer theta*).
cd "$(dirname "$0")/.." || exit 1
export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
O=data/processed/calibration/2026-12-13_stageb_e1_lowS; C=configs/calibration_stageb_e1_lowS.yaml; LOG=$O/profile_s589.log
caffeinate -i -w $$ &
for p in 0 1 2 3 4 5 6; do
  [[ -f $O/profiles_full/S_589_$p.json ]] && { echo "=== S_589 point $p already done, skipped $(date)" >> $LOG; continue; }
  echo "=== S_589 point $p start $(date)" >> $LOG
  .venv/bin/python scripts/run_profiles.py --config $C --out $O --param S_589 --point $p >> $LOG 2>&1
  echo "=== S_589 point $p exit $? $(date)" >> $LOG
done
.venv/bin/python scripts/merge_profiles.py --config $C --out $O >> $LOG 2>&1 && .venv/bin/python scripts/run_calibration.py --config $C --out $O --stage profiles --bands-only >> $LOG 2>&1
echo "profile done $(date)" >> $LOG
