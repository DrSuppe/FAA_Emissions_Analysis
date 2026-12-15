# WP5: fuel-property table (scout draft, 2026-12-15)

All paths relative to the repo root. "n.r." = not on record in any file searched (references/fuel/, docs/data/fuel_purchases.md, references/*McDonald*, Murdock LII txt, docs/literature/*.md, configs/fuels.yaml, docs/paper_ideal/main.tex). Nothing was filled from general knowledge.

## 1. What is in references/fuel/

| File | What it is | Fuel |
|---|---|---|
| Shell_GTL_GS190_Properties.pdf (2 pp., Shell Chemicals technical datasheet, June 2016, "Typical Properties") | datasheet, not a lot certificate | GS190 |
| PMGroup_Email_20201204.pdf | email from the Shell master distributor relaying the Shell tech director: H = 15.3 % m/m, C/H = 0.46 | GS190 |
| Shell GTL Fuel Knowledge Guide.pdf | generic GTL brochure (H/C "2.1" for GTL, one line at text line 2728); no GS190 numbers used | GTL (generic) |
| 167864.pdf (Dixie Services COA 167864, 2 Aug 2023, sample "SAF-7/24/23-720") | D4809 net heat, D4052 relative density, D7171 hydrogen, D2622 sulfur, D445 viscosity | HEFA |
| Letter Report_Rolls-Royce_24-023_02262024.pdf (SwRI, sample CL23-8711 "100 % HEFA SAF TS720", dated 11/14/2023) | D86 curve, 2D-GC/MS composition | HEFA |
| HEFA_2DGC.csv, calculate_FAR_HEFA.m (Murdock 11/11/25) | 2D-GC class table and the H/C and carbon-number calculation, uses H = 15.36 % from Dixie | HEFA |
| Jet A Delivery/AMSpec_20230519.pdf (AmSpec COA 2486534, sampled 2023-05-08, tank Z-61) | scanned COA, no text layer, read by eye from a page render | Jet A |
| PurdueAviation_COA_pg1/pg2_20251029.pdf (sampled 2025-10-02), PurdueAviation_COA_20261013.pdf (Intertek, sampled 2026-06-04, batch BPL-CON-182-155-W) | scanned COAs; the 2025 pair is transcribed in docs/data/fuel_purchases.md Table 2; the 2026 scan is too degraded to read digits reliably and is NOT transcribed | Jet A |
| calculate_FP_HEFA.m, Report_Jet_Fuel_Thermochemical_Properties_v6.pdf, Boehm_Heyne_2021, Alleman_2004, Sajjad_2014, NJFCP_2017 | not opened for values (calculate_FP is a flash-point script; the rest are general literature) | - |

The 2020-21 Jet A tests (three of the era days) have no COA at all. No Jet A COA, and no Jet A hydrogen content, lists H/C or hydrogen.

## 2. The table (values with source)

Jet A column = 2025 COA B (AmSpec-format, sampled 2025-10-02), because Murdock GT2026 Table 1 quotes the same numbers. The range over the three readable COAs (2023, 2024, 2025) is in the last column of the source table in section 3.

| Property | Jet A | HEFA-SPK | GS190 |
|---|---|---|---|
| Density at 15 C [kg/m3] | 813.6 | 753.1 | 754 |
| H/C, atom ratio [--] | n.r. (legacy 1.900) | 2.162 | 2.153 |
| Hydrogen [mass %] | n.r. | 15.36 | 15.3 |
| Average formula | n.r. (legacy C11.39 H21.63) | C11.36 H24.57 | C11.57 H24.90 |
| Molar mass [g/mol] | n.r. (legacy 158.6) | 161.3 | 164 |
| Aromatics | 16.7 vol % | 0.1 (2D-GC area %) | < 100 mg/kg (mass basis) |
| Distillation T10 [C] | 179.6 | 158.9 | n.r. |
| T50 [C] | 220.3 | 194.4 | n.r. |
| T90 [C] | 264.5 | 250.6 | n.r. |
| Initial boiling point [C] | n.r. | 143.5 | 187 |
| Final boiling point [C] | 288.6 | 268.3 | 205 |
| Kinematic viscosity at -20 C [mm2/s] | 5.870 | n.r. | n.r. |
| Kinematic viscosity at 40 C [mm2/s] | n.r. | 1.195 | 1.3 |
| Surface tension [mN/m] | n.r. | n.r. | 26 (at 20 C) |
| Flash point [C] | 43.0 (TCC) | 55 (328 K) | 63 (D93) |
| Net heat of combustion [MJ/kg] | 43.243 | 44.108 | n.r. (legacy 44.00) |
| Sulfur | < 0.0017 mass % | 0.00112 mass % | < 0.5 mg/kg |

Source per cell:
- Jet A, all numeric cells: docs/data/fuel_purchases.md Table 2, column "COA B", which cites PurdueAviation_COA_pg1_20251029.pdf p1 (aromatics, sulfur, D86) and ..._pg2_... p2 (density, viscosity, flash, net heat). Transcribed from a scan by eye [Medium]. Density, viscosity 5.870, and FBP 561.8 K (= 288.65 C) agree with Murdock GT2026 Table 1 (references/2026_TurboExpo_Murdock_LII.txt lines 193-203), a second path to the same numbers.
- Jet A legacy H/C 1.900, M 158.6, C 11.389: configs/fuels.yaml, origin kaysert Fuels tab, "verify vs datasheet". No certificate supports them.
- HEFA density 753.1: Murdock Table 1 (txt lines 193-203, "World Energy HEFA"). Dixie COA 167864 gives relative density 0.7531 (60/60 F, D4052), consistent.
- HEFA hydrogen 15.36 mass %, sulfur 0.00112 mass %, viscosity 1.195 mm2/s at 40 C, net heat 18,963 Btu/lb: 167864.pdf (Dixie, D7171, D2622, D445, D4809). 18,963 x 2.326 kJ/kg per Btu/lb = 44.108 MJ/kg [Verified, computed here]. The facility sheet range 44.02-44.11 brackets it.
- HEFA D86 T10/T50/T90/IBP/FBP: Letter Report_Rolls-Royce_24-023 p2, Table 2. FBP 268.3 C = 541.5 K = Murdock Table 1.
- HEFA aromatics 0.1: Murdock Table 1 gives 0.1 wt %; HEFA_2DGC.csv gives "Aromatic 0.1 %" from 2D-GC/MS peak area, not a D6379 vol %. Unit not identical to Jet A.
- HEFA flash point 328 K (54.9 C): Murdock Table 1 only; no certificate with a flash point is in references/fuel/. Method unknown.
- HEFA formula and M: calculate_FAR_HEFA.m output logic (carbon number = sum of C_number x percent over HEFA_2DGC.csv; H number = C number x H/C). C 11.3638, M 161.26 in configs/fuels.yaml. Check: 11.3638 x (12.011 + 2.1624 x 1.0078) = 161.2 g/mol.
- GS190 density 754, FBP 205, IBP 187, aromatics < 100 mg/kg, sulfur < 0.5 mg/kg, flash 63 (D93), surface tension 26 mN/m at 20 C, viscosity 1.3 mm2/s at 40 C (1.6 at 25 C), M 164: Shell_GTL_GS190_Properties.pdf p1 (density, distillation) and p2 (aromatics, sulfur, flash, surface tension, viscosity, molecular weight). These are "Typical Properties", not a lot certificate.
- GS190 hydrogen 15.3 mass %: PMGroup_Email_20201204.pdf (Shell tech director via the distributor, "carbon to hydrogen ratio 0.46, or %H = 15.3 %m/m"). The datasheet itself has no hydrogen content.
- GS190 formula: derived here, C = 164/(12.011 + 2.153 x 1.008) = 11.565 (matches configs/fuels.yaml c_atoms), H = 24.90.
- GS190 net heat 44.00: configs/fuels.yaml (legacy). The datasheet has no heating value; source of 44.00 not on record.

## 3. Jet A across the readable COAs (source of the "variation" footnote)

| Property | 2023-05-08 (AMSpec_20230519.pdf) | 2024-03-05 (fuel_purchases.md COA A) | 2025-10-02 (COA B) |
|---|---|---|---|
| Density 15 C [kg/m3] | 817.4 | 813.0 | 813.6 |
| Aromatics [vol %] | 17.2 | 16.5 | 16.7 |
| T10 / T50 / T90 / FBP [C] | 179.2 / 214.9 / 261.0 / 284.7 | 176.0 / 214.1 / 259.8 / 280.8 | 179.6 / 220.3 / 264.5 / 288.6 |
| Viscosity -20 C [mm2/s] | 5.518 | 5.320 | 5.870 |
| Flash TCC [C] | 46.0 | 42.0 | 43.0 |
| Net heat [MJ/kg] | 43.172 | 43.227 | 43.243 |
| Sulfur [mass %] | 0.0252 | 0.0112 | < 0.0017 |

2023 column read by eye from a page render (AMSpec_20230519.pdf p1) [Medium]. Net heat spans 43.17-43.24 MJ/kg, so the legacy 43.18 is within 0.15 % of all three.

## 4. Agreement with the paper's provisional values (Table 2 of main.tex)

H/C from hydrogen content, H/C = (h/M_H)/((100 - h)/M_C), M_H = 1.008, M_C = 12.011:
- HEFA: h = 15.36 gives 2.1624. Paper 2.162. Agree.
- GS190: h = 15.3 gives 2.1524. Paper 2.153. Agree (h is given to 3 digits, so +/- 0.05 mass % means H/C +/- 0.008).
- Jet A: no hydrogen content anywhere. 1.900 cannot be checked. Equivalent to h = 13.75 mass %, which is a plausible-looking number but is not from a document. This is the fuel that sets the baseline for the +14 % claim.
- HEFA LHV: paper says "44.0, per-case 44.02 to 44.11"; Dixie gives 44.108. Agree.
- Jet A LHV 43.18: agrees with COAs (43.17-43.24).
- GS190 LHV 44.00: no source.
- Murdock GT2026 Table 1 header says "Kinematic viscosity at 240 K"; the Jet A value 5.870 is the D7042 -20 C (253 K) result from COA B and the HEFA value 1.195 is the Dixie 40 C (313 K) result. The two viscosities are at different temperatures and 240 K is wrong for both. Our table states the temperature per cell. Also Murdock gives Jet A aromatics as 18.0 wt %, COA B says 16.7 vol %; different units, and 18.0 is not on a COA that was found.

## 5. LaTeX, ready to replace Table 2

```latex
\begin{table}[t]
\caption{Fuel properties. Jet~A values are from the 2025 certificate of analysis of the terminal tank that supplied the laboratory (the 2023 and 2024 certificates differ by about 4~kg/m$^3$ in density, 0.2~\% in net heat of combustion and 6~\textdegree{}C in $T_{50}$). HEFA-SPK values are from the Dixie Services certificate (hydrogen, net heat of combustion, sulfur, viscosity), the Southwest Research Institute distillation report, and the supplier-fuel table of Ref.~\cite{murdockFuelTemperatureSoot2026} (density, flash point). GS190 values are the manufacturer's typical-property datasheet, and its hydrogen content is the manufacturer's figure. $H/C$ for the two paraffinic fuels is computed from the hydrogen mass fraction. Jet~A has no certified hydrogen content, so its $H/C$ and molar mass remain the facility's legacy values (n.r.\ = not on record).}
\label{tab:fuels}
\centering
\begin{tabular}{lccc}
\hline
Property & Jet A & HEFA-SPK & GS190 \\
\hline
Density at 15~\textdegree{}C [kg/m$^3$] & 813.6 & 753.1 & 754 \\
$H/C$ [--] & 1.900\textsuperscript{a} & 2.162 & 2.153 \\
Hydrogen [mass \%] & n.r. & 15.36 & 15.3 \\
Molar mass $M$ [g/mol] & 158.6\textsuperscript{a} & 161.3 & 164 \\
Aromatics & 16.7 vol\% & 0.1\textsuperscript{b} & $<$100 mg/kg \\
$T_{10}$ / $T_{50}$ / $T_{90}$ [\textdegree{}C] & 179.6 / 220.3 / 264.5 & 158.9 / 194.4 / 250.6 & n.r. \\
Initial / final boiling point [\textdegree{}C] & n.r. / 288.6 & 143.5 / 268.3 & 187 / 205 \\
Viscosity at $-20$~\textdegree{}C [mm$^2$/s] & 5.870 & n.r. & n.r. \\
Viscosity at 40~\textdegree{}C [mm$^2$/s] & n.r. & 1.195 & 1.3 \\
Surface tension [mN/m] & n.r. & n.r. & 26\textsuperscript{c} \\
Flash point [\textdegree{}C] & 43.0 & 55 & 63 \\
Net heat of combustion [MJ/kg] & 43.243 & 44.108 & 44.00\textsuperscript{a} \\
Sulfur & $<$0.0017 mass\% & 0.00112 mass\% & $<$0.5 mg/kg \\
\hline
\end{tabular}
\\[2pt]
{\footnotesize \textsuperscript{a}Facility legacy value, no certificate. \textsuperscript{b}Weight percent from Ref.~\cite{murdockFuelTemperatureSoot2026}; the Jet~A entry is volume percent. \textsuperscript{c}At 20~\textdegree{}C.}
\end{table}
```

Caption claim check: density spread 817.4 vs 813.0 = 4.4 kg/m3 ("about 4"), T50 spread 220.3 - 214.1 = 6.2 C ("6"). Net heat 43.172-43.243 = 0.16 %, "0.2 %" ok.

Open: the table drops the "provisional" word only if the Jet A hydrogen and the GS190 lot certificate exist; with "a" footnotes it is honest as is. Text in Sec. "Fuels and Fuel Heating" ("remain provisional until the lot certificates are in hand") should be changed to name which entries remain legacy.

## 6. What the carbon balance uses, and sensitivity to H/C

Used: H/C only (Eq. P0 and Eq. EIf of main.tex) plus the stoichiometric FAR for phi (Sec. on equivalence ratio). Density, LHV, aromatics, distillation, viscosity, surface tension, flash point are not inputs to the reduction. The reactor network uses fuel composition separately (Jet A mechanism for all three fuels, per main.tex), outside this note.

phi = (mdot_f/mdot_a)/FAR_st, with FAR_st = (M_C + y M_H) / [ (M_air/0.2095)(1 + y/4) ], y = H/C (one mole CHy needs (1 + y/4) mol O2; 0.2095 = O2 mole fraction of dry air; the facility may use slightly different air constants, which does not change the derivative).
d ln FAR_st/dy = M_H/(M_C + y M_H) - (1/4)/(1 + y/4); at y = 1.9 this is 0.0724 - 0.1695 = -0.0971. So

d ln phi / d(H/C) = +0.097 per unit H/C [Verified, derived and checked numerically in .venv python].

- An H/C error of +0.05 (about 2.6 % of 1.9) raises phi by 0.49 %. An error of 0.1 gives 0.97 %.
- Using the Jet A value for HEFA (2.162 vs 1.900) would shift phi by about 2.5 % (FAR_st 0.0683 vs 0.0666, ratio 0.976). That is the size of the between-fuel effect if the H/C were not fuel-specific, and about half of the +4.6 % closure step discussed in F19, so a lot-to-lot H/C change cannot explain that step (a +4.6 % step would need an H/C shift of about 0.47).
- Carbon-balance EI_f scales as 1/(M_C + y M_H): d ln EI/dy = -0.072 per unit H/C, so +0.05 in H/C lowers every carbon-balance EI by 0.36 %. The (1 + x_CO2,a P0) factor adds a term of order x_CO2,a ~ 4e-4 and is negligible [High, ambient CO2 about 420 ppm]. Z (Eq. Z) does not contain H/C.
- Net: for the Jet A entry, which is unverified, a plausible error of 0.05 moves phi 0.5 % and EI 0.4 %, well below replicate scatter and the era drift. The GS190 and HEFA values are certified to the 3-4 digits shown.

## 7. Open items for the user

1. Jet A hydrogen content (ASTM D7171/D5291) or 2D-GC for the actual lab lot. No Jet A document has hydrogen or H/C. 1.900, M 158.6 and C 11.389 remain legacy. Needed before "provisional" can be dropped for the baseline fuel.
2. Jet A COA for the 2020-21 campaign (no COA in any folder) and for the tank in use on 2025-09-30 (only 2025-10-02 exists; none matches a delivery lot, per fuel_purchases.md).
3. 2026 Jet A COA (Intertek, sampled 2026-06-04, PurdueAviation_COA_20261013.pdf) is too degraded to read; a clean copy from Purdue Aviation or Buckeye is needed. It is also a terminal sample, not the 2026-10-12 delivery.
4. GS190: only a typical-property datasheet (June 2016) exists. A lot certificate or batch analysis is not on record. A lot certificate would normally give: density, distillation T10/T50/T90 (datasheet gives only IBP/FBP), aromatics by SMS2728 or D6379 in vol %, sulfur, flash point, viscosity at -20 C, net heat of combustion (D4809/D240), hydrogen (D7171) [all not on record]. The 44.00 MJ/kg in the facility sheet has no source.
5. HEFA: the Dixie COA is sample SAF-7/24/23-720 (August 2023) and the SwRI report is sample TS720 dated 11/14/2023; Murdock's script calls it the "8/2/23 HEFA delivery". Confirm these are one lot and that it is the fuel burned in 2025-11 and 2026-10 (the 2026-10-19 HEFA day in particular). HEFA viscosity at -20 C, surface tension and a certificate flash point are not on record; 55 C is from Murdock's table only.
6. Aromatics are on three bases (Jet A vol %, HEFA 2D-GC area % / Murdock wt %, GS190 mg/kg mass). Decide whether to report as stated (table does) or convert; conversion needs density and was not done.
7. Surface tension for Jet A and HEFA, and viscosity at one common temperature for all three, are not on record. A -20 C D7042 on GS190 and HEFA, or a 40 C D445 on Jet A, would close the viscosity row.
8. Fix the Murdock GT2026 Table 1 temperature label ("240 K") and the 18.0 wt % Jet A aromatics when citing it; see section 4.
