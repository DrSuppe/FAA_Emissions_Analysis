#!/bin/zsh
# Priority queue started 2026-12-17 (user decision T182: higher-return fits first; the running spilot chain continues on the back burner).
# Start with: nohup zsh scripts/queue_priority_now.sh >> data/processed/calibration/queue.log 2>&1 &
# Runs concurrently with the running chain. Order: rmfix_s589fix -> areafix rmfix -> areafix baseline -> (spilot if not done) -> LOO x2.
# Every stage skips an existing fit.json; the LOO chain skips existing folds. Back-burner the running chain with:
#   renice 19 -p $(pgrep -f run_calibration_chain) $(pgrep -f "python.*calibration")
cd "$(dirname "$0")/.." || exit 1
caffeinate -i -w $$ &
LOG=data/processed/calibration/queue.log
echo "queue_priority_now: started $(date)" >> $LOG
for pair in "2026-12-16_stageb_e1_rmfix_areafix configs/calibration_stageb_e1_rmfix_areafix.yaml" \
            "2026-12-16_stageb_areafix configs/calibration_stageb_areafix.yaml" \
            "2026-12-15_stageb_e1_rmfix_s589fix configs/calibration_stageb_e1_rmfix_s589fix.yaml" \
            "2026-12-15_stageb_e1_spilot configs/calibration_stageb_e1_spilot.yaml"; do
  set -- $(echo $pair)
  if [[ -f data/processed/calibration/$1/fit.json ]]; then echo "queue_priority_now: $1 has fit.json, skipped $(date)" >> $LOG; continue; fi
  if [[ $1 == *spilot* ]] && pgrep -f "run_calibration_chain.sh.*spilot" > /dev/null; then echo "queue_priority_now: spilot running elsewhere, skipped $(date)" >> $LOG; continue; fi
  echo "queue_priority_now: start chain $1 $(date)" >> $LOG
  scripts/run_calibration_chain.sh data/processed/calibration/$1 $2 12 > /dev/null 2>&1
  echo "queue_priority_now: chain $1 ended $(date)" >> $LOG
done
for tag in rmfix baseline; do
  echo "queue_priority_now: start LOO $tag $(date)" >> $LOG
  scripts/loo_chain.sh $tag 4 > /dev/null 2>&1
  echo "queue_priority_now: LOO $tag ended $(date)" >> $LOG
done
echo "queue_priority_now: all done $(date)" >> $LOG
