# T51 metering specialist: element balance per case (2026-12-11)

Scripts: `balance.py`, `tests.py`, `rewet.py` (this folder). Tables: `metering_cases.csv` (per case), `per_day.csv`, `per_day_rewet.csv`, `era_fuel_medians.csv`. Inputs: U3 run 2026-12-08_0f94eda + cases.csv; fuel H/C = configs/fuels.yaml. These match the datasheets for HEFA (15.36 wt% H, references/fuel/calculate_FAR_HEFA.m) and GS190 (15.3 wt% H, PMGroup_Email_20201204.pdf). The Jet A COAs are scanned images, so I could not check Jet A.

## 0. Architect lead: vn_hpw6 (priority)
- `VN-HPW6` is the **combustor high-pressure cooling-water venturi**. The sheet note on case 443 (2025-10-22) says "Swapped combustor hpw venturi for more flow", and the instrumentation list names HPW as water tubing. It is not a gas-path stream. [Verified]
- The film flows are read straight from the sheet's Results columns (`scripts/build_cases.py` l.47). The film venturis are VN-FC1/FC2, with throats 0.44/0.295 in that stay constant over all days. No throat value enters our balance. [Verified]
- Throat per case: every case from 2025-10-22 on carries 0.077 in, all earlier cases 0.065 in. On 2025-10-22 (new throat) the reported beta is 0.99. The step is therefore not tied to the swap. [Verified]
- Leaking cooling water would dilute with H2O. Measured H2O/expected is 0.95-1.16 in 2025-26, with no excess. **Excluded.** [Verified]

## 1. Method
- **Model.** Metered prediction with dry air, X_O2 0.2095, film + film_down as pure N2 and complete combustion, against measured c = CO2 + CO + UHC and o = O2 + CO/2 + 2 UHC.
- **phi_exhaust.** Film-free O2-carbon balance (derived, Spindt-type): n_air = (o + c(1+hc/4))/0.2095 per mole of sample, FAR = c(M_C + hc M_H)/(n_air M_air). Being a ratio of c and o, it cancels the wet/dry basis, condensation and any N2-only dilution.
- **FAR_st (datasheet).** Jet A 0.06829, HEFA 0.06662, GS190 0.06668.

## 2. Numbers (medians) [Verified]
| | 2020-21 Jet A | 2022 Jet A / GS190 | 2025-26 Jet A / HEFA |
|---|---|---|---|
| beta_N2 (re-wetted) | 1.01 (sd 0.09) | 0.945 / 0.952 | 1.092 / 1.106 |
| C meas/pred | 0.996 | 1.018 / 1.016 | 0.971 / 0.967 |
| O2 meas/pred | 1.036 | 1.042 / 1.041 | 1.106 / 1.087 |
| phi_ex/phi_met | 0.978 | 0.988 / 0.986 | 0.937 / 0.939 |
| sheet phi/phi_met | 1.025 | 1.000 / 1.001 | 0.963 / 0.940 |

- **The step starts on 2025-09-30, not 2025-10-29.** phi_ex/phi_met, which condensation cannot affect, is 0.945-0.948 on 09-30, 10-07 and 10-22. Those days measured H2O at only 40-80 % of the expected value but are not flagged `water_condensing`. Re-wetting them gives beta 1.07-1.08 instead of 0.98-1.05. The U3 condensation flag misses these three days.
- **It is a step, not a slow drift.** Within 2025-26, beta drifts by +0.02/yr and day-to-day scatter is ±0.03, against a step of +0.15. The 2025-11 and 2026-10 days sit at the same level. Before 2025 there is a three-year gap in the FTIR data, so the event cannot be dated more closely. [Verified]
- **The fuel does not matter.** HEFA and Jet A on the same era agree within 0.01 on all four ratios after datasheet scaling, and so do GS190 and Jet A in 2022. To explain C 0.967 by H/C, Jet A would need H/C 2.37 and HEFA 2.64, which is beyond the alkane limit. **Fuel property and H/C are excluded.** [Verified]
- The sheet's FAR_st of 0.0709 in 2025-26, used for both fuels, implies H/C 1.53. It is a convention echo (F5) that does not enter the metered streams or the carbon balance. Its step coincides with the drift step, but it does not cause it. [Verified/Medium]
- Within a day, beta correlates with nothing much (|r| ≤ 0.24 against T3, T_fuel, P4, phi, film/air). Film/air (0.47-0.49) and T3 (757-768 K) are the same in every era. [Verified]

