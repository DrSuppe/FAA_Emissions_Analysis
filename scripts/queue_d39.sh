#!/bin/zsh
# D39 compute queue (2026-12-15): wait for the kappa_d profile of the r_m-held run, then run, in order, D37 (B) hpo, the saturating
# share, the separate pilot unmixedness, and the leave-one-day-out sets (rmfix, then baseline). Each chain skips existing outputs.
#   nohup scripts/queue_d39.sh > /dev/null 2>&1 &        Cancel before a stage starts: pkill -f queue_d39.sh (a running chain continues)
cd "$(dirname "$0")/.." || exit 1
caffeinate -i -w $$ &
LOG=data/processed/calibration/queue.log
P=data/processed/calibration/2026-12-14_stageb_e1_rmfix/profile_kappa.log
until grep -q "profile done" "$P" 2>/dev/null || ! pgrep -f profile_kappa_rmfix.sh >/dev/null; do sleep 120; done
echo "queue_d39: profile finished $(date)" >> $LOG
for pair in "2026-12-15_stageb_e1_hpo configs/calibration_stageb_e1_hpo.yaml" "2026-12-15_stageb_e1_sat configs/calibration_stageb_e1_sat.yaml" "2026-12-15_stageb_e1_spilot configs/calibration_stageb_e1_spilot.yaml"; do
  set -- ${=pair}
  echo "queue_d39: start chain $1 $(date)" >> $LOG
  scripts/run_calibration_chain.sh data/processed/calibration/$1 $2 12 > /dev/null 2>&1
  echo "queue_d39: chain $1 ended $(date)" >> $LOG
done
for tag in rmfix baseline; do
  echo "queue_d39: start LOO $tag $(date)" >> $LOG
  scripts/loo_chain.sh $tag 4 > /dev/null 2>&1
  echo "queue_d39: LOO $tag ended $(date)" >> $LOG
done
echo "queue_d39: all done $(date)" >> $LOG
