# T198: day mixed model for EI_NOx (noise ceiling, slope, MDEs)

Script: `scripts/day_mixed_model.py` (spec `docs/specs/journal_statistics.md` sec. 4-5). Stored data only, U3 run 2026-12-08_0f94eda, seed 0, ~100 s.
Outputs here: `lmm.json`, `lmm_loo_scores.csv`, `power.csv`. All numbers below are [Verified: computed, this script] unless tagged.

Model: y = b0 + b1 dphi + b2 dT + b3 dphi dT + u0_day + u1_day dT + e, dphi = phi_metered - 0.49, dT = (T_fuel_avg - 450 K)/100 K,
(u0, u1) ~ N(0, G) with full 2x2 G, e ~ N(0, s^2); REML with beta profiled by GLS, per-day Cholesky. Declared rule: if the full G is
singular (|rho| > 0.99) the diagonal G of spec sec. 4 is primary; both fits are in `lmm.json`.
Sets: **slope** = Jet A pilot_and_main 1 MPa phi 0.47-0.51, days with >= 2 cases: 89 cases / 9 days (t169 join; the paper's 92/12 includes 3 singleton days).
**cal** = the 52 CAL cases / 11 days of `case_manifest.csv` (EI identical to U3, asserted).

## Implementation check (before use)
- Simulated recovery, 200 replicates x 60 days x 8 cases, slope-set-like design, truth s 0.03, tau0 0.10, tau1 0.05, rho 0.4: mean REML
  estimates of s^2, tau0^2, tau1^2, cov01, b2 within 1.9 / 1.7 / 0.8 / 1.0 / 0.5 Monte-Carlo se of truth: **pass**. (On the sd scale tau0 is
  biased ~3 % low, the expected Jensen effect of taking a square root, so the check is made on variances.) A Nelder-Mead polish of
  200 L-BFGS-B optima gained < 1e-12 in log-likelihood.
- Block log density equals `scipy.stats.multivariate_normal.logpdf` on one day to 1e-14: **pass**.

## Fitted model (primary fit)
| set, response | b2 (per 100 K) | se model | se day-jackknife | tau0 (level) | tau1 (slope) | rho | s | REML ll | G |
|---|---|---|---|---|---|---|---|---|---|
| slope, EI g/kg | 3.80 | 0.62 | 0.78 | 1.15 g/kg | 1.67 | +0.16 | 0.66 | -104.71 | full |
| slope, ln EI | 0.256 | 0.044 | 0.059 | 0.076 | 0.118 | +0.20 | 0.059 | 104.32 | full |
| cal, EI g/kg | 2.54 | 0.44 | 1.00 | 0.56 | 0.97 | (0) | 1.01 | -76.45 | diag (full G rho = +1.00) |
| cal, ln EI | 0.158 | 0.028 | 0.049 | 0.034 | 0.054 | (0) | 0.080 | 47.26 | diag (full G rho = -1.00) |

Other fixed effects (slope set, ln): b1 = 2.78 +/- 1.04 per unit phi (phi spans only 0.47-0.51), d = b3 x 0.1 = -0.136 +/- 0.119 per 0.1 phi per 100 K.
CAL, ln: b1 = 3.15 +/- 0.52, d = -0.106 +/- 0.058 (diag G; model-based se, df 10).

## Self-check against the paper's slope 0.041 +/- 0.007 g/kg/K
LMM slope set: **0.0380 g/kg/K, se 0.0062 (model) / 0.0078 (day jackknife)**. Difference -0.0034 = 0.5 se: **agrees, self-check passed.**
Why it is lower: the paper's 0.041 is pooled OLS (every case weight 1). With a day sd of the slope (tau1 = 0.0167 g/kg/K) much larger than the
within-day slope error, GLS weights days nearly equally, so the two 2026 days (61 of 89 cases, slopes ~0.046 [t139]) count less. t139's
"2026 down-weighted" row gives 0.037-0.039, the same number [Verified: t139 Table 1]. Cross-checks in this script on the same 89 cases:
pooled OLS T-only 0.0402, day fixed effects (with phi terms) 0.0424. The CAL-set slope (0.025) is **not** a slope estimate to quote: 7 of 11 CAL
days span < 35 K, the slope comes mostly from 4 days, the full G is singular, the jackknife se is 2.3x the model se and the full-G slope is 0.057 [Medium].

## Day-level variability (slope set)
- Day sd of the slope: tau1 = 0.0167 g/kg/K (44 % of the mean slope), 0.118 ln per 100 K. The paper's +/-0.007 is the se of the mean (~tau1/sqrt(G)), not the day spread.
- Day sd of the level at 450 K: tau0 = 1.15 g/kg, 0.076 ln (CAL: 0.034 ln). Residual within day: 0.059 ln (slope), 0.080 ln (CAL).
  t166 S2 put the 2025-26 day spread at ~0.02 ln and the all-era spread at 0.16 ln; 0.03-0.08 sits between, as expected for a mix of eras [Medium].

## Noise ceiling (leave-one-day-out, refit without the day, fixed effects only for the new day)
Sum of held-out-day log densities: slope ln **89.9 (Gaussian) / 97.0 (t, nu 4)** over 89 cases; CAL ln **29.0 / 50.1** over 52 cases
(g/kg: slope -136.1 / -112.4; CAL -109.1 / -85.4). Per-day rows in `lmm_loo_scores.csv`; `lpd_gauss_with_beta_unc` adds X Cov(beta) X^T
(changes totals by +1.3 / +2.2). The t variant is scaled so its covariance equals V. The Gaussian ceiling is dragged by one day each:
2022-07-01 (slope, -13.0) and 2021-04-01 (CAL, -14.1); the t variant is the more robust ceiling for a network score with outlier days.

## MDE at 80 % power (alpha 0.05 two-sided, t(G-1)), `power.csv`
| test | set | G | sd_day | MDE |
|---|---|---|---|---|
| T slope bias, one model vs the measured day slopes | slope | 7 sweep days | 0.0175 g/kg/K | **0.022 g/kg/K (58 % of slope)** |
| T slope difference, two models, paired days, squared-error score | slope | 7 | same | **0.044 g/kg/K** |
| bias in ln EI_NOx, held-out set of n days | slope | 3 / 4 / 6 / 8 / 11 | 0.109 ln | 0.34 / 0.23 / 0.16 / 0.13 / 0.10 |
| same | cal | 3 / 4 / 6 / 8 / 11 | 0.075 ln | 0.23 / 0.16 / 0.11 / 0.086 / 0.070 |
| phi x T interaction d (per 0.1 phi per 100 K) | slope | 9 | se 0.119 | 0.38 |
| same | cal | 11 | se 0.058 | 0.18 |
Notes: (1) "sweep days" = T range >= 50 K; sd_day^2 = tau1^2 + s^2/Sxx_d. (2) The two-model paired row holds both models fixed: then the
difference of their slopes is data-free, and what the data decide is which is closer; with A at the mean and B off by delta the per-day score
difference is 2 eps delta - delta^2, so MDE = 2 x the one-model MDE. The spec sec. 5 "~14 pts" paired MDE used the scatter of model-vs-model
slope differences across LOO refits, a different (model-side) quantity; it is not superseded by this row [Medium]. (3) The interaction is not
resolvable on either set: the CAL estimate -0.106 +/- 0.058 is 1.8 se, MDE 0.18; consistent with F68's "undetermined".

## Three sentences for the journal statistics section (draft)
A linear mixed model with a random intercept and a random fuel-temperature slope per test day, fitted by REML to the 89 Jet A cases on 9 days,
gives a mean NOx slope of 0.038 +/- 0.006 g/kg/K (day jackknife +/-0.008), in agreement with the pooled estimate of 0.041 +/- 0.007, and a
day-to-day standard deviation of that slope of 0.017 g/kg/K. Its leave-one-day-out predictive log density (90 in ln EI_NOx over the 89 cases,
97 with Student-t errors) is the empirical noise ceiling against which the network models are scored. With 7 days that sweep fuel temperature,
a model slope bias smaller than about 0.022 g/kg/K (60 % of the slope), or a level bias smaller than about 0.10 in ln EI_NOx over 11 held-out days,
cannot be detected at 80 % power.

Not done: CO (spec asks NOx and CO; brief asked NOx only); no Kenward-Roger df correction (se are model-based, t(G-1) used for MDEs).
