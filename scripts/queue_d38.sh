#!/bin/zsh
# D38 areafix queue (2026-12-16): after queue_d39b.sh has finished (its last log line "queue_d39b: chain ended"), refit the rmfix model and
# the baseline (E1 lowS) with the corrected wall areas. Each chain skips an existing fit.json (and other existing outputs); the chain's own
# gate (converged, starts agree, no cliff) is the restart check, per the fit-result gating rule.
#   nohup bash scripts/queue_d38.sh >> data/processed/calibration/queue.log 2>&1 &
cd "$(dirname "$0")/.." || exit 1
caffeinate -i -w $$ &
LOG=data/processed/calibration/queue.log
until grep -q "queue_d39b: chain ended" "$LOG" 2>/dev/null; do sleep 300; done
echo "queue_d38: queue_d39b finished, starting $(date)" >> $LOG
for pair in "2026-12-16_stageb_e1_rmfix_areafix configs/calibration_stageb_e1_rmfix_areafix.yaml" "2026-12-16_stageb_areafix configs/calibration_stageb_areafix.yaml"; do
  set -- ${=pair}
  if [[ -f data/processed/calibration/$1/fit.json ]]; then echo "queue_d38: $1 has fit.json, skipped $(date)" >> $LOG; continue; fi
  echo "queue_d38: start chain $1 $(date)" >> $LOG
  scripts/run_calibration_chain.sh data/processed/calibration/$1 $2 12 > /dev/null 2>&1
  echo "queue_d38: chain $1 ended $(date)" >> $LOG
  tail -n 3 data/processed/calibration/$1/chain.log >> $LOG 2>/dev/null
done
echo "queue_d38: all done $(date)" >> $LOG
