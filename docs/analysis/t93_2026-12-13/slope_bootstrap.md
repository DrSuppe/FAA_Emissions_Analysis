# Slope-ratio day bootstrap (B=2000, seed=0)

Ratio = model slope / measured slope of NOx EI vs fuel temperature (pilot_and_main, phi_metered per-fuel band: GS190 0.51-0.56, others 0.47-0.51 (F13), x = t_fuel_avg_k), % . CI = percentile interval of the day bootstrap; '--' = fewer than 3 test days (not estimable). `meas slope` = day-bootstrap mean +- std of the measured slope (g/kg/K for EI, 1/K for ln EI): the measurement-side share of the CI width.

## Run: e1

| fuel | era | metric | n cases | n days | ratio % | within-day ratio % | 68 % CI | 95 % CI | meas slope boot mean +- std |
|---|---|---|---|---|---|---|---|---|---|
| GS190 | all | EI_NOx | 9 | 3 | 115 | 79 | 88 - 151 | 71 - 729 | 0.02997 +- 0.021 |
| GS190 | 2022 | EI_NOx | 9 | 3 | 115 | 79 | 88 - 151 | 71 - 729 | 0.02997 +- 0.021 |
| HEFA | all | EI_NOx | 20 | 3 | 109 | 81 | -848 - 109 | -857 - 114 | 0.02114 +- 0.016 |
| HEFA | 2025 | EI_NOx | 5 | 2 | -851 | -857 | -- | -- | -- |
| HEFA | 2026 | EI_NOx | 15 | 1 | 67 | 67 | -- | -- | -- |
| Jet A | all | EI_NOx | 92 | 12 | 64 | 59 | 56 - 73 | 50 - 89 | 0.04118 +- 0.0052 |
| Jet A | 2020 | EI_NOx | 1 | 1 | n/a | n/a | -- | -- | -- |
| Jet A | 2021 | EI_NOx | 6 | 3 | 165 | 79 | -422 - 165 | -440 - 229 | 0.02676 +- 0.074 |
| Jet A | 2022 | EI_NOx | 6 | 3 | 64 | 78 | 35 - 80 | 35 - 82 | 0.09191 +- 0.12 |
| Jet A | 2025 | EI_NOx | 18 | 3 | 90 | 80 | 54 - 108 | 33 - 530 | 0.0401 +- 0.011 |
| Jet A | 2026 | EI_NOx | 61 | 2 | 57 | 55 | -- | -- | -- |
| GS190 | all | lnEI_NOx | 9 | 3 | 133 | 96 | 109 - 183 | 84 - 801 | 0.001582 +- 0.00092 |
| GS190 | 2022 | lnEI_NOx | 9 | 3 | 133 | 96 | 109 - 183 | 84 - 801 | 0.001582 +- 0.00092 |
| HEFA | all | lnEI_NOx | 20 | 3 | 89 | 70 | -720 - 89 | -775 - 93 | 0.001558 +- 0.0011 |
| HEFA | 2025 | lnEI_NOx | 5 | 2 | -745 | -682 | -- | -- | -- |
| HEFA | 2026 | lnEI_NOx | 15 | 1 | 59 | 59 | -- | -- | -- |
| Jet A | all | lnEI_NOx | 92 | 12 | 61 | 55 | 54 - 69 | 49 - 84 | 0.002603 +- 0.00033 |
| Jet A | 2020 | lnEI_NOx | 1 | 1 | n/a | n/a | -- | -- | -- |
| Jet A | 2021 | lnEI_NOx | 6 | 3 | 158 | 81 | -419 - 158 | -436 - 220 | 0.001479 +- 0.0039 |
| Jet A | 2022 | lnEI_NOx | 6 | 3 | 74 | 83 | 43 - 84 | 43 - 86 | 0.004831 +- 0.0063 |
| Jet A | 2025 | lnEI_NOx | 18 | 3 | 78 | 65 | 48 - 98 | 33 - 517 | 0.002769 +- 0.00085 |
| Jet A | 2026 | lnEI_NOx | 61 | 2 | 53 | 51 | -- | -- | -- |

## Run: stageb

