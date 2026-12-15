# T127 verifier report (branch agent-t127-2026-12-15 @ c77bc9d), 2026-12-15

Scope: D37 (B) and D39 switches. I did not write this code. Read-only, 2 workers, 4 model cases, plus the two test files.
Scripts and logs of my own runs: /tmp/t127v/check.py, compat.log, hpo.log (not in the repo).

**Verdict: do not merge yet.** The model-side switches (items 1-3, 5) are sound. The D37 (B) loss change (item 4) is right
inside the objective, but three downstream consumers still assume "two residuals per CAL case" and one of them breaks the
planned chain. Fixes are small.

## 1. Backward compatibility: PASS
calibration_stageb_e1_lowS.yaml at theta* of 2026-12-13_stageb_e1_lowS/fit.json, my own runner (ModelRunner, 2 workers,
fit cells), cases 15 and 16 vs residuals_cal_fit.csv of that run:
- EI_NOx max rel diff 1.7e-8, EI_CO 5.4e-9, r_co 8.5e-9, r_nox 7.1e-7 (r_nox of case 15 is only 0.117, so absolute diff ~1e-7).
- 2-case J 3.2165197282 vs 3.2165197382 from the reference rows. Residual vector length 4. use_co column absent from targets.
Solver noise level. The ParamSet theta order follows the `free` list, not the FreeParameters field order, so inserting
f_max/tau_d/S_pilot before kappa_d in the dataclass changes nothing for old configs (no positional FreeParameters use found).

