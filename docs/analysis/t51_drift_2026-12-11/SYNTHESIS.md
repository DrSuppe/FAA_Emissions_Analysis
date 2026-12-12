# T51 skeptic synthesis (2026-12-11)

Scripts: `noO2.py`, `noO2_dry.py` (this folder; inputs `../metering/metering_cases.csv`). Basis: dried facility air (U3 convention). Days are the independent unit.

## 1. Without O2 (carbon, H2O, metered streams only)
- **Condensation-immune carbon ratio** `Cd` = (C/(1-H2O))_meas / (C/(1-H2O))_pred. Partial condensation cancels in it. Day medians: 2022 1.018 (sd 0.004, 7 days); 2025-26 0.972 (sd 0.008, 9 days). **Step 0.954, Welch t = -16, CI of difference ±0.006.** The era step survives without O2 and without re-wetting. [Verified]
- **H2O ratio** (non-condensing days): step 0.960 ± 0.064 (t = -1.3). A common cause (meter, sampling or dilution) predicts 0.954. [Verified]
- **H2O/C meas/pred**: 2022 0.998, 2025-26 1.021. The step is 1.008 ± 0.069. A CO2-only analyser span error predicts 1.048, and every flow or sampling hypothesis predicts 1.000. **H2O is too noisy (day sd 6-7 %) to tell these apart.** It does confirm the fuel H/C to within about 7 %. [Verified]
- **What O2 was doing.** Carbon alone fits any one-factor hypothesis: fuel ×0.954, air ×1.05, film ×~1.10, sampling, or CO2 span. Fuel gain comes out "most parsimonious" only because O2 closes with it. If O2 has no documented source (T94a), that ranking falls away. [Verified logic]

## 2. Timing
- `Cd` is already 0.978 / 0.977 / 0.975 on 2025-09-30, 10-07 and 10-22, the days that look fine on a wet basis (1.00-1.02) only because water condensed. **The step is present from the first 2025 day.** The "2025-10-29" date in F6, F7 and the probe report is a condensation artefact, and so is the probe specialist's two-effect split. The vn_hpw6 swap and anything that happened on 10-29 are ruled out. [Verified]
- Within 2025-26 there is a small creep: 2025 days 0.964-0.978, 2026-10 days 0.960-0.974 (slope -0.010/yr). That is about 1 % on top of the 4.6 % step. [Medium]

## 3. Condensation days
- The U3 rule flags only H2O/expected < 0.25. These days sit at 0.32-0.60, so they are not flagged. [Verified, `water.py`]
- **EI on the D6 basis is unaffected**: EI is a ratio of species to carbon in the same sample. The metered-basis EI on those days reads about 2.6 % high (EI_met/EI_cb 0.98-1.00 against 0.95-0.97 on other days), and beta_N2 reads about 0.08 low. [Verified]
- On 10-07 the NO2 share is 0.046, against about 0.08 on other days. NO2 may have dissolved in the condensate, which would put EI_NOx at most about 4 % low on that day. [Low]
- **Severity for the paper: low.** Fix the flag threshold (for example < 0.9) and correct the dating in F6 and F7.

## 4. Hypotheses × evidence
| Hypothesis | Carbon-only (Cd) | H2O, H2O/C | O2 (if trusted) | Timing (from 09-30) | Fuel independence | Pilot-only vs P+M | Verdict |
|---|---|---|---|---|---|---|---|
| H1 fuel gain, both meters / DAQ scaling | fits (×0.954) | consistent | closes | fits (event in the 2022-25 gap) | fits | predicts no mode difference | **survives** |
| H2 main coriolis only | fits (g ≈ 6.7 %) | consistent | closes | fits | fits | predicts pilot-only = 2022 level; observed -3.5 % | **excluded alone** [Low-Med: there is no 2022 pilot-only baseline] |
| H3 air gain +5 % | fits | consistent | needs a second error | fits | fits | no mode difference | survives |
| H4 film gain +10 % | fits | consistent | contradicts | fits | fits | no mode difference | survives **only** if O2 is untrusted [Medium] |
| H5 sampling (probe change, leaner core) | fits | consistent | fits (air-like excess) | fits | fits | naturally phi/mode-dependent | **survives** |
| H6 FTIR CO2 span -4.6 % | fits | not excluded (0.6 sigma from prediction) | needs an independent O2 error | fits | fits | no mode difference | **survives** |
| H7 fuel H/C or property | needs H/C > alkane limit | H2O/C ≈ 1 | – | – | Jet A = HEFA | – | **excluded** [Verified] |
| H8 wet/dry or condensation | the step persists on dry/dry | – | – | – | – | – | **excluded** [Verified] |

