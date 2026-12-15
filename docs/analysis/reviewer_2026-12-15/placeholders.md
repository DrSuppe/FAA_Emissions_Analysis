# WP11 placeholders (reviewer round 2)

Script: `docs/analysis/reviewer_2026-12-15/placeholders.py` (`PYTHONPATH=src .venv/bin/python placeholders.py full|reduced`). Inputs: `data/processed/calibration/2026-12-11_stageb/` (residuals_final.csv, fit.json cal_case_ids, model_final.csv), `data/processed/cases.csv` (p4_pa, t3_k), `data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv`. Sets as in model_meas_counts.md.

## 1. Regression baseline

OLS of ln EI on the 52 calibration cases (all Jet A), scored on every set. Each cell is regression / network. Bias = mean ln(model/measured), RMS = rms ln error, F2 = fraction within factor 2.

Fuel dummies: the 52 calibration cases are all Jet A, so HEFA and GS190 dummies are not identifiable. The regression carries no fuel offset for them (fuel enters only through the covariates). This is a limit of any fit on the calibration set, the network has the same restriction.

Two variants. "Reduced" is the paper's wording (phi_metered, t_fuel_avg_k). "Full" is the brief (adds ln p4 and t3). Calibration p4 spans only 0.91 to 1.02 MPa and t3 713 to 772 K, so the full model extrapolates wildly to the 0.5 and 2 MPa and low-t3 cases (HEFA/GS190 ratios of order e^8). I recommend the reduced variant as the reported baseline (it is the fairer, stable one) and mention the full one in one clause.

### Reduced (phi, t_fuel)

| set | obs | n | F2 | median ratio | bias | RMS ln |
|---|---|---|---|---|---|---|
| CAL | NOx | 52 | 1.000 / 1.000 | 0.995 / 1.001 | -0.000 / +0.004 | 0.092 / 0.127 |
| CAL | CO | 52 | 0.962 / 0.942 | 0.923 / 0.869 | +0.000 / +0.019 | 0.263 / 0.343 |
| H-T | NOx | 19 | 1.000 / 1.000 | 0.909 / 0.861 | -0.097 / -0.154 | 0.101 / 0.162 |
| H-T | CO | 19 | 1.000 / 1.000 | 0.909 / 0.883 | -0.056 / -0.094 | 0.177 / 0.159 |
| H-HEFA | NOx | 38 | 1.000 / 1.000 | 0.807 / 1.042 | -0.153 / +0.054 | 0.210 / 0.164 |
| H-HEFA | CO | 38 | 0.000 / 0.947 | 0.003 / 0.931 | -5.772 / -0.104 | 5.774 / 0.208 |
| H-GS190 | NOx | 19 | 1.000 / 1.000 | 0.757 / 0.751 | -0.265 / -0.301 | 0.312 / 0.324 |
| H-GS190 | CO | 19 | 0.000 / 0.842 | 0.005 / 1.575 | -5.271 / +0.501 | 5.287 / 0.561 |
| H-PO | NOx | 16 | 1.000 / 0.562 | 1.411 / 1.538 | +0.344 / +0.484 | 0.348 / 0.589 |
| H-PO | CO | 16 | 0.000 / 0.000 | 7.968 / 6.653 | +2.063 / +1.932 | 2.070 / 1.961 |
| H-LEAN | NOx | 43 | 1.000 / 0.721 | 1.009 / 0.600 | -0.038 / -0.528 | 0.184 / 0.645 |
| H-LEAN | CO | 43 | 0.605 / 0.860 | 0.888 / 1.028 | -1.938 / +0.055 | 3.353 / 0.470 |
| H-P20 | NOx | 5 | 1.000 / 1.000 | 0.666 / 0.631 | -0.414 / -0.436 | 0.416 / 0.440 |
| H-P20 | CO | 5 | 0.200 / 0.800 | 2.087 / 1.403 | +0.918 / +0.397 | 0.968 / 0.539 |

### Full (phi, t_fuel, ln p4, t3) NOx and CO bias / RMS, regression only

