#!/bin/zsh
# Reordered compute queue (2026-12-16, architect's call after the chemistry specialist's note): mechanism tests before robustness tests
# for the 2026-12-21 draft. Replaces queue_d39.sh (LOO part), queue_d39b.sh and queue_d38.sh. Start ONLY after those three are stopped:
#   pkill -f queue_d39.sh; pkill -f queue_d39b.sh; pkill -f queue_d38.sh      (the running fit chain is NOT killed and finishes)
#   nohup bash scripts/queue_priority.sh >> data/processed/calibration/queue.log 2>&1 &
# Order: (wait for the running chain) -> spilot -> rmfix_s589fix -> areafix rmfix -> areafix baseline -> LOO rmfix -> LOO baseline.
# Every stage skips an existing fit.json, so a re-run after an interruption is lossless.
cd "$(dirname "$0")/.." || exit 1
caffeinate -i -w $$ &
LOG=data/processed/calibration/queue.log
echo "queue_priority: started $(date); waiting for the running chain" >> $LOG
while pgrep -f run_calibration_chain.sh > /dev/null; do sleep 300; done
for pair in "2026-12-15_stageb_e1_spilot configs/calibration_stageb_e1_spilot.yaml" \
            "2026-12-15_stageb_e1_rmfix_s589fix configs/calibration_stageb_e1_rmfix_s589fix.yaml" \
            "2026-12-16_stageb_e1_rmfix_areafix configs/calibration_stageb_e1_rmfix_areafix.yaml" \
            "2026-12-16_stageb_areafix configs/calibration_stageb_areafix.yaml"; do
  set -- ${=pair}
  if [[ -f data/processed/calibration/$1/fit.json ]]; then echo "queue_priority: $1 has fit.json, skipped $(date)" >> $LOG; continue; fi
  echo "queue_priority: start chain $1 $(date)" >> $LOG
  scripts/run_calibration_chain.sh data/processed/calibration/$1 $2 12 > /dev/null 2>&1
  echo "queue_priority: chain $1 ended $(date)" >> $LOG
done
for tag in rmfix baseline; do
  echo "queue_priority: start LOO $tag $(date)" >> $LOG
  scripts/loo_chain.sh $tag 4 > /dev/null 2>&1
  echo "queue_priority: LOO $tag ended $(date)" >> $LOG
done
echo "queue_priority: all done $(date)" >> $LOG
echo "queue_d39b: chain ended $(date)" >> $LOG
