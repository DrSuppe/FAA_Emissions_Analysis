# T203: hardening the lean-end CO fall

Script `t203_lean_hardened.py` (stored data only, no model runs, day bootstrap B = 2000, seed 0; resamples with fewer than two days of more than 20 K temperature range are discarded, 1797 of 2000 kept). Tables `t203_lean_cases.csv`, `t203_pairs.csv`, `t203_magnitude.csv`; numbers `t203_results.json`; figures `t203_lean_by_day.png`, `t203_magnitude.png`. Data: the 22 lean Jet A cases of `t164b_lean_cases.csv` (phi_metered < 0.42, 1 MPa, pilot_and_main; 5 days), joined to the closure flags of `emissions_cases.csv`.

## 1. The cases

See `t203_lean_cases.csv` (day, case, phi, T_fuel, EI_CO, EI_NOx, EI_UHC, sheet carbon balance, flag) and `t203_lean_by_day.png` (three panels, one line per day, phi labelled). No case has `carbon_closure_out`; one has `drift_flag` (case 52, 2021-05-12, hot, phi 0.409); carbon balances are 98.9-105 %. Days: 2021-04-01 (1 case), 2021-04-21 (6, T 370-473 K), 2021-05-12 (6, T 375-379 and 565-568 K), 2022-06-28 (6, 364 and 476-479 K), 2022-07-01 (3, 585-588 K). Only 2021-05-12 spans cold and hot in one day. 2022-07-01 is hot only; 2021-04-21 and 2022-06-28 reach 470-480 K, not hot. The three hot-level days that carry T leverage are therefore 2021-04-21, 2021-05-12, 2022-06-28 within-day, and the 589 K level comes from 2021-05-12 (3) and 2022-07-01 (3).

## 2. Phi-adjusted contrasts [Verified: computed]

| model (ln EI_CO) | T slope per K | 95 % (day bootstrap) | phi slope per unit phi |
|---|---|---|---|
| T + phi + day offsets | -0.00302 (-0.30 per 100 K) | -0.00444 to -0.00259 | -22.7 (-0.23 per 0.01 phi), 95 % -23.5 to -21.1 |
| T + phi, no day offsets | -0.00289 | -0.0041 to -0.00195 | -23.2 |
| T + day offsets, no phi | -0.00247 | -0.0048 to +0.0014 | n/a |

The phi effect is steep and nearly collinear with the hot/cold split only weakly (cold mean phi 0.391, hot 0.389), so adjusting for phi tightens the T slope rather than creating it. Without phi the interval includes zero, with phi it does not. The interval is narrow because phi explains most of the scatter (residual sd of ln CO 0.14, day-mean residual sd 0.11); with four informative days it is still optimistic, and the independent Codex enumeration (days resampled, -0.47 to -0.21 per 100 K) is the more cautious range [Medium].

Residual contrast: removing the phi effect (within-day slope) and comparing the level means (cold n = 8, hot n = 6): raw -42.0 % (26.6 -> 15.4 g/kg), phi-adjusted **-44.9 %**, 95 % -52 to -35 % (sd 5 points; 7 % of resamples had no cold or hot case). The regression extrapolated over 366 -> 589 K gives -49 % (95 % -44 to -63 %).

## 3. Within-day cold-hot pairs [Verified: computed]

Only 2021-05-12 qualifies (cold < 400 K, hot > 500 K, phi within 0.02). The one-to-one nearest-phi pairs:

| cold case | hot case | phi cold / hot | EI_CO cold -> hot | ratio | NOx ratio |
|---|---|---|---|---|---|
| 47 | 52 (drift flag) | 0.411 / 0.409 | 13.30 -> 8.25 | 0.62 | 1.37 |
| 46 | 53 | 0.384 / 0.385 | 24.90 -> 16.84 | 0.68 | 1.43 |
| 45 | 54 | 0.372 / 0.364 | 33.56 -> 22.30 | 0.66 | 1.35 |

Geometric mean ratio 0.65 (-35 %), range 0.62-0.68, sd of ln ratio 0.046; adjusting the 0.008 phi difference of the third pair with the within-day phi slope gives 0.61 (-39 %). Dropping the drift-flagged pair leaves 0.67. This is a single day (one set of rig conditions), so the sd is a within-pair scatter, not a day-to-day uncertainty; the day sd of the ln CO residual (0.11) is the honest scale for transfer to other days, giving about -35 % with a range of roughly -20 to -45 % [Medium]. Cross-day pairs add nothing beyond the regression and are not listed.

## 4. UHC floor sensitivity [Verified: computed]