## 2. Saturating share: PASS (one remark)
stoich_fraction: f = min(1, f_max * -expm1(-sp/tau_d)), sp = softplus_5K(T - 366) via effective_s, the same as the linear form.
Limits: f(366) = f_max (1 - exp(-5 ln2/tau_d)) (small, the same smoothing as linear: not exactly 0, documented); f -> f_max for
T >> tau_d (test: f(2000) = 0.13). kappa_d inert under saturating (tested), f_max/tau_d inert under linear (code path + my reading
of the coder's run test). e1_f_589K, e1_falsified and the presence test of the closure keys follow e1_shape. ParamSet: f_max/tau_d
are FreeParameters fields, kind free, config bounds 0-0.6 and 20-600 K.
Remark: with f_max <= 0.6 the falsifier f(589 K) > 0.6 can never fire under saturating, so e1_falsified is uninformative there;
report "f_max at the upper bound" instead (not a merge blocker; say it in the README of the sat run).

## 3. Separate pilot unmixedness: PASS
solve_mass_flows: after the S law, `if pilot_unmixedness == "separate" and sc.name != "main": s_val = S_pilot` (raises if None).
Sections of crn_stage_b_lowfloor_spilot.yaml are exactly pilot_primary, pilot_secondary, main, so "!= main" = the two pilots.
s_val feeds bank_bins / bank_bins_split and z_ext, so the GH nodes use S_pilot; no other S evaluation in network.py
(grep params.S0/S1: only the law lines). No floor (raw S_pilot), lower bound 0.02, documented in spec 2.6. Conservation: S only
shapes the bins; air weights are exact and fuel is conserved (rescaled if the phi floor clips) for any S, independent of the switch.
Default "shared" leaves the code path untouched. Not tested by a model run with the switch on (coder's run test covers the switches
off only); recommended but not blocking.

## 4. cal_extra_sets / cal_extra_sets_species: FAIL (objective correct, downstream consumers not)
Correct (measured on the hpo config, no model needed for sets; 2 model cases for the residuals):
- Sets: CAL 68 (52 + 16), no H-PO key, H-P20 = 5, identical to lowS. The 16 use_co = False cases are exactly the added cases.
- Cases 15 (CAL) + 445 (H-PO): residual vector length 3 = [r_nox15, r_co15, r_nox445]; J = (sum rho_nox + rho_co[use_co]) / 3
  matches by hand (6.6584); n_clipped = 2 (case-445 NOx + case-15 CO; case-445 CO, r = 10.55, not counted). So for 68 cases:
  length 2 x 52 + 16 = 120, J = (sum rho_nox over 68 + sum rho_co over 52) / 120.
- identify / fit / final / readme and run_profiles, day_cluster_covariance all build Objective from ctx.targets of make_context,
  which carries use_co, so the objective is honoured everywhere.
Broken or misleading:
- **A. scripts/day_cluster_covariance.py (non-reuse path), blocking for the chain:** case = np.repeat(order, 2), species = tile(NOx, CO)
  assume 2 rows per case; with use_co the vector has 120 rows, so `assert len(case) == len(r) == J.shape[0]` fails (136 vs 120).
  The reuse path reads the jacobian.csv this same script writes, so it inherits the issue. The lowS run has an uncertainty/ folder,
  so this step is in the chain; it will crash on the hpo run. Fix: build case/species with the same use_co mask as residual_vector.
- **B. Profile band width (profiles.band_width, merge_profiles, run_calibration plot):** "chi2" gives delta J = 1/(2 n_cal) with
  n_cal = 68 -> 1/136, but J now divides by 120 residual terms, so delta chi2 = 1 is delta J = 1/120. Bands ~12 % too narrow in J
  (~6 % in the parameter interval). Fix: store and use the number of residual terms (n_terms = 120, i.e. pass n_terms/2 = 60).
- **C. Hold-out table / figure (stage_final, report.holdout_table, final_figure):** H-PO is popped from the sets, so holdout.csv has
  no H-PO row and H-PO CO is neither scored as a hold-out metric nor stated as excluded. Worse, the CAL row's rms_r_co,
  median_ratio_co, frac_inside_co and n_clipped_co now include the 16 excluded pilot-only CO residuals (r_co ~ 10 each), so the CAL CO
  metrics are badly inflated, and the figure colours H-PO as CAL. Fix: compute CAL CO metrics over use_co only, and keep an
  "H-PO (in CAL for NOx)" row with its CO scored and a note "CO excluded from the loss (D37 B)"; same in the README text.
- D. folds.py (fold_rows rms_r_co over r_co_raw of all test cases): would include excluded CO if a fold tested H-PO cases.
  make_folds builds folds from t on its own; not in the planned D37 (B) chain as far as I can see. Low priority, note only.
- Note: co_excluded_cases re-selects "Jet A & pilot_only" from t rather than reading sets["H-PO"]; equal today (checked), but a
  coupling to keep in mind if H-PO's definition changes.
Science heads-up (not a code fault): at the lowS theta*, H-PO case 445 has r_nox = +4.68 (model 11.09). If that is typical, the 16
pilot-only NOx residuals sit on the Huber linear branch and will pull the fit hard; expect a large J jump vs lowS.

## 5. Configs: PASS (cosmetic header fix)
Diffs against calibration_stageb_e1_lowS.yaml: only the header, the intended keys (cal_extra_sets(_species) / network_config /
free entries), start and starts (warm; new LHS seeds). Starts lengths and order match `free` (5, 6, 6). Bounds sane. Network yamls
differ from crn_stage_b_lowfloor.yaml only by one header line and the one switch line; stoich_main stays enabled.
Cosmetic: the sat header line "[Guess] the f_max, tau_d, S_pilot start values" mentions S_pilot (not in that config) and the
spilot header mentions f_max/tau_d (copy-paste). Unguarded case: S_pilot free with pilot_unmixedness shared (or f_max/tau_d free with
linear) would be a silently inert parameter; the identify condition check would catch it, a config-time guard would be cleaner.

## 6. Tests: PASS for the branch
- tests/test_network_stage_b_phase3.py: 12 passed (incl. the 4 new T127 tests), 334 s.
- tests/test_calibration.py: 32 passed, 2 failed (test_merge_profiles, test_merge_profiles_handles_u9_names), KeyError 'n_cal'.
  scripts/merge_profiles.py is identical on MAIN and the branch and reads fit["n_cal"]; every real fit.json under
  data/processed/calibration/ (2026-12-08 ... 2026-12-14) has n_cal. The failure is in the test fixtures (they write fit.json without
  n_cal), not in the script; not a problem for the chain. Fix the fixtures separately. But see 4B: n_cal is the wrong count for hpo.

## Must change before merge
1. day_cluster_covariance.py: case/species row labels from the use_co mask (4A).
2. Profile band: use the residual-term count, not n_cal, when use_co drops terms (4B); write it to fit.json.
3. holdout/README/figure: CAL CO metrics over use_co only; keep H-PO visible with CO scored and labelled excluded (4C).
4. Add a test for 1-3 (e.g. synthetic residual table with use_co False through the covariance labelling and holdout_table).
Should (not blocking): one 1-case run with pilot_unmixedness separate and one with e1_shape saturating checking closure keys and
conservation; header copy-paste fix; config-time guard for inert switch parameters; README note that e1_falsified is moot under
saturating with f_max <= 0.6.

The sat and spilot configs do not touch use_co and could be chained now if needed; the hpo chain waits for fixes 1-3.
