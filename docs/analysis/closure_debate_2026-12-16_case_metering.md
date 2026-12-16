# D40 closure-step debate: the METERING case (advocate brief, 2026-12-16)

Thesis: the 2025 closure step is an error in the metered fuel/air ratio (phi_met reads ~4.6 % high), most likely a one-off gain change on the main-fuel coriolis channel or on the air-venturi pressure/temperature input, and not in the FTIR, the O2 cell or the probe. Inputs: closure_debate_2026-12-16_plots.md + figs 1-3b, findings F19/F24/F26/F27/F33/F34/F45, T51 notes (o2_signature, SYNTHESIS, film_bias_era, metering_report, drift_timeseries), the user's facts of 2026-12-16. Small checks run here on `cases.csv` and the debate CSVs (no TDMS, no model). Advocate's brief: it argues one side; section 4 gives its weakest points.

## 1. The case, strongest first

**1.1 The CO2/O2 pattern points at the prediction, not the sample (F26, o2_signature.md, fig1 a-b).** Dry m/p CO2 1.018 -> 0.973 (-4.6 %), O2 1.044 -> 1.094 (+4.8 %) [Verified, film_bias_era.md]. If metered phi is high by f, predicted CO2 is high by f and predicted O2 (~ 1 - phi) is low by f*phi/(1-phi) = f at phi 0.5. That gives -4.6 % / +4.6 %, which matches the data. The alternatives: N2 film bias gives O2 -4.6 % (wrong sign), an air in-leak gives +8.2 % (too large), and a CO2 span error alone gives 0 %. [Medium-High]
- The 2026-12-15 bottle test (F45) answers F27's objection on the instrument side: CO2 span 0.997 at 2 %, O2 cell 1.0125 at 22 %. An instrument explanation needs ~-4.6 % on CO2 and ~+4.8 % on O2 at once. The cell read +1.25 %, which is a quarter of that, and a +4.6 % gain would read 23.1 % on the bottle. [Verified, F45; limits: one point per gas, today's state]
- The recipe is excluded: a recipe swap moves CO2 by -1.4 % and in the wrong direction (F33) [Medium]. The fuel lot is excluded: density +0.07 %, LHV +0.04 % (F24) [Verified]. H/C is excluded: it would need H/C above the alkane limit (metering_report) [Verified].

**1.2 The step is a jump, fuel-independent, with no change in any FTIR diagnostic that dates it (SYNTHESIS s.2, fig4).** Condensation-immune Cd: 1.018 (2022, day sd 0.004) -> 0.972 (2025-26, sd 0.008), Welch t -16. Jet A = HEFA. [Verified, F19]
- Cell T (191.4-192.0 C) and cell P (0.99-1.01 atm) are flat [Verified, fig4].
- SNR at 2025-09-30 equals 2025-11. SNR also fell 2021-04 -> 2022 by more, and CO2 m/p did not step then [Verified, plots.md]. So nothing on the analyzer side jumps with the step.
- A one-off gain change in a DAQ scaling, a transmitter or a transducer is the textbook source of such a jump. Progressive probe clogging would give a drift.

**1.3 The two step dates: a metering cause predicts the dry date, 2025-09-30 or earlier, and the 10-29 date is an artefact.**
- The dry metrics all step on the first 2025 FTIR day: Cd 0.978/0.977/0.975 on 09-30/10-07/10-22, phi_ex/phi_met 0.945-0.948, CO2 dry 0.980/0.977/0.983 [Verified, SYNTHESIS s.2, metering_report s.2].
- phi_cb/phi_met (1.005/0.986/1.003) and U3 beta use the wet CO2. Measured H2O on those three days is only 0.31-0.58 of expected (condensation), which raises wet CO2 and hides the step until 10-29 [Verified, drift_timeseries.md].
- So there is one physical date, at or before 2025-09-30. A metering error is upstream of every species and acts on every basis at once, so it predicts exactly that: the condensation-immune metrics step first, and the wet ones are masked by water loss.
- The 2025-10-22 HPW cooling-water venturi swap is not a gas-path flow, gave no H2O excess, and does not coincide with the step: excluded [Verified, metering_report s.0].
- The config 7 -> 8 shift on 11-10 (~-0.01 to -0.02 in CO2 dry, fig1a) is a second, separate effect. My thesis does not explain it, because main and pilot flows at nominal are the same in config 7 and 8 (0.0142/0.0060 kg/s, fig3 d-e) [Verified]. I leave it to a geometry or mixing cause.

