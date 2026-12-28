# Journal statistics: pre-registered protocol, model comparison, identifiability, day effect, power

> **Revision 2026-12-17 (after review).** Source: `docs/paper_sections/program_review_2026-12-17_r2_modeling.md` (r2) and
> `_r4_insight.md` (r4). Changes: (1) item 1.6 (pass rule) replaced by a pointer to the single primary decision rule DR in
> `journal_mechanism_program.md` 4f, which merges it with the former pattern rule of `competing_elements.md` Sec. 4; 1.7 now
> refers to DR item 4; (2) new protocol item 1.9: leave-one-day-out for every data-only premise (r4 rejection ground 2);
> (3) 1.4: the phi x T interaction is no longer a secondary test (F68: undetermined); (4) 1.8: N2O is dropped from scoring
> for every element.

Status: spec 2026-12-17 (D44 quorum B, researcher 2, statistics). Read-only design; no fits run, no code written. Feeds
docs/specs/competing_elements.md (parallel). Numbers tagged [computed] were recomputed today from stored outputs
(fit.json, residuals_cal_fit.csv, residuals_final.csv of 2026-12-11_stageb = "B" and 2026-12-14_stageb_e1_rmfix = "E").

## 0. Why the conference-paper statistics are not enough
- The mechanism test compares fixed fits on cases that are partly in-sample (34 of 92 slope cases, F37) and resamples
  days with both networks held fixed (limits table). Six of its dependencies are calibration choices made after data.
- AIC/AICc/BIC on the Huber J are not proper here: (i) 2 N_cal J is a chi2 only for unclipped rows and only if the fixed
  sigma_fit (sigma_model 0.2) is right, so J has no normalised likelihood scale; (ii) every element has p = 4, so all three
  criteria reduce to ranking by delta J, i.e. they add nothing; (iii) residuals cluster by day, so n is ~G = 11, not 104.
  [computed] B vs E: delta chi2 = 104 x (1.1244 - 1.0670) = 5.96. Per-day delta (B - E) on the 11 CAL days: mean 0.54,
  sd 1.50, t(10) = 1.20; 2022-07-01 alone gives 4.69 of 5.96, and 2021-04-01 carries 58 % of both totals (67.7 / 116.9).
  So the in-sample gain is not significant at the day level (as the limits table says), and a criterion that counts cases
  would call it decisive.

## 1. Pre-registered protocol (freeze before the first competing-element fit)
Freeze = one commit containing this section, case_manifest.csv md5, and the element list of competing_elements.md;
its hash is quoted in the paper. Any deviation becomes a row of the limits table with the date it was made.
1. Calibration set (same for every element): the 52 Jet A pilot-and-main CAL cases on 11 days (F37 manifest); r_m held at
   0.0819 for all elements (declared now; it stays a post-hoc choice for E only); 4 free parameters per element
   (S_366, S_589, L_e, element parameter); Huber delta 2, sigma_model 0.2, lean cut 0.42 on phi_main, unchanged.
2. Fit acceptance rule (replaces the overridden multi-start rule): accept theta* if the two lowest of 4 starts agree
   within 0.1 sigma and 0.005 in J; otherwise report the element as "not converged" (no override).
   (E today: starts 0/1 agree, J 1.06702 / 1.06719; starts 2/3 end at bounds, J 3.10 / 2.11 [fit.json]).
3. Primary test (confirmatory, one per element vs baseline B): day-held-out predictive score on CAL days (sec. 2),
   observable = ln EI_NOx and ln EI_CO jointly, plus the within-day Jet A fuel-temperature slope of the held-out day.
4. Secondary tests (no refit, scored once): H-T bias (478 K), H-HEFA and H-GS190 slope ratios, GS190 main-only slope
   427-603 K, pilot-only flat-T3 slope ratio (HEFA 2025-11-12). (The phi x T interaction d, formerly F59 -0.089 per 0.1 phi
   per 100 K, is withdrawn: F68 undetermined, +0.003 [-0.058, +0.072]; not scored until D3.)
5. Cost checks (an element fails if any is worse than B by more than its MDE in sec. 5): H-PO NOx median ratio, H-LEAN
   CO median ratio, GS190 CO within a factor 2.
6. Pass: **see the single primary decision rule DR, `journal_mechanism_program.md` 4f** (gate; consistent; supported over B
   = consistent AND ELPD difference > 0 with one-sided t(10) p < 0.05, Holm-corrected over the K elements, AND LOO
   slope-ratio 95 % CI includes 100 %; discriminated; J guard). Not restated here, so the two specs cannot diverge.
