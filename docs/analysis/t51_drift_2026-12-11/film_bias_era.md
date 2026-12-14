# T108 film bias by era (does probe-hole clogging explain the 4.6 % step?)

Sources: `emissions_cases.csv` (U3 run 2026-12-08_0f94eda: `co2/o2/h2o_pct_wet`, `co2/o2_pct_dry`, `phi_cb`, `phi_metered`, `h2o_ratio_meas_expected`, `beta_n2`); `cases.csv` (`mdot_air_kg_s`, `mdot_film_kg_s`, `mdot_film_down_kg_s`, fuel flows); `model_final.csv` 2026-12-13_stageb_e1_lowS (`X_CO2`, `X_O2`, `X_H2O` = predicted at the sampling plane). Script: `scripts/plot_drift_timeseries.py` (also writes the per-day table in `drift_timeseries.md`). Medians over cases, 261 cases with a model row.

## (i) Measured / predicted majors per era and fuel
Predicted = model `X_*` (wet, metered flows); dry predicted = X/(1-`X_H2O`). Dry-basis CO2 and O2 are condensation-immune; H2O ratio is unreliable (condensation, day sd 6-7 % per SYNTHESIS; cases with `h2o_ratio_meas_expected` < 0.9 treated as condensation-suspected, 27 cases, 19 of them in 2025).

| era | fuel | n | CO2 wet | CO2 dry | O2 wet | O2 dry | H2O wet (all) | H2O wet (n, non-cond.) | phi_cb/phi_met | film frac | film/air |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-21 | Jet A | 40 | 1.018 | 1.015 | 1.043 | 1.042 | 0.970 | 0.982 (36) | 0.996 | 0.317 | 0.478 |
| 2022 | GS190 | 30 | 1.018 | 1.005 | 1.053 | 1.040 | 0.793 | 0.848 (26) | 1.017 | 0.316 | 0.475 |
| 2022 | Jet A | 24 | 1.037 | 1.024 | 1.066 | 1.053 | 0.733 | 0.733 (24) | 1.019 | 0.319 | 0.482 |
| 2025 | HEFA | 39 | 0.963 | 0.963 | 1.071 | 1.071 | 0.987 | 0.987 (39) | 0.970 | 0.312 | 0.466 |
| 2025 | Jet A | 33 | 1.016 | 0.980 | 1.128 | 1.107 | 0.596 | 0.892 (14) | 0.990 | 0.312 | 0.466 |
| 2026 | HEFA | 27 | 0.959 | 0.955 | 1.083 | 1.080 | 0.926 | 0.926 (27) | 0.963 | 0.314 | 0.468 |
| 2026 | Jet A | 68 | 0.980 | 0.970 | 1.139 | 1.126 | 0.798 | 0.798 (68) | 0.966 | 0.314 | 0.474 |
| 2020-21 | all | 40 | 1.018 | 1.015 | 1.043 | 1.042 | 0.970 | 0.982 (36) | 0.996 | 0.317 | 0.478 |
| 2022 | all | 54 | 1.028 | 1.018 | 1.056 | 1.044 | 0.784 | 0.797 (50) | 1.018 | 0.317 | 0.477 |
| 2025 | all | 72 | 1.001 | 0.978 | 1.080 | 1.086 | 0.961 | 0.986 (53) | 0.978 | 0.312 | 0.466 |
| 2026 | all | 95 | 0.979 | 0.969 | 1.135 | 1.123 | 0.809 | 0.809 (95) | 0.965 | 0.314 | 0.474 |

Step 2022 -> cases from 2025-09-30 on (all fuels): CO2 dry 1.018 -> 0.973 (x0.956), O2 dry 1.044 -> 1.094 (x1.048), phi_cb/phi_met 1.018 -> 0.969 (x0.952). The CO2 step reproduces the 4.6 % of F19 on the model prediction. H2O: non-condensing 2020-21 0.982, 2025 0.986 (n=53), 2026 0.809: no usable step (2022 and 2026 are condensation-contaminated at 0.73-0.85). [Medium]

