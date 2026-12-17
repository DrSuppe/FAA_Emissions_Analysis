# T183: four data-only discriminators for the fuel-temperature NOx mechanism (2026-12-16)

Script `t183_discriminators.py` (stored data, seed 0, B = 2000; output `t183_output.txt`, `t183_results.json`). Join, band and AICc as in t169/t170 (band = pilot_and_main, 0.5-1.5 MPa P4, phi_metered 0.47-0.51; Jet A set of 89 cases reproduces the t170 AICc to 0.0). Day offsets are dummies. Slopes are d ln EI_NOx per 100 K unless stated. Intervals are 95 % percentile bootstrap. No commits, no model runs.

## 1. Pilot-only slope at flat T3

| quantity | value | interval | how |
|---|---|---|---|
| HEFA 2025-11-12 pilot-only (n 9, 298-507 K, T3 627-635 K) | 0.054 | 0.047-0.062 | case bootstrap (one day) |
| same, phi control | 0.045 | 0.013-0.069 | case bootstrap |
| pm band slope, Jet A, T <= 480 K, phi control (5 days, n 67) | 0.357 | 0.316-0.376 | day bootstrap |
| pm band slope, HEFA, T <= 480 K (10-19 only, n 14; the other HEFA days drop out below 3 band cases at T <= 480 K) | 0.378 | 0.304-0.489 | case bootstrap |
| pm slope, same day as the pilot-only run (11-12, all phi, phi control, n 10, T <= 480 K) | 0.227 | 0.176-0.296 | case bootstrap |
| **ratio pilot-only / pm Jet A** | 0.15 (phi ctrl 0.13) | 0.13-0.18 (0.04-0.20) | independent resamples |
| **ratio pilot-only / pm HEFA band** | 0.14 (0.12) | 0.11-0.19 (0.03-0.19) | |
| **ratio, same-day pm (11-12)** | 0.24 (0.20) | 0.17-0.32 (0.05-0.32) | |
| pooled pilot-only, ln EI on T + T3 + phi + day offsets, 4 days n 34 | 0.044 | 0.034-0.267 (day boot, 4 days) | |
| same, 6 days n 38 (statistics-note set) | 0.102 (T only 0.132, T + T3 0.097) | OLS se 0.006 only | `t183_1_pooled_variants.csv` |

- The 1/6 to 1/3 range quoted earlier is reproduced: ratio 0.12-0.24 with the CI upper ends at 0.19-0.32. The tighter intervals understate uncertainty: the numerator is one day, so no day-level scatter exists, and phi control widens it 3-5x because phi drifts 0.300 to 0.287 along that day.
- The T3-adjusted pooled slope is not identified robustly. Within every usable pilot-only day T and T3 correlate at 0.94-0.996; on two of the four days the T range is 10-37 K, so the T3 coefficient (0.29 per 100 K, about 0.0029 per K) comes from T3-sweep days and the adjusted fuel-T slope swings between 0.044 (n 34) and 0.102 (n 38) depending on whether two n = 2 days are kept. Treat the pooled value as 0.04-0.10, not as a second estimate with a small interval.
- **What the ratio bounds.** If the pilot zone in the full flame responded as the pilot-only flame does (ln slope s_p ~ 0.05), it can contribute at most f_p x 0.05 to the pm ln slope of 0.23-0.38, with f_p <= 1 the pilot-zone share of NOx. So the pilot circuit accounts for at most about 15-25 % of the response (upper CI ends about 0.20-0.32) and plausibly less. This is an upper bound on one assumption only: the pilot zone in the full flame (phi 0.29 pilot-only against 0.47-0.51, T3 627 K against 700-780 K) behaves like the isolated one. [Medium: single flat-T3 day, different flame, no day-level sd]
- Paper sentences: "Heating only the pilot fuel, with the main circuit off and the air temperature held at about 630 K, raised EI_NOx by about 5 % per 100 K on the one test day that satisfied both conditions, against 23 to 38 % per 100 K for the full flame. The pilot circuit can therefore account for at most about a fifth to a quarter of the observed response, if the isolated pilot flame is representative of the pilot zone in the full flame. The estimate rests on a single day with nine cases, so it has no day-to-day uncertainty, and the pilot-only flame operates at a much leaner overall equivalence ratio. We read it as an upper bound on the pilot share, not as a measured share."

## 2. phi x T interaction on the phi-sweep days

Rule as in the statistics note (within-day phi range >= 0.10 at a fuel-temperature range < 30 K, groups of >= 4 cases, greedy 30 K windows within day) gives 13 groups on 9 days, 77 cases (`t183_2_sweep_groups.csv`); the note's 4 cold + 3 hot days are the subset on 6 days, 59 cases (the note's 63 is not reproduced exactly; the difference is which small groups are counted). Model: ln EI = a_day + b phi + c T + d phi T with phi in 0.1 and T in 100 K units about 0.45 and 450 K.

