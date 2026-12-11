Adopted into the paper on 2026-12-10 (user approval); the LaTeX carries no comments, sources are listed here.

# Proposed abstract: number and claim table (D20, T68)

Proposal: `sections/abstract_proposed.tex` (409 words by `wc -w` after stripping comments; accepted abstract 392, +4 %).
Tags: [Verified] = from a computed table or a run file; [High] = from a drafted section with a source comment.
Model numbers come from run 2026-12-09_d21 (`data/processed/calibration/2026-12-09_d21/holdout.csv`), whose re-fit is still running: **provisional**; no fitted parameter values are quoted.
Abbreviations: ANC = abstract_number_check.md; res = sections/results.tex; con = sections/conclusion.tex; exp = sections/experiment.tex.

| # | Text in proposal | Value | Source | Confidence | In accepted abstract? |
|---|---|---|---|---|---|
| 1 | three fuels Jet A, HEFA-SPK, GS190 | 3 | res:1-6, con:4 | [High] | same |
| 2 | SAE ARP1256, water-cooled blunt-body probe, heated line | - | exp:71-76 | [High] | same (venturi and analyzer order shortened) |
| 3 | FTIR records CO2, CO, H2O, NO, NO2, UHC at 1 Hz | 1 Hz | exp:80 | [High] | same |
| 4 | 262 steady cases, 21 test days | 262; 21 | res:4-7; emissions README run 0f94eda | [Verified] | changed (was "166 steady state points"; 166 is the legacy validation subset, ANC row 0, D20 item 1) |
| 5 | fuel temperature 291 to 596 K | 291.1-596.3 K | con:11; ANC row 7 | [Verified] | changed (was "approximately 290 K to 590 K") |
| 6 | equivalence ratio 0.26 to 0.61 | 0.265-0.613 | ANC row 7 | [Verified] | same (0.265 is pilot-only; pilot-and-main spans 0.33-0.61) |
| 7 | 203 of 262 cases at about 1 MPa | 203; P4 9.06-10.27 bar | res:5-6; ANC M0 | [Verified] | changed (was "operating at 1 MPa" for all) |
| 8 | pilot-only at 0.48 to 0.57 MPa | 4.8-5.7 bar | res:55; ANC row 8 | [Verified] | new |
| 9 | pilot-and-main efficiency median 99.92 %, at least 98.8 % | 99.92; 98.84 | con:13; res:92-96; ANC row 5 | [Verified] | changed (was "99.8 % and higher for all cases", false: min 98.84 %, 68 % of cases >= 99.8 %) |
| 10 | below 99.8 % only toward the lean limit | all 29 cases at phi <= 0.41 below 99.8 %; richest low case phi 0.48 | res:92-96 | [High] | new |
| 11 | pilot-only efficiency median 99.54 % | 99.54 (min 99.36) | res:64-67; ANC row 5 | [Verified] | new |
| 12 | NOx +5.5 +/- 0.2 g/kg per 0.1 phi, pooled, about 1 MPa | 5.54 +/- 0.21 (n = 146) | res:75-80; ANC row 1 | [Verified] | changed (was "about 5 g/kg"; holds, now with the measured value) |
| 13 | NOx +0.040 +/- 0.002 (Jet A), +0.024 +/- 0.006 (HEFA) g/kg per K at matched phi | 0.040; 0.024 | res:16-21; ANC row 3 | [Verified] | changed (was "0.02 g/kg per degree C"; Jet A is twice that; GS190 omitted, 3 cases only) |
| 14 | CO falls about 15 to 20 % per 100 K | -14.9 to -19.6 %; pooled -19.1 +/- 2.6 | res:34-40; ANC row 4 | [Verified] | changed (was "about 14 %") |
| 15 | GS190 lower CO than Jet A (0.83); HEFA-SPK not (1.30) | 0.83 (11 of 14 bins); 1.30 (1 of 12) | res:84-91; ANC row 6 | [Verified] | changed (was "lower CO for the paraffinic fuels"; fails for HEFA; the F6/D7 caveat belongs in the text) |
| 16 | air temperature varied by only 7 K at 1 MPa, effect not resolved | 7 K sd; standardised coefficients 0.18/0.06/0.16/0.01 | res:25-28; ANC row 2 | [Verified] | changed (was "strongest indicator is air temperature and phi"; not supported) |
| 17 | pressure exponent 0.57 +/- 0.03 Jet A, 0.43 +/- 0.06 GS190, 10-20 bar, 589 K, matched pairs | 0.57; 0.43 | F10 (run 2026-12-09_pexp) | [Verified] formal errors; realistic +/- 0.05-0.10 is [Guess] (F10), not in the abstract | new |
| 18 | exponent rises with phi | interaction 3.1 +/- 0.8 per unit phi (3.8 sigma, 36 cases, one fuel temperature) | F10; D25 | [Verified] | new |
| 19 | no constraint at 366/478 K or for HEFA-SPK | no pressure variation there | F10 limits; D25 | [Verified] | new |
| 20 | "to the authors' knowledge, no independent study of heated liquid fuel at these pressures in a staged swirl injector" | hedged gap | D26 (1); docs/literature/positioning_sources.md | [Medium] (scouts read abstracts for most entries) | new |
| 21 | reactor network in Cantera, HyChem A2 skeletal Jet A mechanism with NOx chemistry | - | model.tex:9,111 | [High] | same |
| 22 | calibrated with four parameters (no values) | S0, S1, q, L_e | F8, F12 | [High] | new |
| 23 | regime phi >= 0.42, pilot-and-main | threshold as given in the task brief; D21 text says the CAL exclusion is phi < 0.45 | D21; brief | [High]; **check 0.42 vs 0.45** | new |
| 24 | NOx within factor 2 for all CAL and hold-out cases | frac_inside_factor2_nox = 1.0 for CAL (57), H-T (19), H-HEFA (38), H-GS190 (19) | d21 holdout.csv | [Verified], provisional | new |
| 25 | CO within factor 2 for 89 to 95 % of CAL, H-T, H-HEFA | 89.5 %, 94.7 %, 92.1 % | d21 holdout.csv | [Verified], provisional | new |
| 26 | lean branch and pilot-only outside the regime, model overpredicts CO | H-LEAN median CO ratio 3.49 (21 % within factor 2); H-PO 23.3 (0 %) | holdout.csv; F9; D21 | [Verified], provisional | new |
| 27 | NOx depends most on recirculation and flow-split inputs; film entrainment length governs CO | mu* NOx r_m 1.01, a_pilot 0.79; CO L_e 4.25 | F12 (morris.csv, run d21) | [Verified] | new |
| 28 | indices referenced to the combustor allow comparison among fuels, temperatures, phi | metered/carbon-balance 0.95-1.01 | con:7-10; F6, F7 | [High] | changed (accepted closing sentence reworded; "reactor-network inference" part dropped, see below) |

