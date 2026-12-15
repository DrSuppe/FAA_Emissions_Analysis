# T136 verifier checks (round-4 reviewer challenges)

Script: `docs/analysis/reviewer_2026-12-15/t136_checks.py` (`PYTHONPATH=src .venv/bin/python ...`), read-only, no reactor runs.
Inputs: `data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv`, `data/processed/cases.csv`,
`data/processed/calibration/2026-12-11_stageb/` (fit.json theta and cal_case_ids, residuals_final.csv for network EI and set labels,
model_final.csv closure_phi_ext_main), `configs/crn_stage_b.yaml`. Paper text checked: `docs/paper_ideal/main.tex`.

## 1. Regression baseline CO: the "200-300x" is a BUG [Verified]

Data checks pass: t_fuel_avg_k = (t_fuel_avg_degf - 32)*5/9 + 273.15 equals residuals_final t_fuel_k exactly; EI in g/kg (ei_co_g_kg = ei_co_meas
exactly); fuel and mode columns agree between files; H-HEFA (38) and H-GS190 (19) are all pilot_and_main, single-fuel; CAL = the 52 fit.json ids,
all Jet A pilot_and_main. HEFA/GS190 fuel temperatures 291-596 K vs CAL 338-584 K (essentially inside).

Bug in `placeholders.py`: `fuels = sorted(...) = [GS190, HEFA, Jet A]`, `fuels[1:] = [HEFA, Jet A]`, and `present` keeps those found in CAL,
i.e. **[Jet A]**. The design matrix therefore carries a Jet A dummy that is identically 1 on the calibration set, collinear with the intercept.
`lstsq` returns the minimum-norm split (CO: const 5.496 + JetA 5.496 instead of const 10.992). Every non-Jet A case loses half the intercept:
exp(-5.5) = 0.004, the "0.003-0.005 median ratio". The same bug drives the H-LEAN CO RMS 3.35 (15 of 43 lean cases are HEFA/GS190) and
biases HEFA/GS190 NOx (intercept 0.39 halved). The "full" variant has the same dummy, so its "e^8" HEFA/GS190 numbers are also artefacts.
The replica in the script with the dummy reproduces placeholders.md to the third decimal; without it:

Reduced regression (const, phi_metered, T_fuel avg), bias / RMS ln error, regression vs network:

| set | n | NOx reg | NOx net | CO reg | CO net |
|---|---|---|---|---|---|
| CAL | 52 | +0.00 / 0.09 | +0.00 / 0.13 | +0.00 / 0.26 | +0.02 / 0.34 |
| H-T (478 K) | 19 | -0.10 / 0.10 | -0.15 / 0.16 | -0.06 / 0.18 | -0.09 / 0.16 |
| H-HEFA | 38 | +0.04 / 0.15 | +0.05 / 0.16 | -0.28 / 0.32 | -0.10 / 0.21 |
| H-GS190 | 19 | -0.07 / 0.18 | -0.30 / 0.32 | +0.23 / 0.47 | +0.50 / 0.56 |
| H-PO | 16 | +0.34 / 0.35 | +0.48 / 0.59 | +2.06 / 2.07 | +1.93 / 1.96 |
| H-LEAN | 43 | +0.03 / 0.18 | -0.53 / 0.65 | -0.02 / 0.33 | +0.06 / 0.47 |
| H-P20 | 5 | -0.41 / 0.42 | -0.44 / 0.44 | +0.92 / 0.97 | +0.40 / 0.54 |

Median model/measured CO, regression: HEFA 0.77, GS190 1.32 (network 0.93, 1.58). Full variant (adds ln p4, t3), corrected, CO bias/RMS:
HEFA -0.26/0.30, GS190 +0.06/0.33, LEAN -0.29/0.39, PO +3.04/3.06, P20 +0.16/0.41; NOx: LEAN +0.26/0.35, PO -0.47/0.50, P20 +0.41/0.41.

Reading: the regression matches or beats the network on NOx on every set (unchanged conclusion). For CO it is comparable: better on CAL, GS190
and LEAN, worse on HEFA (0.32 vs 0.21), 478 K (marginally) and 2 MPa (0.97 vs 0.54); both fail on pilot-only (about 2). The network has no
general CO-transfer advantage. Adding p4 and t3 hurts the pilot-only set (NOx 0.50, CO 3.06) and lean NOx (0.35), but helps 2 MPa CO (0.41).