**1.4 The air flow function drops by about the right amount, and the drop predates 2025 (fig3 a-b, own check).** At fixed geometry, true air ~ p4 * A_eff / sqrt(T3). An air meter that under-reads lowers air*sqrt(T3)/p4 by the same factor. Nominal-setpoint day medians:
- 2022 (config 3/5): 17.07. 2025-26 (config 7/8): 16.49. That is -3.4 %; air/p4 is -3.1 % (0.617 -> 0.598). [Verified, nominal_setpoint.csv]
- The 2024 config-7 days already sit at 16.31 / 16.01 / 16.83, the 2025 level, and they have no FTIR data. So if the cause is on the air side, the event lies between 2022-08 and 2024-04, inside the FTIR gap. That is consistent with "a jump in the gap" (F26).
- Per day within an era, the flow function does not track Cd (r = -0.05, 18 days) [Verified]. So this is an era-level argument only, and it is confounded with config 5 -> 7 (see 4).

**1.5 The fuel channel can hide a pure 4.6 % gain error by construction, and its architecture makes small errors large.**
- Operators set fuel to a target phi_met from the metered air. Fuel/(air*phi_sheet) is therefore a per-era constant, i.e. a convention (plots.md), and no stored fuel quantity can show a gain step.
- Fuel at nominal scatters ±5 % between setpoints (fig3 d-e), about the size of the effect.
- The main coriolis runs 0-600 pph on 4-20 mA through 250 ohm (user). Nominal main flow is 0.0142 kg/s = 112.7 pph, 19 % of range, V = 1.751 V [Verified, arithmetic].
- If the DAQ converts pph = 150*(V - 1), a fractional change e in the shunt resistance or the voltage gain gives a flow error of e*(1 + 150/pph) = 2.33 e at 112.7 pph. A 2.0 % shunt or gain change therefore gives +4.7 % [Verified, arithmetic; DAQ formula assumed, Medium].
- The same error on a pilot channel at ~24 pph would be ~7x e. The observed pilot-only Cd sits +0.016 above P+M (F19), which puts the error on the main channel.
- A transmitter URV reset (e.g. the meter set to 0-573 pph while the DAQ assumes 0-600) gives a pure gain of 600/573 = 1.047 with no zero shift. That fits the metering report's fitted zero offset of only -0.35 kg/h (r = -0.12), i.e. a gain error rather than an offset [Medium]. "The range never changed" refers to the DAQ setting and does not exclude a transmitter-side reset.