## (ii) Film fraction at the sampling plane
(`mdot_film_kg_s` + `mdot_film_down_kg_s`) / (`mdot_air_kg_s` + both film + all fuel flows) [assumes `mdot_air_kg_s` excludes the film, as F6 film/air 0.48 implies]: 2020-21 0.317, 2022 0.317, 2025 0.312, 2026 0.314; film/air 0.478, 0.477, 0.466, 0.474. Identical across eras and fuels, so the metered film N2 dilution is unchanged (about 31 % of the mass, N2 mole fraction in the model about 0.84 total, median `1-X_CO2-X_O2-X_H2O`). The era step is therefore not a change in the metered film flow. [Verified for the columns; the exclusion of film-gain errors is F19's]

## (iii) Arithmetic: weight shift needed
Mixed model: measured CO2 = X_core (1 - w g), X_core = CO2 of the undiluted core products, w = sampling weight of the film-rich stream, g = N2 content of that stream (g = 1 pure N2 purge; g < 1 partially mixed layer). Baseline w g = film fraction f = 0.314 (the film-as-N2 prediction matches to 1.018 in 2022, so the 2022 sample is about the fully mixed stream; mass fraction used for mole fraction, about 3 % error, [Medium]). Requirement (1 - w' g)/(1 - w g) = 0.954:

Delta(w g) = 0.046 (1 - f) = 0.046 x 0.686 = 0.0316, so Delta w = 0.0316 / g.

| film-rich stream | g | w baseline | w required | shift |
|---|---|---|---|---|
| pure N2 purge | 1.0 | 0.314 | 0.346 | +0.032 absolute, +10 % relative |
| half-mixed layer | 0.5 | 0.63 | 0.69 | +0.063 absolute |
| quarter N2 | 0.25 | (w g = 0.314 needs w = 1.26, impossible) | - | not applicable |

For g = 0.5 the baseline w is 0.628 (w g = f). g below about 0.31 cannot reproduce the 2022 mixed baseline with w <= 1, so the plausible range is g = 0.5-1, shift +0.03 to +0.06 absolute. [Medium: simple two-stream model, no profile data]

Sign: carbon-balance phi fell relative to metered phi in 2025 (`phi_cb`/`phi_metered` 1.018 -> 0.969), `beta_n2` rose 0.947 -> 1.07-1.11, CO2 fell. Both mean more N2 per unit carbon in the sample, so a shift toward the film-rich stream has the right sign for CO2. [Verified from the columns]

But O2 goes the opposite way: dry O2 measured/predicted rose 1.044 -> 1.094 (+4.8 %). N2 dilution lowers every major by the same factor (O2 -4.6 %, expected 1.044 -> about 0.998). The observed O2 is 5 % higher than that, a total gap of about 9.5 % from the dilution prediction. [Verified arithmetic; caveat: PRN O2 has an undocumented source, T94a]. CO2 down and O2 up together is the signature of an air-rich (leaner or core-excess) sample, not of N2 dilution alone (F19 H5, "leaner core"); the model `beta_model` is constant 0.5047 (sd 0) in all cases, so it carries no era information and cannot test this.

## (iv) What the pictures show
Five photos of one short cylindrical probe piece (about 1 in long, about 0.5 in diameter by the rulers) in a bag, with a manifold fitting block behind it. Readings [Medium], hole-size numbers [Low]:
- `Ports.jpg` (ruler, face on): flat face with a dark soot or deposit patch in the centre; a column of four tiny dark pinholes (about 0.3-0.4 mm, spacing about 0.3 in, from the ruler scale) all visibly open; yellow-green and orange corrosion or oxide on the rim and the left and right edges.
- `Ports_1.jpg` (end-on): four pinholes in a row across the dark patch, open, tiny; orange-yellow crust along the edge; green-blue spot at the corner.
- `Ports_2.jpg`: orange and yellow banded oxide covering the side of the piece, dark patch on the face with open holes visible at the edge of the view. Fittings behind are blue-bagged.
- `Ports_3.jpg`: same face as Ports.jpg at another angle: the holes sit inside the dark deposit area; the lower, wall-side-looking end is cleaner and light-coloured with a green tint.
- `Ports_4.jpg`: with a cm/inch ruler, same face; four visible holes, the upper one is partly in the deposit and looks the least distinct.
What I cannot read from these: which end is wall-side and which is toward the centre, the fifth hole, hole diameters against a drawing (no as-built value in hand), and whether any hole is bridged inside the bore. No hole looks flared or oval (no visible erosion); no hole looks plugged at the face. The user's report (inner holes clogged, wall-side open) is not contradicted but is not visible at this resolution. A pin-gauge or bore-scope check of each hole is the real test. [Medium/Low]

## (v) Verdict
1. **Size: possible, but needs a specific shift.** A fuel-independent 4.6 % CO2 loss needs the film-rich stream's weight to rise by +0.03 (pure N2) to +0.06 (half-mixed) absolute on a baseline of 0.31-0.63, about 10 % relative. Progressive clogging of the central holes would do that, and it would be fuel-independent. [Medium]
2. **Sign: CO2 agrees (phi_cb falls); O2 disagrees.** Pure film dilution predicts O2 -4.6 %; the data show O2 +4.8 %. So film dilution alone does not explain the step; a core-leaner sample fits both (H5), and so does an FTIR CO2 span error with an independent O2 error (H6). [Medium; O2 source unverified]
3. **Confirming observations.** (a) O2 and H2O should drop with CO2 by the same factor if it is N2 dilution (O2 data say no); only CO2 down means FTIR span; (b) the day-resolved dry CO2 ratio is a jump at 2025-09-30 (0.977-0.983 on the first three days, against 1.018 in 2022), not a drift, which suits a discrete event (a clogging event, a meter or DAQ change) more than progressive clogging, although a 2025 clogging event cannot be excluded; (c) bench flow of each hole (pin gauge, flow per hole) and a probe-tip span or traverse with film on and off; (d) span gas on the FTIR (T94a, F19 check 4).
Confidence: hole-clogging film bias as the cause [Low-Medium]; as a contributor to the 5 % that is not N2 dilution [Low].
