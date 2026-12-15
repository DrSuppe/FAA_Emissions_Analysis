# references/fuel inventory (T129 scout, 2026-12-15)

Every file in `references/fuel/` was opened. Text-layer PDFs were read with pdftotext; scans were rendered with pdftoppm (150-400 dpi) and read by eye. Tags: [Verified] = value in the PDF text layer (or a shown computation); [Medium] = read by eye from a clean scan; [Low] = read by eye from a degraded scan, a digit may be wrong; [illegible] = not readable. Companion to `docs/paper_draft/addition/fuel_table.md` (WP5), which this updates.

## 1. File list

| File | Size [B] | Type | Text layer |
|---|---|---|---|
| 167864.pdf | 81,976 | PDF 1 p, Dixie COA | yes |
| Letter Report_Rolls-Royce_24-023_02262024.pdf | 1,142,858 | PDF 11 pp, SwRI report | yes |
| HEFA_2DGC.csv | 915 | CSV, 2D-GC class sums | - |
| calculate_FAR_HEFA.m | 1,590 | MATLAB script (Murdock 11/11/25) | - |
| calculate_FP_HEFA.m | 800 | MATLAB script (Murdock 12/1/25) | - |
| Jet A Delivery/AMSpec_20230519.pdf | 31,261 | PDF 1 p, scan | no |
| PurdueAviation_COA_pg1_20251029.pdf | 86,571 | PDF 1 p, scan | no |
| PurdueAviation_COA_pg2_20251029.pdf | 90,981 | PDF 1 p, scan | no |
| PurdueAviation_COA_20261013.pdf | 101,351 | PDF 1 p, degraded scan | no |
| Shell_GTL_GS190_Properties.pdf | 140,888 | PDF 3 pp, Shell datasheet | yes |
| PMGroup_Email_20201204.pdf | 69,798 | PDF 1 p, email print | yes |
| Shell GTL Fuel Knowledge Guide.pdf | 5,662,484 | PDF 39 pp, brochure | yes |
| Report_Jet_Fuel_Thermochemical_Properties_v6.pdf | 2,149,696 | PDF 23 pp, NJFCP report | yes |
| NJFCP_2017_AIAA.pdf | 2,620,736 | PDF 18 pp, journal paper | yes |
| Boehm_Heyne_2021_Fuel.pdf | 1,499,300 | PDF 7 pp, journal paper | yes |
| Alleman_2004_NREL.pdf | 777,299 | PDF 19 pp, NREL report | yes |
| Sajjad_2014_RSER.pdf | 2,372,286 | PDF 26 pp, review paper | yes |
| .DS_Store | 6,148 | macOS metadata | - |

## 2. Per-file record

### 167864.pdf - certificate, HEFA (Dixie Services, Galena Park TX)
COA No. 167864, dated 2023-08-02, client Rolls-Royce Corp. (attn S. R. Rice). Sample "HEFA Sustainable aviation fuel, submitted 1 Aug 23", Marks "SAF-7/24/23-720", Date 24 Jul 23. All values p1 [Verified]:
- D4809 net heat of combustion at 25 C: 18,963 Btu/lb (= 44.108 MJ/kg, x 2.326)
- D4052 relative density 60/60 F: 0.7531; API 56.4
- D7171 hydrogen: 15.36 mass %; carbon by difference 84.64 %
- D2622 sulfur: 0.00112 mass %
- D445 kinematic viscosity, printed as: "- 40 C 1.195", "100 C 3.801", "40 C 7.455" mm2/s.

**The viscosity labels are printed wrongly.** As printed they are physically impossible (viscosity cannot be 1.195 at -40 C and 7.455 at +40 C; 3.801 at 100 C is ~5x too high for a C9-C16 paraffin). The only assignment consistent with fuel behaviour is 40 C = 1.195, -20 C = 3.801, -40 C = 7.455. Check: the ASTM D341 (Walther) line through (40 C, 1.195) and (-40 C, 7.455) predicts 3.810 mm2/s at -20 C, within 0.2 % of the printed 3.801 [Verified, computed in .venv python: log log(nu+0.7) linear in log T]. So the "100 C" label is a typo for "-20 C" and the "-" sits on the wrong row [High]. Result: **HEFA viscosity at -20 C = 3.801 mm2/s** (gap closed, with the label caveat), at -40 C = 7.455. The 40 C value 1.195 already used in the table stays.
Side finding: `calculate_FP_HEFA.m` takes the labels literally (T = [100, 40] C, nu = [3.801, 7.455]) and extrapolates to -40 C, which is wrong under this reading; any viscosity Murdock reports from it should not be reused.