7. "Element A distinguished from element B": DR item 4 (paired difference beyond the MDE of sec. 5, or a robust fail of a
   predicted test); otherwise the paper says "not distinguishable with this data set" (not "A is better").
8. Exploratory (not scored for pass, for any element): CO response, 2 MPa, N2O, NO2/NOx. E vs B is itself exploratory (designed after
   seeing the slope); only the January tests are fully pre-registered data.
9. **Leave-one-day-out for every data-only premise**, not only for the network (r4 rejection ground 2): main-only, pilot-only,
   lean CO, lean UHC, CO/NOx coupling, Jet A slope, concavity, NO2 share. Each premise is recomputed with each day dropped
   (day-bootstrap CI per drop); a premise whose conclusion (sign, or CI excluding 0) flips under any single drop is reported
   as day-dependent and leaves layer 1 of the mechanism statement. Single-day premises (GS190 main-only, HEFA pilot-only)
   cannot be dropped and are stated as single-day with their population. Output: one row per premise x dropped day in
   `docs/analysis/journal_stats/premise_lodo.csv` (programme item D10).
Mapping to the limits-table dependencies: r_m held -> declared in 1 (remains for E); multi-start -> rule 2; screening
-> unchanged, disclosed; lean cut -> fixed in 1; fixed-network bootstrap -> replaced by LOO refits (sec. 2); slope
cases in CAL -> every scored slope is from a refit without that day; profile band independence -> day jackknife (sec. 3).

## 2. Model comparison: day-cross-validated predictive log score (primary)
Folds: leave-one-day-out over the 11 CAL days (configs/loo/{baseline,rmfix}_<day>.yaml exist, D39 item 4; the rmfix
chain started 2026-12-17 07:46, day 2021-04-01 first, CAL n 45, H-DAY 7). Each competing element needs the same 11 refits.
Residuals of the held-out day d: e_d = ln EI_model - ln EI_meas (n_d rows per species). Predictive density: Gaussian with
a shared day offset, Sigma_d = s^2 I + tau^2 1 1^T, with (s, tau) per species estimated by REML from the TRAINING-fold
residuals of that refit only (no peeking). Closed form (n = n_d, S1 = sum e, S2 = sum e^2):
    log p_d = -1/2 [ n log 2pi + (n-1) log s^2 + log(s^2 + n tau^2) + (S2 - tau^2 S1^2/(s^2 + n tau^2)) / s^2 ]
Also a Student-t (nu = 4) version of the same block as the robust analogue of Huber; report both.
Comparison: ELPD_A = sum_d log p_A,d; delta = ELPD_A - ELPD_B; se = sqrt(G) sd_d(log p_A,d - log p_B,d); quote
delta, se, t(G-1), the per-day table, and delta with the highest-leverage day removed (2021-04-01 and 2022-07-01 dominate,
sec. 0). For K > 2 elements: Bayesian bootstrap over days (Dirichlet(1,...,1) weights, 4000 draws) -> P(element best).
Uncertainty of the comparison: se is unreliable when |delta| < ~4 or G is small (Vehtari, Gelman, Gabry 2017, Stat Comput
27:1413, sec. 5.2 [unverified location]; Sivula et al. 2020 arXiv:2008.10296 [unverified]); say so and quote t(10).
Slope observable: per held-out day with a T range > 60 K, b_d(model) / b_d(meas) (F13 definition, within day); pool by
the day-weighted mean with day-bootstrap CI. This replaces the fixed-network paired bootstrap as the headline.
Secondary, as a sensitivity only: Laplace evidence on the day-block likelihood, log Z = log L(theta*) + log pi(theta*)
+ (p/2) log 2pi + 1/2 log det Sigma_theta. With 3 shared parameters the Bayes factor E:B is 1/2 delta chi2_eff +
log(sigma_kappa / w_kappa) - log(sigma_rm / w_rm): it moves by log(w_rm / w_kappa ratio), i.e. it depends on the prior
widths w (Lindley); report it for two prior widths (config bounds, and +/- 3x) and do not use it for pass.
Script: scripts/cv_score.py --tags baseline rmfix [<element tags>] --out docs/analysis/journal_stats/
  in: data/processed/calibration/loo_<tag>/<day>/{residuals_cal_fit.csv, residuals_final.csv (set H-DAY), fit.json}
  out: cv_scores.csv (tag, day, species, n, s, tau, logp_gauss, logp_t4, slope_ratio), cv_compare.md, jackknife.csv.