| set | n, days | d (per 0.1 phi per 100 K) | d interval (day bootstrap) | d interval (day + case) | c at phi 0.45 |
|---|---|---|---|---|---|
| all sweep groups (Jet A, GS190, HEFA) | 77, 9 | -0.089 (OLS se 0.025) | -0.127 to -0.033 | -0.165 to +0.005 | 0.084 (0.016-0.230) |
| the note's 6 days | 59, 6 | -0.098 (se 0.036) | -0.169 to +0.006 | not run | 0.084 |
| Jet A only | 42, 6 | -0.070 (se 0.028) | -0.122 to -0.014 | -0.186 to +0.046 | 0.230 (-1.18 to 0.30) |
| all, fuel offsets instead of day offsets | 77 | -0.084 (se 0.028) | | | 0.121 |

- Fuel-temperature slope grows toward lean phi: all-set values 0.147, 0.111, 0.075, 0.039 per 100 K at phi 0.38, 0.42, 0.46, 0.50 (a change of 0.036 per 0.1 phi); Jet A only 0.28 to 0.19 over the same range. Equivalently the phi slope falls with fuel temperature: 0.53 (370 K), 0.46 (450 K), 0.34 (580 K) per 0.1 phi. The per-level phi slopes in `t183_2_phi_slopes_by_level.csv` show the same fall (cold 0.39-0.62, hot 0.27-0.48 per 0.1 phi), with one exception (HEFA 11-12 at 586 K, 0.48 +- 0.13).
- Sign is the same in every variant. The interval excludes zero with day resampling alone and touches zero with the two-stage bootstrap; with 6-9 days I read it as a lean, not a detection. [Medium for the sign, Low for the size]
- Cautions. (i) d is identified mainly from the within-group phi slopes at different levels, so it survives day offsets; the T coefficient c is not (only days with several levels inform it) and sits well below the matched-band 0.30, so do not quote the absolute slopes in the bullet above, only their trend. (ii) Part of d can be saturation: the hot levels are on the flat part of the concave T curve and the richest phi cases there may compress. (iii) Fuels are mixed (GS190 and HEFA days carry weight).
- Reading: favours the explanation in which the fuel-temperature effect matters more where the bulk is lean (flame position and burnout, mechanism C) over near-stoichiometric pockets whose gain would be expected to track the rich end (A). A pocket mechanism can also give a larger relative effect at lean mean phi, so this is a lean, not a separation. [Low-Medium]
- Paper sentences: "On the days where the equivalence ratio was varied at fixed fuel temperature, the response of ln EI_NOx to equivalence ratio weakened as the fuel was heated (0.53 per 0.1 in phi at 370 K, 0.34 at 580 K). The fuel-temperature slope is correspondingly larger at lean conditions, by about 0.04 per 100 K for each 0.1 decrease in phi, with a 95 % interval that excludes zero by day resampling but not by a two-stage bootstrap. A larger effect at leaner conditions fits a change in flame position or burnout better than a growing share of near-stoichiometric burning, but the interval does not exclude either."

## 3. Curvature with density and momentum proxies

