# T101: does reprocessing with another recipe help the 4.6 % drift question?

Date 2026-12-13. Read-only. Read: `ftir_report.md`, `SYNTHESIS.md` (this folder); FTIR docs folder `/Volumes/block/Laboratory/Equipment/Emissions/FTIR/` (R4 recipe PDF = "R4 doc", "How to create and tune..." = "tune", "How to reprocess..." = "repro"); data `/Volumes/crank/data/FAA-HFC/`. Tags: [Verified] read or measured here; [High]/[Medium]/[Low] reasoned, uncited; [unverified] recalled citation.

## 0. What exists and what does not
- No recipe/method/calibration files (.rcp, .mth, .cal) in the FTIR docs folder or under `crank/data/FAA-HFC` (find, depth 2) [Verified]. Only manufacturer PDFs. Recipes live on the MG2000 PC; the user must supply them.
- The raw spectra DO exist: `crank/data/FAA-HFC/<day>/` holds LAB files for every day, 2020-08-17 to 2026-10-15 (e.g. 20220228, 20250930, 20251029) next to the PRNs. Reprocessing is therefore feasible for any day [Verified by `ls`].
- LAB files are binary (QUANT/TPCP/DIAGNOSTICS/EXTERNAL blocks); `strings` finds no recipe or pathlength text. The first LAB of 2022-02-28 and of 2025-09-30 are both exactly 319064 bytes [Verified], so the spectral record layout (points, resolution, stored blocks) is the same in both eras [Medium: same size, contents not decoded].
- The PRN has no metadata header, only column names (ftir_report; confirmed on `20220228.prn`: line 1 is the column row) [Verified]. Recipe, pathlength, resolution, calibration version are not written to it. Pathlength and T/P are stored in the LAB files (tune) [Verified].

## 1. Recipe parameters that can move reported CO2 by 4-5 %
R4 doc [Verified]: a calibration meets the 2 % accuracy claim only inside its calibration range and after a span (cylinder 14-20 % for CO2% (20)); accuracy degrades at high concentration through "saturation of absorbance peaks". Uncertainty terms listed: gas T, Baratron, optical alignment and its drift, pressure broadening, calibration, cylinder.

| # | Parameter | Physical reason | Size for CO2 | Tag |
|---|---|---|---|---|
| 1 | Calibration version/content under an unchanged column name (`CO2% 191C`) | Reported ppm = calibration model applied to the absorbance. A rebuilt calibration (new reference spectra, new fit region) changes every reading by its own bias; names do not encode the version | any, up to several % | [Medium]; no evidence of a swap, but no evidence against |
| 2 | Quantification band, saturation | Hot gas is 3-5 % CO2; the main CO2 bands are strongly absorbing at ~5 cm path, so Beer-Lambert is nonlinear and the calibration relies on weaker lines/wings. Which region the calibration uses decides how it responds to line-shape (resolution, alignment) changes | 2-5 % plausible if the instrument line shape changed; concentration-dependent | [Medium]; [Griffiths & de Haseth 2007, quantitative analysis chapter, unverified] |
| 3 | Span factor | A multiplier from a cylinder (R4 doc). A factor 0.954 would be exactly a step in all CO2 | exactly 4.6 % possible | [High] that it fits; no span record exists (user) |
| 4 | Pathlength in SETUP | C scales as 1/L; 4.6 % = about 0.24 cm of 5.1 (tune example 5.11) | only if edited | [Medium] |
| 5 | Cell T and P compensation | Line strength and pressure broadening depend on T, P. Logged T 191-192 C and P 0.99-1.02 atm in all eras (ftir_report), so a 1 % P error gives about 1 % | <1-2 % unless the Baratron drifted (UB term) | [Medium] |
| 6 | Interferent cross-terms (H2O, CO into the CO2 window) | H2O is 7-12 % wet here and overlaps CO2 lines; R4 doc advertises better CO2 "in presence of % CO" | <1 %; a step equal for all fuels does not point at composition | [Medium] |
| 7 | Resolution / instrument line shape and alignment | Spectra are fixed by the hardware; sBeam@2500 fell 0.62-0.66 (2022) to 0.48 (2025) (ftir_report) | can bias saturated lines; reprocessing cannot remove it | [Low-Medium] |