| fuel | era | metric | n cases | n days | ratio % | within-day ratio % | 68 % CI | 95 % CI | meas slope boot mean +- std |
|---|---|---|---|---|---|---|---|---|---|
| GS190 | all | EI_NOx | 8 | 3 | 44 | 32 | 32 - 68 | 25 - 76 | 0.02657 +- 0.0029 |
| GS190 | 2022 | EI_NOx | 8 | 3 | 44 | 32 | 32 - 68 | 25 - 76 | 0.02657 +- 0.0029 |
| HEFA | all | EI_NOx | 20 | 3 | 57 | 44 | -197 - 57 | -235 - 58 | 0.02114 +- 0.016 |
| HEFA | 2025 | EI_NOx | 5 | 2 | -215 | -168 | -- | -- | -- |
| HEFA | 2026 | EI_NOx | 15 | 1 | 41 | 41 | -- | -- | -- |
| Jet A | all | EI_NOx | 89 | 11 | 31 | 27 | 26 - 36 | 23 - 46 | 0.04199 +- 0.0052 |
| Jet A | 2021 | EI_NOx | 6 | 3 | 23 | 29 | 23 - 87 | 23 - 144 | 0.02676 +- 0.074 |
| Jet A | 2022 | EI_NOx | 6 | 3 | 38 | 40 | 18 - 44 | 18 - 48 | 0.09191 +- 0.12 |
| Jet A | 2025 | EI_NOx | 17 | 3 | 52 | 39 | 34 - 65 | 19 - 225 | 0.03909 +- 0.011 |
| Jet A | 2026 | EI_NOx | 60 | 2 | 27 | 24 | -- | -- | -- |
| GS190 | all | lnEI_NOx | 8 | 3 | 55 | 41 | 40 - 91 | 31 - 100 | 0.001447 +- 0.00019 |
| GS190 | 2022 | lnEI_NOx | 8 | 3 | 55 | 41 | 40 - 91 | 31 - 100 | 0.001447 +- 0.00019 |
| HEFA | all | lnEI_NOx | 20 | 3 | 48 | 39 | -174 - 48 | -227 - 49 | 0.001558 +- 0.0011 |
| HEFA | 2025 | lnEI_NOx | 5 | 2 | -197 | -138 | -- | -- | -- |
| HEFA | 2026 | lnEI_NOx | 15 | 1 | 36 | 36 | -- | -- | -- |
| Jet A | all | lnEI_NOx | 89 | 11 | 31 | 26 | 26 - 36 | 24 - 47 | 0.002654 +- 0.00033 |
| Jet A | 2021 | lnEI_NOx | 6 | 3 | 23 | 31 | 23 - 99 | 23 - 159 | 0.001479 +- 0.0039 |
| Jet A | 2022 | lnEI_NOx | 6 | 3 | 47 | 46 | 25 - 49 | 25 - 53 | 0.004831 +- 0.0063 |
| Jet A | 2025 | lnEI_NOx | 17 | 3 | 48 | 33 | 30 - 62 | 19 - 242 | 0.002693 +- 0.00085 |
| Jet A | 2026 | lnEI_NOx | 60 | 2 | 26 | 24 | -- | -- | -- |

## Reading

1. 95 % CIs excluding 1 (run e1): Jet A/all/EI_NOx (64 %); Jet A/2022/EI_NOx (64 %); HEFA/all/lnEI_NOx (89 %); Jet A/all/lnEI_NOx (61 %); Jet A/2022/lnEI_NOx (74 %).
2. 95 % CIs containing 1 (not distinguishable from a perfect slope): GS190/all/EI_NOx; GS190/2022/EI_NOx; HEFA/all/EI_NOx; Jet A/2021/EI_NOx; Jet A/2025/EI_NOx; GS190/all/lnEI_NOx; GS190/2022/lnEI_NOx; Jet A/2021/lnEI_NOx; Jet A/2025/lnEI_NOx.
3. Comparing E1 and Stage B by whether one point ratio lies inside the other's CI is NOT valid: the two ratios share the measured-slope denominator and the same day draws (bootstrap correlation about 0.86). Use the paired table below.
4. 12 of 14 estimable groups have only 3-6 test days; their percentile CIs are unstable (draws with a near-zero measured slope give ratios of order +-10, so a CI end can be far from the point value).
5. Case selection is a reverse-engineered reproduction of the F23b set (see script header); GS190 uses its own phi band 0.51-0.56 (F13).
6. GS190 95 % intervals (3 days, upper end 700-800 %) are not quotable; Stage B's GS190 set has 8 cases vs E1's 9 in the per-run tables (the paired table uses the common cases only).

