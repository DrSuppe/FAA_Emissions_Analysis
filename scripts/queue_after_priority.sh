#!/bin/zsh
# Post-priority queue (T222), written 2026-12-19, NOT started. Purpose: after queue_priority_now.sh finishes, (1) write the LOO summaries,
# (2) after the feat/e2-burnout merge (T200, Monday 2026-12-21, only when no fit chain runs) fit M3 postflame_0, then E2 film as the burnout control.
# Start (only when the user says compute may run; never while compute is paused for the user):
#   nohup zsh scripts/queue_after_priority.sh >> data/processed/calibration/queue.log 2>&1 &
# After a reboot: move the partial fit.log of an interrupted fit aside first, or the chain's recover stage fakes a fit.json and the queue moves on.
# Every stage skips an existing result (loo md newer than chain_all.log; run folder with fit.json), so a relaunch is safe.
#
# GATE (architect, before the merge day): on feat/e2-burnout the committed M3 config configs/calibration_stageb_m3_rmfix_areafix.yaml uses the
# FILM late sink (network ..._m3.yaml) and g_366 box [0, 0.4]. "M3 postflame_0 with g_366 box 0.2" (T200) exists as NO fit config: only the network
# configs/crn_stage_b_lowfloor_rmfix_areafix_m3_postflame.yaml exists. The architect must create configs/calibration_stageb_m3_postflame_rmfix_areafix.yaml
# (copy of the m3 one, network_config -> the _m3_postflame network, g_366 high 0.2), then touch configs/.m3_bound_decided.
# Without that sentinel (and that config) the M3 stage is printed and SKIPPED; the E2 film control still runs.
cd "$(dirname "$0")/.." || exit 1
caffeinate -i -w $$ &
LOG=data/processed/calibration/queue.log
CAL=data/processed/calibration
PY=.venv/bin/python
M3_CFG=configs/calibration_stageb_m3_postflame_rmfix_areafix.yaml
E2_CFG=configs/calibration_stageb_e2_rmfix_areafix.yaml
log() { echo "queue_after_priority: $* $(date)" >> $LOG; }
log started

# 1. wait for the priority queue and for any calibration python process
until grep -q "queue_priority_now: all done" $LOG && ! pgrep -f "python.*scripts/run_calibration.py" > /dev/null; do sleep 600; done
log "priority queue done, no run_calibration.py running"

# 2. LOO summaries (skip when the md is newer than that tag's chain_all.log)
for tag in rmfix baseline; do
  md=docs/analysis/loo_$tag.md; chain=$CAL/loo_$tag/chain_all.log
  if [[ -f $md && ( ! -f $chain || $md -nt $chain ) ]]; then log "LOO summary $tag up to date, skipped"; continue; fi
  log "start LOO summary $tag"
  nice -n 10 env OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 $PY scripts/loo_summary.py --tag $tag >> $CAL/loo_$tag/summary.out 2>&1
  log "LOO summary $tag ended"
done

# 3. wait for the merge of feat/e2-burnout (the committed M3 and E2 configs appear in the working tree)
until [[ -f configs/calibration_stageb_m3_rmfix_areafix.yaml && -f configs/calibration_stageb_e2_rmfix_areafix.yaml ]]; do sleep 600; done
log "merge landed (m3 and e2 areafix configs present)"

# 4. fits: M3 first (gated), then E2 film control; 12 h cap, niced, skip folders with fit.json
for pair in "$M3_CFG" "$E2_CFG"; do
  name=${${pair:t:r}#calibration_}; run=$CAL/2026-12-21_$name
  if [[ $pair == $M3_CFG && ( ! -f configs/.m3_bound_decided || ! -f $M3_CFG ) ]]; then
    log "GATE: M3 stage SKIPPED (needs configs/.m3_bound_decided and $M3_CFG: architect sets g_366 bound 0.2 on the postflame network)"
    continue
  fi
  if [[ -f $run/fit.json ]]; then log "$name has fit.json, skipped"; continue; fi
  log "start chain $name"
  nice -n 10 scripts/run_calibration_chain.sh $run $pair 12 > /dev/null 2>&1
  log "chain $name ended"
done
log "all done"
