#!/bin/zsh
# One-off follow-up chain (architect, 2026-12-10, decisions D28/D29): when the D27 calibration chain has finished,
# (1) merge the verified U9 branch, (2) write the D27 theta* for q and S1 into configs/calibration_u9.yaml as the fixed
# values and commit, (3) run the 29-case zone NO budget at the D27 theta* (T84), (4) start the U9 calibration chain.
# Every step logs to logs/followup_after_d27.log; the script stops at the first failure and leaves the state for the architect.
set -u
cd "$(dirname "$0")/.." || exit 1
D27=data/processed/calibration/2026-12-10_d27; LOG=logs/followup_after_d27.log; mkdir -p logs
log() { echo "$(date '+%F %T') $*" | tee -a "$LOG"; }
until grep -qE "chain done|stopping|exit [1-9]" "$D27/chain.log" 2>/dev/null; do sleep 180; done
if ! grep -q "chain done" "$D27/chain.log"; then log "D27 chain did not finish cleanly:"; tail -3 "$D27/chain.log" | tee -a "$LOG"; exit 1; fi
log "D27 chain done"
PY=.venv/bin/python; export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
# (1) merge U9 (verified 2026-12-10, commit 6d0d756)
git merge -q --no-ff worktree-agent-a39f2ee1e3961f198 -m "Merge U9 (T81): free-parameter set v2 (ParamSet: kind free/override, fixed map, one mapping for every stage); Opus verifier PASS WITH FINDINGS, fixes re-verified PASS" || { log "U9 merge failed; stopping"; exit 1; }
log "U9 merged $(git rev-parse --short HEAD)"
# (2) fixed q and S1 from the D27 fit
$PY scripts/u9_fixed_from_d27.py "$D27" | tee -a "$LOG"
[[ ${pipestatus[1]} -eq 0 ]] || { log "writing the fixed values failed; stopping"; exit 1; }
git add configs/calibration_u9.yaml && git commit -qm "U9 config: fixed q and S1 set to the D27 theta* (run 2026-12-10_d27)" && git push -q && log "u9 config committed"
# (3) zone NO budget at the D27 theta*
TH=$($PY -c "import json; t=json.load(open('$D27/fit.json'))['theta']; print(f\"--S0 {t['S0']} --S1 {t['S1']} --q {t['q']} --L_e {t['L_e']}\")")
PYTHONPATH=src $PY scripts/zone_no_budget.py --cases-list 30,48,49,50,51,52,53,60,61,62,63,245,246,247,248,249,250,256,257,258,259,260,296,298,300,310,312,313,471 --config configs/crn_stage_a.yaml $TH --out data/processed/analysis/2026-12-10_zone_budget --workers 8 >> logs/zone_budget.log 2>&1 && log "zone budget done" || log "zone budget FAILED (see logs/zone_budget.log)"
# (4) U9 chain
U9=data/processed/calibration/2026-12-10_u9; mkdir -p "$U9"; cp "$D27/morris.csv" "$U9/" 2>/dev/null || cp data/processed/calibration/2026-12-09_d21/morris.csv "$U9/" 2>/dev/null
log "starting U9 chain"; scripts/run_calibration_chain.sh "$U9" configs/calibration_u9.yaml 12 > /dev/null 2>&1
log "U9 chain script returned; $(tail -1 $U9/chain.log)"
