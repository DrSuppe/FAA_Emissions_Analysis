# T139: robustness of the Jet A measured NOx fuel-temperature slope

Script: `t139_slope_robustness.py` (full table: `t139_slope_robustness.csv`). Read-only, B = 2000 day bootstrap, seed 0.
Set: `case_manifest.csv` `slope_set` & Jet A = 92 cases / 12 days, identical to the F13 selection of `scripts/slope_bootstrap.py`
(pilot_and_main, `phi_metered` 0.47-0.51; x = `t_fuel_avg_k`; y = `ei_nox_g_kg` from `emissions_cases.csv`, run 2026-12-08_0f94eda).
Slopes in g/kg/K. Day bootstrap resamples `test_date`; for day FE the resampled days keep separate intercepts.
Flagged = `drift_flag` or `short_window` or non-empty `flags` (the manifest has no separate closure column) = 30 of 92 cases.
"2026" = the two days 2026-10-15 (27) and 2026-10-22 (34). Down-weighting (e): each 2026 day gets total weight 3.1 cases (= mean day weight of the other 10 days, 31/10), weighted OLS and weighted within-day fit.
Era "2020-21" merges 2020-11-13 with the three 2021 days (4 days; 2020 has 1 day alone). Interval only for >= 3 days; "pt" = point estimate only.

## Table 1: measured slope, one line per subset  [Verified: computed, this script]

| Subset | n | days | OLS slope (sd) | Day-FE slope (sd) |
|---|---|---|---|---|
| (a) all (headline) | 92 | 12 | 0.0414 (0.0052) | 0.0440 (0.0049) |
| (b) 2020-21 only | 7 | 4 | 0.0126 (0.024) | 0.0311 (0.17) |
| (b) 2022 only | 6 | 3 | 0.0623 (0.12) | 0.0393 (0.30) |
| (b) 2025 only | 18 | 3 | 0.0382 (0.011) | 0.0349 (0.014) |
| (b) 2026 only | 61 | 2 | 0.0461 (pt) | 0.0461 (pt) |
| (c) flagged removed | 62 | 8 | 0.0382 (0.0076) | 0.0433 (0.0081) |
| (d) leave out 2020-21 | 85 | 8 | 0.0451 (0.0047) | 0.0443 (0.0049) |
| (d) leave out 2022 | 86 | 9 | 0.0396 (0.0055) | 0.0445 (0.0056) |
| (d) leave out 2025 | 74 | 9 | 0.0422 (0.0064) | 0.0452 (0.039) |
| (d) leave out 2026 | 31 | 10 | 0.0363 (0.0083) | 0.0362 (0.018) |
| (e) 2026 down-weighted | 92 | 12 | 0.0373 (0.0073) | 0.0391 (0.0061) |

The era-only rows with 3-4 days (2020-21, 2022) have sds as large as the slope, and the FE sd for 2020-21 / 2022 / 2025 / leave-out-2025 is inflated by
bootstrap draws that sit on one or two days; read those as "undetermined", not as a measurement. 2026-only: two days, no interval by the rule.

## Table 2: two-segment fit, slopes below / above the break  [Verified: computed; sd see caveat]

Continuous hinge model, y = a (per day for FE) + b1 x + b2 max(x - c, 0); c from a 1 K grid search on the point fit (>= 5 points each side).
Reproduces t115 for the full set: FE break 449 K, 0.058 / 0.015 (t115: 449, 0.058 / 0.015). Pooled (OLS): 446 K, 0.055 / 0.020 (t115 446, 0.055 / 0.020).

| Subset | FE: break K | FE below / above | OLS: break K | OLS below / above |
|---|---|---|---|---|
| (a) all | 449 | 0.058 / 0.015 | 446 | 0.055 / 0.020 |
| (b) 2020-21, 2022 | n < 12 or not fitted | | | |
| (b) 2025 only | 449 | 0.060 / -0.004 | 449 | 0.064 / 0.000 |
| (b) 2026 only | 446 | 0.058 / 0.020 | 444 | 0.058 / 0.021 |
| (c) flagged removed | 449 | 0.059 / 0.011 | 527 (poorly identified) | 0.048 / -0.090; at fixed 449: 0.055 / 0.009 |
| (d) leave out 2020-21 | 451 | 0.058 / 0.014 | 435 | 0.058 / 0.028 |
| (d) leave out 2022 | 452 | 0.058 / 0.010 | 524 (poorly identified) | 0.049 / -0.074; at fixed 449: 0.057 / 0.007 |
| (d) leave out 2025 | 412 | 0.061 / 0.031 | 437 | 0.055 / 0.026 |
| (d) leave out 2026 | 443 | 0.061 / 0.011 | 450 | 0.049 / 0.023 |
| (e) 2026 down-weighted | 446 | 0.060 / 0.011 | 449 | 0.051 / 0.022 |

Caveat on two-segment sds [Medium]: the bootstrap sd was computed with the break fixed at 449 K (CSV columns `*_lo449_sd`, `*_hi449_sd`). For the full set OLS they are 0.0059 below / 0.0143 above;
the FE versions blow up (0.026 / 0.021 for the full set, up to 1e9 for leave-out-2025/2026) because resampled day sets can contain days entirely on one side of the break, which makes the hinge collinear with the day intercepts. Do not quote FE two-segment sds. If an interval is needed, use the t115 breakpoint bootstrap or a block bootstrap that keeps >= 1 day per side.

## Reading for the paper

1. The headline survives every perturbation in sign and rough size: all sets with >= 8 days give 0.036-0.045 (OLS) and 0.036-0.045 (day FE) against 0.0414 / 0.0440 [Verified: Table 1].
2. The one subset that moves it most is the 2026 data: leaving out both 2026 days drops OLS to 0.0363 (-12 %, about 1 sd) and FE to 0.0362 (-18 %, about 1.6 sd); down-weighting them gives 0.0373 / 0.0391. Flag removal is next (OLS 0.0382, -8 %).
3. The headline is therefore carried partly by 2026, which holds 61 of 92 cases on 2 days; with 2026 gone the interval is wider (sd 0.008-0.018) but still excludes zero by > 4 sd on OLS [Medium: sd from 10 days].
4. The per-era slopes (2025: 0.038 +/- 0.011; 2026: 0.046) agree within noise, so no era contradicts the others; the 2020-22 eras (13 cases) are too small to say anything alone [Verified: Table 1].
5. The knee at ~449 K is robust: the day-FE break stays 443-452 K in 8 of 9 subsets (412 K when 2025 is removed) and the slope drops from ~0.058-0.061 to 0.010-0.020 wherever 2026 or 2025 data sit above the break; the above-break slope is the weak part (-0.004 to 0.031) and is the number to quote with a caveat. The pooled (OLS) break is unstable (524-527 K) when 2022 or the flagged cases are removed.

Confidence: computed values [Verified]; interpretive statements [Medium].
