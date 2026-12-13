# T93 results (2026-12-13): uncertainty of the E1 fit before it enters the paper

Spec: docs/specs/t93_uncertainty.md. Run: data/processed/calibration/2026-12-13_stageb_e1_lowS (theta* in fit.json, 52 CAL cases on 11 Jet A
test days). Status: verifier PASS after corrections (verifier_report.md: every number reproduced; three readings corrected below). Codex
out-of-family review: network failure on 2026-12-13, retried (see T93 log).

## 1. kappa_d profile band (D35 rule, delta chi2 = 1, i.e. delta J = 1/(2 N_cal) = 0.0096)
Profile (7 points, each re-optimised over the other four parameters, profile_kappa.log):

| kappa_d (1e-3/K) | 0 | 0.5 | 1.0 | 1.5 | 2.0 | 2.5 | 3.0 |
|---|---|---|---|---|---|---|---|
| J | 1.1245 | 1.0530 | 1.1280 | 1.9055 | 2.4030 | 2.8629 | 2.8049 |

Band (profiles_full_bands.csv): parabola through the 3 points within 5 sigma plus the anchor (theta*, J_min): **3.15e-4 to 6.74e-4 per K**, half-width
1.79e-4 (robust: unanchored 3-point parabola 1.81e-4, read from J_min 1.82e-4). Vertex 4.95e-4, i.e. 0.44 sigma below theta*: the three grid points
alone put the minimum 0.0013 above J_min, consistent with the fitter's 0.1-sigma stop (profile points slightly under-optimised); a parabola forced to
centre on theta* is rejected by the data (residuals 1.6-2.9 widths). J'' = 6.0e5 K^2 (D35 estimate 5.9e5). Hessian sigma 1.67e-4: agrees. Chord
reading 4.42e-4 to 6.27e-4 is too narrow (grid 3x the half-width). kappa_d = 0 costs delta J 0.073 = delta chi2 7.6 (2.8 sigma if cases were
independent). Old rule (delta J = 1) would read "< 0 to 1.65e-3", a ~10-sigma band. The 8 clipped residuals (of 104) lie on the linear Huber branch
and add no curvature; the mapping holds while no residual crosses delta inside the band. The profile top end is not monotone (J 2.80 at 3.0e-3 <
2.86 at 2.5e-3): unconverged far point, outside the band. **Quote: kappa_d = (5.7 +/- 1.8)e-4 per K (asymmetric 3.2 to 6.7e-4); f(589 K) = kappa_d x 223 K
= 0.13 +/- 0.04.**

## 2. Day-clustered (sandwich, CR1) covariance, G = 11 days (day_cluster.json; the iid column reproduces fit.json sigma_theta to all digits)
Hessian weights: psi' (Huber 1981: 1 inside delta, 0 on clipped rows; the Gauss-Newton IRLS weights delta/|r| are also stored).

| parameter | theta* | sigma_iid (psi) | sigma_cluster (psi) | ratio | sigma_iid (IRLS) | sigma_cluster (IRLS) |
|---|---|---|---|---|---|---|
| S_366 | 0.1601 | 0.0085 | 0.0122 | 1.44 | 0.0078 | 0.0104 |
| S_589 | 0.0140 | 0.0753 | 0.0853 | 1.13 | 0.0735 | 0.0772 |
| L_e (m) | 0.7197 | 0.0426 | 0.0626 | 1.47 | 0.0379 | 0.0494 |
| r_m | 0.0947 | 0.0099 | 0.0094 | 0.95 | 0.0098 | 0.0089 |
| kappa_d (1/K) | 5.73e-4 | 1.69e-4 | 1.09e-4 | 0.65 | 1.67e-4 | 1.06e-4 |

Reading. The sandwich lets residuals of one day share an error; it counts days, not cases. For S_366 and L_e it widens the error by ~45 %. kappa_d's
clustered sigma is *below* iid: not because of few-cluster noise or negative within-day correlation (the within-day cross terms are only -8 % of its
variance; the plain row-wise robust HC0 ratio is already 0.63) but because the residuals that drive kappa_d are smaller than the unit sigma_fit the
iid formula assumes. Three days carry 89 % of the clustered variance (2021-05-12, 2021-04-01, 2026-10-15). With G = 11 the CR1 sandwich is biased
low (Cameron & Miller 2015 recommend CR2 or a wild-cluster bootstrap), so the larger of iid and clustered is quoted and 95 % intervals use t(10) =
2.23. **Quoted 1-sigma: kappa_d (5.7 +/- 1.8)e-4 per K (profile band); S_366 0.160 +/- 0.012; L_e 0.72 +/- 0.06 m; r_m 0.095 +/- 0.010; S_589 = 0.014 +
0.085 -> "S_589 <= 0.10 at 1 sigma, not identified".**

