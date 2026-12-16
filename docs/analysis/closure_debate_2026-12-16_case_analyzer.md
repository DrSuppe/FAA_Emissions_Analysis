# D40 closure debate: the case for a MEASUREMENT-side cause (analyzer / sampling advocate), 2026-12-16

Role: advocate, argued as strongly as the evidence allows; section 4 states where it is weak. Read-only. Inputs: closure_debate_2026-12-16_plots.md and fig1-fig4, findings F19/F24/F26/F27/F33/F45, t51_drift_2026-12-11/{o2_signature, film_bias_era, recipe_comparison, recipe_assessment, ftir_calibration_2026-12-15, ftir_report}.md, docs/data/o2_sensor.md. Arithmetic run in .venv python (one-liners, not saved). Ratios are measured/predicted, dry, from film_bias_era.md (i) unless stated otherwise.

## 0. The thesis in one paragraph
The 2025 step is a property of what reaches the sensor and how it is read, not of the metered flows. Three facts carry it. First, everything on the metering side that can be read at a fixed setpoint is flat across 2025-09-30 (fig3, fig3b), and the step has no config change. Second, the only things in the record that are known to have changed in the 2022-2025 gap are on the instrument side: optical throughput (sBeam 0.62-0.66 -> 0.48, SNR ~400 -> ~335, fig4a), an MKS service exchange on the O2 cell (2023-07-26), and probe-tip deposits (photos). Third, the CO2/O2 pattern is not the clean equal-and-opposite pattern metering predicts once fuels and campaigns are split. On that reading the "equal and opposite" signature is a coincidence of two channels, or a sampled stream that is not pure N2.

## 1. The case, strongest point first

**1.1 The only documented changes in the gap are on the instrument side, and the metering record cannot see a 4.6 % error.** [Verified for the records; Medium for the inference]
- fig3/fig3b: air/p4, air*sqrt(T3)/p4, main and pilot fuel and T3 at the nominal setpoint show no step at 2025-09-30. The air/p4 day medians are 0.59-0.606 after against 0.58-0.634 before (plots.md). That cuts both ways: setpoint scatter is +-4-5 %, so a 4.6 % metering error would be invisible. The metering side has no positive evidence, only absence of evidence, just like the analyzer side.
- fig4a: SNR steps 579 (2021-04) -> 434 (2021-05) -> ~390-410 (2022) -> 329-337 (2025) -> 282-301 (2026). sBeam@2500 (PRN only) 0.62-0.66 (2022) -> 0.48-0.49 (2025) -> 0.37-0.42 (2026) -> 0.399 (2026-12-15 cal run). The written daily-check floor (60 % of original sBeam) has been failed since 2022 (ftir_report.md). The optical path degraded *inside the same 2022-2025 gap* that holds the step.
- o2_sensor.md section 4: MKS wrote on 2023-07-26 that the O2 cell is "likely non-functional". So someone was working on the analyzer in the gap. What was done after that (replacement, recalibration, re-span of the instrument) is not on record [Verified absence].
- Metering-side changes in or near the gap: VN-VF throat 0.250 -> 0.242 in (2022-07 to 2024-03), the cooling-water venturi on 2025-10-22, config 7 -> 8 on 2025-11-10. None of them is dated 2025-09-30. The VN-VF change is the one to face (section 4).

**1.2 The O2 channel is the weakest instrument in the chain, and the "equal and opposite" proof rests on it.** [Verified facts; Medium inference]
- F27: Electrovac SO-XX-250 add-on, 1 % of a 25 % range = +-0.25 % absolute; no calibration record; MKS calls the design unreliable. The 2022 -> 2025 O2 shift is +0.39 % absolute (7.57 -> 7.96 %), 1.6x the stated accuracy.
- The cell already read 3-6 % high in 2020-22 (O2 m/p 1.03-1.06 with CO2 m/p ~1.00-1.02, fig1b). An offset or gain of the cell's own size was there before 2025, so a further +5 % between 2022 and 2025 needs no new mechanism, only drift of a known-drifting part. The pre-existing O2 excess is not explained by metering at all.
- Today's span (F45): 22.375 % on a 22.1 % bottle, gain 1.0125, zero 0.005 %. Extrapolated linearly to the exhaust level: 7.6 % -> 7.69 % (+1.25 %) [computed]. So today the cell is not +5 % off *at 22 %*. But (a) the bottle is +-2 % (+-0.44 % absolute), so a +3 % gain is inside the bottle band; (b) one point does not test linearity at 8 %, the level that matters; (c) the 2026 Jet A O2 m/p is 1.126 against 1.053 in 2022, +6.9 % [computed], larger than the 2025 shift and larger than metering's +4.6 %. If the cell is good to +1.25 % today, the extra +2.3 points of 2026 O2 over the metering prediction need another source; if it is not linear, the 22 % point does not clear it.
- Slow response: 12.6 % at LAB ~325 -> 22.38 % by LAB ~700, minutes to settle (F45). A cell this slow, on short case windows after setpoint moves, reads a lagged value. Sign depends on the direction of the last move. [Medium that lag matters for the case means; checkable: window length vs settling time]