rho_L(T) = 813.6 - 0.70 (T - 288.15) kg/m3 (813.6 from the fuel table; slope -0.70 kg/m3/K is [recalled, unverified: check against CRC Handbook p. 635 / the fuel supplier's density-temperature table before quoting]). x = 1/rho_L; x = rho_L^-0.5 (momentum-flux ratio^0.5 at fixed mass flow, u ~ 1/rho_L); x = sqrt(dP_main) from the logged `main_fuel_pressure_pa - p4_pa` (rho u^2 = 2 dP, so (rho u^2)^0.5 ~ sqrt(dP)). Same sets and AICc as t170 (`t183_3_density_momentum_fits.csv`).

AICc, linear / quadratic (lower is better):

| set (n) | T | 1/T | 1/rho_L | rho^-0.5 | sqrt(dP) measured |
|---|---|---|---|---|---|
| 10-15 (27) | -42.6 / -88.8 | -81.6 / -88.0 | -23.9 / -88.8 | -28.1 / -88.9 | +54 / +55 |
| 10-22 (34) | -31.4 / -146.9 | -117.0 / -114.9 | -9.9 / -147.1 | -14.7 / -152.7 | +76 / +77 |
| both days (61) | -46.5 / -210.8 | -184.9 / -182.6 | -8.7 / -211.0 | -17.2 / -215.1 | +156 / +131 |
| full set (89) | +10.5 / -78.7 | -67.4 / -67.2 | +46.2 / -80.3 | +37.7 / -80.8 | +225 / +225 |

- Linear: density and momentum fit worse than T by 15-37 AICc units on the sweep days and by 27-36 on the full set, and worse than 1/T by 100-190. The quadratic term stays large (|t| 15-44, p < 1e-13 everywhere): the convex map does not remove the curvature. [Verified, computed]
- Quadratic: all T-like transforms are within 4-5 units of each other (rho^-0.5 is 4.3 better than T on both days). This is not evidence for density or momentum; rho_L is linear in T over the range, so a quadratic in 1/rho_L or rho^-0.5 spans nearly the same function space as a quadratic in T. Quadratic comparisons cannot discriminate these transforms; only the linear fits can. [Verified, algebra]
- Measured dP_main (0.48-1.05 bar per day) is unusable as a momentum proxy: its day-wise slope with T ranges from -0.04 to +0.94 bar per 100 K (density alone predicts +0.06), within-day r from -0.72 to +0.96, and the fits have rms 2.4-3.4 g/kg against 0.16-0.6 for the other x. Consistent with the transducer-resolution caveat; it neither supports nor contradicts the density route. [Verified, computed; Medium on the reading]
- Side finding to carry back: on the two sweep days a quadratic in T beats a linear 1/T model by 26 AICc units (-210.8 against -184.9; rms 0.162 against 0.204), and on the full set by 11, despite one more parameter. "Linear in 1/T" is the better of the one-parameter shapes, not an adequate description by itself on the sweep days. (Per day: 30 units on 10-22 and 7 on 10-15.) [Verified, computed]
- Paper sentences: "A response driven by liquid momentum or density would depend on the reciprocal of the fuel density or its square root. Over the tested range the density changes by about 9 to 10 % per 100 K, nearly linearly, and fits using these variables are 15 to 37 AICc units worse than a linear fit in temperature and about 100 to 190 units worse than a linear fit in 1/T on the sweep days; the curvature remains significant. The measured main-circuit pressure drop is too small and too noisy (0.5 to 1 bar) to serve as a momentum proxy. These results weaken a density or momentum control of fuel placement, but they cannot exclude it, because the density is linear in temperature and any additional curve can be absorbed by a quadratic term."

## 4. HEFA shift test

Jet A matched-band curve: quadratic in T with day offsets (9 days, 89 cases, 298-584 K, centred offsets); HEFA band: 3 days, 20 cases, 299-583 K. Model EI_HEFA = A f_JetA(T + dT), shift searched on -80..80 K in 1 K steps, f evaluated with T clipped to the Jet A range. Bootstrap: Jet A days, HEFA days, cases within day, Jet A curve refitted each time.

| fit | dT | A | RSS (g/kg)^2 | bootstrap interval |
|---|---|---|---|---|
| dT and A free | 38 K | 0.87 | 41.2 | dT -78 to +80 (23 % of replicates at the grid edge); A 0.75-0.98; P(dT >= 15 K) = 0.79 |
| A only | 0 | 0.94 | 64.9 | A 0.75-1.01 |
| dT only | -1 K | 1 | 87.2 | dT -80 to +17 |
| dT, A and per-day HEFA offsets | 80 K (edge) | 1.54 | 18.5 | not usable |

- Profile in dT (A free): within 2 AIC of the minimum from 21 to 57 K, conditional on the Jet A curve being exact. Bootstrap probability that dT falls in 5-10 K: 0.09; in 20-26 K: 0.09. Property offsets: viscosity 5-10 K [Low], volatility 20-26 K (D86 T10 -21 K, T50 -26 K) [Verified from the fuel table].
- Reading: freeing both parameters lowers RSS by 37 % relative to amplitude only (64.9 to 41.2), which is a lean toward a shift of about 20-55 K. But the bootstrap interval spans the whole search range and the per-day-offset variant runs to the edge, so with three HEFA days the interval is **not informative**: it contains both offset families and a pure amplitude change. The preferred point estimate (38 K) is above the volatility offset and well above the viscosity offset. Hot HEFA cases fall at the Jet A range limit (clipping) so the shift is only constrained where the curve still has slope. [Low]
- Paper sentences: "If the response were a common function of a fuel property that is offset between fuels, the HEFA curve would equal the Jet A curve shifted in fuel temperature. Fitting a shift and an amplitude to the three HEFA days gives a shift of about 38 K and an amplitude of 0.87 with a 95 % interval running across the whole search range of plus or minus 80 K, so the data cannot separate the 5 to 10 K offset expected from viscosity from the 20 to 26 K expected from volatility, nor from a pure amplitude difference. The point estimate leans toward the larger volatility-type offset."

## Conclusions

| item | result | tag |
|---|---|---|
| 1 pilot circuit | ratio 0.12-0.24 (0.03-0.32); pilot share of the pm response <= ~15-25 % if the isolated flame is representative | Medium |
| 2 phi x T | d = -0.09 (-0.13 to -0.03 day boot; -0.17 to +0.005 two-stage); slope grows toward lean by ~0.04 per 100 K per 0.1 phi; mild lean to C over A | Medium sign, Low size |
| 3 density/momentum | linear fits 15-37 AICc worse than T, ~100-190 worse than 1/T; quadratics indistinguishable (rho linear in T); dP column unusable | Verified computed; reading Medium |
| 4 HEFA shift | dT 38 K, A 0.87; interval spans +-80 K, uninformative; lean to >= 15 K (P 0.79) | Low |

Files: `t183_discriminators.py`, `t183_output.txt`, `t183_results.json`, `t183_1_pilot_days.csv`, `t183_1_pooled_variants.csv`, `t183_2_sweep_groups.csv`, `t183_2_phi_slopes_by_level.csv`, `t183_2_phi_x_T.png`, `t183_3_density_momentum_fits.csv`, `t183_3_dp_main_by_day.csv`, `t183_3_density_momentum.png`, `t183_4_profile.csv`, `t183_4_hefa_shift.png`.