### Letter Report_Rolls-Royce_24-023_02262024.pdf - test report, HEFA (SwRI)
SwRI project 08.28361.49, letter dated 2024-02-26 to Rolls-Royce (M. Folk), PO 8000-00699376, WO 24-023. Table 1 p2: SwRI sample ID CL23-8711, "100% HEFA SAF", "TS720", 11/14/2023. All [Verified]:
- p2 Table 2, D86 [C]: IBP 143.5, 5 % 155.1, 10 % 158.9, 15 % 162.7, 20 % 165.9, 30 % 173.9, 40 % 183.0, 50 % 194.4, 60 % 207.5, 70 % 221.7, 80 % 236.4, 90 % 250.6, 95 % 258.7, FBP 268.3; residue 1.1 %, loss 0.6 %; T50-T10 35.5, T90-T10 91.7.
- pp3-8 Table 3: 2D-GC/MS peak list (10,000x dilution). p9 Table 4: aromatic area 729,468 = 0.1 % of total area 1,456,780,693; "Other" 0.01 %. Area %, not mass or volume %.
- No density, flash point, hydrogen, viscosity, surface tension in this report.
Lot link: "720" appears in both the Dixie marks (SAF-7/24/23-720) and the SwRI legend (TS720). This suggests the same tote/batch "720" but is not proof [Medium].

### HEFA_2DGC.csv and calculate_FAR_HEFA.m (Murdock, 11/11/25)
CSV = Table 4-style class sums from the SwRI 2D-GC (aromatic 0.1 %, C8-C17 branched / cyclic / n-alkane area %). Script header: "the 8/2/23 HEFA delivery organized by Rolls Royce" (8/2/23 = Dixie COA date); uses H = 0.1536, C = 0.8464 from Dixie, gives H/C 2.162 and C number from the CSV [Verified, source read].

### calculate_FP_HEFA.m (Murdock, 12/1/25)
**The HEFA flash point 55 C (328 K) in Murdock's GT2026 Table 1 is calculated, not measured**: ASTM D7215 correlation CFP = -55.5 + 0.164 IBP + 0.095 T5 + 0.453 T10 with the SwRI D86 values = 54.75 C [Verified, recomputed]. So no measured HEFA flash point exists in the folder. Viscosity part: see the label note above.

### Jet A Delivery/AMSpec_20230519.pdf - certificate, Jet A (AmSpec, Plainfield IL), scan
COA 2486534, "Page 1 of 2", **page 2 is missing from the file**. Vessel Z-61 (BPL-CON-182-135-W), Buckeye Pipeline Indianapolis; Phillips 66 / 132002; job 136-23-00901, sample 136-23-00901-001 "TANK Z-61 Submitted Sample"; sampled and tested 05/08/23. Values p1 [Medium]: acidity 0.003 mg KOH/g; D6379 aromatics 17.2 vol %; D4294 sulfur 0.0252 wt %; mercaptan S 0.0020 mass %; D86 T10 179.2, T50 214.9, T90 261.0, FBP 284.7 C, residue 1.2, recovery 98.7, loss 0.1 %vol (no IBP); D56 flash 46.0 C; D4052 density 15 C 817.4 kg/m3, API 41.4; D5972 freezing -47.1 C; D7042 viscosity -20 C 5.518 cSt; D3338 net heat 43.172 MJ/kg; D1322 smoke point 21.0 mm; D1840 naphthalenes 0.94 vol %; D130 1A; JFTOT 260 C, dP 0, 5 nm; IP540 gum < 1 mg/100 ml; MSEP 99. Certified to D1655-22a.

