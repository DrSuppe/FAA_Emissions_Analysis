# Spec: screening, calibration and hold-out (architect, 2026-12-08; plan unit U6)

Status: **implemented on branch worktree-agent-ab775d71c73f6650c; first fit unconverged (D21 re-fit pending); verifier PASS WITH FINDINGS 2026-12-08 (S1-S3 fixed before merge, N1-N6 noted)**. Was: draft, ready for a coder once U4b is merged (it adds `r_back_main` and the new zone-volume defaults;
section 4 lists the parameter set with it). Implements D5 (Morris screening plus profile bounds for the
December draft; Bayesian posterior on a surrogate for the journal version), D10 (calibrate on Jet A
pilot-and-main at two fuel-temperature levels; predict the rest without refitting; leave-one-fuel-out and
leave-one-temperature-out folds), D6 (measured EI on the carbon-balance basis from U3), and the parameter table
of `crn_stage_a.md` section 5 as amended in sections 12-14.

## 1. Goal and definition of done

Rank the model's inputs by their influence on the two observables (Morris), fit the four global parameters
(S0, S1, q, L_e) on the calibration set, and test the fitted model without refitting on the hold-out sets, with
bounds on each parameter. Done means: `morris.csv` and its figure; `fit.json` with a converged optimum;
`holdout.csv` with the pass band per set; conditional profile bounds for the four parameters on the laptop and
the cluster job files for the full profiles and the folds, dry-run tested; the calibrated measured-vs-model
figure; a `docs/findings.md` row stating which parameters are pinned and which sit at a range limit (D5).

## 2. Observables, targets, residuals

- **Measured**: `ei_nox_g_kg` and `ei_co_g_kg` on the carbon-balance basis from the U3 run folder
  (`data/processed/emissions/<run>/emissions_cases.csv`, joined on `case`; the run hash is recorded). Never the
  sheet's EI (F5, F6). Measured phi is `phi_metered`; fuel temperature `t_fuel_avg_k`; mode from the fuel flows.
- **Model**: `EI_NOx_model`, `EI_CO_model` from `run_crn_cases.py` at 10 cells per segment for screening and
  fitting (10 vs 20: NO 0.2 %, CO 3.8 %, spec 12.1) and 20 cells for the final reported run.
- **Replicate scatter (S-O2)**: cases on the same day, same mode, |delta phi_metered| <= 0.01, |delta T_fuel| <=
  10 K, |delta P4| <= 0.3 bar form a replicate group (rule as implemented and verified 2026-12-08: greedy complete linkage inside one day and mode, cases visited in (phi, T_fuel, case) order, a case joins a group only if it is within tolerance of every member, bounds inclusive; single linkage would give 19 groups and pooled 0.030 / 0.077, still below the floors); sigma_ln per observable = the pooled standard deviation of
  ln EI within groups of >= 2, floored at 0.05 for NOx and 0.10 for CO [Guess floors: FTIR window std and
  carbon-balance scatter; the pooled values replace them when larger]. Pass band for a hold-out set = 2 sigma_ln.
- **Residual** r_i = ln(EI_model,i / EI_meas,i) / sigma_ln, clipped at |r| <= 4 so that one structural outlier
  cannot steer the fit (clipping count reported). Objective J(theta) = mean over the calibration cases of
  (r_NOx^2 + r_CO^2) / 2.

## 2b. Model-form term in the fit weights (D21 option b; prepared 2026-12-09, off by default)

- Config key `sigma_model: {nox: 0.0, co: 0.0}` (ln units). The fit weight per observable is
  sigma_fit = sqrt(sigma_ln^2 + sigma_model^2), where sigma_ln is the replicate scatter with its floor (section 2).
  Residuals, clipping and J use sigma_fit. With the default 0.0 nothing changes (the first fit is reproduced).
- The hold-out statement keeps the measurement's own band: `holdout.csv` reports the fraction inside 2 sigma_ln
  (unchanged), and additionally the fraction inside a factor 2, and records sigma_fit per observable in a column.