## 3. Identifiability (practical, per element)
Known now [fit.json]: B cond 4.1, all four identified; E cond 10.8, weakest singular vector (S_589 -0.69, kappa_d +0.72),
sigma S_589 0.037 on 0.036: the S_589-kappa_d ridge. Collinearity in the data (statistics plenum): within-day r(T_main,
T_pilot) 0.94-0.99 (VIF 17-50), phi the only variable independent of T (6 sweep days), 589 K on only 8 CAL days.
I1 Fisher partition (no fit; p+1 model evaluations of the 52 cases per element):
  F = J^T W J (W = Huber psi' weights, J from day_cluster_covariance.py --run <dir>, which writes uncertainty/jacobian.csv;
  apply the T127 use_co fix first). For each group g in {each day, T level 366/589, phi tercile}: F_g from its rows, and
  leave-group-out inflation VIF_{g,k} = [(F - F_g)^-1]_kk / [F^-1]_kk. Eigen-decomposition of the correlation form of F^-1.
  Expected: kappa_d (and any T-driven element parameter) loses most information without the 589 K days, VIF > 3 when
  2026-10-15 or 2022-07-01 is removed; the weakest direction stays S_589 vs element parameter for every element that acts
  at 589 K only.
I2 Element distinguishability (predictions only, before scoring): for elements A, B at their theta*, delta = y_A - y_B on
  every case; D_g = delta_g^T Sigma_g^-1 delta_g per contrast group (Sigma from sec. 4, day block). D_g is the
  noncentrality of a test on group g: D_g < 7.9 means < 80 % power at alpha 0.05 (1 df). Expected: pilot-side vs
  main-side elements give D < 1 on CAL (T_main and T_pilot collinear) and are separable only on the GS190 main-only day
  and the pilot-only day; elements that differ in phi dependence separate on the 6 sweep days through d.
I3 Day jackknife of theta from the 11 LOO refits: se_J,k = sqrt((G-1)/G sum_d (theta_(d),k - mean)^2). Replaces the CR1
  sandwich (biased low at G = 11, T93) and the iid profile band. Expected: S_366 and L_e near the CR1 values (x1.4-1.5
  iid); kappa_d wider than its profile band if 2022-07-01 drives it (sec. 0).
I4 Profile likelihood of S_589 and of each element parameter (scripts/run_profiles.py, 7 points, threshold delta chi2 =
  1 and 3.84, then x the I3 inflation). Expected: S_589 flat to its lower bound in E (practically non-identifiable;
  Raue et al. 2009, Bioinformatics 25:1923 [unverified page]); element parameters bounded on both sides.
Scripts: scripts/fisher_partition.py --run <dir> (in jacobian.csv, cases.csv; out uncertainty/fisher_partition.csv);
scripts/element_distinguish.py --runs <dirA> <dirB> (in model_final.csv; out docs/analysis/journal_stats/distinguish.csv).

## 4. The day effect: linear mixed model as the reference
Replaces the pooled OLS baseline of F30/F36. On the Jet A 1 MPa pilot-and-main cases (slope set, 92 cases, 12 days;
and separately on the 52 CAL cases), with dphi = phi - 0.49, dT = (T_fuel_avg - 450 K)/100 K:
    ln EI_ij = b0 + b1 dphi + b2 dT + b3 dphi dT + u0_j + u1_j dT + e_ij,  (u0, u1) ~ N(0, diag(tau0^2, tau1^2)), e ~ N(0, s^2)