Replacement for main.tex l.632-635 ("For CO the regression fails ... worse for both species."):
> For CO the regression is about as good as the network: its RMS error is 0.32, 0.47 and 0.33 on the HEFA-SPK, GS190 and lean sets against 0.21, 0.56 and 0.47 for the network, and both fail on the pilot-only cases (about 2). The network is clearly better only at 2~MPa (0.54 against 0.97). Adding pressure and inlet air temperature to the regression fixes the 2~MPa CO but makes the pilot-only cases worse for both species.

The following sentence ("The network's value is thus not NOx skill. It lies in the transfer of CO outside the calibration envelope") is not
supported and should become e.g. "The network's value is thus not predictive skill over a smooth fit on these sets, but a physical account of
where NOx and CO form." (author's call). placeholders.py/.md must be fixed (drop the fuel dummies: none is identifiable on an all-Jet-A CAL set).

## 2. Beta ranges: paper numbers are cherry-picked [Verified]

Daily medians of beta_n2 (all modes; matches closure_numbers.csv / fig_closure.py exactly):

| era | days (fuel: median) | range of daily medians |
|---|---|---|
| 2020-21 | 11-13 0.843, 04-01 0.881, 04-21 1.036, 05-12 1.052, 05-13 0.877 (Jet A) | 0.84-1.05 |
| 2022 | Jet A 0.933-0.946 (3 days); GS190 0.931-0.974 (4 days) | 0.93-0.97 |
| 2025 | Jet A 09-30 0.984, 10-07 1.045, 10-22 0.992, 10-29 1.098; HEFA 11-10 1.139, 11-12 1.074 | 0.98-1.14 |
| 2026 | Jet A 10-15 1.081, 10-22 1.121; HEFA 10-19 1.120 | 1.08-1.12 |

From October 2025 on: 0.99-1.14 (not 1.07-1.14; 2025-10-22 is 0.99, 2025-10-07 1.05). "0.84-0.88" covers only three of five 2020-21 days;
the other two are 1.04-1.05. "Daily medians flat within each campaign (IQR about 0.01)" is false for 2020-21 and 2025. The reviewer's
reading (2022 0.93-0.97, 2025 0.98-1.14) is correct.

Replacement for main.tex l.908-911 ("Expressed as the share ... (interquartile range about 0.01)."):
> Expressed as the share $\beta$ of the metered film nitrogen that the measured carbon implies, the daily medians are 0.84 to 1.05 in 2020--2021, 0.93 to 0.97 in 2022 (Jet~A and GS190), 0.98 to 1.14 in 2025 and 1.08 to 1.12 in 2026, for Jet~A and HEFA-SPK alike. The 2022 campaign is the most uniform; the 2020--2021 and 2025 campaigns vary from day to day by up to 0.2.

Also the older wording in `sections/reduction.tex` l.46 / `main_pre_2026-12-14.tex` ("0.84 to 0.88 on three 2020-2021 days and 1.07 to 1.14
from October 2025 on") is wrong in the same way. Not checked here: the carbon-ratio numbers on l.905-906 and the "step between September 2022
and 30 September 2025" sentence (2025-09-30 at 0.98 sits between eras, so the step is not a clean single step).

## 3. Richest main bin: 0.54 over the calibration set; 0.457 is one case [Verified]

Definition (network.py split_quadrature, configs/crn_stage_b.yaml N_b = 3): richest burning node phi = phi_main (1 + S z_1), phi_main = main
section fuel/air / far_stoich (model section air split, not the sheet value), S = softplus(S_366 + (S_589 - S_366)(T_fuel,main - 366)/223),
z_1 = top Gauss-Legendre node of the burning panel above the extinction cut (1.21 when nothing is cut, up to 1.37 here), phi_ext from model_final.
Cross-check: reproduces zone_no_budget.md M1 exactly (cases 244/237/245: 0.457 / 0.443 / 0.425).

Over the 52 CAL cases: richest node 0.40-0.54, median 0.49; max **0.540** at case 18 (phi 0.565, phi_main 0.456, T_fuel 374 K, S 0.153).
Max at the 589 K level: 0.46. The comment's 0.55 used sheet phi_main 0.464 x (1 + 0.155 x 1.21) = 0.552: right definition, sheet instead of model
phi_main, so 0.54 is the correct value. The 0.457 / 0.425 are the three budget cases at phi 0.47 only.

Main.tex l.374 "the richest burning bin reaches about 0.46 at most" is wrong (that is the max at 589 K, or one 366 K case). Replace with:
> the richest burning main bin reaches 0.54 at most (0.46 at 589~K), still far below stoichiometric.

and l.391 comment: "richest burning node 0.540 (case 18, model phi_main 0.456, S 0.153, z_1 1.21; 0.46 max at 589 K); t136_checks.py".
Zone-budget text keeps 0.457 -> 0.425 but should say "for the three budget cases at phi 0.47".