- `fit.json` records sigma_ln, sigma_model and sigma_fit. The README states which weights were used.
- The D21 re-fit configuration `configs/calibration_d21.yaml` differs from `configs/calibration.yaml` only in:
  `sigma_model: {nox: 0.2, co: 0.2}`; `free` S1 range [-5.0e-3, 2.0e-3]; `start` = theta* of the first fit
  (0.353, -0.002, 2.289, 0.524); it is used only after the user decides D21. Run:
  `OMP_NUM_THREADS=1 .venv/bin/python scripts/run_calibration.py --config configs/calibration_d21.yaml --out data/processed/calibration/<date>_<hash>_d21 --stage fit --max-hours 12`
  (then profiles, final, readme, each WITH the same --config: without it make_context falls back to calibration.yaml).
  `scripts/run_calibration_chain.sh <out> <config> [hours]` runs the four stages in order, skipping existing outputs,
  under caffeinate; `compute_control.sh` can pause and resume it. The 10-input Morris run is not repeated; the
  11-input re-screen with a_pilot is section 5b.

## 2c. Loss function (D21 decided 2026-12-09 = option B; task T70; implemented 2026-12-09, branch worktree-agent-af482907be9562076)

- Config key `loss: {kind: clip | huber, delta: 2.0, r_fail: 4.0}`. An absent key means `{kind: clip}` with the
  existing `clip` value, and reproduces today's objective bit-identically (regression test on the toy table).
- `clip` (today): rho(r) = min(|r|, clip)^2; a failed or non-positive model value has r = +clip.
- `huber`: rho(r) = r^2 for |r| <= delta, and 2 delta |r| - delta^2 for |r| > delta (continuous with a continuous
  first derivative at delta; inside delta identical to the clip objective, so J values compare across the two losses
  where the model fits). delta is in units of sigma_fit; D21 fixes delta = 2.0. A failed or non-positive model
  value is assigned r = r_fail (default 4.0, the old clip magnitude) and counted as failed.
  J = mean over the calibration cases of (rho(r_NOx) + rho(r_CO)) / 2.
- Why Huber: the hard clip makes J flat beyond the clip, so a badly missed case exerts no pull at all; plain least
  squares lets the pull grow with the miss (r^2), so one unrepresentable case dominates. Huber grows linearly beyond
  delta, so every case keeps a constant, bounded pull. Huber, P.J. (1964), Robust estimation of a location
  parameter, Ann. Math. Statist. 35(1) 73-101, doi:10.1214/aoms/1177703732 [High: standard reference, recalled].
- Residual table: `r_<key>_raw` unchanged; `r_<key>` is the residual that enters J (clip: clipped; huber: equal to
  raw, nothing is cut off); new column `rho_<key>`; `clipped_<key>` keeps its name and under huber means
  "|r_raw| > delta or failed" (the linear branch), which `n_clipped`, `holdout.csv` and the README then report as
  "beyond delta". `fit.json`, `final_run.json` and the README state the loss kind, delta and r_fail; the README
  sentence on clipping is written per loss kind.
- Unchanged: hold-out bands (2 sigma_ln and factor 2 do not use the loss); the conditional-profile band (J within one
  unit of its minimum) keeps its definition, and its "one typical case shifted by one sigma_fit" reading holds inside
  delta; `fit.py`, `profiles.py`, the network.
- `configs/calibration_d21.yaml` gains `loss: {kind: huber, delta: 2.0, r_fail: 4.0}`; the test that counts the keys
  in which the D21 config differs from `calibration.yaml` moves from three to four.

## 3. Sets (D10)

Fuel-temperature levels: nearest of {366, 478, 589} K within +/- 30 K, else `off_level` (reported, excluded
from level-based sets). Mode: pilot_only if main fuel = 0.

