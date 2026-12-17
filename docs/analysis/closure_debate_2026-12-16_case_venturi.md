# D40 round 2, advocate A: the air venturi (heating, PT calibration) as the cause of the 2025 closure step

Script and inputs: `closure_debate_2026-12-16_case_venturi.py` (cases.csv, emissions_cases.csv run 2026-12-08_0f94eda, model_final.csv; no TDMS read). Tags: [Verified] computed here or read from a file, [High]/[Medium]/[Low] reasoned, [Guess] unverified.

## 0. Gaps in the brief that change the answer
- `cases.csv` carries no air-venturi inlet temperature. `t_line_up_k` is the SAMPLE-line temperature upstream of the emissions metering venturi (sampling_train.md rows 13, 37), not the main-air venturi. The metering case (section 1.6) used it as T0 for VN-MA; that is a mislabel [Verified]. The fit "closure vs t_air_venturi" cannot be run; I used time since first case of the day (from the LF file time stamp, parsed for all cases) and T3 as proxies.
- `mdot_air_kg_s` is copied from the facility sheet (Results, "Main Air Mdot"); the equation is not in the repo. Inputs by the instrumentation list: PT-MA-CD-001/002 (main air pressure 1, 2), TC-MA-CD-001/002 (main air temperature 1, 2), PT-MA-CD-003 (venturi throat pressure), VN-MA throat 0.725 in on every day [Verified]. The form below (choked, Cd 0.9999) is the user's statement plus the standard choked-flow law, not a read formula [Guess on the exact sheet formula].

## 1. Air flow and the heating arithmetic
Choked flow: mdot = Cd A p0 sqrt(gamma/(R T0)). Log-differential: dm/m = dCd/Cd + dA/A + dp0/p0 - 0.5 dT0/T0.
- Throat area grows with wall temperature: A = A_cold (1 + alpha dT)^2, so dA/A = 2 alpha dT. With alpha = 17e-6 /K for stainless [Medium, textbook recall, uncited]: **0.034 % per 10 K**. The computed flow uses the cold bore (0.725 in), so the true flow is higher than the computed one: **the computed flow UNDER-states the true flow**.
- User's 1-2 % needs dT = 290-590 K above the bore measurement temperature. Gas at T3 ~ 755 K (day medians 752-770 K, every era) vs ~295 K bench gives 2 alpha dT = 1.6 % at full soak [Verified arithmetic]. So the 1-2 % figure is the whole-soak value and is about right.
- The gas-temperature input matters far more than the throat: 0.5 dT0/T0 = 1.0 % per 10 K at 480 K (4.6 % needs a T0 reading 9.4 % off, ~45 K at 480 K; metering case 1.6). A PT span of 4.6 % or a gauge/absolute mix-up (-4.2 % to -8.4 %) are the other single-factor routes [arithmetic Verified].
- Per 10 K the heating effect is 30x smaller than a 10 K thermocouple error. The 4.6 % step through heating alone needs dT = 1350 K [Verified arithmetic, impossible].

## 2. Sign check (F46: phi_cb is 4.6 % below phi_met in 2025-26)
True air > computed air => true phi = mdot_fuel / mdot_air_true < phi_met. The carbon balance measures carbon per true air, so phi_cb < phi_met and CO2 measured < predicted from metered flows. **Heating (and an under-reading PT or too-high T0) has the RIGHT sign for the 2025-26 deficit** [High]. It has the WRONG sign for the 2022 level: the 2022 ratio is 1.018 (CO2) and 1.00-1.02 (phi_cb/phi_met, per day medians 1.008-1.024), meaning true air BELOW metered air by ~2 %, which heating cannot produce. Cd 0.9999 against a real 0.985-0.995 over-reads air by 0.5-1.5 %, the opposite sign again [Medium, ISO 9300 range recalled]. Net constant bias of Cd + heating is within +-1 %, so it shifts the level but not the step.

## 3. Within-day drift (nominal-air cases 0.55-0.62 kg/s, non-condensing; day fixed effects)
A warming throat predicts true flow rising through the day: phi_cb/phi_met and dry CO2 ratio should FALL with time since first case (and with T3).
| era | metric | slope vs time since first case, %/h | n (days) |
|---|---|---|---|
| 2022 | phi_cb/phi_met | +0.66 +- 0.26 | 43 (3) |
| 2022 | CO2 dry m/p | +1.48 +- 0.32 | 43 (3) |
| 2025-26 | phi_cb/phi_met | +0.16 +- 0.10 | 112 (4) |
| 2025-26 | CO2 dry m/p | +0.16 +- 0.14 | 112 (4) |
Per-day slopes in the .py output: all positive except 2025-11-10 CO2 (-0.07) [Verified]. **Sign opposite to warm-up, magnitude 0-1.5 %/h.** Time slopes are confounded with the run order (ramps, phi and T3 change through a day), so this is a weak test: it says no warm-up signature of >~0.3 %/h is present in 2025-26, not that heating is absent. Warm-up may have finished before the first case (hot-air soak before ignition) [Guess]. Within-day T3 slope (sd only 3.8-7 K): -3.7 +- 1.1 %/100 K (2025-26, right sign) and +1.6 +- 1.5 (2022); the 2025-26 value is 11x the heating prediction (-0.34 %/100 K), so it reflects phi/ramp covariance, not the throat [Medium]. Day medians vs ambient: r = 0.67 (n=5, 2022), 0.29 (n=7); not informative. The air flow is a setpoint: 0.5857 +- 0.0018 (2022) and 0.5897 +- 0.0035 kg/s (2025-26), so flow itself shows no step.

