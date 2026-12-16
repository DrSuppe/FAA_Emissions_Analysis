# T168: is the NOx break in fuel temperature a fuel property or an operating variable?

Verdict: no operating variable in cases.csv explains the 400 K vs 444 K break, and the instability candidate cannot be tested. The break is better read as the location of curvature on a saturating curve, and the hinge puts it wherever the sampled range ends. Files: `t168_knee_diagnosis.py` (tables, covariate hinge, figure), `t168b_truncation.py`, `t168_operating_variables.csv`, `t168_hinge_covariates.csv`, `t168b_axis_truncation.csv`, `t168_knee_diagnosis.png`. Set: Jet A, pilot_and_main, 1 MPa, phi_metered 0.47-0.51, EI_NOx (g/kg), n = 27 (10-15) and 34 (10-22). The 10-22 break is 443 K here vs 444 K in t164 (one more case with valid NOx; within the t164 bootstrap band).

## 1. Operating variables by day (sweep mean, range)
| variable | 10-15 | 10-22 | comment |
|---|---|---|---|
| t_fuel_avg (K) | 387 (304-478) | 409 (308-549) | 10-22 sweep reaches 70 K higher |
| phi_metered | 0.505 (0.498-0.509) | 0.507 (0.499-0.510) | same |
| T3 (K) | 757.6 (750.5-759.7) | 757.5 (754.9-758.3) | same; drifts +9 K / +3 K with fuel T |
| P4 (MPa) | 0.997 (0.992-1.005) | 0.985 (0.981-0.990) | 12 kPa lower on 10-22 |
| air flow (kg/s) | 0.588 (0.586-0.591) | 0.588 (0.582-0.598) | same |
| pilot fuel split (%) | 29.7 (28.9-30.3) | 30.1 (29.9-30.3) | same |
| pilot primary/secondary split (%) | 32.5 (31.9-32.9) | 31.2 (30.8-32.0) | 1 point |
| T_fuel main (K) | 386 (302-491) | 414 (307-567) | |
| T_fuel pilot primary (K) | 362 (312-418) | 384 (314-469) | logged separately |
| T_fuel pilot secondary (K) | 406 (306-465) | 404 (308-524) | logged separately |
| T_main - T_pilot primary (K) | 24 (-10 to 77) | 30 (-8 to 100) | tracks T_avg, r = 0.97-0.98 on both days |
| film air (kg/s) | 0.194 | 0.193 | same, falls with T_fuel (r = -0.99 both days) |
| ambient T / RH | 290.9 K / 78 % | 294.3 K / 38 % | humidity differs; EI is humidity-corrected upstream |

Full table with correlations against T_fuel: `t168_operating_variables.csv`. Nothing besides P4 (-0.6 %) differs between the days, and P4 is far too small to move a break by 45 K [Medium: NOx pressure scaling is weak, ~P^0.5 would give <1 %].

## 2. Look for a variable that changes at the break
The figure (`t168_knee_diagnosis.png`) plots EI_NOx and 11 variables against T_fuel_avg with the fitted break marked. T3, air flow, film flow, and pilot split drift monotonically with T_fuel (T3 and air flow by 0.4-1 %), with no step at either break. On 10-15 air flow correlates r = +0.93 with T_fuel, on 10-22 r = -0.89, so air flow is not a common driver. No variable shows a kink at 400 K on 10-15 and at 444 K on 10-22 [Medium: judged by eye on n = 27-34 and by the covariate fits below].

## 3. Hinge with covariates (standardised covariates, break by grid search, bootstrap 16-84 % in the CSV)
| covariates | break 10-15 (K) | break 10-22 (K) | difference |
|---|---|---|---|
| none | 400 | 443 | 43 |
| phi | 403 | 443 | 40 |
| P4 | 402 | 438 | 36 |
| air flow | 402 | 442 | 40 |
| T_main - T_pilot | 390 | 442 | 52 |
| T4 adiabatic | 406 | 444 | 38 |
| film flow | 393 | 443 | 50 |
| T3 | 422 | 445 | 23 |
| pilot split | 422 | 456 | 34 |
| phi + T3 + P4 | 422 | 449 | 27 |
| phi + T3 + P4 + air | 421 | 450 | 29 |