**1.3 The fuel contrast inside each campaign has the dilution/instrument signature, not the metering one.** [computed from film_bias_era.md table (i); Medium]
A metered phi error moves CO2 and O2 in opposite directions. Between Jet A and HEFA within one campaign, both move the *same* way:
- 2025: HEFA/Jet A CO2 0.963/0.980 = 0.983, O2 1.071/1.107 = 0.967.
- 2026: HEFA/Jet A CO2 0.955/0.970 = 0.985, O2 1.080/1.126 = 0.959.
Same-sign CO2 and O2 changes, with O2 moving about twice as much, is what a gain/dilution effect or an O2 cell with a load-dependent error does. The O2 m/p is not a clean function of phi, so using it as the discriminator of phi_met is weaker than F26 assumes. (Caveat: the HEFA H/C in the model could carry part of this.)
And between campaigns, Jet A only: 2022 -> 2025 CO2 0.957, O2 1.051 (-4.3 / +5.1 %); 2022 -> 2026 CO2 0.947, O2 1.069 (-5.3 / +6.9 %) [computed]. Not equal and opposite; the O2 side outruns CO2 by 0.8-1.6 points.

**1.4 A sampled stream that is not pure N2 reproduces both signs.** [computed; mechanism Guess]
Two-stream model: measured = (1-w) x true + w x S. Needed: CO2 x0.954, O2 x1.048 (o = 7.96/1.048 = 7.60 % true dry O2).
- If S carries no CO2: w = 0.046 and O2_S = o (1.048-0.954)/0.046 = 2.04 o = **15.5 % O2**, i.e. S is 74 % air + 26 % N2 by O2 content.
- Equivalently, an addition of **3.4 % unburned air + 1.2 % N2** (mole fractions of the sample) gives CO2 -4.6 % and O2 +4.8 % exactly. Pure air (o2_signature.md) gives +8.1 %; pure N2 (film) gives -4.6 %. Any mix of the two in a 3:1 ratio lands on the observation.
- Where could unburned air enter with the line pressurised? The user's leak exclusion holds for the line against the lab. It does not hold for the probe body against the combustor casing: compressor-discharge air in the plenum/annulus sits above the liner pressure by the liner drop, so a cracked weld, a fitting at the probe mount, or a wall-side hole drawing from a cooling-air layer pulls air in although the line is above ambient [Guess: no probe drawing in hand]. Deposits at the face (photos: dark patch around the holes, "upper hole least distinct", user: inner holes clogged) shift weight toward the wall side, which is where N2 film and any un-reacted cooling air sit. The film is N2 only, so the air part needs a wall-side air source; that is the gap in this mechanism.

**1.5 CO2 quantification at 3-5 % is not bracketed by any check.** [Verified gap; mechanism Low-Medium]
- F45 span is at 2.00 %; exhaust runs 3.5-5 %. recipe_assessment.md row 2: the CO2 bands are strongly absorbing at ~5 cm path, so the result depends on the instrument line shape and on which band the calibration uses; row 7: the ILS changes with alignment/throughput, which is exactly what sBeam tracks.
- R4 reads 3.8-4.0 % low at 1 % but only 1.1-1.4 % low at 2-4.5 % (F45, F33): the recipes' CO2 response is demonstrably concentration-dependent. Nothing shows FAA_HFC is linear between 2 and 5 %.
- Size check: if the error scales with concentration, a 4.8 % deficit at 4.5 % (2026 vs 2022, 0.969/1.018) would be ~2.1 % at 2 % [computed], i.e. the bottle would read ~0.979. It read 0.997 +- 0.020 (bottle): 0.9 sigma, not excluded. Saturation errors grow faster than linearly, so the 2 % point is weaker still as a test.

**1.6 The H2O / dry-basis handling on the early 2025 days.** [Verified flags; Low as a cause]
fig1c: condensation-suspected cases on 2025-09-30, 10-07, 10-22 (H2O m/p 0.32-0.66), the 0.25 flag misses several. The legacy `water.py` rewet scales CO2 only (ftir_report.md); O2 is not rescaled. Any case where it fires moves CO2 against O2. It fires on few cases (F7: 4), and the step is present on non-condensing HEFA days, so this cannot be the main cause; it can inflate the O2-vs-CO2 asymmetry on those three days.