| Set | Definition | Use |
|---|---|---|
| CAL | Jet A, pilot_and_main, levels 366 and 589 K, both eras | fit |
| H-T | Jet A, pilot_and_main, level 478 K | hold-out: temperature interpolation |
| H-HEFA | HEFA, pilot_and_main (needs D7 surrogate; until then runs on the Jet A mechanism and is reported as such) | hold-out: fuel transfer |
| H-GS190 | GS190, pilot_and_main (same caveat) | hold-out: fuel transfer |
| H-PO | Jet A, pilot_only | hold-out: mode transfer; CO reported as a bound only (spec crn 13.4) |
| H-ERA | Jet A 2026 vs 2025 at matched conditions | era check (F6) |

Folds (D10): leave-one-fuel-out over {Jet A, HEFA, GS190} with pilot_and_main cases, and leave-one-level-out over
{366, 478, 589} K for Jet A pilot_and_main: refit on the rest, predict the left-out, report RMS r and the median
ratio. Invariant: CAL and every hold-out set are disjoint by case id (asserted).

## 3b. Calibration phi floor and the H-LEAN set (D21 second ruling 2026-12-09 = option D; task T72; implemented 2026-12-09, branch worktree-agent-a4627f6514fe565df)

- Why: T65 (crn_stage_a.md 16) showed that one film entrainment length cannot serve the lean branch and the nominal
  branch together; the lean pilot-and-main cases are a structural model limit, not a parametric one. They leave the
  calibration and are reported as a prediction. The floor sits where the first fit's CO ratio stops being structurally
  high: 0.410-0.419 still 4-10x, from 0.424 upward within a factor 2 bar one case (residuals_final.csv of run
  2026-12-08_c1fc4e6). Hence 0.42, not the 0.45 named in the D21 option text.
- Config key `cal_phi_min: 0.42` (absent = no floor, sets bit-identical to today). Rule: a pilot_and_main case with
  `phi_metered < cal_phi_min` (strict) is **lean**. Pilot-only cases are untouched (they have their own set H-PO).
- Sets: lean cases are removed from CAL, H-T, H-HEFA and H-GS190 and form the new set **H-LEAN** (all fuels, all
  levels including off_level). H-ERA is unchanged (era pairs are matched on phi, both members lean or both not; it
  overlaps CAL by construction anyway). Disjointness is asserted as before, H-LEAN included.
  With the floor: CAL 57 of 77 cases (20 lean leave, all Jet A); H-LEAN about 43 pilot-and-main cases over all fuels.
- Folds: `make_folds` takes the same floor; lean cases are excluded from every fold's train AND test set (the folds
  test the calibration claim, which is phi >= 0.42).
- Reporting: `holdout.csv` gains the H-LEAN rows like any other set (fraction inside 2 sigma_ln, inside a factor 2,
  rms_r, median ratio), with note "prediction outside the calibration range; model limit (crn 16)". The README names
  the floor, the CAL count, and states that H-LEAN is a prediction and a model limit. `fit.json` / `final_run.json`
  record `cal_phi_min`. The calibrated model-vs-measured figure colours H-LEAN (tab:purple).
- The sets table in section 3 reads, with the floor: CAL = Jet A, pilot_and_main, levels 366 and 589 K, phi >= 0.42;
  hold-outs likewise phi >= 0.42; H-LEAN = pilot_and_main, phi < 0.42, all fuels.
- `configs/calibration_d21.yaml` gains `cal_phi_min: 0.42` (then five keys differ from `calibration.yaml`;
  the key-count test moves to five). `configs/calibration.yaml` is not edited.
- Tests (toy table in test_calibration.py): absent key = today's sets exactly; with a floor placed between two toy
  phi values the lean case moves from CAL (or a hold-out) to H-LEAN, every set stays disjoint, folds contain no lean
  case; a pilot_only case below the floor stays in H-PO.

## 4. Parameters and ranges