- **Pilot-only vs P+M.** Measured on the same day, pilot-only `Cd` is +0.016 above P+M on 5 of 6 days. [Verified]
- **phi dependence.** Within P+M there is none (r = -0.20). The pooled phi correlation is just the mode difference (corr(main fraction, phi) = 0.96), so phi dependence cannot be separated from a main-meter effect. [Verified]

**Ranked survivors:**
1. H1, fuel-meter scaling (single factor, era-timed). The mode difference allows a small main-only addition on top.
2. H5, sampling. It explains the mode difference without extra assumptions.
3. H6, CO2 span. Nothing excludes it: the user reports span calibrations but no record exists.
4. H3, air gain.
5. H4, film gain.

## 5. Checks, cheapest first (no rig time for 1-5)
1. **T94a: where does PRN O2 come from?** If it comes from a calibrated paramagnetic analyser, O2 becomes a constraint again, and H3 and H4 fall away.
2. **DAQ config 2022 vs 2025:** channel scaling for the main and pilot coriolis (mA span, units, K-factor or density), the air-venturi dP/P and the film channels. F3 is the precedent. This settles H1/H2/H3.
3. **Coriolis totaliser vs tank level, or fuel bought per campaign:** a 5 % gain shows up over a campaign if level resolution is ≤ 2 %. This settles H1.
4. **Span gas on the FTIR now**, plus reprocessing one 2022 LAB file and one 2025 LAB file with the same recipe. If CO2 reads about 4.6 % low, that is H6.
5. **Probe inspection:** hole diameters and photos. Supports H5.
6. Rig point: gravimetric fuel, probe-tip span, traverse with film on and off. This resolves whatever is left.

## 6. Paper consequences
- **Which axis carries the 4.6 %.**
  - Under H1-H3 it sits on phi: phi_metered is about 4.6 % high in 2025-26 relative to 2022.
  - Under H6 it sits on EI: **EI_cb is about 4.6 % high**. D6 is not immune to a CO2-specific span error.
  - Under H5 it sits on neither.
  - Until check 4 is done, cross-era comparisons carry a ~5 % unresolved systematic on either phi or EI. [Medium]
- **phi uncertainty.** Report phi_metered with a per-era systematic equal to the closure deviation: 2022 ±2 % (closure +1.8 %); 2025-26 ±3-4 % (closure -2.5 to -4 %, mode-dependent ±1 %); 2020-21 ±4 % (day sd 3.3 %). **A ~3 % (1σ) phi systematic per era is defensible.** Name the 4.6 % 2022→2025-26 offset explicitly. [Medium]
- **F13, fuel-temperature NOx slope.** 79 of the 91 matched-phi Jet A P+M cases are 2025-26 cases, so the slope is within one era and the step does not touch it. The per-era slopes are 0.044 (2025-26), 0.062 (2022, n = 6) and 0.011 (2020-21, n = 6) g/kg/K, so do not pool across eras. [Verified]
- **F10, pressure exponent.** It uses only 2021-05-13 and 2022 days, so the 2025 step is not involved. However, the 2020-21 day-to-day closure scatter (`Cd` 0.99-1.06) means each pressure day carries ~±3 % on phi or EI, and the exponent uncertainty should include that. [Medium]
- **Calibration targets (F18, 52 CAL cases).** If they span eras, either add an era offset (phi or EI) as a nuisance parameter or flag the targets with a ±5 % cross-era systematic. NOx is steep in phi, so put it on phi first. [Low: magnitude via the model Jacobian, not computed here]
