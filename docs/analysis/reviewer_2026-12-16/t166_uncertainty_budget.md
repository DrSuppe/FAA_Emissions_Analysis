# T166: measurement uncertainty budget beyond repeatability (reviewer round 7, weaknesses 2-3, TOP 5 item 2)

Script: `t166_uncertainty_budget.py` (read-only; output in `t166_uncertainty_budget_output.txt`). Data: `case_manifest.csv` (reviewer_2026-12-15) joined to
`data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv`, pilot-and-main, P4 < 1.3 MPa (207 cases). No model runs.
Units: ln EI (0.01 = 1 %) unless stated. "Bound" = one-sided or +/- limit, not a 1-sigma. Era = metering era: 2020-22 vs 2025-26 (the 2025-09-30 step, F19/F26/F46).

## 1. What is known about each source

| # | Source | Value used | Basis | Confidence |
|---|---|---|---|---|
| S1 | Replicate scatter (same day, same point) | 0.017 NOx, 0.059 CO | paper Sec. reduction; fit.json sigma_ln pooled 0.01723 / 0.05927 | [Verified] |
| S2 | Day-to-day scatter | Jet A slope: day-bootstrap sd 0.0052 on 0.041 g/kg/K. Day-mean ln residual (phi 0.47-0.51, Jet A): 2025-26 days 0.005-0.04 (5 days, sd ~0.02 NOx, ~0.04 CO); over all 11 days 0.16 NOx / 0.50 CO, dominated by 2020-21 days on other injector configurations | t139 Table 1; this script | [Verified] numbers; [Medium] that the 2020-21 spread is configuration, not analyzer |
| S3 | FTIR span, CO2 | 0.997 at 2.00 % (bottle +/-2 %), one point, 2026-12-15 | F45 | [Verified] one point; exhaust 3.3-5.6 % CO2 not bracketed |
| S4 | FTIR span, NO / NO2 / CO | **No span check on record for any campaign.** Calibration is the factory 191 C reference set; daily checks are zero/background only. The MKS per-gas accuracy statement was not available: the equipment folder (`/Volumes/block/...`) was not mounted on 2026-12-15 and no repo file quotes it. Working bound **+/-5 % NO, +/-5 % CO, +/-10 % NO2** of reading | F19, ftir_report.md l.21/31, ftir_equipment_and_recipes.md; bound scale from the recipe swap of F33 (Diesel_R4 vs FAA_HFC on the same spectra: NO -3.2 %, CO -1.2 %, NO2 -8 %, CO2 -1.4 %, EI_NOx -1.7 %), i.e. the spread from the reference-spectra choice alone | [Low] (a bound by analogy, not a specification). To be replaced by the manual's figure and a span check |
| S5 | Linearity at exhaust levels | NO 77-268 ppm, NO2 12-32 ppm, CO 26-431 ppm (5-95 %, wet). Unknown; bounded by S4 at the extremes; for slopes a 2 % gain change across the range is assumed | this script; no multi-point data | [Guess]: verify with a two-level span (e.g. ~100 and ~250 ppm NO) |
| S6 | NO2 share of NOx (mass as NO2) | median 0.084 (0.05-0.30) | this script | [Verified] |
| S7 | Metered phi, campaign offset | one-sided up to 5 % (2025-26 reads high vs 2020-22; F26 measured step 4.6 %) | F19, F26, F46; paper Sec. reduction | [Medium] on the attribution |
| S8 | Metered phi, within one era | ~3 % (1 sigma, per era); day-level part Cd day sd 0.004 (2022) / 0.008 (2025-26) | F19 | [Medium] |
| S9 | H/C (Jet A, D3343) | +/-0.04 -> phi -/+0.4 %, carbon-balance EI +/-0.3 % | docs/data/fuel_hydrogen_d3343.md sec. sensitivity (0.02 -> 0.20 % / 0.15 %, scaled x2) | [Medium] |
| S10 | Sampling representativeness | measured/predicted CO2 1.000 (fully mixed film) +/-0.02 -> +/-2 % on any EI for NOx; CO not bounded by this test (CO can be distributed unlike CO2 near the film) | F1/F26/F27, paper Sec. film; probe photos 2026-12-14 (open pinholes, deposits) | [Low-Medium] |
| S11 | Film term in the carbon balance | +0.26 to 0.38 % on every EI | F35 | [Verified] |