Single CO2 column: the PRN holds `CO2% 191C` and `CO2% autorange dry`, not separate `CO2 low% (4)` / `CO2% (20)` columns [Verified, 2022-02-28 header]. The stock R4 two-range split is thus not what the project reads; the in-use recipe is a customised or older-lineage set (names also differ from R4 `CO2% (20) 191C (1of2) R4`). That removes the "range switch at 4 %" mechanism as a quick PRN check, and makes the single calibration's band choice (row 2) the main recipe-side suspect.

## 2. Recipe evidence 2022 vs 2025 from the headers
- Column-name hash `93dfe1`, 154 columns, identical in every PRN 2021-04-20 to 2026-10-22; same CO2/H2O/O2 column names in 2022 and 2025 [Verified, via ftir_report; 2022-02-28 header re-read here].
- Names per era: 2020-08-17 R4 raw-range names (`CO2% (20)...R4`, 139 columns); 2020-11 to 2021-04-01 `191C` set (151 columns, hash b47ee4); 2021-04-20 onward `191C` set (154 columns; only `FIDeq THC ppmC` split old/new). No recipe file name or date is present in any of them.
- The stale 2024 run name on the 2025 files shows the run template was not recreated (ftir_report). Whether the calibrations inside were replaced, or any PRN was regenerated with REPROCESS, cannot be told from headers or file names: not answerable from these files [Low confidence in "no change"].

## 3. Recommendation: reprocess two days (diagnostic), after one free check
Value: a clean yes/no on the recipe/calibration share of H6 (CO2 span, rank 3 in SYNTHESIS). It cannot recover a missing span or an optical drift (row 7), so a null result does not clear H6 in full.

Step 0 (free): compare the 2022 and 2025 spectral record sizes (all LAB 319064 bytes, done for one pair) and read the pathlength/T/P values in the MG2000 SETUP screen for both eras.

Step 1 (null test): reprocess day Y22 (a 2022 Jet A day with hot-gas CO2 > 1 %, e.g. 2022-08-05 or 2022-08-12, non-condensing) and day Y25 (2025-09-30 Jet A) with the recipe in use at that time. Result must match the stored PRN within 0.2 % in CO2; if not, the stored PRNs came from different calibrations or recipes, which is itself the finding.

Step 2 (test): reprocess both days with ONE recipe R (newest available, e.g. the current calibrated or a manufacturer R4 `CO2% (20)`/`CO2 low% (4)` set), same pathlength, T and P acquired, same external devices (repro: do not change the green boxes). Compare hot-gas medians of CO2 (wet), CO, H2O, O2 per day, plus the ratio Y25/Y22.
- Rule: a stored-vs-reprocessed change in CO2 greater than 1 % implicates the recipe. The step is explained only if the reprocessed 2025/2022 CO2 ratio moves by about +4.6 % relative to the stored ratio.
- Both days shift by the same factor: calibration-version effect common to both eras; the step stays (recipe excluded for the step) but the absolute CO2 level changes for the paper.
- CO2 changes but CO, H2O do not: a CO2-specific calibration/span effect. All species change alike: pathlength, T or P.
- O2 will not change: it is a pass-through sensor value, not computed from the spectrum (ftir_report) [High].
- Optional third run: R4 `CO2 low% (4)` vs `CO2% (20)` on Y25 (about 4 % CO2 sits at the top of the low range) to expose saturation (row 2).

Needed from the user: names/versions of the recipe used in 2022 and 2025, candidate recipe R, and the pathlength and T/P settings. Effort: a few LAB files per day (hot-gas stretch), not a whole campaign.

Day scatter in Cd (sd 0.004-0.008, SYNTHESIS) is far below 4.6 %, so one day per era is enough statistically. Complement outside this task: a CO2 span cylinder (4-14 %) on the FTIR now (SYNTHESIS check 4).
