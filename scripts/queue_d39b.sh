#!/bin/zsh
# T143 (2026-12-15): after queue_d39.sh has finished everything, run the r_m-held + S_589-held two-mode fit.
#   nohup scripts/queue_d39b.sh > /dev/null 2>&1 &
cd "$(dirname "$0")/.." || exit 1
caffeinate -i -w $$ &
LOG=data/processed/calibration/queue.log
until grep -q "queue_d39: all done" "$LOG" 2>/dev/null; do sleep 300; done
echo "queue_d39b: start chain 2026-12-15_stageb_e1_rmfix_s589fix $(date)" >> $LOG
scripts/run_calibration_chain.sh data/processed/calibration/2026-12-15_stageb_e1_rmfix_s589fix configs/calibration_stageb_e1_rmfix_s589fix.yaml 12 > /dev/null 2>&1
echo "queue_d39b: chain ended $(date)" >> $LOG
