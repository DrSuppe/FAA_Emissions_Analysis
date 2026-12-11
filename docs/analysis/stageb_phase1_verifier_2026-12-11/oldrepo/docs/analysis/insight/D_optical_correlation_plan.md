# D. Optical diagnostics vs emissions: plan for ~10 days (2026-12-10)

Sources: S = data/processed/ftir_cases_to_fill.xlsx Sheet1 (256 FTIR cases, my counts); I = docs/data/piv_inventory_crank_2026-12-09.md; M = Murdock GT2026-177451 text; L = docs/literature/comrad_library.md; F13 = docs/findings.md; H = insight/README.md s3. Fuel-T bins mine: <400 K, 400-520, >520 (t_fuel_avg_k; 4 cases "ambient").

## 1. Inventory (cases with the diagnostic, from S)
Caveat: simultaneous_OHstar is True for all 256 and simultaneous_PIV/is_piv_day/is_plif_day are all False, so I use the `notes` column for OH*/imaging type. Fuel-PLIF has no column in S; only I lists FUELPLIF (20261022).

| Diagnostic | Cases | Days (S) | By fuel x fuel-T (K bin) | By phi_total |
|---|---|---|---|---|
| LII (simultaneous_LII, 10 kHz) | 66 | 2025-10-07 (5), 10-22 (9), 10-29 (13), 11-10 (15), 11-12 (24) | Jet A 15 / 10 / 2; HEFA 17 / 15 / 7 (<400 / 400-520 / >520) | <.42: 29; .42-.47: 5; .47-.51: 26; .51-.6: 6 |
| OH-PLIF (simultaneous_PLIF) | 109 | 2022-08-12/16/17 GS190 (10 kHz, 16 cases); 2026-10-15 Jet A (34), 10-19 HEFA (26), 10-22 Jet A (33), all 100 kHz | Jet A 40 / 22 / 5; HEFA 18 / 8 / 0; GS190 1 / 3 / 12 | <.42: 21; .42-.47: 5; .47-.51: 76; .51-.6: 6; >.6: 1 |
| OH* chemiluminescence (notes) | 172 | 2022-07-01, 07-06 (13, 10 kHz); 2025 LII days (66, 50 kHz); 2026 PLIF days (93) | follows the two rows above plus the 2022 Jet A days | as above |
| Broadband imaging (notes) | 44 | 2022-06-28 (11), 2022-08-05/12/16/17 (33), 2025-09-30 (5, 25 kHz) | GS190 and Jet A | not binned |
| Fuel-PLIF | unknown | 20261022 only (I) | no per-case flag | no per-case flag |
| High-speed .cine (SHEET/HF/LF) | folder-level only | 2025-2026 days (I) | - | - |

LII and OH-PLIF never overlap (no case has both). Case split by config: LII 8 (39) and 7 (27); PLIF 8 (93), 5 (16). Phi gaps: LII and PLIF cover phi .42-.47 and >.51 with only 5-6 cases each. Jet A at >520 K has only 2 (LII) and 5 (PLIF) cases, so the hot end of the fuel-T slope is thin; HEFA >520 K has 7 (LII) and 0 (PLIF). Note I lists 20251022 as OHCL while S notes say 10 kHz LII there, and I calls HF/LF "fuel flow" (the architect already doubted that).

## 2. What can be extracted in days, and what it tests
Hypothesis (H, F13): extra NO forms in near-stoichiometric gas that gains fuel as fuel-T/P rise, i.e. fuel moves between pilot zone and main.

| Diagnostic | Extractable quantity (days) | Processing | Emissions partner | Sign if H holds / falsifier |
|---|---|---|---|---|
| OH* CL (172 cases) | Mean-image axial centroid / decay length of OH* along the main flame; radial position of the main flame wings; pilot/main OH* intensity ratio; all vs fuel-T at fixed phi | Time-average of the stack, one profile per case. Philo 2023 reported wings moving downstream and inward (L); no script found in repo [not checked beyond docs] | Jet A phi .47-.51 NOx slope 0.0419 +/- 0.0021 g/kg/K (F13), per-day slope | Main-wing OH* shifts inward (towards pilot/IRZ) and pilot/main ratio drops while NOx rises. Falsifier: OH* geometry unchanged where NOx still rises, or moves outward |
| OH-PLIF (109) | Lift-off/anchoring height of main OH front, OH zone radial extent, pilot vs main OH signal, fraction of frames with main OH present; vs fuel-T, phi | Threshold + flame-edge from mean and instantaneous images; 100 kHz sets are large, so use ~500 frames per case | NOx slope; lean (phi<.42, 21 cases) CO and NO2/NOx | Hot fuel: main OH more continuous, shorter lift-off (hot lean main burns better, matches lean CO -0.24 ln/100 K, F13). Falsifier: lift-off or main-OH fraction independent of fuel-T |
| Fuel-PLIF (one day) | Spray/vapour penetration and radial spread vs fuel-T (Murdock cites that penetration drops toward boiling, refs [3,5]) | Mean image, penetration at an intensity threshold; needs the day-folder to be mapped to cases | NOx slope | Penetration falls and vapour sits nearer the injector axis as T rises. Falsifier: no change at 366 vs 589 K |
| LII (66) | Location of peak LII (axial) and its pilot-and-main vs pilot-only shift; integrated LII (relative, uncalibrated) | Murdock's method: gated 2D LII, time-average and std images, normalised (M) | Not NOx. Use as a local-phi marker: soot only where phi exceeds the critical sooting limit | Soot pockets vanish above ~450 K (M conclusion) = rich pockets are gone, i.e. fuel is more premixed or in the gas phase. This weakly supports pilot-zone fuel dilution, but does not locate NO. Falsifier: soot persists at 579 K with phi_pilot unchanged |
| High-speed .cine | Flame length and shape statistics; frame rate 25-100 kHz | Needs cine reader; folder meaning unconfirmed | Lean CO, instability | Low priority |

