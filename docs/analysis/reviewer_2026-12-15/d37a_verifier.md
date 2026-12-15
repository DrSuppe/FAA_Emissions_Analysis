# D37 (A) verifier: E1 refit with r_m held at 0.08186 (run 2026-12-14_stageb_e1_rmfix)

Verifier did not produce the run. Read-only except this file; scratch outputs in
/Users/timkayser/.claude/jobs/c4ca384d/tmp/{d37a_slope,d37a_zone}. Model evaluations: 3 cases on 2 workers (zone budget).
Runs compared: base = 2026-12-11_stageb, free = 2026-12-13_stageb_e1_lowS, rmfix = this run.

**Verdict: PASS WITH FINDINGS.** Fit for the paper as the two-mode mechanism result, provided (a) the running kappa_d
profile on this run puts its vertex near 4.9e-4 (it is the real restart check along the weak direction), and (b) the
README/fit.json flags `converged: False` / `multistart_agree: False` get a written override note.

## 1 Convergence and the gating rule

| start | origin | J | S_366 | S_589 | L_e | kappa_d | at bound |
|---|---|---|---|---|---|---|---|
| 0 | E1 theta* (S_589 0.014) | 1.06702 | 0.1573 | 0.0362 | 0.6964 | 4.90e-4 | none |
| 1 | base theta* (S_589 0.092) | 1.06719 | 0.1574 | 0.0398 | 0.6965 | 4.71e-4 | none |
| 2 | LHS | 3.103 | 0.173 | 0.139 | 2.000 | 3.0e-3 | L_e, kappa_d high |
| 3 | LHS | 2.109 | 0.481 | 0.600 | 0.473 | 8.7e-4 | S_589 high |

- Warm starts: dJ 1.7e-4 (dchi2 0.018). Differences in sigma_theta units: S_366 0.01, S_589 0.10, L_e 0.005,
  kappa_d 0.100 (flag false by a hair). The difference lies along the weakest singular vector (S_589 -0.69,
  kappa_d +0.72; corr(S_589, kappa_d) = -0.68 from the covariance). Both starts stop at xtol 0.1 sigma, so up to
  ~0.2 sigma between them is expected. They approached from S_589 0.014 and 0.092: agreement in substance. Weak point:
  both started at kappa_d 5.73e-4, so kappa_d was not probed from two sides. The running kappa_d profile closes that.
- Cliff flag false (max |dJ| 5.3e-4 vs 0.01). No parameter of the best end at a bound. Condition number 10.8.
- Cold starts are failures, not a better basin: both have higher J (dchi2 108 and 212), sit on box limits, and stopped
  after 4-5 iterations (20-25 evals) by xtol at the bound, i.e. stuck. They prove nothing about global uniqueness either.
  Start 3 (S_589 = 0.6, J 2.11) matches the far, worse branch of the free fit's S_589 profile (F32 (1): J 2.06 at 0.6).
- Code: 2cc5d34..7739b41 changes only calibration/profiles.py; network configs differ only in r_m (0.05 default ->
  0.08186438 for both modes). So the J comparison with the free fit is like for like.
- Gating rule: formally NOT met (chain stopped correctly). In substance met for the reported basin. Do not let
  downstream chains read `converged` from fit.json without the override note.

## 2 The trade

| | base | free E1 | rmfix | rmfix - free (sigma) |
|---|---|---|---|---|
| J (10 cells, CAL 52) | 1.1244 | 1.0517 | 1.0670 | +0.0153 = dchi2 1.6 |
| J (20 cells, final) | 1.1206 | 1.0412 | 1.0534 | +0.0122 = dchi2 1.3 |
| S_366 | 0.1554 | 0.1601 | 0.1573 +/- 0.0074 | -0.38 |
| S_589 | 0.0919 | 0.0140 | 0.0362 +/- 0.0367 | +0.6 (free sigma 0.073) |
| L_e | 0.714 | 0.720 | 0.696 +/- 0.031 | -0.76 |
| r_m | 0.0819 | 0.0947 | 0.0819 fixed | |
| kappa_d [1/K] | 0 | 5.73e-4 +/- 1.67e-4 | 4.90e-4 +/- 1.89e-4 | -0.44 |

