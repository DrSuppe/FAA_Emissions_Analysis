# T181 Exhaust observables vs fuel temperature, and model scoring (stored data only)

Script `t181_exhaust_observables.py`; outputs `t181_exhaust_observables.csv` (pooled slopes), `t181_perday.csv`,
`t181_model_scoring.csv`, `t181_exhaust_observables.png`. Hardens section 1 of `../mechanism_plenum_2026-12-16_chemistry.md` (F55).
No model runs, no commits.

## Method
- Cases: `cases.csv` joined to `emissions_cases.csv` as in `t169_saturating_fit.py`; pilot_and_main, p4 0.5-1.5 MPa.
  Bands: Jet A and HEFA phi_metered 0.47-0.51, GS190 0.51-0.56, Jet A lean phi < 0.42. Days with n < 2 dropped (an offset would absorb them).
- Slope per 100 K = pooled within-day OLS slope, i.e. regression with one offset per day. 95 % CI = percentile over B = 2000 day-bootstraps (seed 0).
  Few days means the CI is coarse: HEFA has 2 days (one sweep day), GS190 3 days (one sweep day), lean 4 days. Treat those as direction only [High].
- N2O EI (g/kg) is derived per case as n2o_ppm x (44.01/46.01) x EI_NO2/NO2_ppm (the pipeline's NO2 g/kg per ppm factor); the pipeline has no N2O EI.
- Ambient N2O: `reduction/pipeline.py` applies **no** ambient N2O correction (only ambient CO2 in the carbon balance; `n2o_ppm_mean` is the raw FTIR mean times the water factor). So "excess" = raw - 0.337 ppm.
  The 0.337 ppm is NOAA GML global mean for ~2023, **as recalled, unverified**; verify at https://gml.noaa.gov/ccgg/trends_n2o/ . A constant offset does not change the ppm slope, only the log slope and the percent fall.
- FTIR detection limit: `docs/data/mks_multigas_2030_specs.md` lists NO, NO2, CO, CO2 only (NO2 24 ppb/5 min, 0.4 ppm/1 s). **N2O has no detection limit or accuracy in that file**, so the fall cannot be compared with a stated limit. The datasheet N2O value needs to be looked up (T173 follow-up).

## Measured slopes per +100 K T_fuel, day offsets, [95 % day-bootstrap CI]

| Quantity | Jet A matched (89 cases, 9 days) | HEFA matched (19, 2 d) | GS190 matched (9, 3 d) | Jet A lean (21, 4 d) |
|---|---|---|---|---|
| N2O [ppm] | -0.084 [-0.124, -0.062] | -0.068 [-0.094, -0.011] | -0.043 [-0.061, n/a*] | -0.102 [-0.198, -0.072] |
| N2O EI [g/kg] | -0.0062 [-0.0095, -0.0045] | -0.0045 [-0.0064, -0.0002] | -0.0032 | -0.0088 [-0.0184, -0.0022] |
| d ln N2O raw | -0.12 [-0.17, -0.09] | -0.10 [-0.14, -0.02] | -0.09 | -0.10 [-0.18, -0.07] |
| d ln N2O excess (raw - 0.337) | -0.25 [-0.32, -0.18] | -0.21 [-0.28, -0.06] | -0.29 | -0.14 [-0.25, -0.11] |
| NO2/NOx | -0.012 [-0.017, -0.005] | -0.014 [-0.021, +0.004] | -0.007 | -0.025 [-0.059, +0.055] |
| NO [ppm wet] | +59 [45, 69] | +41 [-4, 62] | +45 | +21 [6, 32] |
| NO2 [ppm wet] | +2.5 [1.7, 3.4] | +1.8 [0.2, 2.5] | +1.3 | +2.7 [1.7, 8.6] |
| d ln NO | +0.31 [0.24, 0.38] | +0.25 [-0.03, 0.38] | +0.19 | +0.23 [0.03, 0.40] |
| d ln NO2 | +0.15 [0.11, 0.21] | +0.10 [0.01, 0.14] | +0.08 | +0.10 [0.06, 0.38] |
| d ln NOx | +0.30 [0.22, 0.36] | +0.23 [-0.02, 0.35] | +0.18 | +0.20 [0.10, 0.32] |
| d ln CO | -0.23 [-0.39, -0.15] | -0.22 [-0.33, +0.02] | -0.31 | -0.25 [-0.47, +0.09] |
| d ln CO / d ln NOx (pooled) | -0.79 [-1.45, -0.61] | -0.94 [only 2 days] | -1.74 [1 usable day] | -1.26 [-1.46, +0.87] |

*GS190 and HEFA upper CI ends are meaningless where a resample holds no sweep day (one sweep day each). Bin means (raw, pooled, no day offset):
N2O Jet A 290-340 K 0.78 ppm (n 16) vs 560-620 K 0.61 ppm (n 4); excess 0.44 -> 0.27 ppm (-38 %). HEFA 0.77 -> 0.61 (n 4, 2). GS190 has no case below 340 K (only 560-620 K: 0.38 ppm, n 2).
Jet A NO2/NOx 0.096 -> 0.072; NO 132 -> 238 ppm, NO2 14.1 -> 18.2 ppm (absolute NO2 rises 29 %, NO rises 80 %, so the ratio falls).
Per-day (sweep days, span > 100 K, n >= 5), Jet A: d ln N2O -0.19, -0.01, -0.15, -0.10 per 100 K; d ln CO/d ln NOx -0.90, (+0.84, no response day 2025-10-29), -0.71, -0.68 (`t181_perday.csv`).

Reading, [Medium-High]: (a) N2O falls with fuel heating in every fuel and in the lean band, same sign on 3 of 4 Jet A sweep days; (b) NO2/NOx falls because NO rises about 3x faster than NO2 in log terms (0.31 vs 0.15), not because NO2 falls; (c) CO falls about 0.8 per unit ln NOx rise. The 2025-10-29 day (n 6, no NOx response) is the one exception and it is also the day with no N2O response, so N2O tracks the combustion change, not the thermometry [Medium].
N2O caveat [Low]: values 0.4-1.2 ppm raw are 1-2 orders above the NO2 detection limit scale but N2O's limit is not documented here; the fall (0.17 ppm raw) is consistent across days, but a cross-sensitivity of the N2O band to hot H2O/CO/NO cannot be excluded without the datasheet. Ambient subtraction makes the relative fall larger (-38 % instead of -22 %); the **ppm slope is background-independent**.

## Model scoring (`model_final.csv` on disk; same cases, pooled day-offset slopes per 100 K, T_fuel from cases.csv)
Columns present in all: X_CO, X_NO, X_NO2, X_N2O, X_UHC per case (sample-point mole fractions), so NO2/NOx, ln CO, ln NOx, ln N2O are scored. 2026-12-15_stageb_e1_hpo and _sat have **no model_final.csv yet** (fit in progress / not written); scored: stageb (baseline), e1, e1_fixs589, e1_lowS, e1_rmfix.

Jet A matched (87-89 cases, 9 days), measured: d NO2/NOx -0.012, d ln N2O -0.12, d ln NOx +0.30, d ln CO -0.23, ratio -0.79.

| Network | d NO2/NOx | d ln N2O | d ln NOx | d ln CO | ratio CO/NOx |
|---|---|---|---|---|---|
| baseline (12-11) | -0.014 [-0.031,-0.010] | **+0.033** [0.024,0.059] | +0.08 [0.07,0.11] | -0.24 | -3.0 [-3.9,-2.7] |
| e1 (12-11) | -0.017 | **+0.043** | +0.16 | -0.27 | -1.66 [-2.4,-1.3] |
| e1_fixs589 | -0.014 | +0.034 | +0.09 | -0.23 | -2.4 |
| e1_lowS | -0.018 | +0.044 | +0.16 | -0.28 | -1.7 |
| e1_rmfix (12-14) | -0.016 [-0.034,-0.011] | **+0.041** [0.033,0.068] | +0.14 [0.13,0.18] | -0.26 [-0.43,-0.20] | -1.84 [-2.5,-1.5] |

Jet A lean (21 cases, 4 d), measured: d NO2/NOx -0.025 [-0.06,+0.06], d ln N2O -0.10, d ln CO -0.25 [-0.47,+0.09], ratio -1.26 [-1.46,+0.87]. Model: NO2/NOx -0.011 to -0.017 (right sign, within CI); d ln N2O -0.003 (baseline) to -0.075 (e1, e1_lowS), -0.063 (rmfix) (right sign for the e1 family, size 0.6-0.8x); **d ln CO +0.15 to +0.17 for the e1 family and +0.05 for fixs589 (wrong sign; measured -0.25)**; baseline lean CO is flat (-0.006), but its NOx falls (-0.04).
HEFA and GS190 repeat the matched pattern (model N2O slope positive +0.03 to +0.05 vs measured -0.09 to -0.10; model NO2/NOx -0.011 to -0.026 vs -0.007 to -0.014). Level: model NO2/NOx 0.067 (matched) vs measured 0.080; lean 0.38 vs 0.24 (model too NO2-rich on lean by 1.6x [High]).

Which network is right? [Medium] No network has the measured N2O sign on the matched band (all four +0.03 to +0.04 vs -0.12 per 100 K, CIs separated), so the N2O fall is unreproduced by every variant, including E1. NO2/NOx slope sign and size is right for all (baseline closest, -0.014 vs -0.012; the e1 family slightly steep at -0.016 to -0.018). On CO vs NOx, the baseline has the right sign but the wrong size (-3.0, because NOx barely rises: +0.08 vs +0.30); the e1 family is closer (-1.7 to -1.8 vs -0.79, still 2x too steep, NOx rise +0.14-0.16 is half the measured) so E1 improves NOx and the ratio. At the lean end the e1 family has the wrong CO sign (+0.15 to +0.17 vs -0.25), and the baseline is the only one with a flat CO. So E1 (rmfix) is better on NOx and CO/NOx matched, worse on lean CO, and none reproduces N2O.

## Plain conclusions
1. The N2O fall with fuel heating is robust within the data (all fuels, lean and matched, 3 of 4 sweep days, CI excludes zero for Jet A), -0.08 ppm per 100 K [High on the sign, Medium on the cause]. Whether it is real chemistry is open until the N2O detection limit/interference is checked [no source in the repo].
2. NO2/NOx falls because NO rises faster than NO2 (absolute NO2 also rises) [High].
3. CO falls ~0.8 per ln NOx rise on Jet A (CI -1.45 to -0.61), i.e. less partial burnout as the fuel warms [Medium].
4. Models: right sign for NO2/NOx, wrong sign for N2O in every network, E1-family lean CO wrong sign [Medium; HEFA/GS190/lean rest on 2-4 days].

## Paper text (draft, no internal IDs)
Heating the fuel from about 300 to 600 K raised NO by roughly 80 % and NO2 by about 30 %, so the NO2 share of NOx fell from about 0.10 to 0.07. At the same time CO fell, by about 0.8 % for each 1 % rise in NOx, and the FTIR N2O signal dropped by about 0.08 ppm per 100 K (from about 0.8 to 0.6 ppm, with an ambient background near 0.34 ppm). The same signs appeared for HEFA and GS190 and in the lean band, although with fewer sweep days. A chemical reactor network that reproduces the NOx increase also has to reproduce these concurrent falls in CO and N2O. The calibrated networks we tested reproduce the NO2 share but predict N2O rising, and for the lean band a CO increase, with fuel temperature.