## 2. Quantitative predictions this explanation makes (not yet checked)
| test | measurement-side prediction | metering-side prediction |
|---|---|---|
| CO2 span at 4-5 % (FAA_HFC) | reads 0.95-0.97 of the bottle (span/ILS nonlinearity) | 1.00 +- bottle |
| O2 span at 8-10 % (cell, settled) | reads >= 1.03 of the bottle, or non-linear vs the 22 % point (1.0125) | 1.00-1.0125 |
| Reprocess 2022-08-12 and 2025-09-30 LABs with one recipe (recipe_assessment step 2) | Y25/Y22 CO2 ratio unchanged (ILS is in the spectra), so the recipe is not it; but a band-restricted (weak-line) calibration moves 2025 up by 3-5 % relative to 2022 | no recipe or band choice changes the Y25/Y22 ratio |
| Single-beam history from the PRNs, per day | the per-day CO2 m/p correlates with sBeam inside 2025-26 (0.49 -> 0.37): slope ~0.3 per unit sBeam [computed from the 2022->2025 pair] predicts -2.5 % for 2025->2026 | no correlation within an era |
| Probe traverse / probe-tip span with film on and off | CO2 m/p rises toward 1.00 with film off or at the core position; probe-tip span gas reads low relative to the cell inlet | no dependence on film or position |
| Probe-body leak test against casing pressure (pressurise the rig side, cold) | O2 rises in a cold N2-purged sample | no O2 seen |

## 3. The single record that decides it
A **span gas near 4.5 % CO2 / 8 % O2 in N2, introduced at the probe tip** (not at the cell), read with FAA_HFC through the whole sample train. If CO2 reads 0.95-0.97 and/or O2 reads >= 1.04 of the certificate, the step is on the measurement side and the size tells how much. If both read 1.00 +- 1 %, the analyzer and the line are cleared for *today's* state and my case reduces to "the instrument was different in 2025", which cannot then be tested and loses to metering. A cheaper partial version: the same bottle at the cell inlet (tests the analyzer alone, not the probe).

## 4. Weakest points, honestly
1. **Today's span check is good on both channels** (CO2 0.997 at 2 %, O2 1.0125 at 22 %, F45). My case needs the instrument to be off in 2025-26 by ~5 % on *two independent channels with independent physics* (IR absorbance, electrochemical/other cell), in opposite directions, in the same 3-year window, and to have stayed off through 2026 while reading right at the bottle levels today. The joint probability of an uncorrelated CO2 span drop and an O2 gain rise of matching size is low [Medium-High that this is the weakest link]. Only the sampled-stream mechanism (1.4) produces both with one cause, and it needs an unburned-air source at the wall that no drawing shows.
2. **sBeam does not map onto CO2.** The 2022->2025 slope (~0.3 per unit sBeam) predicts -8.9 % at the 2021-04 -> 2021-05 throughput loss (1.0 -> 0.70) where CO2 m/p moved ~0 (1.002 -> 0.998), and -2.5 % for 2025 -> 2026 against an observed ~-1 % [computed]. Throughput alone is not the mechanism; it would have to be a specific alignment event.
3. **The recipe is excluded** (F33: -1.4 % at 4.5 %, wrong direction for 2026) and the PRN header is identical 2021-2026, so a quantification change has to hide inside the spectra or inside an unlogged span factor.
4. **NOx m/p falls from 1.1-1.5 (2022) to ~0.9-1.0 (2025-26)** (fig1e). A phi over-read of 4.6 % makes the model over-predict NOx, which a measurement explanation does not give (a 4.6 % dilution moves NOx only 4.6 %). Rebuttal: config changed 5 -> 7 in the same gap, and NOx m/p is model-skill dependent (plots.md), so this is confounded, not decisive [Medium].
5. **The jump shape.** Deposit build-up and optical/cell ageing are gradual; the step is a jump between campaigns with flat days inside each (F26). A gradual process across a 3-year gap with no data in it looks like a jump too, so this only weakens, not refutes.
6. Probe photos: four open holes, no erosion. The deposit/weight-shift mechanism needs a ~10 % relative weight change (film_bias_era iii) that the photos do not show.

Net: I rate the measurement side as the cause of the *whole* step at [Low-Medium], as the cause of a *part* of it (the O2 excess beyond metering's prediction, ~1-2 points, and any CO2 nonlinearity above 2 %) at [Medium]. The probe-tip 4.5 %/8 % span (section 3) settles both shares.