### PurdueAviation_COA_pg1/pg2_20251029.pdf - certificate, Jet A (AmSpec), scans
COA 4217239 pp1-2, Tk Z61 (BPL-con-182-262), Phillips 66 / TBD, job 136-25-01543, sampled and tested 10/02/25. [Medium]
- p1: densities 15 C, upper (-001) 813.5, middle (-005) 813.6, lower (-009) 813.6 kg/m3 (API 42.3/42.2/42.3). Composite -013: acid < 0.001; aromatics 16.7 vol %; mercaptan S < 0.0003 mass %; sulfur < 0.0017 wt %; D86 T10 179.6, T50 220.3, T90 264.5, FBP 288.6 C, residue 1.2 %vol.
- p2 (-013): recovery 98.1, loss 0.7 %vol, barometer 99.9 kPa; D56 flash 43.0 C; density 813.6, API 42.2; freezing -47.9 C; D7042 viscosity -20 C 5.870 cSt; D3338 net heat 43.243 MJ/kg; smoke 20.1 mm; naphthalenes 0.16 vol %; JFTOT 260 C, dP 0, 12 nm; gum 5 mg/100 ml; MSEP 100. Certified to D1655-24b.
These match docs/data/fuel_purchases.md Table 2 COA B (re-read here independently).

### PurdueAviation_COA_20261013.pdf - certificate, Jet A (Intertek, Romeoville IL), degraded scan
Client Buckeye Partners LP; sampling point Zionsville IN, "Buckeye Zionsville - Tank Z-61 - All Level"; batch BPL-CON-182-155-W; lab ref 2026-CHGO-00098?-001 [Low]; sampled 04-Jun-2026, tested 05-Jun-2026; certified to D1655-25a. Read from a 400 dpi thresholded crop of the result column [Low unless noted]:
- acid number 0.002 mg KOH/g; D6379 aromatics 17.8 vol % (first digit faint); D4294 sulfur "<0.010" (digits faint) ; mercaptan < 0.0003 [Low]
- D86: IBP 145.5, T10 178.8 (or 173.8), T20 192.0, T50 221.4 (middle digit faint), T90 267.? (last digit illegible), FBP 292.3 C; residue 1.2, loss 0.9, recovery 97.9 %vol
- D56 flash 43.5 C; API 41.8; **density 15 C 816.0 kg/m3** [Medium: consistent with API 41.8, which implies about 815.7-816.0]
- D5972 freezing -45.6 C; D7042 viscosity -20 C "?.004" (5.004 most likely, first digit faint) [Low]
- D3338 net heat 43.193 MJ/kg (second digit faint) [Low]; smoke 20.8 mm; naphthalenes 0.52 vol % [Low]
- JFTOT 260 C, dP < 1; gum 3; MSEP 97; conductivity < 1 pS/m at 24.0 C.

### Shell_GTL_GS190_Properties.pdf - typical-properties datasheet, GS190 (Shell Chemicals, June 2016)
Product code Q6546, CAS 185857-36-7. Not a lot certificate. p1-2 [Verified]: API 56.1; SG 60/60 F 0.754; density 15 C 754 kg/m3; cubic expansion 10e-4 /C; refractive index 1.421; Saybolt +30; Cu 1a; D86 IBP 187, FBP 205 C; evaporation rate 0.03; VOC 754 g/L; paraffins 97 % m/m, naphthenes 3 % m/m (GC); aromatics < 100 mg/kg (SMS2728); benzene < 1 mg/kg; sulfur < 0.5 mg/kg (ISO 20846); flash 63 C (D93); LEL/UEL 0.5/7.0 % v/v; AIT 205 C (E659); conductivity < 0.1 pS/m; thermal conductivity 0.13 W/m/C; aniline point 82 C; KB 24; pour point -50 C; surface tension 20 C 26 mN/m; viscosity 25 C 1.6, 40 C 1.3 mm2/s (D445); molecular weight 164 g/mol (calculated). No heat of combustion, no hydrogen, no T10/T50/T90.

### PMGroup_Email_20201204.pdf - email, GS190
B. Barnes (PMGI, Shell Chemicals master distributor) to J. Philo, cc C. McDonald, 2020-12-04, relaying the Shell tech director: "Carbon to hydrogen ratio, based on average molecular weight on 0.46, or % H = 15.3 %m/m" [Verified]. 15.3 % gives H/C = 2.153 (C/H 0.464) [Verified, computed]. No lot id.