Only T3-containing sets shrink the difference (43 to 23-29 K), and they do it by moving the 10-15 break up, not by explaining it: T3 correlates r = 0.72-0.78 with T_fuel on both days (T3 rises a few K as the heated fuel line warms the rig), so it is nearly collinear with the temperature axis and the hinge becomes poorly determined. The break is not removed by any covariate, and every covariate leaves a 23 K or larger gap with non-overlapping bootstrap bands. Instability: no indicator exists (see `reviewer_2026-12-15/instability_covariate.md`: only a 100 Hz P4 record, no channel for the 825 Hz mode), so it is untested, not excluded.

## 4. Pilot fuel temperature (logged separately: yes)
Hinge on each circuit's own temperature (no covariates):

| axis | break 10-15 | break 10-22 | difference |
|---|---|---|---|
| T_fuel_avg | 400 | 443 | 43 |
| T main | 380 | 422 | 42 |
| T pilot primary | 375 | 421 | 46 |
| T pilot secondary | 435 | 470 | 35 |

The shift persists on every circuit axis (35-46 K), so the two-circuit temperature difference does not account for it. The circuits track each other to within 25-30 K on average (T_main - T_pilot primary 24 and 30 K).

## 5. The break depends on the sampled range
Refit on 10-22 with the sweep truncated to the 10-15 range (T_avg <= 478 K): break 413 K (443 K full). Truncated to <= 450 K: 384 K; to <= 420 K: 391 K. On 10-15 truncating to <= 450 K moves the break to the grid edge (330 K). The two days also sample differently: 10-15 has no cases between 425 and 475 K except one at ~450 K (bin counts in the script output), so its break sits at the edge of a 70 K gap. Mean EI_NOx in the 475 K bin is 19.7 g/kg on both days, so the curves meet at the top: the 10-15 data end in the plateau and the 10-22 data continue past it with a weak slope. A hinge fitted to a smoothly saturating curve places its break wherever the data run out [Medium: shown by the truncation result, but I did not fit a smooth saturating function (e.g. exponential approach) for comparison; that is the natural next check].

## Confidence summary
- [High] Fuel pre-set, phi, air flow, pilot split, T_main - T_pilot, pilot circuit temperature, film flow, P4 do not explain the shift (differences small or the shift survives as covariate or axis).
- [Medium] T3 explains part only through collinearity with fuel temperature; not a clean mechanism.
- [Medium] The break location is sample-range dependent, so "400 K vs 444 K" is not a measured fuel property with a 45 K day-to-day change.
- Undetermined: instability (no usable data); whether a smooth saturating form fits both days with one parameter set (not fitted); a genuine day-to-day effect on the high-temperature slope (10-22 slope above the break 0.023 vs 0.040 on 10-15, n = 5-8 points per side above).

## Paper text
The fuel-temperature response of NOx rises steeply at low temperature and flattens at high temperature, and a two-segment fit places the transition at about 400 K on one test day and about 444 K on another a week later. The operating variables that we logged (equivalence ratio, inlet temperature and pressure, air flow, pilot fuel split, and the separately logged pilot and main fuel temperatures) agree between the days to within a few percent, and adding them to the fit does not remove the difference. The transition location also moves by 30 K to 60 K when the longer sweep is truncated to the range of the shorter one. We therefore treat the transition as a description of curvature in a saturating response, not as a fuel property with a fixed temperature, and report the saturation level (about 19.7 g/kg at 475 K on both days) instead. Combustion instability, which has been reported to weaken with fuel temperature, could not be tested because no fast pressure record exists for these days.