## 3. Hypotheses (factor needed in 2025-26 against 2022)
- **Film ×k.** Closing carbon needs k ≈ 1.10, but closing O2 needs k ≈ 0.70-0.75, the opposite direction, and phi_ex is film-invariant yet it moved. **Excluded as the sole cause.** This also excludes a PT drift on the critical-flow venturi, any N2-only dilution, and probe erosion that only changes the N2 share sampled. [Verified]
- **Air ×k.** Closing carbon needs k_a = 1.05 (2022: 0.98, so a step of +7 %). Closing phi_ex needs +5 %. That leaves an O2 residual of 1.075 in 2022 and 1.01-1.03 in 2025-26, so it only works if the O2 sensor gain also changed, plus about +5 % extra film. Thermal growth of the venturi (+1 %, the same in every era) explains 0 % of the step; even if it were era-specific it would explain about 14 %. **Excluded as single cause; survives only as a 3-factor combination.** [Verified/Medium]
- **Ambient-air leak into the sample.** The signature is the same as air ×k (O2 residual 1.07 to 1.01-1.03 after closing carbon). Same verdict. [Verified]
- **Fuel ×k.** One factor, k_f ≈ 0.967-0.972 (2022: 1.017), a step of about -4.8 %. It closes C, phi_ex and O2 at once, and leaves a nearly era-invariant O2 offset (1.05-1.06 in 2022, 1.05-1.07 in 2025-26; the T53 offset). **Survives; it is the most parsimonious.** [Verified] There is no flow-dependent offset (fitted zero offset -0.35 kg/h, r = -0.12), so this would be a gain error. Pilot-only 2025-26 cases need only k_f ≈ 0.982 against 0.965 for main+pilot, so the error would sit mostly on the main meter (about -5 %). A coriolis gain shift of 5 % is far outside typical spec [Medium, uncited]; a DAQ or transmitter scaling change, as in F3, would be more plausible [Low].
- **Sampling non-representativeness** (probe position or hole change, sampling leaner gas). This is indistinguishable from fuel ×k by element balance. It is supported by the phi_ex deficit growing with phi (r = -0.64) and being smaller on pilot-only cases. **Survives.** [Medium]
- **Analyzer span** (CO2 about -5 % and O2 about +3-5 % at once). It needs two independent errors that happen to mimic a fuel ratio. **Survives, weakly** (FTIR specialist's lane). [Low]
- **Quench water and cooling water.** There is no H2O excess, and quench flows are the same in every era. **Excluded.** [Verified]

## 4. Figures
- `fig1_per_day.png`: beta, phi_ex/phi_met, O2 and C ratios per day (colour = fuel, marker = era).
- `fig2_vs_conditions.png`: the four ratios against film/air, T_fuel, P4, phi and T3.
- `fig3_hypotheses_o2_after_carbon_fix.png`: O2 residual after each single-stream fix, per day.
- `fig4_rewet_and_fuel_offset.png`: k_f against fuel flow, and beta after re-wetting.

## 5. Discriminating measurement
Run a steady 2025-26-type point with **gravimetric fuel flow** (weigh the run tank over ≥ 10 min against the coriolis total), together with a certified CO2/O2 span gas injected at the probe tip.
- If the scale reads about 5 % below the main coriolis, the fuel-meter or scaling hypothesis is confirmed.
- If the meter agrees and the probe-tip span reads true, sampling non-representativeness remains; move or traverse the probe to confirm it.
- If the probe-tip span reads low on CO2, the analyzer or sample line is the cause.

The cheapest first step is the raw DAQ and transmitter scaling of the main fuel coriolis channel, compared between 2022 and 2025.
