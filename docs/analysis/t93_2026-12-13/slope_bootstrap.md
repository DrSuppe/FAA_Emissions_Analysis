# Slope-ratio day bootstrap (B=2000, seed=0)

Ratio = model slope / measured slope of NOx EI vs fuel temperature (pilot_and_main, phi_metered 0.47-0.51, x = t_fuel_avg_k), % . CI = percentile interval of the day bootstrap; '--' = fewer than 3 test days (not estimable). `meas slope` = day-bootstrap mean +- std of the measured slope (g/kg/K for EI, 1/K for ln EI): the measurement-side share of the CI width.

## Run: e1

| fuel | era | metric | n cases | n days | ratio % | 68 % CI | 95 % CI | meas slope boot mean +- std |
|---|---|---|---|---|---|---|---|---|
| GS190 | all | EI_NOx | 5 | 3 | 93 | 81 - 152 | 81 - 182 | -0.02326 +- 0.1 |
| GS190 | 2022 | EI_NOx | 5 | 3 | 93 | 81 - 152 | 81 - 182 | -0.02326 +- 0.1 |
| HEFA | all | EI_NOx | 20 | 3 | 109 | -848 - 109 | -857 - 114 | 0.02114 +- 0.016 |
| HEFA | 2025 | EI_NOx | 5 | 2 | -851 | -- | -- | -- |
| HEFA | 2026 | EI_NOx | 15 | 1 | 67 | -- | -- | -- |
| Jet A | all | EI_NOx | 92 | 12 | 64 | 56 - 73 | 50 - 89 | 0.04118 +- 0.0052 |
| Jet A | 2020 | EI_NOx | 1 | 1 | n/a | -- | -- | -- |
| Jet A | 2021 | EI_NOx | 6 | 3 | 165 | -422 - 165 | -440 - 229 | 0.02676 +- 0.074 |
| Jet A | 2022 | EI_NOx | 6 | 3 | 64 | 35 - 80 | 35 - 82 | 0.09191 +- 0.12 |
| Jet A | 2025 | EI_NOx | 18 | 3 | 90 | 54 - 108 | 33 - 530 | 0.0401 +- 0.011 |
| Jet A | 2026 | EI_NOx | 61 | 2 | 57 | -- | -- | -- |
| GS190 | all | lnEI_NOx | 5 | 3 | 116 | 102 - 194 | 101 - 206 | -0.0004012 +- 0.0039 |
| GS190 | 2022 | lnEI_NOx | 5 | 3 | 116 | 102 - 194 | 101 - 206 | -0.0004012 +- 0.0039 |
| HEFA | all | lnEI_NOx | 20 | 3 | 89 | -720 - 89 | -775 - 93 | 0.001558 +- 0.0011 |
| HEFA | 2025 | lnEI_NOx | 5 | 2 | -745 | -- | -- | -- |
| HEFA | 2026 | lnEI_NOx | 15 | 1 | 59 | -- | -- | -- |
| Jet A | all | lnEI_NOx | 92 | 12 | 61 | 54 - 69 | 49 - 84 | 0.002603 +- 0.00033 |
| Jet A | 2020 | lnEI_NOx | 1 | 1 | n/a | -- | -- | -- |
| Jet A | 2021 | lnEI_NOx | 6 | 3 | 158 | -419 - 158 | -436 - 220 | 0.001479 +- 0.0039 |
| Jet A | 2022 | lnEI_NOx | 6 | 3 | 74 | 43 - 84 | 43 - 86 | 0.004831 +- 0.0063 |
| Jet A | 2025 | lnEI_NOx | 18 | 3 | 78 | 48 - 98 | 33 - 517 | 0.002769 +- 0.00085 |
| Jet A | 2026 | lnEI_NOx | 61 | 2 | 53 | -- | -- | -- |

## Run: stageb