(sigmas = Hessian iid of each run; dchi2 = 2 N_cal dJ, D35.)
- kappa_d keeps 85.5 % of its value; 2.6 sigma from 0 (local, Hessian).
- rmfix and base have the same number of free parameters (kappa_d swapped for r_m) and rmfix nests base at kappa_d = 0:
  dchi2 base - rmfix = 6.0 (10 cells) / 7.0 (20 cells). Caveat: base used crn_stage_b.yaml (hard 0.02 S floor, code
  2963fa7), rmfix the softplus low floor; F25 put the floor/cells effect at ~2.6 % on pilot-only. An exact "kappa_d = 0
  costs dchi2 X" needs the profile point at 0 (the running profile gives it).
- "S_589 interior" is overstated: 0.036 +/- 0.037 is not at the box, but the 1-sigma interval reaches the 0.002 floor.
  Say "not identified, <= ~0.07 at 1 sigma".

## 3 Hold-out skill (final run, 20 cells, ln(model/measured) per case from residuals_final.csv)

NOx: f2 = fraction within factor 2, med = median ratio, bias = mean ln, rms = RMS ln.

| set | n | f2 base/free/rmfix | med base/free/rmfix | bias base/free/rmfix | rms base/free/rmfix |
|---|---|---|---|---|---|
| CAL only (27) | 27 | 1/1/1 | 0.98/0.97/1.02 | -0.04/-0.03/+0.01 | 0.14/0.11/0.10 |
| H-T | 6 | 1/1/1 | 0.88/0.95/0.96 | -0.13/-0.07/-0.04 | 0.13/0.09/0.05 |
| H-HEFA | 38 | 1/1/1 | 1.04/1.02/1.05 | 0.05/0.07/0.10 | 0.16/0.16/0.17 |
| H-GS190 | 19/21/21 | 1/1/1 | 0.75/0.80/0.82 | -0.30/-0.24/-0.21 | 0.32/0.27/0.23 |
| **H-PO** | 16 | 0.56/0.06/0.56 | **1.538/2.378/1.539** | 0.48/0.87/0.48 | 0.59/0.88/0.59 |
| H-LEAN | 43/44/44 | 0.72/0.80/0.86 | 0.60/0.62/0.69 | -0.53/-0.48/-0.38 | 0.65/0.55/0.47 |
| H-P20 | 5 | 1/1/1 | 0.63/0.73/0.73 | -0.44/-0.32/-0.29 | 0.44/0.32/0.29 |
| H-ERA (only) | 33/34/34 | 1/1/1 | 0.99/1.00/1.02 | 0.05/0.07/0.09 | 0.19/0.15/0.17 |

CO:

| set | f2 base/free/rmfix | med base/free/rmfix | rms base/free/rmfix |
|---|---|---|---|
| CAL only (27) | 0.89/0.89/0.89 | 1.09/1.08/1.15 | 0.45/0.44/0.44 |
| H-HEFA | 0.95/0.97/0.97 | 0.93/0.96/0.97 | 0.21/0.19/0.19 |
| **H-GS190** | 0.84/0.71/0.71 | 1.58/1.60/1.64 | 0.56/0.57/0.58 |
| H-PO (bound only) | 0/0/0 | 6.65/5.33/6.81 | 1.96/1.74/1.98 |
| **H-LEAN** | 0.86/0.75/0.77 | 1.03/1.19/1.27 | 0.47/0.71/0.69 |

Reading: pilot-only NOx returns exactly to the baseline (1.539x vs 1.538x; per-case median ln change vs base -0.001),
confirming F25 (4): the 2.4x was the r_m shift. NOx skill elsewhere equals or beats the free fit (H-LEAN, H-GS190,
H-T, H-P20 better than base). CO costs inherited from the two-mode law remain: H-LEAN CO median 1.27x vs base 1.03x,
H-GS190 CO within-factor-2 0.71 vs 0.84 (2 more cases outside of 19-21).

## 4 Fuel-temperature slope ratios (scripts/slope_bootstrap.py, B 2000, seed 0, models fixed)