| Parameter | Class | Range for Morris | Fitted? | Source of the range |
|---|---|---|---|---|
| S0 | free | 0 to 0.5 | yes | prior (crn 5) |
| S1 | free | -2e-3 to +2e-3 per K | yes | sign from OH* wing shift; magnitude [Guess] |
| q | free | 0 to 3 | yes | prior (crn 5) |
| L_e | free | 0.1 to 2 m | yes | L_e scan (crn 12.1) |
| r_p | flow-field | 0.2 to 0.8 | no | crn 11 scan, scout T46 |
| r_m | flow-field | 0 to 0.2 | no | crn 11 scan |
| r_back_main | flow-field | 0 to 1 | no | crn 14.1 |
| flame_zone_fraction_of_window | flow-field | 0.2 to 0.8 | no | crn 14.2 |
| R share of the flame zone | flow-field | 0.1 to 0.5 | no | crn 14.2 (PP, PS, M renormalised, PP <= M) |
| T_wall window / metal | hardware | 700-1100 K / 450-800 K | no | [Guess] |
| n_cells | numerics | 10 vs 20 | no | convergence check only |

Any flow-field input that ranks above a free parameter in Morris (mu* on NOx or CO) is named in the paper as an
input the results depend on, with its range; it is not fitted (4 free parameters, D9).

## 4b. Free-parameter set v2 (D28 = B, 2026-12-10; task U9 / T81)

- Why: the 11-input Morris (F12) ranks every fitted parameter below the five flow-field and split inputs for NOx, and
  the D21/D27 fits leave q and S1 unidentified (D27). The fit should act on the inputs the observables answer to.