H-HEFA NOx +8.56 / 8.56, CO -14.86 / 14.86; H-GS190 NOx +8.58 / 8.58, CO -14.54 / 14.54; H-PO NOx -0.47 / 0.50, CO +3.04 / 3.06; H-LEAN NOx +3.23 / 5.20, CO -5.38 / 8.87; H-P20 NOx +0.41 / 0.41, CO +0.16 / 0.41; CAL NOx RMS 0.070, CO 0.238; H-T NOx RMS 0.068, CO 0.190. Full table printed by the script.

### Reading (honest)

- NOx: the reduced regression is as good as or better than the network on every set, including H-LEAN (RMS 0.18 vs 0.65) and H-PO (0.35 vs 0.59). The ln EI_NOx versus phi and fuel temperature trend is smooth and extends to lean and pilot-only points. The network does not beat it on NOx there. Where the regression has covariates it cannot know (pressure, inlet temperature) it breaks (full variant).
- CO: the network wins clearly outside the calibration envelope: HEFA and GS190 (the linear-in-fuel-temperature fit extrapolates to 291 K and gives RMS above 5 vs 0.21 and 0.56), and H-LEAN (3.35 vs 0.47). H-PO CO is poor for both (about 2).
- Network advantage is therefore CO and the fuel/pressure/temperature extrapolation, not NOx on lean and pilot-only cases. The expectation that the network wins on pilot-only and lean NOx is not supported by these numbers.

### Paper text

A regression baseline (ln EI on equivalence ratio and fuel temperature, fitted by ordinary least squares on the same 52 calibration cases and scored on the same sets) matches or beats the network for NO\textsubscript{x} on every set, including the lean and pilot-only cases (RMS error in ln EI 0.18 and 0.35 against 0.65 and 0.59), so the network adds no accuracy for NO\textsubscript{x} over a smooth trend in these two variables. For CO the regression fails where the fuel temperature leaves the calibration range, with a median factor of about 300 error on the HEFA-SPK and GS190 sets and an RMS error of 3.4 on the lean set, against 0.2, 0.6 and 0.5 for the network, and adding pressure and compressor exit temperature to the regression makes the extrapolation worse for both species.

% src: docs/analysis/reviewer_2026-12-15/placeholders.py reduced; full variant: `... placeholders.py full` (calibration set Jet A only, p4 0.91-1.02 MPa, t3 713-772 K)

(Check: "factor of about 300" is 1/0.003 for HEFA and 1/0.005 = 200 for GS190; say "two to three hundred" if you prefer.)

## 2. NO2/NOx at the probe tip and along the line

Finding: the model has no sampling-line element. `model_final.csv` stores X_NO, X_NO2 and T_sample_k at the sampling plane only (the last reactor, `sp = GasState(last.phase.T, ...)`, network.py line 1083). T_sample_k there is the gas temperature of the plane, 1015 to 1633 K (median 1466 K), not a line temperature. No line outputs (no change of NO2/NOx or CO along the line) are stored, and the E5 quench mixer is a listed follow-up (crn_stage_b.md line 337), so the line change cannot be given. Only the plane values are available. Fraction f = NO2/(NO+NO2), from model mole fractions and from measured wet ppm (nox = NO + NO2).

| set / mode | n | model f (median) | measured f (median) |
|---|---|---|---|
| pilot_and_main (all) | 215 | 0.074 | 0.083 |
| pilot_only (all) | 37 | 0.431 | 0.346 |
| CAL | 52 | 0.065 | 0.081 |
| H-T | 19 | 0.057 | 0.073 |
| H-HEFA | 38 | 0.077 | 0.089 |
| H-GS190 | 19 | 0.068 | 0.069 |
| H-PO | 16 | 0.420 | 0.264 |
| H-LEAN | 43 | 0.406 | 0.241 |
| H-P20 | 5 | 0.102 | 0.057 |

