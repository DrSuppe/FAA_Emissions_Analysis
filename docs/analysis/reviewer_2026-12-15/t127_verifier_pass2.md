# T127 verifier, second pass (branch agent-t127-2026-12-15 @ 5d95cde), 2026-12-15

Scope: the four must-change items of t127_verifier.md (fixes in 47958ac) and the T125 leave-one-day-out merge (5d95cde).
I did not write this code. Read-only, 2 workers, 2 model cases. My scripts and logs: /tmp/t127v2/ (synth.py, ctx.py, compat.log, tests.log, mock/, lowS_scratch/), not in the repo.

**Verdict: merge.** All four must-change items pass, backward compatibility holds at solver noise, the LOO sets are exact and every config in the
planned chain builds. Nothing blocks. Four small should-items at the end (one documentation gap on the H-PO x LOO edge case).

## (a) Diff
git diff codex/init...HEAD: 47 files, +3190/-42; 22 of them generated configs/loo/*.yaml. Read: day_cluster_covariance.py, profiles.py,
objective.py (n_resid), run_calibration.py (all fit.json writers, write_bands, plot_profiles, stage_final, readme), report.py, targets.py
(make_sets, co_excluded_cases, extra_set_cases), context.py, params.py (check_switches), fig_model_meas.py, merge_profiles.py, loo_chain.sh,
make_loo_configs.py, loo_summary.py, calibration.md section.

## (b) The four fixes
1. Jacobian row labels: PASS. `row_labels(targets, order)` emits NOx per case and CO only where use_co. My 3-case check with the CO-excluded case
   in the middle and the residual-table order differing from the targets order: labels and values match `lsq_fit.residual_vector` row by row
   (length 5). --reuse-jacobian path: jacobian.csv written by the fresh path carries `r`; the legacy fallback merges NOx rows plus CO rows of
   use_co cases only, one_to_one, and reproduces the vector exactly (checked).
2. Band width: PASS. `band_width(cfg, n_cal, n_resid)`: chi2 -> 1/n_resid, else 1/(2 n_cal). Synthetic: n_resid 5 -> 0.2; absent -> 1/6.
   n_resid is written by all three fit.json writers (stage_fit_lsq, stage_fit, stage_recover; lines 132/161/210) and by identify.json;
   write_bands, plot_profiles (now uses the same width) and merge_profiles all pass fit.get("n_resid"). hpo config: n_resid 120 (68 + 52), old configs 104.
3. Hold-out / README / figure: PASS. stage_final scores {sets + extra_sets}, so holdout.csv gets an H-PO row with CO scored and note
   "CO excluded from the loss (D37 B); in CAL for NOx"; CAL CO metrics (rms, median ratio, frac inside, n_clipped) use use_co cases only.
   Synthetic: CAL CO median ratio 1.0817 = sqrt(1.3 x 0.9) over the two use_co cases, H-PO CO ratio 8.0, n_clipped_co 0 vs 1.
   final_figure labels H-PO last, so those cases are drawn red. fig_model_meas: numbers_table CAL CO n = 2 of 3, H-PO row present;
   plot_label("CAL;H-PO") = H-PO. README text adds the D37 B sentence when cal_extra_sets is set.
4. Tests: PASS. tests/test_network_stage_b_phase3.py + tests/test_calibration.py: 48 passed, 2 failed in 459 s. The 2 failures are the known
   fixture issue from pass 1 (test_merge_profiles*, fixtures write fit.json without n_cal; KeyError in merge_profiles), unchanged, not a
   regression. New tests cover band width, n_resid, row labels, the H-PO hold-out row, check_switches and 1-case switch runs (sat, spilot) with
   mass conservation and closure keys (pass-1 should-items done; header copy-paste fixed; config-time guard added and every chain config passes it).

## (c) Backward compatibility on the merged code: PASS
calibration_stageb_e1_lowS.yaml at theta* of 2026-12-13_stageb_e1_lowS, cases 15 and 16, 2 workers, vs residuals_cal_fit.csv:
max rel diff EI_NOx 1.4e-9, EI_CO 2.6e-9, r_nox 1.4e-8, r_co 4.0e-9; 2-case J 3.21651972 vs 3.21651974; vector length 4. residual_table now
always carries use_co (all True for old configs), which leaves J and the vector unchanged.
merge_profiles.py on a scratch copy of the lowS fit.json (no n_resid) + profiles_full/: width 0.0096154 = 1/104, kappa_d band 3.153e-4 to 6.739e-4,
S_589 < 0.002 to 0.04287, identical to the stored profiles_full_bands.csv.

## (d) Leave-one-day-out: PASS (one documentation gap)
- make_context on all 22 LOO configs: H-DAY holds only cases of the named day and CAL none; rmfix_2026-10-22 gives CAL 40, H-DAY 12;
  H-DAY sizes over the 11 days sum to 52 (7+4+4+2+5+3+3+4+1+7+12). LOO configs differ from the base only in header, cal_exclude_days, start,
  one explicit start, jacobian_check false and out_root (yaml anchor on start is fine for safe_load).
- Order in make_sets: lean, then H-P20, then H-DAY (from CAL only), then cal_extra_sets. Edge case: under cal_extra_sets: [H-PO], the H-PO
  cases of the excluded day are NOT moved to H-DAY; they enter CAL (NOx) and leak that day into the refit. No LOO config uses cal_extra_sets,
  so it is latent. It is stated in the merge commit message only, not in calibration.md and not guarded. Should-fix (see below).
- loo_chain.sh: `zsh -n` OK, executable. nullglob set, ${${CFG:t:r}#${TAG}_} yields the day, paths quoted where they matter. Gate keys exist in
  the real rmfix fit.json (ends[0].finished, ends[0].converged_xtol_sigma, cliff.cliff_bounded). Mocked fit.json: good -> final; not converged,
  cliff_bounded, unfinished -> stop; cliff missing -> final. A single start always gives starts_agree False (len(fin) >= 2 required), so
  run_calibration_chain stops before final with exit 1 and loo_chain runs final + readme itself, as designed.
- loo_summary.py --tag rmfix with no LOO fits: clean exit "no finished runs in .../loo_rmfix", no traceback, nothing written.

## (e) Chain order (D37 B hpo, sat, spilot, LOO rmfix, LOO baseline): PASS
make_context succeeds for calibration_stageb_e1_hpo/sat/spilot/rmfix and all configs/loo/*.yaml (incl. check_switches against their networks).
hpo: CAL 68, no H-PO key, extra_sets H-PO 16, n_resid 120. day_cluster_covariance on the hpo run now labels 120 rows (fix 1).

## Should (not blocking)
1. Document (calibration.md LOO section) or guard in make_sets: cal_exclude_days together with cal_extra_sets leaves the H-PO cases of the
   excluded day in CAL. Simplest guard: drop excluded-day cases from the extra set too, or raise when both keys are set.
2. holdout.csv CAL row: `n` counts all CAL cases while the CO columns cover use_co only; add n_co (or say so in the note).
3. loo_chain.sh runs final/readme after run_calibration_chain (and its caffeinate) has exited; wrap the loop in `caffeinate -i -w $$ &`.
   It also uses .venv/bin/python relative to the repo root, so launch it from the main checkout (worktrees have no .venv).
4. No unit test for cal_exclude_days / H-DAY in make_sets; fix the test_merge_profiles fixtures (add n_cal) so the suite is green.
