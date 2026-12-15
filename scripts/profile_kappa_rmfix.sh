#!/bin/zsh
# D37 (A): kappa_d profile for run 2026-12-14_stageb_e1_rmfix, 7 points over [0, 3e-3], walking outward from the
# optimum (5.7e-4 lies between points 1 and 2) so each point starts from its neighbour; skips points already done.
cd "$(dirname "$0")/.." || exit 1
export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
O=data/processed/calibration/2026-12-14_stageb_e1_rmfix; C=configs/calibration_stageb_e1_rmfix.yaml; LOG=$O/profile_kappa.log
caffeinate -i -w $$ &
for p in 1 2 0 3 4 5 6; do
  echo "=== kappa_d point $p start $(date)" >> $LOG
  .venv/bin/python scripts/run_profiles.py --config $C --out $O --param kappa_d --point $p >> $LOG 2>&1
  echo "=== kappa_d point $p exit $? $(date)" >> $LOG
done
.venv/bin/python scripts/merge_profiles.py --config $C --out $O >> $LOG 2>&1 && .venv/bin/python scripts/run_calibration.py --config $C --out $O --stage profiles --bands-only >> $LOG 2>&1
echo "profile done $(date)" >> $LOG
