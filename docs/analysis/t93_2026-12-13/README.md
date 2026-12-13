# T93 results (2026-12-13): uncertainty of the E1 fit before it enters the paper

Spec: docs/specs/t93_uncertainty.md. Run: data/processed/calibration/2026-12-13_stageb_e1_lowS (theta* in fit.json, 52 CAL cases on 11 Jet A test days). Status: architect's reading, verifier pending.

## 1. kappa_d profile band (D35 rule, delta chi2 = 1, i.e. delta J = 1/(2 N_cal) = 0.0096)
Profile (7 points, each re-optimised over the other four parameters, profile_kappa.log):

| kappa_d (1e-3/K) | 0 | 0.5 | 1.0 | 1.5 | 2.0 | 2.5 | 3.0 |
|---|---|---|---|---|---|---|---|
| J | 1.1245 | 1.0530 | 1.1280 | 1.9055 | 2.4030 | 2.8629 | 2.8049 |

Band (profiles_full_bands.csv): quadratic through the 3 points within 5 sigma plus (theta*, J_min): **3.15e-4 to 6.74e-4 per K**
(half-width 1.79e-4; vertex 4.95e-4, J'' = 6.0e5 K^2; quadratic misfit 0.12 of the width, i.e. the profile J values scatter by ~0.001,
the fitter's 0.1-sigma stop). Hessian sigma (fit.json) 1.67e-4: agrees. Chord reading 4.42e-4 to 6.27e-4 (too narrow, grid 3x the half-width).
kappa_d = 0 costs delta J 0.073 = delta chi2 7.6 (2.8 sigma if cases were independent). Old rule (delta J = 1) would read "< 0 to 1.65e-3", a ~10-sigma band.

## 2. Day-clustered (sandwich) covariance, G = 11 days (day_cluster.json; sigma_iid reproduces fit.json to all digits)

| parameter | theta* | sigma_iid | sigma_cluster | ratio |
|---|---|---|---|---|
| S_366 | 0.1601 | 0.0078 | 0.0104 | 1.33 |
| S_589 | 0.0140 | 0.0735 | 0.0772 | 1.05 |
| L_e (m) | 0.7197 | 0.0379 | 0.0494 | 1.30 |
| r_m | 0.0947 | 0.0098 | 0.0089 | 0.91 |
| kappa_d (1/K) | 5.73e-4 | 1.67e-4 | 1.06e-4 | 0.64 |

Reading. The sandwich lets residuals of one day share an error; it counts days, not cases. For S_366 and L_e it widens the error by 30 %. For
kappa_d it comes out smaller than iid, which means the within-day residual correlation of the kappa_d score is negative or, more likely, that with
G = 11 the estimate is simply noisy (cluster-robust SEs with few clusters are downward biased; Cameron & Miller 2015). Quoted (conservative, spec
"open decisions"): kappa_d = (5.7 +/- 1.8)e-4 per K (profile band), f(589 K) = 0.13 +/- 0.04; S_366 0.160 +/- 0.010; L_e 0.72 +/- 0.05 m; r_m 0.095 +/- 0.010;
S_589 <= 0.09 (not identified). Days with the most rows: 2026-10-22 (24), 2021-04-01 (14), 2026-10-15 (14).

## 3. Slope ratios with day-bootstrap CIs (slope_bootstrap.md; definition F13: pilot_and_main, matched phi, x = t_fuel_avg_k)

| group | days | E1 ratio (95 % CI) | Stage B ratio (95 % CI) |
|---|---|---|---|
| Jet A, all eras, linear EI | 12 | 64 % (50-89) | 31 % (23-46) |
| Jet A, all eras, ln EI | 12 | 61 % (49-84) | 31 % (24-47) |
| HEFA, linear | 3 | 109 % (not quotable: measured slope spread includes 0) | 57 % |
| GS190, linear (phi 0.51-0.56) | 3 | 115 % (71-729, upper end uninformative) | 44 % (25-76) |
| Jet A 2026 / 2025 / 2022 / 2021 | 2 / 3 / 3 / 3 | 57 / 90 / 64 / 165 % (CIs not quotable) | - |

Reading. Only Jet A (12 days) carries a usable interval: E1's CI excludes 1 (E1 under-predicts the slope) AND excludes Stage B's ratio, and Stage B's CI
excludes E1's. On the paper's headline quantity the improvement therefore holds at the test-day level, unlike the J-gain t-test of F23b (which asks a
different question: total misfit, dominated by one day). Per-era and hold-out-fuel ratios are point estimates with 2-3 days each: report them, no CI.

## 4. r_m attribution of the pilot-only NOx rise (rm_attribution.md; 38 pilot-only hold-out cases, no refit, 10 cells, lowfloor network)

| variant | median NOx model/measured | share of the rise |
|---|---|---|
| E1 theta* | 2.75 | 0 |
| r_m -> Stage B value (0.082 instead of 0.095) | 2.05 | 0.995 |
| S_366 -> Stage B | 2.74 | 0.01 |
| L_e -> Stage B | 2.75 | 0.00 |
| S_589 -> Stage B | 2.75 | 0.00 |
| all four -> Stage B | 2.05 | 1 |

Reading. The pilot-only over-prediction that grew from Stage B to E1 is entirely the shared parameter r_m (main-zone recirculation ratio): E1's fit
moved r_m from 0.082 to 0.095 to buy the fuel-temperature slope, and pilot-only NOx is very sensitive to it (F8: r_m has the largest Morris mu*).
E1 itself (f_main = 0 in pilot-only) plays no part, confirming F23b (4). Caveat for the verifier: the all->Stage B level here is 2.05, not the 1.54 of
the Stage B run's final stage (20 cells, network crn_stage_b.yaml, not lowfloor): the difference is cells or the floor and should be checked.

## 5. Config/README (item 5): configs/calibration_stageb_e1_lowS.yaml header lists kappa_d as identified; band rule chi2. Run README: not edited (data folder).