| fuel | n / days | rmfix ratio (95 % CI) | free E1 (F25) | base | within-day rmfix / base |
|---|---|---|---|---|---|
| Jet A, EI | 92 / 12 | **57 % (43-79)** | 64 % (50-89) | 31 % (23-46) | 51 / 27 % |
| Jet A, ln EI | 92 / 12 | 53 % (42-74) | | 31 % | 48 / 26 % |
| HEFA, EI | 20 / 3 | 106 % (CI not usable) | 109 % | 57 % | 77 / 44 % |
| GS190, EI | 9 / 3 | 101 % (64-774) | 115 % | 44 % | 71 / 32 % |

Paired gain over base on the 89 common Jet A cases, shared day draws: **+27.2 pts (95 % CI 19.9-39.6, P(<= 0) = 0)**,
ln EI +23.8 (18.0-33.9). Free fit: +34.7 (25.9-48.3). So holding r_m keeps ~78 % of the free fit's gain. The Jet A CI
still excludes 100 %: the model reproduces about half the measured slope. HEFA/GS190 rest on 3 days: point estimates.

## 5 f(589 K) and the per-zone split

f(589 K) = kappa_d x 223 K = 0.109 +/- 0.042 (free: 0.128 +/- 0.04). Network f_D at case 245 (588.4 K) = 0.1089.

Zone budget rerun with rmfix theta (zone_budget_runs.worker unchanged, wrapper in scratch, 3 cases, 2 workers,
~40 s each; shares on the NO basis, `share` column, contributions = share x EI_NOx, same method applied to the
stored base/E1 rows):

| | EI 244 -> 245 (363 -> 588 K) | rise | pilot | bin D | recirc. |
|---|---|---|---|---|---|
| measured | 12.75 -> 19.84 | +7.08 | | | |
| base | 12.77 -> 15.03 | +2.25 | +1.67 | 0 | -0.08 |
| free E1 | 12.25 -> 17.11 | +4.86 | +2.28 | +2.37 | -0.06 |
| rmfix | 12.76 -> 17.59 | +4.83 | +2.59 | +2.01 | -0.10 |

The split moves from ~47/49 % (pilot/bin D) to ~54/42 %. The expectation "less narrowed pilot -> smaller pilot part"
does not hold: S_eff at 588 K is 0.037 (E1 0.014), yet the pilot rise is larger, because r_m at 0.082 changes the
pilot's sensitivity. Rmfix also hits case 244 (12.76 vs 12.75 measured) and 237 (17.68 vs 17.74). The paper's "about
half pilot, about half near-stoichiometric bin" still holds; the zone text (zone_no_budget.md) must be updated to the
rmfix numbers if this becomes primary. The pilot half still rides on the shared S law (D39 item 3).

## Findings

1. Gating flags false in fit.json/README; substance OK (above). Needs the kappa_d profile vertex and an override note.
2. kappa_d not probed from two sides by the warm starts (both 5.73e-4); the running profile is the check.
3. "S_589 interior" -> "not identified (0.036 +/- 0.037)".
4. "carries most of the fuel-temperature gain" is true relative to the free fit (78 % of +35 pts), not relative to the
   measurement: Jet A 57 % (43-79).
5. CO on H-LEAN and H-GS190 worse than base; quote it.
6. Base comparison crosses a network floor change and code hash; dchi2 6-7 vs base is approximate.

## Numbers the paper would quote

J 1.053 (20 cells; base 1.121), dchi2 1.3-1.6 vs free r_m; kappa_d (4.9 +/- 1.9)e-4 per K (to be replaced by the profile
band), f(589 K) 0.11 +/- 0.04; S_366 0.157 +/- 0.007, L_e 0.70 +/- 0.03 m, S_589 not identified; pilot-only NOx 1.54x
(= baseline); Jet A slope 57 % (95 % CI 43-79) vs 31 %, paired gain +27 pts (20-40); HEFA 106 %, GS190 101 % point
estimates (3 days each); rise 363 -> 588 K +4.8 of +7.1 g/kg measured, ~54 % pilot / ~42 % bin D.