## Dropped from the accepted abstract

| Accepted sentence | Reason |
|---|---|
| "166 steady state points" | replaced by 262 cases (row 4) |
| "combustion efficiency 99.8 % and higher for all cases" | false: min 98.84 % (ANC row 5) |
| "strongest indicator for NOx is the air temperature and equivalence ratio" | untestable: T3 varies by 7 K (ANC row 2) |
| pilot-and-main "representative of cruise"; pilot-only "stands in for taxiing and approach" | interpretation with no number or source in the data files or drafted sections |
| "overall equivalence ratio held fixed while fuel temperature varied" | only the matched band (abs(phi - 0.49) <= 0.02) is analysed; no source documents the fixed-phi design |
| "responds to ... fuel aromatic content" | no aromatic content in the data; fuel certificates pending (D7, CITE-NEEDED exp:45) |
| "determine the sensitivity of the product to the sampling system"; "entire sampling train"; "follows AIR5917 guidelines" | sampling-train run (U5/U7) pending (res:146-150 are placeholders); standards claim is CITE-NEEDED (model.tex:187) |
| "measured air and fuel flow rates, inlet conditions, and sample-line temperatures constrain the model" | no source row checked for this statement |

## Not sourced or open

- The brief gives CO 89-95 % for CAL/H-T/H-HEFA/H-GS190, but holdout.csv gives H-GS190 CO within factor 2 for 68.4 %; the proposal lists only CAL, H-T and H-HEFA for CO (row 25).
- Row 23: regime threshold phi >= 0.42 (brief) vs 0.45 in the D21 text; confirm before approval.
- Pilot-only NOx is also outside the regime (H-PO NOx within factor 2: 37.5 %); the proposal says "outside" without quoting it.
- Model rows 22-27 rest on the d21 run while a re-fit is running; re-check after it finishes.
- Pressure-exponent errors are the formal ones (independent pairs; 2 and 1 high-pressure days).
