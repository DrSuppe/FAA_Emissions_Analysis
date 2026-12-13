# T93: uncertainty of the fitted parameters and slope ratios before they enter the paper

Status: spec 2026-12-13 (architect). Decisions: D35 (band rule), D36 (open: which model the draft quotes). Findings
served: F18b, F23b. Runs: E1 `data/processed/calibration/2026-12-13_stageb_e1_lowS` (theta* in `fit.json`, 52 CAL
cases on 11 Jet A test days), Stage B `data/processed/calibration/2026-12-11_stageb`.

## Goal
Replace the independent-case uncertainties of F23b by ones that respect (a) the correct band rule and (b) the test-day
correlation the verifier found, so that D36 can be decided on numbers: a kappa_d band, day-clustered sigma for every
free parameter of both runs, and confidence intervals on the model/measured NOx fuel-temperature slope ratios.

## Definitions (invariants: anyone touching these files keeps them)
- J = mean over the N_cal cases of (rho(r_NOx) + rho(r_CO))/2, rho = Huber with delta from `loss.delta` (`objective.py`).
  So 2 N_cal J = chi2 for unclipped residuals. **Band at delta chi2 = 1 means delta J = 1/(2 N_cal)** (D35).
- Residual vector: `lsq_fit.residual_vector(obj.residuals(theta))`, order = residual table rows (NOx then CO per case;
  check in code, do not assume). Residuals are in sigma_fit units already (no s^2 factor, `lsq_fit.covariance`).
- Jacobian: `lsq_fit.fd_jacobian` in unit-box coordinates, h = `optimizer.diff_step` (1e-2). sigma in theta units via
  `lsq_fit.sigma_theta`.
- Cluster = `test_date` of the case (`data/processed/cases.csv`, join on `case` as float). G = 11 days for the E1 CAL set.
- Day-clustered (sandwich, "cluster-robust") covariance: with W the Huber weights, A = (J^T W J), and the per-day score
  g_d = sum over residual rows i on day d of w_i r_i J_i (a 1 x p vector), V_cl = A^-1 (sum_d g_d^T g_d) A^-1 * G/(G-1).
  Report V_iid = A^-1 (the existing covariance) next to it; the ratio sqrt(V_cl_kk / V_iid_kk) is the inflation factor.
  Why: the iid formula counts every case as independent evidence; the sandwich lets residuals within a day share a
  common error (instrument state, phi convention, fuel lot) and so counts days, not cases. With G = 11 the estimate is
  itself noisy (state that: cluster-robust SEs with G < 20-30 are downward biased).
- Profile band of kappa_d: from `profiles_full/kappa_d_*.json` with `merge_profiles.py` under the D35 rule. The grid
  spacing (5e-4 per K) is ~3x the band half-width, and a chord over a convex curve crosses the threshold too early, so
  the chi2 band is read from a parabola fitted to the points within 5 sigma of the minimum plus the anchor (theta*,
  J_min); the chord band and the quadratic misfit (rms residual / width) are reported next to it (added 2026-12-13); then the
  day-clustered band = band half-widths times the inflation factor of kappa_d. Quote both.
- Slope ratio (per fuel, per era, linear EI and ln EI), definition from F13: ordinary least-squares slope of EI_NOx
  against `t_fuel_avg_k` (cases.csv) over the pilot_and_main cases of that fuel at matched phi (phi_metered 0.47-0.51
  for Jet A and HEFA, 0.51-0.56 for GS190), CAL and hold-out cases alike; measured EI from the U3 run's
  `emissions_cases.csv`, model EI from `model_final.csv`; ratio = model slope / measured slope; era = year of test_date.
  (Corrected 2026-12-13: the first draft said t_fuel_main_k and all cases; that gives 20 %, not the F23b 64 %.)
  Bootstrap: resample test days with replacement (B = 2000, seed 0), recompute the ratio, report the 16/84 and 2.5/97.5
  percentiles and the number of days per group; groups with < 3 days are "not estimable". Groups whose measured slope
  has a day-spread that includes zero give ratio draws of order +/-10 (division by a near-zero slope): their CI ends are
  not quotable; only groups with G >= ~10 days (Jet A, all eras) carry a usable interval.
- r_m attribution (item 4): evaluate, on the pilot-only cases, the E1 theta* with r_m (then S_366, then L_e) replaced
  one at a time by the Stage B value; no refit. Done by the architect after the profile (one evaluation each).

## File layout
- `src/faa_emissions_analysis/calibration/profiles.py`: `band()` unchanged in logic; `profile_bands()` gains the width
  from a rule: config `profiles.band` is either a number (old meaning, delta J) or the string `"chi2"` with
  `profiles.band_delta_chi2` (default 1.0) meaning width = band_delta_chi2 / (2 N_cal). Both `merge_profiles.py` and
  `run_calibration.py` pass N_cal (= `fit["n_cal"]`). Output bands CSV gains columns `rule`, `width`.
- `scripts/day_cluster_covariance.py --run <dir> [--config <yaml>] [--workers 8] [--smoke]`: writes
  `<run>/uncertainty/day_cluster.json` (theta*, sigma_iid, sigma_cl, inflation per parameter, G, n_rows, h) and
  `<run>/uncertainty/jacobian.csv` (rows = residual rows with case, species, test_date; columns = parameters).
  `--smoke` runs on 3 cases only (code path test; numbers meaningless).
- `scripts/slope_bootstrap.py --run <dir> --out docs/analysis/t93_2026-12-13/`: `slope_bootstrap.csv` (fuel, era, metric,
  n_cases, n_days, ratio, p16, p84, p2.5, p97.5) and `slope_bootstrap.md` (table + 5 lines of reading).
- `configs/calibration_stageb_e1_lowS.yaml`: `profiles: {points: 7, band: chi2, band_delta_chi2: 1.0, ...}`; header
  comment lists kappa_d among the identified parameters and drops the Nelder-Mead leftovers (item 5).
- `docs/analysis/t93_2026-12-13/README.md`: results summary written by the architect from the agents' outputs.

## Acceptance
1. `merge_profiles.py` on the E1 run under `chi2` gives a kappa_d band whose half-width is within 30 % of the Hessian
   sigma 1.7e-4 per K (F23b); the old rule still reproduces the old band when `band: 1.0`.
2. `day_cluster_covariance.py --smoke` runs in < 5 min; the full run reproduces sigma_iid of `fit.json` within 10 %
   (same h, same theta*) before the clustered numbers are read.
3. `slope_bootstrap.py` reproduces the F23b point ratios (Jet A 64 %, HEFA 109 %, GS190 115 % linear) within 1 %.
4. No file under `data/processed/calibration/2026-12-13_stageb_e1_lowS/` other than `uncertainty/` and
   `profiles_full*` is modified. No edit to `src/` in the main checkout while `profile_kappa_lowS.sh` runs (the 8-worker
   pool re-imports modules); agents work in worktrees, merge after the profile ends.
5. Verifier (did not write the code) checks the sandwich formula against a textbook (e.g. Cameron & Miller 2015,
   J. Human Resources 50(2), "A practitioner's guide to cluster-robust inference") and the band rule against D35.

## Open decisions
- Which inflation to quote in the paper if V_cl and the bootstrap disagree: architect proposes the larger (conservative).
- D36 after items 1-3 are in.