## 3. Citable now without processing
- Murdock GT2026 (M; L row murdock2026jegtp): Tfuel 291-579 K; pilot+main P3 1.01 MPa, T3 759 K, phi 0.49, 29.7% pilot; with aromatics, soot goes from small intense pockets to frequent weaker dispersed fields as T rises; "as fuel injection temperatures pass 450 K, soot pockets are no longer observed due to rapid boiling of the liquid fuel spray"; the soot region moves downstream and inward. Also M says elevated fuel T gives slower OH* decay, and cites Philo's reading as combustion farther downstream (M disagrees: higher flame T).
- Philo 2023 Fuel (L): main flame wings (OH* CL) move downstream and inward with fuel T. Only a second-hand statement via Murdock; the Fuel paper itself is not in references/ [L says Jet A assumed].
- McDonald 2021 (L): same rig, OH* with emissions, phi 0.33-0.51; this paper is the existing link between OH* and NOx. ASCENT 2025: NO rises by a factor of two for Tfuel 366-589 K (L, prose only).
These support "fuel-T moves the flame inward and removes rich pockets" (consistent with H) but none measures NO location. Cite as consistency, not proof.

## 4. Ranked correlations
1. **OH* axial/radial flame position vs fuel-T vs NOx slope, Jet A, 2025-2026 days** (172 cases, 3 fuels). Inputs: OH* stacks on crank (50 kHz days 2025-10..11, 100 kHz 2026), cases.csv. Effort 2-3 days (crank access, mean-image centroid and wing position). Agent from raw files, if the user confirms the folder maps. Decision: which OH* channel is the OH* one (full-frame vs PLIF-day stacks).
2. **OH-PLIF lift-off/main-OH fraction vs fuel-T and lean CO / NO2/NOx**, 2026-10 days (93 cases, Jet A + HEFA at phi .47-.51 mainly). Effort 3-4 days. Agent can do it if images are raw tiff/cine; user's processed statistics would halve the time. Decision: accept an uncalibrated, thresholded OH as the metric.
3. **LII peak position/intensity vs fuel-T as a rich-pocket marker** (66 cases, both fuels, 20 with phi<.42 split ok). Effort 1-2 days using Murdock's published figures; 3 days to reproduce. Needs the user's processed LII or Murdock's data. Decision: cite Murdock only, or reprocess.
4. **Fuel-PLIF penetration vs fuel-T** (one day, 20261022, 33 cases). Effort 2 days; only if the folder is mapped to cases. Decision: whether a one-day dataset suffices for a paper claim.
5. (stretch) Pilot/main OH ratio vs NOx at matched phi, pooling 1-3. Effort 1 day after 1-2.

Decisions for the user: (a) go for 1 and 2 only, and drop 4-5; (b) accept that no diagnostic measures NO, so the paper says "consistent with" not "shows"; (c) cutoff day for the sentences to be ready before the 12-21 draft.

## 5. Open questions
- Where do processed OH-PLIF / LII images or statistics live (workstation, Murdock's/Hodge's drive)? Is OH* extractable from the 100 kHz PLIF-day stacks?
- What do HF, LF, LFV, SHEET, DSLR, SCOPE denote (I's reading "fuel flow" is unsupported; are HF/LF cameras, with LFV a video)? Which folder is OH* vs OH-PLIF vs broadband per day?
- Which day and folders hold fuel-PLIF besides 20261022? Does that day's 33 cases have it?
- Can the agent read the .cine/raw files off /Volumes/crank (slow, read-only), or should the user copy a subset to kaysert?
- Reason simultaneous_OHstar is True for all 256 cases while notes show broadband-only on 44.