Inter-quartile ranges (pilot_and_main / pilot_only): model 0.058 to 0.183 / 0.417 to 0.447; measured 0.073 to 0.120 / 0.264 to 0.419.

Note H-LEAN model f of 0.41 is far above the measured 0.24 and similar in size to the pilot-only value: the lean cases are near pilot-dominated in the model and NO2 formed (or retained) at the plane is high. The measured value is the end of the real line, the model value is at the plane, so a plane-to-end change cannot be separated from a plane error with the stored outputs.

### Paper text

At the sampling plane the model gives a median NO\textsubscript{2} share of the NO\textsubscript{x} of 0.07 for the pilot-and-main cases (measured 0.08) and 0.43 for the pilot-only cases (measured 0.35), so the plane composition already carries the observed split. The model has no sampling-line element, so the change of the NO\textsubscript{2} share and of CO along the line is not computed, and the model values are those at the probe tip.

% src: docs/analysis/reviewer_2026-12-15/placeholders.py (model_final.csv X_NO, X_NO2; emissions_cases.csv no_ppm_wet, no2_ppm_wet); network.py:1083 (sampling plane = last reactor state)

## 3. Fuel metering basis

Code: `src/faa_emissions_analysis/model/case_inputs.py`, lines 74-81 and 86-87: the section fuel flows are read from the case's metered mass flows (`mdot_fuel_main_kg_s`, `mdot_fuel_pilot_primary_kg_s`, `mdot_fuel_pilot_secondary_kg_s`) and phi is derived as `phi = (fuel[k]/air[k]) / far` with `far = stoich_far(cfg.mechanism, cfg.fuel_species)` (line 66), the stoichiometric fuel/air mass ratio of the Jet A surrogate species. The sheet phi (`phi_pilot`, `phi_main`) is used only for the consistency assert on a_pilot (lines 67-72). HEFA-SPK and GS190 are flagged `fuel_proxy_jet_a_mechanism` (lines 86-87) and run on the same Jet A mechanism. Residual caveat: the fuel mass flow itself is the metered one, so the mass-based metering carries the fuel's own heat of combustion only through the mechanism's surrogate, not through the fuel's LHV.

True sentence: for HEFA-SPK and GS190 the model takes the metered fuel mass flow of each case (equal mass, as measured) and converts it to equivalence ratio with the stoichiometric fuel-air ratio of the Jet A surrogate, so phi is not matched to the sheet value.

### Paper text

For HEFA-SPK and GS190 the model uses the metered fuel mass flow of each case and the stoichiometry of the Jet A surrogate to obtain the equivalence ratio, so the two fuels differ from Jet A in the model only through their metered flow, and the equivalence ratio is not matched to the value reported for the fuel.

% src: src/faa_emissions_analysis/model/case_inputs.py:66,74-81,86-87

## Correction 2026-12-15 (T136): regression-baseline numbers above are superseded

The regression section of this file was produced with a Jet A fuel-dummy column that is identically 1 on the all-Jet-A
calibration set and therefore collinear with the intercept. `lstsq` split the intercept in half, so every non-Jet-A
prediction was off by exp(-intercept/2): the "CO two to three hundred times too low on HEFA-SPK and GS190" (median ratio
0.003-0.005), the H-LEAN CO RMS 3.35 and the "full" variant's HEFA/GS190 numbers are artefacts. `placeholders.py` now has
no fuel dummies (none is identifiable on this calibration set); `placeholders.py reduced` reproduces the corrected table in
`t136_checks.md` section 1 (NOx RMS reg/net: CAL 0.09/0.13, H-T 0.10/0.16, HEFA 0.15/0.16, GS190 0.18/0.32, PO 0.35/0.59,
LEAN 0.18/0.65, P20 0.42/0.44; CO: CAL 0.26/0.34, H-T 0.18/0.16, HEFA 0.32/0.21, GS190 0.47/0.56, PO 2.07/1.96,
LEAN 0.33/0.47, P20 0.97/0.54). Use t136_checks.md and findings F36 for any paper number; the NO2/NOx and metering sections
above are unaffected.