| fuel | era | metric | n cases | n days | ratio % | 68 % CI | 95 % CI | meas slope boot mean +- std |
|---|---|---|---|---|---|---|---|---|
| GS190 | all | EI_NOx | 5 | 3 | 61 | 55 - 81 | 28 - 101 | -0.02326 +- 0.1 |
| GS190 | 2022 | EI_NOx | 5 | 3 | 61 | 55 - 81 | 28 - 101 | -0.02326 +- 0.1 |
| HEFA | all | EI_NOx | 20 | 3 | 57 | -197 - 57 | -235 - 58 | 0.02114 +- 0.016 |
| HEFA | 2025 | EI_NOx | 5 | 2 | -215 | -- | -- | -- |
| HEFA | 2026 | EI_NOx | 15 | 1 | 41 | -- | -- | -- |
| Jet A | all | EI_NOx | 89 | 11 | 31 | 26 - 36 | 23 - 46 | 0.04199 +- 0.0052 |
| Jet A | 2021 | EI_NOx | 6 | 3 | 23 | 23 - 87 | 23 - 144 | 0.02676 +- 0.074 |
| Jet A | 2022 | EI_NOx | 6 | 3 | 38 | 18 - 44 | 18 - 48 | 0.09191 +- 0.12 |
| Jet A | 2025 | EI_NOx | 17 | 3 | 52 | 34 - 65 | 19 - 225 | 0.03909 +- 0.011 |
| Jet A | 2026 | EI_NOx | 60 | 2 | 27 | -- | -- | -- |
| GS190 | all | lnEI_NOx | 5 | 3 | 81 | 74 - 121 | 35 - 122 | -0.0004012 +- 0.0039 |
| GS190 | 2022 | lnEI_NOx | 5 | 3 | 81 | 74 - 121 | 35 - 122 | -0.0004012 +- 0.0039 |
| HEFA | all | lnEI_NOx | 20 | 3 | 48 | -174 - 48 | -227 - 49 | 0.001558 +- 0.0011 |
| HEFA | 2025 | lnEI_NOx | 5 | 2 | -197 | -- | -- | -- |
| HEFA | 2026 | lnEI_NOx | 15 | 1 | 36 | -- | -- | -- |
| Jet A | all | lnEI_NOx | 89 | 11 | 31 | 26 - 36 | 24 - 47 | 0.002654 +- 0.00033 |
| Jet A | 2021 | lnEI_NOx | 6 | 3 | 23 | 23 - 99 | 23 - 159 | 0.001479 +- 0.0039 |
| Jet A | 2022 | lnEI_NOx | 6 | 3 | 47 | 25 - 49 | 25 - 53 | 0.004831 +- 0.0063 |
| Jet A | 2025 | lnEI_NOx | 17 | 3 | 48 | 30 - 62 | 19 - 242 | 0.002693 +- 0.00085 |
| Jet A | 2026 | lnEI_NOx | 60 | 2 | 26 | -- | -- | -- |

## Reading

1. 95 % CIs excluding 1 (run e1): Jet A/all/EI_NOx (64 %); Jet A/2022/EI_NOx (64 %); GS190/all/lnEI_NOx (116 %); GS190/2022/lnEI_NOx (116 %); HEFA/all/lnEI_NOx (89 %); Jet A/all/lnEI_NOx (61 %); Jet A/2022/lnEI_NOx (74 %).
2. 95 % CIs containing 1 (not distinguishable from a perfect slope): GS190/all/EI_NOx; GS190/2022/EI_NOx; HEFA/all/EI_NOx; Jet A/2021/EI_NOx; Jet A/2025/EI_NOx; Jet A/2021/lnEI_NOx; Jet A/2025/lnEI_NOx.
3. 95 % CIs of e1 excluding the stageb point ratio: GS190/all/EI_NOx (E1 93 vs B 61 %); GS190/2022/EI_NOx (E1 93 vs B 61 %); Jet A/all/EI_NOx (E1 64 vs B 31 %); GS190/all/lnEI_NOx (E1 116 vs B 81 %); GS190/2022/lnEI_NOx (E1 116 vs B 81 %); Jet A/all/lnEI_NOx (E1 61 vs B 31 %).
4. 12 of 14 estimable groups have only 3-6 test days; their percentile CIs are unstable (draws with a near-zero measured slope give ratios of order +-10, so a CI end can be far from the point value).
5. Case selection is a reverse-engineered reproduction of the F23b set (see script header); GS190 (5 cases) does not reproduce the F23b value and its CI is not informative.
