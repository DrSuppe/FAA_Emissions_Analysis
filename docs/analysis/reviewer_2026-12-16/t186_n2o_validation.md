# T186: N2O trend validation (noise floor, interference, background, detection limit)

Script `t186_n2o_validation.py`; outputs `t186_output.txt`, `t186_window_noise.csv` (per case), `t186_replicate_groups.csv`, `t186_interference.csv`, `t186_background.csv`, `t186_noise_summary.csv`, `t186_n2o_validation.png`. Selection identical to T181 (Jet A matched band phi 0.47-0.51, 89 cases, 9 days; HEFA 19 cases, 2 days; GS190 9 cases, 3 days). Day-cluster bootstrap B = 2000, seed 0. Raw PRNs read from /Volumes/crank (read-only).

## 1. Noise floor

`emissions_cases.csv` stores NO per-window N2O sd (only `n2o_ppm_mean`; sd columns exist for CO2, O2, CO, NO, NO2, UHC, H2O, NOx). The sd was therefore recomputed from the 1 Hz PRN rows in each case window. The recomputed window mean equals the stored `n2o_ppm_mean` to 0.0 ppm (max abs diff, all 117 windows) [Verified, t186_output.txt line 1].

| Quantity (Jet A matched, 89 windows) | Value |
|---|---|
| Within-window sd of 1 Hz N2O, median (p10 / p90) | 0.123 ppm (0.099 / 0.150) |
| Lag-1 autocorrelation, median | 0.26 |
| Window-mean uncertainty (sd / sqrt(n_eff); n = 31 spectra) | 0.027 ppm (0.022 if independent) |
| Replicate sd between cases, same day, same phi (rounded 0.01), T within 15 K | 0.040 ppm (15 groups, 47 dof; includes the window noise) |
| HEFA replicate sd | 0.025 ppm (4 groups, 11 dof); GS190 has no replicate group |
| Scatter about the day-offset linear trend (resid sd) | 0.054 ppm |
| Bin means 290-340 K / 560-620 K | 0.777 (n 16) / 0.609 (n 4) ppm; difference -0.168 |
| Welch SE of that difference | 0.049 ppm; difference / SE = 3.4 |
| Slope (day offsets) | -0.084 ppm per 100 K, day-bootstrap 95 % CI [-0.124, -0.062] (reproduces T181) |

Reading: a single spectrum is noisy (0.12 ppm), the 0.17 ppm bin difference is only 1.4x one spectrum, but a window averages ~31 spectra and the case-to-case replicate sd is 0.04 ppm, so the bin difference is about 4x the replicate sd and 3.4 SE; the slope over 100 K is 2.1x the replicate sd. The fall is above the noise floor [High; the high bin has only 4 cases, the CI rests on 9 days].

## 2. Interference (Jet A, day dummies in every model)

Partial correlation r of window-mean N2O with the named variable after removing day offsets and the listed controls (bootstrap CI over days):

| Test | Jet A r [CI] | HEFA r | GS190 r |
|---|---|---|---|
| N2O ~ T | -0.74 [-0.81, -0.61] | -0.67 | -0.62 |
| N2O ~ CO, day only | 0.85 [0.81, 0.94] | 0.93 | 0.85 |
| N2O ~ CO, controlling T | 0.73 [0.62, 0.94] | 0.89 | 0.76 |
| N2O ~ ln CO, controlling T | 0.78 [0.64, 0.97] | 0.91 | 0.82 |
| N2O ~ CO, controlling T, CO2, H2O | 0.61 [0.48, 0.91] | 0.73 | 0.47 |
| N2O ~ CO2 | T | -0.54 [-0.78, -0.39] | -0.69 | -0.75 |
| N2O ~ H2O | T | -0.19 [-0.65, 0.24] | -0.75 | -0.62 |
| N2O ~ ln NO | T | -0.64 [-0.92, -0.41] | -0.85 | -0.71 |

Slope of N2O on T per 100 K, adding covariates: Jet A -0.084 (T only), -0.039 [-0.056, -0.011] (T + CO), -0.041 (T + CO, CO2, H2O). HEFA -0.068 / -0.021 / -0.042. GS190 -0.043 / +0.021 / +0.016 (9 cases, 3 days, CIs span 1). Per sweep day (partial r with CO given T; slope N2O/100 K; d ln CO/100 K): 2025-10-22 0.90; -0.15; -0.34. 2025-10-29 0.996; -0.006; +0.03 (n 6, no CO or N2O response). 2026-10-15 0.80; -0.10; -0.27. 2026-10-22 0.38; -0.065; -0.18. HEFA 2026-10-19 0.74; -0.094; -0.33. N2O falls on every sweep day where CO falls, flat on the one where CO is flat.

