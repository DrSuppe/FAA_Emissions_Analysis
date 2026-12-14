#!/bin/zsh
# D37 queue (2026-12-14): wait for the S_589 profile of run 2026-12-13_stageb_e1_lowS to finish, then start the r_m-fixed E1 refit chain.
#   nohup scripts/queue_after_profile.sh > /dev/null 2>&1 &
# Cancel before it fires: pkill -f queue_after_profile.sh
cd "$(dirname "$0")/.." || exit 1
LOG=data/processed/calibration/2026-12-13_stageb_e1_lowS/profile_s589.log
until grep -q "profile done" "$LOG" 2>/dev/null || ! pgrep -f profile_s589_lowS.sh >/dev/null; do sleep 120; done
echo "queue: profile finished $(date); starting D37 chain" >> data/processed/calibration/queue.log
nohup scripts/run_calibration_chain.sh data/processed/calibration/2026-12-14_stageb_e1_rmfix configs/calibration_stageb_e1_rmfix.yaml 12 > /dev/null 2>&1 &