### Literature in the folder (general, no lab-lot values)
- Report_Jet_Fuel_Thermochemical_Properties_v6.pdf: R. Xu, H. Wang, M. Colket, T. Edwards, "Thermochemical Properties of Jet Fuels", NJFCP report, 6 July 2015. p1 Table 1: A2 = POSF 10325 "Jet A (middle case)", average formula C11.4H21.7, MW 158.6 g/mol (formula from MW and hydrogen mass fraction). **This is the origin of the legacy Jet A values in configs/fuels.yaml** (H/C 21.7/11.4 = 1.904, M 158.6) [Verified, matched]. It implies H = 13.77 mass % for A2 [Verified, computed]. Also A1 JP-8 C10.8H21.6 (H/C 2.00), A3 JP-5 C12.0H22.3 (1.86).
- NJFCP_2017_AIAA.pdf: Colket, Heyne, Rumizen et al., "Overview of the National Jet Fuels Combustion Program", AIAA J. 55(4), 2017, doi:10.2514/1.J055361. Text line 469 (pdftotext): A-3 hydrogen content 13.4 %, "the lower limit of JP-8 specifications" [Verified, text].
- Boehm_Heyne_2021_Fuel.pdf (H/C impact on engine performance, Table 4 p.~5), Alleman_2004_NREL, Sajjad_2014_RSER, Shell GTL Fuel Knowledge Guide (generic GTL H/C "2.1"): general literature, no lot values for our fuels; not mined further.

## 3. Updated fuel table (deltas vs fuel_table.md marked **bold**)

| Property | Jet A (2025 COA B) | HEFA-SPK | GS190 |
|---|---|---|---|
| Density at 15 C [kg/m3] | 813.6 | 753.1 | 754 |
| H/C [--] | n.r. (legacy 1.900 = NJFCP A2 POSF 10325, Xu et al. 2015) | 2.162 | 2.153 |
| Hydrogen [mass %] | n.r. (**A2 reference 13.77**) | 15.36 | 15.3 |
| Average formula | n.r. (legacy C11.39H21.63 = **NJFCP A2 C11.4H21.7**) | C11.36H24.57 | C11.57H24.90 |
| Molar mass [g/mol] | n.r. (legacy 158.6 = **NJFCP A2**) | 161.3 | 164 |
| Aromatics | 16.7 vol % | 0.1 (2D-GC area %) | < 100 mg/kg |
| T10 / T50 / T90 [C] | 179.6 / 220.3 / 264.5 | 158.9 / 194.4 / 250.6 | n.r. |
| IBP [C] | n.r. | 143.5 | 187 |
| FBP [C] | 288.6 | 268.3 | 205 |
| Viscosity at -20 C [mm2/s] | 5.870 | **3.801 (Dixie 167864, label printed "100 C", see 2)** | n.r. |
| Viscosity at 40 C [mm2/s] | n.r. | 1.195 (**printed "-40 C"**) | 1.3 |
| Surface tension [mN/m] | n.r. | n.r. | 26 (20 C) |
| Flash point [C] | 43.0 (D56) | **55, calculated by D7215 from D86, not measured** | 63 (D93) |
| Net heat [MJ/kg] | 43.243 | 44.108 | n.r. (legacy 44.00) |
| Sulfur | < 0.0017 mass % | 0.00112 mass % | < 0.5 mg/kg |

Jet A lot spread (three COAs, all terminal tank Z-61): density 817.4 (2023) / 813.6 (2025) / 816.0 (2026, [Medium]); net heat 43.172 / 43.243 / 43.193 [Low]; aromatics 17.2 / 16.7 / 17.8 [Low] vol %; viscosity -20 C 5.518 / 5.870 / ~5.004 [Low]; flash 46.0 / 43.0 / 43.5 C. (2024 COA A, 813.0 kg/m3 and 43.227 MJ/kg, is in docs/data/fuel_purchases.md, not in this folder.)

## 4. Remaining gaps