Cross-talk probe: inside steady windows at 1 Hz the N2O and CO readings correlate weakly (median r 0.05 Jet A, 0.06 HEFA, 0.34 GS190 with 9 windows). The implied slope is dN2O/dCO = 0.0026 ppm/ppm (mean 0.0027, se 0.0028: not different from zero), while the between-case slope at fixed day and T is 0.0027 ppm/ppm [0.0020, 0.0050]. The two agree, which cannot separate a spectral leak of CO into the N2O retrieval (about 0.27 %, 0.27 ppm N2O per 100 ppm CO) from a common physical cause (both rise where the combustor is cooler or richer). CO falls 16.6 ppm per 100 K on this band (83 -> 53 ppm bin means); times 0.0027 that is 0.045 ppm per 100 K, i.e. 54 % of the measured slope. Removing that CO-tied part leaves -0.039 to -0.040 ppm per 100 K, CI excluding zero [-0.056, -0.011] [Medium; 9 days, one leak coefficient].

Answer: N2O is NOT independent of CO at fixed temperature (r about 0.7). That does not prove a retrieval artefact: a plausible chemistry link exists (N2O and CO both indicate cool, incompletely burnt pockets; N2O is also destroyed by H/O radicals as the pocket heats), and the 1 Hz probe is too weak to decide. It does mean half the headline slope is tied to the CO decline and the paper cannot treat N2O as an independent second observable.

## 3. Background

No spectra are flagged zero/ambient: the PRNs contain no BKG rows (0 of 14060 in the 2026-10-22 file) and no flag column. Used instead the non-combustion rows (CO2 < 0.12 %, CO < 5 ppm, whole file; n 311 to 10389 per day, 14 days): the cell then reads CO2 0.00-0.01 %, H2O 0.00-0.23 %, i.e. dry nitrogen or zero gas, not lab air. N2O there: day means -0.05 to +0.09 ppm (median -0.01; 2026-10-22: 0.06 +/- 0.17 sd; 2026-10-15: -0.01; 2026-10-19: -0.01; 2025-10-22: 0.03; 2025-10-29: 0.01), 1 Hz sd 0.08-0.17 ppm. So the zero offset is under 0.1 ppm on every day and consistent with the 0.12 ppm single-spectrum noise; the spread of zero readings across days (sd about 0.04) is similar to the replicate sd. No lab-air reading exists, so the ambient N2O is not measured here. NOAA GML global mean N2O (about 0.337 ppm in 2023) is RECALLED, not measured; verify at https://gml.noaa.gov/ccgg/trends_n2o/ [unverified]. Exhaust N2O is sampled raw with no ambient subtraction (F56), and the compressed combustor air carries the ambient N2O, so the excess is roughly 0.44 -> 0.27 ppm if 0.337 holds.

## 4. Detection limit and accuracy on record

`docs/data/mks_multigas_2030_specs.md`: the datasheet detection-limit table lists only NO, NO2, CO, CO2 (1 s: 3.6, 0.4, 1.2, 0.2 ppm; 5 min: 210, 24, 72, 12 ppb); H2O not listed; no N2O entry. The only N2O statement is that N2O is among the gases calibrated from cylinders, inside the R4 recipe uncertainty Table 8 row (Ucal 2 %, Umeas 3 % without span, 2 % with span, PDF p. 33). The recipe name is N2O (100,200,300) 191C (1of2) R4 (t51 recipe pairing), so the calibrated range reaches 100-300 ppm, far above 0.3-0.8 ppm; a 2 % claim does not apply at 0.6 ppm (outside, far below, the stated calibration range). No N2O detection limit and no N2O precision are on record. Our measured 1 Hz noise 0.12 ppm is the only number; scaling with the CO ratio is not a valid inference.

## Verdict

1. The fall is above the noise floor: slope -0.084 ppm per 100 K [-0.124, -0.062] against a replicate sd of 0.04 ppm; bin difference 0.17 ppm = 3.4 SE; zero offset < 0.1 ppm.
2. It is not independent of CO at fixed temperature (partial r 0.73 [0.62, 0.94]; r 0.61 after CO2 and H2O). The N2O slope shrinks to about -0.04 ppm per 100 K (still nonzero) when CO is a covariate; GS190 flips to +0.02 (9 cases). Cross-talk is neither shown nor excluded. HEFA falls like Jet A.
3. Paper sentence (suggested): "The N2O reading near 0.6-0.8 ppm falls by about 0.08 ppm per 100 K of fuel temperature, well above the case-to-case scatter of 0.04 ppm, but it co-varies with CO, the instrument has no documented N2O detection limit at this level, and half of the trend disappears when CO is held fixed, so we treat it as indicative only and do not use it to fit the model."
