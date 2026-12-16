# T164: CO slope, lean-end CO and efficiency, knee in the two sweep days

Script `t164_co_lean_knee.py` (stored outputs only, no reactor runs, seed 0, B = 2000). Tables: `t164a_co_slopes.csv`, `t164a_co_slopes_withinday.csv`, `t164b_levels.csv`, `t164b_lean_cases.csv`, `t164c_knee_sweepdays.csv`; numbers `t164_results.json`. Figures: `t164a_co_matched.png`, `t164b_lean_end.png`, `t164c_knee.png`.

**Data.** Measured: `emissions_cases.csv` (2026-12-08_0f94eda) joined to `cases.csv` on `case`, `mode == pilot_and_main`, 1 MPa only (p4 below 1.5 MPa, which drops the one 2 MPa case). x = `t_fuel_avg_k`. Models: `EI_CO_model` of the baseline Stage B run (2026-12-11) and of the two-mode, r_m-held run (2026-12-14 e1_rmfix). Combustion efficiency is stored (`eta_b_pct`); I checked that it equals 1 - (EI_CO x 10.1 MJ/kg + EI_UHC x LHV_fuel) / (1000 x LHV_fuel) to within 0.001 percentage points [Verified: computed]. The models store no EI_UHC, so model efficiency is not available, only model CO. Measured EI_UHC scatters around zero at low values (negative entries exist), so UHC relative changes are noisy.

## (a) CO slope on the matched band

Matched band phi 0.47-0.51 (Jet A, HEFA), 0.51-0.56 (GS190). Cases with non-positive CO (measured or model) are dropped for the ln fit (Jet A 91 -> 88). Measured sd = day bootstrap. All values [Verified: computed].

| Fuel (n cases / days) | source | d ln EI_CO / dT [1/K] | EI_CO slope [g/kg/K] |
|---|---|---|---|
| Jet A (88 / 10) | measured | -0.00214 +- 0.00043 (95 % -0.0030 to -0.0014) | -0.0063 +- 0.0016 |
| | baseline | -0.00209 | -0.0055 |
| | two-mode | -0.00216 | -0.0061 |
| HEFA (20 / 3) | measured | -0.0020 +- 0.0012 (95 % -0.0032 to +0.0003) | -0.0069 +- 0.0050 |
| | baseline | -0.0032 | -0.0101 |
| | two-mode | -0.0032 | -0.0113 |
| GS190 (8 / 3) | measured | -0.0029 +- 0.0003 | -0.0035 +- 0.0004 |
| | baseline | -0.0020 | -0.0044 |
| | two-mode | -0.0017 | -0.0038 |

Within-day (day fixed effect) ln slopes, Jet A: measured -0.0024, baseline -0.0024, two-mode -0.0026, so the agreement is not a day-offset artefact.

Reading.
- The model's CO falls with fuel temperature, in the measured sign, and for Jet A matches the measured size within 2 % (ln) to 13 % (linear) for both networks, well inside the measured sd (20 %). The two networks are indistinguishable on CO here [High].
- HEFA: model slope is about 1.6x the measured one, but the measured value has only 3 days and its 95 % interval touches zero, so size is not testable. GS190: model slope is 60-70 % of measured in ln terms (and 110 % / 125 % in linear terms for two-mode / baseline); 3 days, 8 cases, so this is indicative only [Medium].
- CO changes by about 20 % per 100 K (ln slope -0.0021/K). The model reproduces that, which is consistent with the cold-film picture for CO [Medium]: I tested only that the model's temperature response matches, not the mechanism.

Paper text. In the matched band the measured Jet A CO emission index falls with fuel temperature at about 0.2 % per kelvin (0.0063 g/kg per kelvin, day-bootstrap sd 0.0016). Both networks reproduce the sign and the size of this slope, with ln slopes of -0.0021 and -0.0022 per kelvin against -0.0021 measured. For HEFA and GS190 the measured slopes rest on three test days each, and the network slopes agree in sign and within a factor of about 1.6, which is the most the data can resolve. The CO response to fuel temperature is therefore weak and well captured, in contrast to NOx.

## (b) Lean end, Jet A, 1 MPa, phi_metered < 0.42

22 cases, 5 days (2021-04-01, 2021-04-21, 2021-05-12, 2022-06-28, 2022-07-01), phi 0.364-0.412, T 359-588 K. Levels as in the earlier lean-end note: cases within 25 K of 366 K or 589 K (cold n = 8, mean 369 K; hot n = 6, mean 577 K, 3 of them from one day). The 0.49 comparison uses the matched band (cold n = 21, hot n = 4, mean 575 K).

| quantity | lean cold | lean hot | change | phi 0.49 cold | phi 0.49 hot | change |
|---|---|---|---|---|---|---|
| eta_b [%] | 99.356 | 99.628 | +0.27 pt (loss 0.644 -> 0.372 %, -42 %) | 99.908 | 99.939 | +0.03 pt (loss -34 %) |
| EI_CO measured [g/kg] | 26.6 | 15.4 | -42 % | 3.34 | 2.39 | -28 % |
| EI_UHC measured [g/kg] | 0.22 | 0.12 | -48 % | 0.139 | 0.047 | -66 % |
| EI_CO baseline model | 16.5 | 16.4 | -1 % | 2.97 | 2.12 | -29 % |
| EI_CO two-mode model | 17.4 | 27.7 | +59 % | 2.96 | 2.35 | -21 % |