1. Jet A hydrogen / H/C for any lab lot: **none in the folder** (no D7171, D5291, D3343 or 2D-GC for Jet A on any COA).
2. Jet A COA for 2020-21: none. For the tank in use on 2025-09-30: none (2025 COA sampled 10-02).
3. 2026 Intertek COA: partly readable now (density, flash, IBP/FBP, API fairly solid), but aromatics, T10/T50/T90, viscosity, net heat, sulfur remain [Low]. Still a terminal sample of 06-04, not the 10-12 delivery.
4. AmSpec 2023 COA page 2 of 2 is missing from the file.
5. GS190 lot certificate: none (datasheet only; no heat of combustion, T10-T90, hydrogen by method).
6. HEFA lot identity across Dixie (sample 24 Jul 23, COA 2 Aug 23), SwRI (TS720, 11/14/2023) and the 2025-26 tests: only the "720" mark and Murdock's "8/2/23 delivery" note link them; nothing in the folder ties the 2025-11 or 2026-10-19 HEFA to this lot.
7. HEFA measured flash point and surface tension; Jet A surface tension: none.
8. Aromatics on three bases (vol %, 2D-GC area %, mg/kg): unchanged.
9. Dixie viscosity label error: resolved by D341 consistency [High], but formally only Dixie/RR can confirm.

## 5. For the user: what to read by eye (one pass)

Only one file has values I could not read reliably. The rest are either clean or the value is not in any file.

| File | Page | Values (my reading in brackets) |
|---|---|---|
| PurdueAviation_COA_20261013.pdf | p1, "Composition" block | Total aromatics D6379 [17.8 vol %], sulfur D4294 [<0.010 ?] |
| same | p1, "Volatility" block | IBP [145.5], 10 % [178.8 or 173.8], 50 % [221.4], 90 % [267.?], FBP [292.3], density 15 C [816.0] |
| same | p1, "Fluidity" block | kinematic viscosity -20 C [?.004, likely 5.004], freezing point [-45.6] |
| same | p1, "Combustion" block | net heat D3338 [43.193], naphthalenes [0.52] |
| same | header | lab reference number [2026-CHGO-00098?-001] |
| Jet A Delivery/AMSpec_20230519.pdf | - | page 2 of 2 is missing; do you have it (paper or email)? |

Questions that no file answers (need a document or a decision, not eyes): a Jet A hydrogen (D7171/D5291) for any lot; a Jet A COA for 2020-21 and for September 2025; a GS190 batch certificate; confirmation that the 2025-26 HEFA came from the Rolls-Royce lot "720" (Dixie 167864 / SwRI CL23-8711); whether Rolls-Royce/Dixie can confirm the viscosity labels on COA 167864.

## 6. Jet A hydrogen / H/C evidence

No lot-level evidence in the folder. No COA carries D7171, D5291 or D3343, and there is no Jet A 2D-GC.
What the folder does give:
- Xu, Wang, Colket, Edwards (2015), NJFCP report, Table 1 p1: A2 (POSF 10325, average Jet A, Shell Mobile refinery per Colket 2017) C11.4H21.7, M 158.6 -> H/C 1.904, H 13.77 mass %. This is the source of the legacy 1.900 / 158.6 [Verified].
- Colket et al. 2017, AIAA J 55(4), doi:10.2514/1.J055361: the A-3 (JP-5, "worst case") fuel has H = 13.4 %, the JP-8 minimum (-> H/C 1.844) [Verified, text].
- Conversion: H/C = (w_H/1.008)/((100 - w_H)/12.011): 13.4 % -> 1.84, 13.5 -> 1.86, 13.8 -> 1.91, 14.0 -> 1.94, 14.3 -> 1.99 [Verified, computed].
- Literature range from memory: hydrogen content of US Jet A typically about 13.4-14.3 mass %, mean about 13.8 (CRC World Fuel Sampling Program, CRC Report No. 647, 2014; Edwards, "Advancements in gas turbine fuels from 1943 to 2005", J. Eng. Gas Turbines Power 129, 2007) [unverified - check the CRC report tables before citing]. That is H/C about 1.84-1.99.
- Option to get a lot-specific estimate: ASTM D3343 (estimation of hydrogen content of aviation fuels) uses API gravity, aromatics vol % and the mean of T10/T50/T90, all of which are on the 2023 and 2025 COAs. Coefficients were not applied here (not in the folder; need the standard).

Suggested paper wording: H/C of Jet A taken as 1.90 (NJFCP A2 average Jet A, Xu et al. 2015), not measured for the lab lots; the 13.4-14.3 % hydrogen range of Jet A corresponds to H/C 1.84-1.99, i.e. +/-0.05 to 0.09, which moves phi by <=0.9 % and EI by <=0.7 % (sensitivity from fuel_table.md sec. 6).