## 3. Slope ratios with day-bootstrap CIs (slope_bootstrap.md, slope_paired.csv; definition F13: pilot_and_main, matched phi, x = t_fuel_avg_k)
Per-run intervals (E1 92 Jet A cases on 12 days; Stage B 89 on 11, its model_final lacks cases 7, 449, 623):

| group | days | E1 ratio (95 % CI) | Stage B ratio (95 % CI) |
|---|---|---|---|
| Jet A, all eras, linear EI | 12 / 11 | 64 % (50-89) | 31 % (23-46) |
| Jet A, all eras, ln EI | 12 / 11 | 61 % (49-84) | 31 % (24-47) |
| HEFA, linear | 3 | 109 % (not quotable: measured slope spread includes 0) | 57 % |
| GS190, linear (phi 0.51-0.56; 9 vs 8 cases) | 3 | 115 % (CI not quotable) | 44 % |
| Jet A 2026 / 2025 / 2022 / 2021 | 2 / 3 / 3 / 3 | 57 / 90 / 64 / 165 % (CIs not quotable) | - |

Comparing the two runs by overlap of these intervals is invalid: both ratios share the measured-slope denominator and the day draws (bootstrap
correlation 0.87). Paired day bootstrap of the difference on the 89 common Jet A cases, same days drawn for both runs (B 2000, seed 0):

| metric | E1 | Stage B | E1 - Stage B | 68 % CI | 95 % CI | P(diff <= 0) | within-day ratios E1 / B |
|---|---|---|---|---|---|---|---|
| linear EI | 65.8 % | 31.1 % | 34.7 pts | 30.4-39.9 | 25.9-48.3 | 0.000 | 59 / 27 % |
| ln EI | 62.4 % | 31.0 % | 31.4 pts | 28.1-36.0 | 24.6-42.9 | 0.000 | 56 / 26 % |

Reading. On the same cases and the same resampled days, E1 reproduces 31 to 35 points more of the Jet A fuel-temperature NOx slope than Stage B,
and no draw gives a difference at or below zero; the within-day (day fixed-effect) ratios show the gap is not a between-day pooling artefact.
Limits: both models are held fixed (no refit per draw: the interval reflects day sampling of the *measured* slope only); 52 of the 92 cases are E1's
CAL cases (in-sample); 60 of the 89 cases sit on two 2026 days. This is a different question from the day-level J-gain t-test of F23b (total misfit,
dominated by one day): on the paper's headline quantity the gain is robust to which days are sampled, on total misfit it is not. The 3-day groups
(HEFA, GS190, the Jet A eras) get point estimates only.

## 4. r_m attribution of the pilot-only NOx rise (rm_attribution.md; 38 pilot-only cases, 16 of them in the H-PO set; no refit, 10 cells, lowfloor network, U3 measured EI)

| variant | median NOx model/measured, H-PO (16) | share of the rise | all 38 |
|---|---|---|---|
| E1 theta* | 2.39 (holdout.csv final stage: 2.378) | 0 | 2.74 |
| r_m -> Stage B value (0.082 instead of 0.095) | 1.58 | 0.994 | 2.04 |
| S_366 -> Stage B | 2.38 | 0.01 | 2.74 |
| L_e -> Stage B | 2.39 | 0.00 | 2.74 |
| S_589 -> Stage B | 2.35 | 0.05 | 2.74 |
| all four -> Stage B | 1.58 (Stage B final stage: 1.538) | 1 | 2.03 |
| all four -> Stage B and kappa_d = 0 | 1.58 (identical) | 1 | 2.03 |

Reading. The pilot-only over-prediction that grew from Stage B to E1 is ~99 % the shared parameter r_m (main-zone recirculation ratio): E1's fit moved
r_m from 0.082 to 0.095 to buy the fuel-temperature slope, and pilot-only NOx is very sensitive to it (F8: r_m has the largest Morris mu*). E1 itself
plays no part: kappa_d = 0 changes nothing (f_main = 0 in pilot-only). The earlier 2.05-vs-1.54 puzzle was the case set (all 38 pilot-only cases vs
the 16 H-PO cases); the remaining 1.58 vs 1.538 is cells (10 vs 20, ~0.2 %) and the softplus floor (eps 0.002 vs 0.01), together ~2.6 %.

## 5. Config: configs/calibration_stageb_e1_lowS.yaml header lists kappa_d as identified; profile band rule chi2 (D35). Run README not edited (data folder).