## 4. An independent look at the air meter: effective-area index
Ae = mdot_air sqrt(T3) / (P3 sqrt(dP/P)) uses P3, P4, T3 (PT-TA-001/002, validated to 0.002 psi vs the sheet, tdms_pressure_calibration.md) and the metered main air. Metered air under-reading by x lowers Ae by x at fixed hardware (T3 735-790 K, 0.55-0.65 kg/s) [Verified, table in the .py output]:
- 2022 (cfg 2-6): 0.876-0.894 (cfg 5 0.885-0.888); 2024 cfg 7: 0.8934 / 0.8981 / 0.8884 (mean 0.8933); 2025-26 cfg 7: 0.8754 / 0.8725 / 0.8766 / 0.8762 (mean 0.8752); 2025-26 cfg 8: 0.8772.
- **Same configuration 7, 2024 -> 2025: -2.0 %** (day sd 0.2-0.5 %). No step 2022 -> 2024 (the 2024-03-05 channel move of PT-MA-CD-001/002/003 from TC4 MIL to the FAA IL, instrumentation list Change Log, is followed by 2024 days with the old level, so a channel move at that date is not the cause). It brackets the change to 2024-04-19 .. 2025-09-30.
- It is 2.0 of the 4.6 % needed (43 %), right sign. Caveat: Ae also moves with combustor Cd/fouling and any rebuild under the same config label [Medium].
- Counter-signal: including film air, Ae falls 3.1 % (1.3245 -> 1.2833) because the film share falls 5.3 % at the same config. If all venturi chains had shifted together, main air and film would move equally; they do not (2.0 vs 5.3 %). The film venturis have different PTs/TCs, so this is consistent with a main-air-chain-specific change but also with operator film settings [Low].

## 5. Hardware change between campaigns
- Main-air venturi throat VN-MA 0.725 in on every case 2020-2026 (cases.csv) [Verified]. No document records a change in its heating, insulation or location.
- DAQ: 2024-03-05 main air P1/P2/throat P moved to the FAA IL; 2025-08-13 fake liner TCs removed (Change Log) [Verified]. Neither date lands in the 2024-04-19 .. 2025-09-30 window except as a nearby hint for the second.
- Other hardware changes in the record: VN-VF 0.250 -> 0.242 in (2022-07 -> 2024-03), HPW venturi 2025-10-22 (not gas path). No instrumentation-list or sheet note on the air-venturi PT/TC replacement [Verified absence].

## 6. The case (as strongly as the data allow)
(A) has the right sign, an independent partial confirmation (Ae -2.0 % at constant config, flow-chain specific, absent 2022 -> 2024), and survives the O2 check (an air error moves CO2 and O2 together). Heating itself is the weak ingredient: it supplies a constant 1-2 % bias with the right sign for 2025-26. The step then needs a change in the chain (PT or TC offset/span, T0 channel, gauge/absolute), which is the user's (B). The two combine as "air-venturi chain": heating sets the level, a PT/TC change sets the step.

## 7. Weakest point
Heating is era-invariant (T3 ~755 K every era) and 0.034 %/10 K, so it cannot produce a step, and the 2022 level has the wrong sign for it [High]. Also no warm-up signature in the data (slopes positive), no air-venturi T stored, and Ae explains only 43 % of the step. (A) as stated needs (B) to carry it.

## 8. Confirm or kill
- Pull the DAQ/sheet scale constants and PT-MA-CD-001/002/003, TC-MA-CD-001/002 calibration records dated 2024-04..2025-09 (decisive only if positive). Cheapest kill of (A): identical constants and a calibration within 0.5 %.
- Raw TDMS check (free, if /Volumes data exist for 2025): channel a throat-pressure ratio PT-MA-CD-003/PT-MA-CD-001 and TC-MA-CD-001 vs -002 agreement over a day. Disagreement of the two TCs > 10 K or a drifting throat ratio confirms; a quiet record kills heating.
- Add one logged thermocouple on the throat wall and run the rig at fixed set point for 3 h: a rise of dT_wall x 3.4e-5/K in computed-vs-true flow is the heating signature; expect <= 1.6 %.
- Bench: weigh/compare the main venturi against a reference sonic nozzle or gravimetric/Coriolis air at 750 K and 300 K. The bench discriminates A from B directly.
- Ae re-run when the 2025 sheet's discharge coefficient and injector flow bench are known; if a combustor flow bench in 2024 vs 2025 gives the same Cd, Ae -2.0 % hardens.

## Confidence
Heating has the right sign [High]; heating alone explains the step [Very low, ~2 %]; air-venturi chain (heating + PT/TC change) explains 2.0 of 4.6 % per Ae [Low-Medium]; the mechanism for the remaining 2.6 % is unassigned (fuel, probe sampling, or analyzer).