Sensitivities measured here (pilot-and-main, 1 MPa, day x fuel-temperature-level fixed effects): d ln EI_NOx / d phi = 4.9 (Jet A, 138 cases), 4.8 (HEFA), 3.7 (GS190);
d ln EI_CO / d phi = -21.8 (Jet A), -22.0 (HEFA), -17.7 (GS190) [Verified, this script]. (The brief's 5.1 for NOx agrees within 4 %.)
Hence a 4.6-5 % phi offset at phi 0.45-0.49 (dphi 0.021-0.025) is worth **0.10-0.12 in ln NOx (9-11 %) and 0.45-0.53 in ln CO (factor 1.6-1.7)** at a labelled phi.
Direction: if 2025-26 metered phi reads high, a 2025-26 point is truly leaner than its label, so at matched label it shows lower NOx and higher CO than a 2020-22 point.

## 2. How each source propagates

| Source | Same day | Same era, other day | Across eras | Slope vs T_fuel (within day) | Pressure exponent (same-day pairs) |
|---|---|---|---|---|---|
| S1 replicate | enters | enters | enters | in bootstrap | in pair sd |
| S2 day | cancels | enters | enters | in day bootstrap | cancels (pairs same day) |
| S3/S4 span (gain) | cancels in ratios | cancels if stable (creep ~-1 %/yr, F19) | enters if span changed (unknown) | scales slope by gain: +/-5 % of slope | cancels |
| S5 linearity | enters slopes/ratios over large EI ranges | same | same | <= 0.002 g/kg/K for 2 % gain change over 13-22 g/kg | 2 % -> 0.03 in n |
| S7 campaign phi | cancels | cancels | **enters, one-sided** | cancels within day; pooled OLS vs day-FE difference 0.003 bounds it | cancels |
| S8 within-era phi | cancels | day part enters (~0.02-0.04 ln NOx) | enters | cancels | signed phi mismatch bias 0.016-0.024 (F35) |
| S9 H/C | cancels within a fuel | cancels within a fuel | cancels within a fuel | none | none |
| S10 sampling | cancels | cancels if probe state stable | enters (probe history unknown) | cancels | cancels if mixing same at 2 MPa [Low] |

Which fuel pairs are same-era (from the data): GS190 ran only in 2022 (3 days); HEFA-SPK only in 2025 (2 days) and 2026 (1 day); Jet A in 2020 (1), 2021 (3), 2022 (2), 2025 (4), 2026 (2).
So **GS190 vs Jet A is same-era only against Jet A 2020-22; HEFA vs Jet A is same-era only against Jet A 2025-26**, which covers phi 0.49-0.52 only (Jet A 2025-26 has no leaner points).
The paper's pooled fuel ratios (CO 0.83 and 1.30) mix same-era and cross-era partners.

## 3. Fuel comparisons split by era (matched |dphi| <= 0.02, |dT_fuel| <= 15 K, residual dphi corrected with the slopes above)

| Comparison | Jet A partner era | cases (days) | NOx ratio | sd ln | CO ratio | sd ln |
|---|---|---|---|---|---|---|
| HEFA / Jet A | 2025-26 (same era) | 32 (3) | 0.978 | 0.060 | 1.16 | 0.19 |
| HEFA / Jet A | 2020-22 (cross) | 33 (3) | 0.912 | 0.187 | 1.64 | 0.59 |
| GS190 / Jet A | 2020-22 (same era) | 20 (3) | 0.999 | 0.113 | 0.92 | 0.19 |
| GS190 / Jet A | 2025-26 (cross) | 10 (3) | 1.017 | 0.094 | 0.61 | 0.16 |

HEFA same-era per day (median ln): NOx +0.003 / -0.019 / -0.029, CO +0.08 / -0.14 / +0.19 (2025-11-10, 2025-11-12, 2026-10-19). [Verified, this script]

Reading [Medium]: the cross-era minus same-era differences are -0.07 (HEFA NOx), +0.35 (HEFA CO) and -0.41 (GS190 CO, opposite direction because the fuel is in the other era). Divided by the sensitivities these imply a metered-phi offset of 0.014-0.019, i.e. **3.0-3.6 % of phi, the sign and about the size of the 4.6 % step**. This is an independent, emission-side confirmation that the metering step exists in phi and acts on the emission levels at a labelled phi. It also includes configuration changes between eras, so it is not a measurement of the step.

## 4. Budget per comparison

Combined = root-sum-square of the terms that do not cancel; one-sided terms listed separately. Analyzer terms marked (L) rest on the [Low] bound S4/S5.

| Quantity (paper value) | Terms that enter | Combined | Outcome | Confidence |
|---|---|---|---|---|
| Jet A NOx fuel-T slope, 0.041 g/kg/K (12 days) | day 0.0052; span +/-5 % -> 0.002 (L); linearity 0.002 (L); era (OLS vs FE) 0.003 | **+/-0.007** (17 %) | survives: > 5 sd from zero | [Medium] |
| Knee near 450 K, 0.058 -> 0.015 g/kg/K | gain cancels (moves both segments by the same factor); break 443-452 K in 8 of 9 subsets, present in 2025-only and 2026-only | break +/- ~5 K; above-break slope -0.004 to 0.031 | knee survives; above-break slope value does not | [Medium] |
| Jet A NOx rise 366 -> 589 K (48-69 %) | ratio within day: gain cancels; linearity (L) ~2 % | ~+/-3 % on the percentage | survives | [Medium] |
| HEFA-SPK slope 0.024 (3 days) vs Jet A 0.041 | day sd 0.016 dominates; same era for HEFA | difference 0.017 +/- 0.017 | inside (1 sd). Reviewer's 3.8 g/kg over 223 K is this same number | [Medium] |
| GS190 slope 0.026 (3 days, phi 0.51-0.56) | day sd 0.021; other phi band | +/-0.021 | inside; not comparable with Jet A at another phi | [Medium] |
| CO fall 15-20 % per 100 K | within day; gain cancels; replicate 0.059 | pooled 19 +/- 3 % | survives | [Medium] |
| EI_NOx HEFA vs Jet A at matched phi, same era | day (3 days, sd 0.016 of day medians); H/C 0.01; span cancels | 0.978, about +/-0.03 | no resolved difference (within 3 %) | [Medium] |
| EI_NOx HEFA vs Jet A, cross era | adds one-sided 0.10-0.12 (era phi) and S10 2 % | 0.91, -0 / +0.12 one-sided | inside; do not quote | [Medium] |
| EI_NOx GS190 vs Jet A, same era | day sd 0.11 | 1.00 +/- ~0.07 | no difference | [Medium] |
| CO HEFA / Jet A 1.30 (paper, pooled) | pooled across eras: one-sided era term 0.45-0.53 in ln CO (factor 1.6-1.7) | same era: **1.16, day spread -0.14 to +0.19 (SE ~0.10)** | **inside**: the 1.30 is mostly the metering step; same era 1.16 is about 1.5 SE, one of three days reverses | [Medium] |
| CO GS190 / Jet A 0.83 (paper, pooled) | same as above, the other way | same era: **0.92 (sd 0.19, 3 days)** | inside; "GS190 lowest CO" is not established at the same era | [Medium] |
| Pressure exponent, Jet A 0.57 (2 days) | same-day pairs: gain, era, H/C cancel; linearity 0.03 (L); phi mismatch bias -0.016 (F35); day/configuration and pair-vs-regression gap 0.1 | the stated 0.05-0.10 stands; analyzer adds <= 0.03 | survives as "about 0.5-0.6" | [Medium] |
| GS190 exponent 0.43 vs Jet A 0.57 | one GS190 day; config confounded | difference 0.14 against 0.05-0.10 each | inside | [Medium] |
| Absolute EI_NOx level (any case) | span NOx +/-5 % (L) (NO2 at 8 % share adds < 1 %); CO2 span +/-2 %; sampling +/-2 %; H/C 0.3 %; film +0.3 % | **+/-6 %** (L) | absolute levels carry a Low-confidence 6 % | [Low] |
| Absolute EI_CO level | span +/-5 % (L); CO2 span 2 %; sampling not bounded | >= +/-6 % | as above, plus unbounded sampling | [Low] |
| Pooled calibration / era check across campaigns | era term one-sided 0.10-0.12 ln NOx | as in the paper (0.09) | consistent; paper's 0.09 is at the low end | [Medium] |

## 5. Conclusions inside vs outside the budget

Outside the budget (survive): the Jet A fuel-temperature slope (0.041 +/- 0.007 with analyzer and era terms); the knee near 450 K (each 2025 and 2026 era shows it alone);
the 48-69 % Jet A rise; the CO fall with fuel temperature; the Jet A pressure exponent as 0.5-0.6.

Inside the budget (do not claim as resolved): the HEFA vs Jet A slope difference (1 sd, three HEFA days); the GS190 slope; the HEFA vs Jet A CO ordering
(1.30 pooled is mostly the cross-era metering term; 1.16 at the same era is not resolved on three days); the GS190 vs Jet A CO ordering (0.92 at the same era);
any EI_NOx level difference between fuels at matched phi (0.98 and 1.00 at the same era); the GS190 vs Jet A pressure-exponent difference; absolute EI levels to better than ~6 %.

## 6. Unknowns and the tests that close them

1. NO, NO2, CO span: none on record. Span check planned with certified NO (~100 and ~250 ppm), NO2 (~20-30 ppm) and CO (~50 and ~400 ppm) through probe fitting, heated line and analyzer; one bottle level near 4-5 % CO2 (F45 next test). The earlier lab verification gas (24.9 ppm NO, 10.2 ppm CO, 6.03 % CO2, 7.99 % O2; EmissionReport.pdf p.6) is below the exhaust NO and CO levels and has no reading on record.
2. The MKS per-gas accuracy figure: read it from the MG2030 manual or `FTIR_Specs.docx` when the equipment volume is mounted, and replace the [Low] +/-5 % bound.
3. Re-quote the paper's fuel CO ratios at the same era (1.16 and 0.92) or carry the era term explicitly.

Confidence: computed numbers [Verified]; analyzer bounds [Low]; propagation and readings [Medium].