fitted by REML, separately for NOx and CO (optionally a quadratic dT term, F59 side result). Uses: (a) b2 with its
day-level se is the measured slope the networks must reproduce; tau1 is the day sd of the slope (feeds sec. 5); (b) its
leave-one-day-out score (fixed effects only for the new day, predictive covariance s^2 I + tau0^2 11^T + tau1^2 dT dT^T)
is the empirical noise ceiling in the same units as sec. 2: a network within one se of it is "at the ceiling"; a network
need not beat it to support a mechanism, but the paper reports the gap; (c) the day random effect is the s/tau
structure used for Sigma_d in sec. 2.
statsmodels is not in .venv: implement REML with scipy (profile beta by GLS, optimise log tau0, log tau1, log s; ~80
lines), cross-check one fit against the OLS-with-day-dummies slope, or install statsmodels into .venv (user's call).
Script: scripts/day_mixed_model.py --u3 data/processed/emissions/2026-12-08_0f94eda --out docs/analysis/journal_stats/
  out: lmm.json (beta, se, tau0, tau1, s per species and set), lmm_loo_scores.csv, power.csv (sec. 5 recomputed).

## 5. Power: what this data set can and cannot discriminate (MDE at 80 % power, alpha 0.05 two-sided, t(G-1))
MDE = (t_{0.975,G-1} + t_{0.8,G-1}) sd_day / sqrt(G). Paired = per-day difference E - B in mean ln residual [computed,
residuals_final.csv, models fixed]; others from F48, F59, the statistics plenum.
| test | G days | effect now | sd_day | MDE | resolvable now? |
|---|---|---|---|---|---|
| total CAL misfit, E vs B (delta chi2) | 11 | 5.96 | 1.50 per day | ~15 | no |
| Jet A slope ratio vs 100 % (one network) | ~11 | 57 % (43-79) | slope 0.041 +/- 0.007 | ~45-50 pts | only a gross deficit |
| Jet A slope ratio, element vs element, paired | 11 | 27 pts (20-40) | ~5 pts se | ~14 pts | yes, if > 14 pts |
| H-T NOx bias shift (6 cases) | 3 | +0.079 ln | 0.013 | 0.04 | yes |
| H-HEFA NOx bias shift | 3 | +0.050 | 0.026 | 0.08 | no |
| H-GS190 NOx bias shift | 4 | +0.092 | 0.050 | 0.105 | borderline no |
| H-LEAN NOx bias shift | 11 | +0.151 | 0.110 | 0.10 | yes |
| H-PO NOx cost, E vs B | 3 | +0.002 | 0.006 | 0.02 | yes (cost resolvable to 2 %) |
| HEFA vs Jet A slope (property effect) | 3 vs 7 | -0.06 ln/100 K | 0.075 | 0.17 (~50 % of slope) | gross only |
| phi x T interaction d, element predictions | 9 | -0.089 | se ~0.024 (day boot) | ~0.07 (0.12 day+case) | yes, if elements differ in d by > 0.07-0.12 |
| GS190 main-only slope, pilot share | 1 | 0.0136 g/kg/K | GS190 day sd 0.021 | none (no replicate) | existence only |
| pilot-only flat-T3 share | 1 | 0.14-0.15 of pm | none | none | bound only |
| slope at 2 MPa, P x T | 0 | - | - | - | impossible |
Reading: with this data set the paper can (i) rank elements on the Jet A slope if they differ by > ~14 points, (ii) use
H-T, H-LEAN and the H-PO cost as tests, (iii) use the phi x T interaction as the one independent mechanism contrast. It
cannot rank elements on total misfit, on HEFA/GS190 bias or slope, or on pilot vs main attribution. Those need the
January tests: a Jet A main-only series with pilots cold (>= 2 days for a day sd), a Jet A pilot-only series at flat T3,
and cold 2 MPa points. Rule of thumb for January: G days give MDE ~ 3.1 sd_day / sqrt(G) (G >= 4); with the GS190 day sd
0.021, 4 days resolve 0.033 g/kg/K, 8 days 0.023.
Caveats: sd_day from 3-4 days is itself uncertain by ~+/-50 % [Medium]; the paired MDEs hold the models fixed and will
widen under LOO refits; sets labelled CAL;H-ERA / H-T;H-ERA were left out of the table.

## 6. Computations ranked by value per hour
| rank | computation | input | hours | blocks |
|---|---|---|---|---|
| 1 | day_mixed_model.py (LMM + power.csv) | cases.csv, U3 EI, case_manifest | 2 | fixes the MDEs and pass margins before any competing fit (pre-registration) |
| 2 | Freeze commit of sec. 1 + manifest md5 | this file | 0.5 | competing fits |
| 3 | cv_score.py on B and E LOO (incl. I3 jackknife) | loo_baseline, loo_rmfix | 3 (+ LOO compute) | the headline comparison |
| 4 | element_distinguish.py (I2) | model_final.csv per element | 1 | which element pairs are worth scoring |
| 5 | fisher_partition.py (I1) after day_cluster_covariance on E and each element | jacobian.csv | 2 + p+1 model evaluations | identifiability table |
| 6 | Profiles S_589 + element parameters (I4) | run_profiles.py | 1 + ~7 refits each | supplement |
| 7 | Laplace evidence sensitivity | fit.json covariance, bounds | 1 | supplement only |
Acceptance: rank 1 reproduces the Jet A slope 0.041 +/- 0.007 (F48) within its se and the F59 d within its CI; rank 3
reproduces the in-sample per-day losses of sec. 0 when run on the full-fit residuals; a verifier who did not write the
code checks the block log-density against a direct numpy multivariate_normal.logpdf on one day.