ln EI_CO slopes (all cases of the set, OLS on T, day bootstrap): lean measured -0.0026 +- 0.0009 per K (with phi as covariate -0.0029 +- 0.0007; day fixed effect -0.0025); matched band measured -0.0021 +- 0.0004. Ratio lean / matched = 1.23, 95 % interval 0.37-2.13 (68 %: 0.78-1.63) [Verified: computed]. Model lean slopes: baseline -0.0002 per K, two-mode +0.0018 per K (matched band: -0.0021 and -0.0022).

Reading.
- Measured CO at the lean end falls by 42 % between the two levels, against 28 % at phi 0.49. By group means that is a factor 1.5 more in relative terms (1.6 in ln terms), by regression slopes 1.2. A claim that CO falls "about twice as fast" is not supported at a quantified level: the ratio interval 0.4-2.1 contains 1 and 2. Only 5 days, the hot level is 3 cases from one day, and hot and cold come from different days [Medium]. A safe statement is "at least as fast, possibly faster".
- In absolute terms the lean CO drop is large (11 g/kg versus 1 g/kg), and efficiency gains 0.27 points against 0.03 points. Efficiency rises with fuel temperature at both phi, and the lean end loses about 7 times more at 366 K, so the heat-release penalty from CO is mostly a lean-end phenomenon [Verified: computed].
- Model, lean end: the baseline network gives no CO change (-1 %), and the two-mode network gives the wrong sign (+59 %, 17 to 28 g/kg). Both models therefore miss the measured fall. Model CO at the lean end sits at 16-17 g/kg cold (measured 27), and 16-28 g/kg hot (measured 15). The same networks are right on CO at phi 0.49, so the failure is specific to the lean branch, where the two-mode element changes the main-zone state [Medium: the cause was not isolated here].

Paper text. At phi_metered below 0.42 the measured Jet A CO emission index falls from 27 to 15 g/kg between the 366 K and 589 K fuel levels (-42 %), and combustion efficiency rises from 99.36 to 99.63 %. At phi 0.49 the same temperature change lowers CO by 28 % and raises efficiency by only 0.03 points. The fall is therefore at least as strong at the lean end, though the five test days available cannot separate it from a factor of two (the ratio of the logarithmic slopes is 1.2 with a 95 % interval of 0.4 to 2.1). Neither network reproduces the lean-end CO trend: the baseline network predicts no change and the two-mode network a rise of 59 %, although both match the CO slope at phi 0.49.

## (c) Knee inside the two sweep days

Jet A, 1 MPa, matched band, EI_NOx; days 2026-10-15 (27 cases, 304-478 K) and 2026-10-22 (33 cases, 308-549 K). Continuous two-segment fit (break on a 1 K grid, at least 4 cases per side) versus line, AICc (Gaussian, as in the earlier knee analysis). Uncertainty: B = 2000 bootstrap resamples of cases within each day (not days), refitting break and slopes. Slopes in g/kg/K. [Verified: computed]

| set | n | AICc line | AICc 2-seg | dAICc | break [K] (68 % / 95 %) | slope below | slope above (95 %) | draws with dAICc > 2 |
|---|---|---|---|---|---|---|---|---|
| 2026-10-15 | 27 | -42.6 | -85.8 | 43 | 400 (397-403 / 394-407) | 0.063 | 0.040 (0.039-0.041) | 100 % |
| 2026-10-22 | 33 | -31.8 | -137.7 | 106 | 444 (438-446 / 417-448) | 0.055 | 0.023 (0.022-0.029) | 100 % |
| pooled, day offset | 60 | -45.1 | -183.5 | 138 | 446 (443-449 / 411-452) | 0.058 | 0.020 (0.017-0.030) | 100 % |
| full set (92 cases, 12 days) | 92 | | | 87 | 449 (409-458 / 363-524, day bootstrap) | 0.058 | 0.015 | 97 % |

Reading.
- The bend is visible in each sweep day alone: the line is rejected by 43 and 106 AICc units and the slope above the break is smaller than below in every draw. In the 10-22 day (reaching 549 K) the upper slope is 42 % of the lower; in 10-15, which stops at 478 K, only 63 %.
- The two days place the break differently (400 versus 444 K, intervals not overlapping), so the "449 K" location is not a property each day reproduces. This fits a gradual saturation rather than a sharp threshold, as found before (a saturating curve fits as well as the hinge in the full set). The 10-15 break also sits where little data lies above it (6 Jet A cases above 440 K that day, all phi, before the band cut), so its upper segment is the least constrained [Medium].
- The pooled sweep-day result (446 K, 0.058 / 0.020) reproduces the full-set values (449 K, 0.058 / 0.015) closely, so the full-set knee is carried by these two days. The case-level bootstrap intervals are narrow because they condition on the sweep days being a representative draw: they exclude day-to-day variation, which the full-set day bootstrap (409-458 K) includes [Medium].

Paper text. Within each of the two continuous fuel-temperature sweeps the Jet A NOx emission index rises more slowly above a break than below it, and a straight line is rejected on each day alone. The break lies at 400 K on 15 October and 444 K on 22 October, with slopes falling from 0.063 to 0.040 and from 0.055 to 0.023 g/kg per kelvin. Pooled with a day offset, the two sweeps give a break at 446 K (95 % interval 411-452 K) and slopes of 0.058 and 0.020 g/kg per kelvin, close to the full-data result of 449 K, 0.058 and 0.015. Since the two days disagree on the break by about 45 K and a smooth saturation fits equally well, we describe the behaviour as a flattening above roughly 450 K and not as a sharp threshold.
