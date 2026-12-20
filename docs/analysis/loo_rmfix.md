# Leave-one-day-out validation, tag `rmfix` (T125, D39 item 4)

Base run `data/processed/calibration/2026-12-14_stageb_e1_rmfix` (full CAL, 52 cases). Each refit drops one calibration test day from CAL (config key `cal_exclude_days`, held-out set H-DAY), warm-started at the base theta*, one start. Bias = mean ln(model/measured), RMS = sqrt(mean ln(model/measured)^2), both at the 20-cell final run, measured EI = U3 carbon-balance basis. `base` columns are the same cases scored by the full-CAL fit (in-sample), so refit minus base is the cost of not having seen the day.

## Held-out day scores

| day | n | NOx bias | NOx RMS | CO bias | CO RMS | base NOx bias | base NOx RMS | base CO bias | base CO RMS |
|---|---|---|---|---|---|---|---|---|---|
| 2021-04-01 | 7 | -0.004 | 0.098 | +0.719 | 0.812 | -0.001 | 0.099 | +0.686 | 0.766 |
| 2021-04-21 | 4 | +0.012 | 0.025 | +0.388 | 0.390 | +0.031 | 0.039 | +0.279 | 0.292 |
| 2021-05-12 | 4 | +0.021 | 0.063 | +0.145 | 0.256 | -0.003 | 0.060 | +0.092 | 0.226 |
| 2022-06-28 | 2 | +0.030 | 0.063 | +0.150 | 0.232 | +0.030 | 0.063 | +0.146 | 0.222 |
| 2022-07-01 | 5 | -0.106 | 0.159 | -0.028 | 0.148 | -0.084 | 0.129 | -0.012 | 0.138 |
| 2025-09-30 | 3 | +0.073 | 0.088 | -0.204 | 0.220 | +0.069 | 0.085 | -0.183 | 0.201 |
| 2025-10-29 | 1 | +0.244 | 0.244 | -0.552 | 0.552 | +0.231 | 0.231 | -0.498 | 0.498 |
| 2026-10-15 | 7 | +0.018 | 0.019 | -0.269 | 0.269 | +0.006 | 0.008 | -0.216 | 0.216 |
| 2026-10-22 | 12 | +0.099 | 0.113 | -0.229 | 0.230 | +0.092 | 0.106 | -0.160 | 0.162 |
| **all (case-weighted)** | 45 | +0.031 | 0.101 | +0.034 | 0.403 | +0.029 | 0.093 | +0.045 | 0.361 |

Cases where the model failed or EI is non-positive are dropped from the ln error (per-day counts in `n`, `*_n` of the script output).

## Refit theta per excluded day

| day | S_366 | S_589 | L_e | kappa_d | J | n_eval |
|---|---|---|---|---|---|---|
| 2021-04-01 | 0.15992 | 0.048022 | 0.72462 | 0.00042993 | 0.4643 | 23 |
| 2021-04-21 | 0.17592 | 0.034183 | 0.64714 | 0.00055182 | 1.0320 | 33 |
| 2021-05-12 | 0.1537 | 0.028864 | 0.71525 | 0.00058817 | 1.0961 | 26 |
| 2022-06-28 | 0.15701 | 0.039088 | 0.70464 | 0.0004729 | 1.0808 | 23 |
| 2022-07-01 | 0.15364 | 0.055964 | 0.71735 | 0.00035455 | 1.1332 | 23 |
| 2025-09-30 | 0.15429 | 0.038999 | 0.69945 | 0.00047703 | 1.1101 | 23 |
| 2025-10-29 | 0.16058 | 0.0077571 | 0.67918 | 0.00046874 | 1.0295 | 39 |
| 2026-10-15 | 0.15338 | 0.0023281 | 0.683 | 0.00052354 | 1.1723 | 33 |
| 2026-10-22 | 0.15098 | 0.044203 | 0.68104 | 0.00046772 | 1.2812 | 28 |
| base theta* | 0.15733 | 0.03621 | 0.69635 | 0.00048983 | | |

## Spread across the 9 refits

| parameter | base | mean | sd | min | max | sd / |mean| (%) |
|---|---|---|---|---|---|---|
| S_366 | 0.15733 | 0.15772 | 0.00753 | 0.15098 | 0.17592 | 4.8 |
| S_589 | 0.03621 | 0.033267 | 0.0178 | 0.0023281 | 0.055964 | 53.6 |
| L_e | 0.69635 | 0.69463 | 0.0244 | 0.64714 | 0.72462 | 3.5 |
| kappa_d | 0.00048983 | 0.0004816 | 6.83e-05 | 0.00035455 | 0.00058817 | 14.2 |

Not yet finished (no model_final.csv): 2025-10-07, 2025-10-22.