**1.6 Air-side mechanisms that could have the right size and sign (user's facts, own arithmetic).** VN-MA throat 0.725 in, the same on every day [Verified, cases.csv; that VN-MA is the main-air meter: Medium].
- If the venturi is choked: mdot = 0.0404*Cd*A*p0/sqrt(T0), A = 2.663e-4 m2. With T0 = t_line_up, 2025-26 implies p0 = 11.5-12.7 bar against p3 ≈ 10.2 bar [Verified arithmetic; choked assumption Guess]. The stored `p_venturi_up_pa` (5-8.5 kPa) cannot be this pressure, which is why K_vent "varies" 1.59-2.64e3. Panel fig3c is not a test of the metering transducer [Medium].
- An air under-read of 4.6 % (the right sign) needs one of:
  - a p0 span of -4.6 % or an offset of about -0.55 bar (-8 psi) at 12 bar;
  - a T0 used in the formula that is 9.4 % above the true value (about +45 K at 480 K), e.g. a thermocouple moved downstream of a heater or another channel substituted.
- A gauge-read-as-absolute error alone would give -8.4 % if choked and -4.2 % for a subsonic dP venturi (mdot ~ sqrt(p dP)) [arithmetic Verified; which applies: unknown].
- Cd 0.9999 against a physical 0.985-0.995 (critical-flow venturi, ISO 9300 [unverified]) over-reads air by 0.5-1.5 %. Throat heating at 440-570 K (stainless, alpha ~17e-6/K [unverified]) enlarges the area by 0.5-0.9 %, so air is under-read by that much (the user estimates 1-2 %). Both biases are constant: they shift the absolute phi level in every era and roughly cancel. They do not make a step unless the venturi's thermal state differed between eras, and t_line_up is not stored before 2025 [High].

## 2. Predictions for unchecked records (what the judge can score)
| record | metering predicts | analyzer/probe predicts |
|---|---|---|
| TDMS main-fuel raw channel at pre-light zero flow, 2022 vs 2025 | 4.00 mA (V = 1.000) in both eras, no zero shift; the ratio of raw mA to reported pph changes by 4.6 % at fixed V, or the shunt/scale constant differs by ~2 % [Medium] | same constants in both eras |
| DAQ/sheet constants 2022 vs 2025 (coriolis URV, shunt, venturi Cd, T0 channel, PT scale) | one constant differs, worth 4.6 % on phi at nominal (2.0 % shunt/gain, 4.6 % on URV, 9.4 % on T0, 4.6 % on p0 span) | all identical |
| PT calibration record (user is searching) | an air-venturi PT replaced between 2022-08 and 2024-04, reading 4-5 % low against its replacement, or a gauge/abs mismatch [Low-Medium] | no change, or a change worth < 1 % |
| air*sqrt(T3)/p4 at an identical config across a metering change | steps by the air share of the error. Already: config 7 2024 = 2025 (no step), so air must have changed before 2024-04 or the error is on the fuel side | flat |
| 2026 instrument state | coriolis vs gravimetric (tank weight over ≥10 min) reads ~4.6 % high on main; a CO2 4-5 % span and an O2 8-10 % point read true within 1-2 % | the 4-5 % CO2 span reads ~4.6 % low, or the 8-10 % O2 point reads ~+4.8 % |
| tank level or fuel bought per campaign vs the coriolis total | coriolis total exceeds the delivered volume by ~4.6 % (2026: 200 gal = 757 L bracket, F24) | totals agree |

## 3. The single deciding record
A gravimetric fuel check on the main line at a 2026 nominal point: weigh the run tank over ≥10 min against the main coriolis total.
- +4-5 %: confirms the fuel side.
- Agreement within 1 % refutes the fuel side and leaves only the air-side variant, to be settled by the 2022 vs 2025 DAQ constants and the PT calibration record.

If rig time is not available, the paper-only substitute is the 2022 vs 2025 TDMS/DAQ scaling constants for the main coriolis and the air-venturi PT. If those are identical, my case drops to [Low].

## 4. Weakest points, honestly
1. **No record yet shows any metering constant or instrument changing between 2022 and 2025.** The coriolis range is fixed (user), the throat is constant, and Cd and heating are era-invariant biases. The case is inferential: the O2 signature plus the absence of an analyzer-side jump.
2. **The O2 leg rests on one 22 % bottle point.** The exhaust O2 is ~8 %, and a cell that is linear at 22 % may not be at 8 %. If the O2 cell gain at 8 % shifted by +4.8 %, H6 (an instrument cause) is back and carbon alone cannot separate the hypotheses (SYNTHESIS s.1).
3. **The air-side evidence (1.4) is confounded and mistimed.** The -3.4 % flow-function drop coincides with config 5 -> 7, which changes the combustor effective area. 2024 = 2025 at config 7, so the air side cannot have stepped at 2025-09-30 itself. The fuel-side variant is invisible in all stored data by construction, which also makes it unfalsifiable from the processed record.
4. **The pilot-only +0.016 offset and the phi-dependence of the phi_ex deficit (r = -0.64) fit sampling non-representativeness (H5) as naturally as a main-only meter error.** H5 also reproduces the O2-up/CO2-down pattern ("leaner core").
5. **Metering does not explain the config 7 -> 8 second shift, the 2020-21 day-to-day swings, or the ~-1 %/yr creep.** On 2021-05-12 -> 05-13, CO2 dry goes 0.998 -> 1.072 while O2 m/p barely moves (1.037 -> 1.043). The equal-and-opposite pattern does not hold in that era, so it is not a universal law of this rig.

Overall confidence that the main step is metering: [Medium]. Fuel side over air side ~2:1 [Low-Medium].