- Config: entries of `free` carry `kind: free` (a network FreeParameters field: S0, S1, q, L_e) or `kind: override`
  (any key `apply_overrides` accepts: r_p, r_m, r_back_main, flame_zone_fraction_of_window, R_share, t_wall_u,
  a_pilot); absent `kind` means `free` (today's configs are unchanged). A `fixed:` map gives the value of every
  FreeParameters field that is not in `free`; it is an error to leave one unspecified. theta is the `free` list in order.
- Mapping: one function (the Morris mapping in `morris_setup.py` already does this for unit-box points) splits theta
  into the FreeParameters and the override dict; the model runner is called as `run(theta_free, case_ids, n_cells,
  overrides)`. Objective, restart check, profiles, folds, the final run and the hold-out use the same mapping, so no
  stage can silently fall back to the four network parameters.
- Records: fit.json and final_run.json carry `free` (name, kind, low, high) and `fixed`; the README names the set in
  its first lines; profiles run over every free parameter; `at_limit` covers them all.
- `configs/calibration_u9.yaml` = `calibration_d27.yaml` with: free = S0 [0, 0.5], L_e [0.1, 2.0], r_m [0.0, 0.3],
  flame_zone_fraction_of_window [0.2, 0.8]; fixed = {q: <D27 theta*>, S1: <D27 theta*>} (placeholders = the D21
  values 3.0 and -0.00172 until the D27 run reports; the architect fills them before the run); start = S0 0.40,
  L_e 0.52, r_m 0.05, flame_zone_fraction_of_window 0.4 (the network defaults for the two new ones); the Morris
  block, loss, sigma_model, cal_phi_min and 9 profile points as in d27. Run folder data/processed/calibration/<date>_u9
  via the chain script.
- Tests (toy): (1) a config whose `free` list is the four network parameters and no `fixed` gives bit-identical
  Objective calls to today (the injected runner receives no overrides); (2) a config with one override parameter: the
  injected runner receives the override under its name with the theta value and the FreeParameters built from
  `fixed`; (3) a missing `fixed` entry raises with a clear message; (4) profiles/folds/final use the mapping (a
  recorded-call test on the injected runner).
- Acceptance: the chain runs end to end on the u9 config; verifier recomputes J; the profiles give bands for the four
  free parameters; the README's identifiability paragraph states which of the nine candidate levers (S0, S1, q, L_e, r_p, r_m, r_back_main, flame-zone fraction, a_pilot) are fitted,
  fixed, or [Guess] with Morris ranks.

## 4c. Per-fuel-temperature-level fits of the zone inputs (D29 = C, 2026-12-10; task T86)

- Question: does the fitted zone split / recirculation move with fuel temperature? If the network needs a different
  r_m or flame-zone fraction at 366 K than at 589 K to match NOx, the fuel-temperature NOx rise is carried by where
  the fuel burns, which the four-parameter set cannot express (F13).
- Config key `cal_levels: ["366"]` (or `["589"]`): CAL is restricted to the Jet A pilot-and-main cases of the listed
  levels (default: both, as today, bit-identical). Everything else as the U9 config (free S0, L_e, r_m,
  flame_zone_fraction_of_window; q and S1 fixed at the D27 values; Huber; phi floor 0.42).
- Runs: `calibration_u9_366.yaml` and `calibration_u9_589.yaml` after the U9 run on both levels, each about 1-2 h
  (about 30 cases), each with profiles on the four parameters. The hold-outs are reported as usual, plus the other
  level as a prediction (reported in holdout.csv under its set name).
- Reading: the two theta* with their bands side by side; a level difference larger than both bands in r_m or the
  flame-zone fraction is the quantitative handle on the mechanism; no difference means the mechanism is not in the
  zone inputs either, and the paper says so.
- Code: one key in make_sets (filter CAL by level), recorded in fit.json; test on the toy table.

## 5. Morris screening

`sensitivity/morris.py` (Morris 1991; r = 10 trajectories, p = 4 levels, k = 10 inputs = 110 evaluations) on a
fixed screening subset of 20 cases (12 Jet A pilot_and_main spread over phi and T_fuel as in `scan_stage_a.py`,
4 HEFA, 4 pilot_only), 10 cells, 8 workers: about 110 x 20 x 6 s / 8 = 28 min. Outputs per observable (median
ln NOx ratio, median ln CO ratio, T_sample, fraction of cases where M3 ignites): mu*, sigma, rank; `morris.csv`,
`morris.png` (mu* vs sigma per observable). Seed fixed; the trajectories are written so a re-run is identical.

## 5b. Morris re-screen with the pilot air share (D22 decided 2026-12-09 = option B; task T71)

Status: implemented 2026-12-09, branch worktree-agent-a5a838f0ea09f0b5b (code and unit test; Morris run pending).

- New override key `a_pilot` in `calibration/overrides.py`: sets `cfg.a_pilot = v` and, for every section whose
  `air_fraction` is not None (today only `main`), `air_fraction = 1 - v`, so pilot plus main air stays the whole air
  (invariant); pilot sections stay None (D19 proportional split). The sheet check in `build_case_inputs` (a_pilot
  against the sheet-implied value) is a guard against a stale config and is meaningless for a what-if: when
  `a_pilot` is among the overrides, `run_crn_cases.py` calls `build_case_inputs` with `tol=float("inf")`. The override values of every Morris
  evaluation are recorded in `morris_runs.csv` (one column per input), not in `run.json` (verifier 2026-12-09). Unit test: override 0.15 gives a_pilot 0.15, main 0.85,
  pilot sections None, every other field unchanged; no override = config unchanged (bit-identical).
- `configs/calibration_d21.yaml` Morris inputs gain `{name: a_pilot, kind: override, low: 0.10898, high: 0.16347}`
  (0.13622 x 0.8 and x 1.2); 11 inputs, r = 10 trajectories, p = 4 levels: 120 evaluations; the 20-case screening
  subset and the seed stay as in section 5 so the ranks compare with F8 (the subset keeps its lean cases for that
  reason; the floor of 3b is a calibration-set rule, not a screening rule). `configs/calibration.yaml` is not edited.
- Run: `OMP_NUM_THREADS=1 .venv/bin/python scripts/run_morris.py --config configs/calibration_d21.yaml --out
  data/processed/calibration/<date>_d21 --workers 8` (about 25 min at the T61 speed) into the same run folder as the
  D21 fit, so the README's Morris table shows the 11-input ranks. Result: a_pilot's mu* and rank per observable into
  `docs/findings.md` as a new row (F8 stays as the 10-input record) and the paper's inputs-the-result-depends-on
  sentence (D22).

## 6. Fit

Nelder-Mead (scipy.optimize.minimize, xatol 1e-3 in scaled units, fatol 1e-3, maxfev 300) on theta = (S0, S1, q,
L_e) in a scaled unit box, flow-field inputs at the section-14 defaults, starting from (0.2, 0, 1, 0.35). One J
evaluation = the CAL set at 10 cells on 8 workers (about n_CAL x 6 s / 8; CAL is of order 40-60 cases, so 30-45 s);
a fit of 150-300 evaluations takes 1.5-4 h on the laptop. **Measured 2026-12-08 (T59): one case costs about 21 s CPU at 10 cells (half in the coupled bank solve at RTOL 1e-9 / ATOL 1e-15, the rest in per-cell Cantera object construction), one CAL evaluation 280 s, so 300 evaluations would take 23 h; the first fit ran under a 4 h cap (about 52 evaluations) and is reported as unconverged; T61 holds the speed levers before the re-fit.** Ruling 2026-12-09: the T61 object reuse is accepted with a regression criterion of 1e-8 relative on EI, T_sample, T_M3 and mole fractions (the bank solve's own rtol is 1e-9); the bank solve runs at rtol 1e-7 / atol 1e-12 for screening, fit and profiles (max change in ln EI 6.5e-8 on the 20-case subset, no ignition flip, one third less CPU) and at 1e-9 / 1e-15 for the reported final run; both settings are stated in `run.json`. Every evaluation appends `eval n J=... theta=[...]
t=...s` to `fit.log` (the Compute tab parses it). Convergence: J change below 1e-3 over the last 20 evaluations
and the simplex inside the tolerance; a restart from the best point confirms it. `fit.json`: theta, J, number of
evaluations, clipped-residual count, wall time, code and config hashes, U3 run hash, case ids of CAL.

## 7. Bounds (D5)

- **Conditional profiles (laptop)**: for each free parameter, 7 points over its range with the other three held at
  the optimum; J(theta_k); the bound is the interval where J <= J_min + 1 (one unit of the mean squared scaled
  residual, i.e. the parameter shift that moves the typical residual by one sigma) [convention stated in the
  README; it is a profile-likelihood-style band, not a posterior]. About 28 evaluations.
- **Full profiles (cluster job)**: the same 7 points with the other three re-optimised (Nelder-Mead, maxfev 100):
  about 4 x 7 x 100 evaluations, 25-40 h of laptop time, so `scripts/run_profiles.py --param S0 --point 3` runs
  one point per job; `jobs/profiles.sh` writes the 28 job lines (SLURM array or GNU parallel); `--dry-run` checks
  the arguments. Results merge with `scripts/merge_profiles.py`.
- **Folds (cluster job)**: `scripts/run_folds.py --fold leave_out=HEFA` etc.; 5 refits; same job mechanism.
- A parameter whose band reaches a range limit is reported as "at the limit" (D5), never as a value.

## 7b. Target set bookkeeping (verifier 2026-12-08, finding S1)

The targets are the U3 cases that cases.csv flags `has_ftir` and that have a fuel temperature. Five U3 cases with valid carbon-balance EI are not flagged (295, 297 GS190 pilot-and-main at 589 K; 449 whose PRN date disagrees with the test date; 615, 623) and four config-1 cases (5-8) lack a fuel temperature, so the final run has 252 of 256 cases and H-GS190 has 28 instead of 30. Both drop lists are written to `fit.json` and the README; whether the five belong in the targets is T63, to be decided before the re-fit (D21).

## 8. Outputs

`data/processed/calibration/<date>_<hash>/`: `morris.csv`, `morris.png`, `fit.log`, `fit.json`,
`holdout.csv` (set, n, RMS r, median ratio, fraction inside the band, for NOx and CO), `profiles_conditional.csv`
and `.png`, `folds.csv` (when run), `model_vs_measured_calibrated.png` (20-cell final run on all 256 cases at
theta*, colour by set), `README.md` with the reading and the run times, `run.json`. A `docs/findings.md` row and
a dashboard card on merge.

## 9. Files and interfaces

- `src/faa_emissions_analysis/calibration/targets.py` (join U3 output and cases, levels, modes, replicate
  groups, sigma_ln, sets), `objective.py` (residuals, clipping, J; takes a `run_cases(theta, case_ids,
  n_cells) -> DataFrame` callable so tests can inject a synthetic model), `fit.py` (Nelder-Mead wrapper, log,
  restart), `profiles.py`, `folds.py`, `morris_setup.py` (ParameterSpec list from `configs/calibration.yaml`).
- `scripts/run_morris.py`, `run_calibration.py`, `run_profiles.py`, `run_folds.py`, `merge_profiles.py`;
  `jobs/profiles.sh`, `jobs/folds.sh` generated by `--write-jobs`.
- `configs/calibration.yaml`: ranges, floors, level centres and tolerance, replicate tolerances, screening
  subset rule, cells, workers, U3 run folder.
- Model access through `run_crn_cases.py`'s Python entry (`run_many(case_ids, params, cfg, n_cells, workers)`);
  the coder adds that entry if it does not exist, without changing the CLI.
- `tests/test_calibration.py`: targets (levels, modes, replicate sigma on a toy table; set disjointness);
  objective invariant to case order and to a permutation of NOx/CO columns; clipping counted; Nelder-Mead
  recovers a planted optimum of a synthetic quadratic "model" within 1e-2; conditional profile band on a quadratic
  equals the analytic +/- sqrt(1/curvature); Morris on a known additive function ranks the inputs correctly;
  job-file writer and `--dry-run`; determinism of `morris.csv` with the fixed seed.

## 10. Invariants

1. No per-case parameter anywhere; theta has four entries.
2. Measured targets come from the U3 run folder named in the config; the sheet's EI columns are never read.
3. CAL and the hold-out sets are disjoint by case id; the folds' train and test sets are disjoint.
4. Every evaluation is logged with theta and J; the fit is reproducible from the log's best point.
5. Model runs at 10 cells for screening and fitting and 20 cells for the reported final run, both stated.
6. Range limits are never silently clipped: a parameter at a limit is flagged in `fit.json` and the README.

## 11. Acceptance

Morris table and figure; fit converged per section 6 with the restart agreeing within tolerance; `holdout.csv`
for all sets; conditional profiles with bands or "at the limit"; job files written and dry-run tested; the
calibrated figure; tests green; README states the fraction of hold-out cases inside the band per set.

Roles: architect owns this spec; coder (Sonnet, worktree, ~30 turns) implements sections 5-9 and runs Morris,
the fit and the conditional profiles on the laptop (the fit may run overnight; the Compute tab shows it);
verifier (Opus) checks sections 2-3 and 10 by measurement, re-derives J on two cases by hand, and reads the
Morris ranking against the scan results of `crn_stage_a.md` sections 11-12; no merge without the pass. The
cluster jobs are the user's to launch (D5).

## Leave-one-day-out (T125, D39 item 4)

Config key `cal_exclude_days: [YYYY-MM-DD, ...]` (default absent): CAL cases on those test days move to hold-out set H-DAY (targets.make_sets). The final stage scores every target case, so H-DAY appears in holdout.csv and model_final.csv. Configs: `scripts/make_loo_configs.py`; run: `scripts/loo_chain.sh <tag>`; table: `scripts/loo_summary.py --tag <tag>` -> docs/analysis/loo_<tag>.md.

With `cal_extra_sets` also set (e.g. `[H-PO]`), the excluded days' cases are dropped from the extra set before it joins CAL, so an excluded day never leaks into CAL; those cases belong to no set (H-DAY holds only the day's former CAL cases). `holdout.csv` carries `n_co`, the number of cases whose CO counts (equals `n` unless `cal_extra_sets_species` excludes CO).