## Paired comparison E1 - Stage B (common cases, same day draws)

Ratios in %, difference in percentage points. P = bootstrap fraction of draws with diff <= 0. Within-day = day fixed-effect slope ratio (point estimate).

| fuel | era | metric | n cases | n days | E1 % | Stage B % | diff pts | 68 % CI | 95 % CI | P(diff<=0) | within-day E1 / B % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GS190 | all | EI_NOx | 8 | 3 | 95 | 44 | 52 | 47 - 57 | 45 - 62 | 0.000 | 79 / 32 |
| GS190 | 2022 | EI_NOx | 8 | 3 | 95 | 44 | 52 | 47 - 57 | 45 - 62 | 0.000 | 79 / 32 |
| HEFA | all | EI_NOx | 20 | 3 | 109 | 57 | 52 | -613 - 52 | -689 - 57 | 0.271 | 81 / 44 |
| HEFA | 2025 | EI_NOx | 5 | 2 | -851 | -215 | -636 | -- | -- | -- | -857 / -168 |
| HEFA | 2026 | EI_NOx | 15 | 1 | 67 | 41 | 26 | -- | -- | -- | 67 / 41 |
| Jet A | all | EI_NOx | 89 | 11 | 66 | 31 | 35 | 30 - 40 | 26 - 48 | 0.000 | 59 / 27 |
| Jet A | 2021 | EI_NOx | 6 | 3 | 165 | 23 | 142 | -511 - 142 | -527 - 142 | 0.228 | 79 / 29 |
| Jet A | 2022 | EI_NOx | 6 | 3 | 64 | 38 | 26 | 17 - 34 | 17 - 38 | 0.000 | 78 / 40 |
| Jet A | 2025 | EI_NOx | 17 | 3 | 95 | 52 | 43 | 24 - 55 | 14 - 305 | 0.000 | 83 / 39 |
| Jet A | 2026 | EI_NOx | 60 | 2 | 58 | 27 | 31 | -- | -- | -- | 55 / 24 |
| GS190 | all | lnEI_NOx | 8 | 3 | 114 | 55 | 59 | 55 - 67 | 53 - 70 | 0.000 | 96 / 41 |
| GS190 | 2022 | lnEI_NOx | 8 | 3 | 114 | 55 | 59 | 55 - 67 | 53 - 70 | 0.000 | 96 / 41 |
| HEFA | all | lnEI_NOx | 20 | 3 | 89 | 48 | 41 | -546 - 41 | -549 - 45 | 0.271 | 70 / 39 |
| HEFA | 2025 | lnEI_NOx | 5 | 2 | -745 | -197 | -547 | -- | -- | -- | -682 / -138 |
| HEFA | 2026 | lnEI_NOx | 15 | 1 | 59 | 36 | 23 | -- | -- | -- | 59 / 36 |
| Jet A | all | lnEI_NOx | 89 | 11 | 62 | 31 | 31 | 28 - 36 | 25 - 43 | 0.000 | 56 / 26 |
| Jet A | 2021 | lnEI_NOx | 6 | 3 | 158 | 23 | 135 | -520 - 135 | -535 - 135 | 0.228 | 81 / 31 |
| Jet A | 2022 | lnEI_NOx | 6 | 3 | 74 | 47 | 27 | 17 - 33 | 17 - 37 | 0.000 | 83 / 46 |
| Jet A | 2025 | lnEI_NOx | 17 | 3 | 82 | 48 | 35 | 21 - 45 | 14 - 275 | 0.000 | 67 / 33 |
| Jet A | 2026 | lnEI_NOx | 60 | 2 | 54 | 26 | 28 | -- | -- | -- | 52 / 24 |

### Reading of the paired difference

- The paired difference answers whether E1 has a steeper model slope than Stage B on the same cases and days; it removes the shared measurement noise that makes the unpaired CIs misleading.
- Limits: both models are held fixed (no refit per draw), so only test-day sampling is propagated, not parameter uncertainty.
- 52 of the 92 E1 Jet A cases are E1 CAL cases, so the E1 side is in-sample for those.
- 60 of the 89 Jet A cases lie on two 2026 days; the all-era result is dominated by them, and 2026 alone has 2 days (not estimable).
- Groups with < 3 days show the point difference only; 3-day groups (HEFA, GS190, Jet A 2021/22/25) have unstable CIs and should not be quoted.