| variant | T slope per K | 95 % |
|---|---|---|
| CO | -0.00302 | -0.0044 to -0.0026 |
| CO + UHC | -0.00304 | -0.0045 to -0.0026 |
| CO + UHC, UHC < 0.05 set to 0 | -0.00304 | -0.0045 to -0.0026 |
| CO, only the 17 cases with UHC >= 0.05 | -0.00274 | -0.0040 to -0.0023 |
| ln UHC alone, UHC >= 0.05 only | -0.0040 | -0.0103 to -0.0032 |

UHC is 0.1-0.4 g/kg against CO of 8-48, so adding it changes nothing (carbon not fully oxidised is 99 % CO). Cutting the five cases below 0.05 g/kg moves the CO slope by 10 %. The UHC fall is real in sign but the interval is wide, and it is a minor carbon term.

## 5. Magnitude argument [uses F60, fitted f network-conditional]

Bound: a pocket taking fraction f of the main fuel removes at most the fraction f of CO (pocket makes no CO, rest unchanged), so the CO ratio hot/cold cannot fall below 1 - f. Inputs: f = 0.11 (0.06-0.13, fitted, network-conditional) and f up to 0.2 (stress value). Because the main fuel is only part of the total, the bound on total CO is below f, so this is generous. Baseline burnout: the frozen baseline network gives lean CO hot/cold 0.99, so burnout change is negligible, and the sensible-heat part (F60: CO x 0.883 for the 366 -> 589 K rise) is deducted as the more generous allowance; deducting a full third of the ln fall gives similar numbers.

| estimator | measured fall | after sensible-heat deduction (CO ratio / 0.883) |
|---|---|---|
| regression (T, phi, day offsets) | 49 % (44-63) | 42 % (37-58) |
| level means, phi-adjusted | 45 % (35-52) | 38 % (26-46) |
| within-day pairs (3, one day) | 35 % (range 32-38) | 26 % (23-29) |

Against f = 0.11 (bound 11 %), 0.13 (13 %) and 0.2 (20 %) the deducted fall exceeds the bound with its lower interval end in every estimator except the pairs at f = 0.2, where the margin is 3 points (26 % against 20 %, one day, three pairs). Worst combination: the lower end of the phi-adjusted level contrast (26 %) with a third of the ln fall deducted gives 25 %, still above 20 %. Verdict by magnitude: "a pocket element alone cannot give the lean CO fall" holds for the fitted f and the 0.2 stress value on the pooled estimators [Medium]. It does not hold as a hard exclusion: it rests on the bound's assumptions (the pocket takes fuel only from the CO-producing stream at unchanged mixing, the pocket heat does not burn out the remainder faster), on a network-conditional f, and the within-day evidence is a single day. The second argument (the leaner remainder should emit more CO, not less, lemma) is independent and points the same way.

## 6. Paper sentences to adjust

- Limits table row (line 591, `Lean-end CO`): "-42 %" is the raw level contrast; add that it is -45 % phi-adjusted and -35 % in three phi-matched pairs on one day, and keep "5 days" visible. The "+59 %" and "about no change" model figures stay.
- Line 441 "the lean band show[s] the same signs": holds for CO; add that lean CO falls at least as steeply and that the ratio to the matched band (1.23, 0.4-2.1) cannot be ordered.
- Line 459 "every case at phi <= 0.41 falls below 99.8 %": in the 22 lean cases efficiency is 98.84-99.80 % (none at or above 99.8 %), so the sentence holds for this set [Verified: computed].
- Lines 541-549 (pocket fraction and "CO gets worse on the lean set"): safe, but if a sentence says pockets cannot produce the lean fall it should be stated by magnitude with f and the interval (bound f = 0.11 against a fall of 26-46 % after sensible heat), not as general exclusion, per the Codex review.
- No sentence in main.tex quotes 26.6 -> 15.4 or "twice as fast".

## Paragraph for the programme

At lean metered equivalence ratios (below 0.42, Jet A, 1 MPa) the measured CO emission index falls with fuel temperature by about 42 % between 366 and 589 K, 45 % after removing the equivalence-ratio effect, and by about 35 % in three pairs of the same test day matched within 0.01 in equivalence ratio. The fall is larger than the most CO a near-stoichiometric pocket of the fitted size (11 % of the main fuel) could remove, even after allowing for the sensible-heat effect of heating the fuel, so a pocket mechanism cannot be the whole explanation unless it also changes the mixing or burnout of the rest of the flame. The evidence is limited to five test days and one day with cold and hot levels together, and the pocket fraction is itself conditional on the network.
