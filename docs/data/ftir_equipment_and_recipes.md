# FTIR equipment, recipe names, 2026-10-22 completeness (T110 scout, 2026-12-14)

All sources read-only. EQ = `/Volumes/block/Laboratory/Equipment/Emissions/FTIR`; CR = `/Volumes/crank/data/FAA-HFC/<day>/Emissions/`; KA = `/Volumes/kaysert/Projects/EMISSIONS/FAA/Emissions_PRNs/`.

## 1. Equipment folder

Top level of EQ (names/sizes): `CAI_600seriesFTIR_manual.pdf` (321 kB), `CAI_600seriesNDIR.pdf`, `FTIR_Specs.docx` (17 kB), `FTIRintro_CalTech.pdf`, 7 `MKS_*.pdf` brochures, `How to create and tune a MultiGas FTIR Calibration.pdf` (718 kB, Jan 2025), folders `20200624 Training` / `20200625 Training` (phone JPGs only), `Example Interferogram` (1 raw interferogram txt + `fft_to_create_spectogram.m`), `Procedures` (2015-2019: `MultiGas Daily Checks.docx`, MG2000 manual rev B, LaTeX report, sampling photos), `Example recipes from manufacturer` (2 PDFs), `FTIR Manuals and Info` (6 PDFs + O2 sensor screenshot), `MKS_FTIR_Training_Slides_24_6` (4 PDFs: Method Analyzer, Intro and Calibrations Jan 2024, Software/Hardware Rev E and G).

| Fact | Value | Source | Confidence |
|---|---|---|---|
| Instrument | MKS MultiGas 2030 (MG2030), "2102 Process FTIR" | `FTIR_Specs.docx` (document.xml text) | [Verified] |
| Resolution | 0.5-128 cm-1 (spec sheet); CAI manual says 0.9-128 cm-1 | `FTIR_Specs.docx`; `CAI_600seriesFTIR_manual.pdf` spec list | [Verified] both; they disagree, not the operating value |
| Spectral range | 305-7500 cm-1 (CAI manual) | CAI manual | [Verified] |
| Cell | 316 SS, 750 cc, gold mirrors, KBr windows, effective pathlength 4.2 m | CAI manual "Gas Cell" block | [Verified] for the CAI 600 series; that it is OUR cell is [Medium] (docx has no path entry; calibration PDF says path is read from the LAB file) |
| Detector | LN2 or TE-cooled MCT (docx); DTGS (CAI manual) | both | [Verified]; which is fitted: unknown |
| Pressure sensor | MKS Baratron (docx) | `FTIR_Specs.docx` | [Verified] |

Recipe/method/calibration files: none. `find` for `*.rcp *.mth *.cal *.qnt *.mgm` returned nothing; no `.lab` method files in EQ. Recipes exist only as documentation:
- `FTIR Manuals and Info/Engines Vehicles Recipes R4 Information.pdf` (Jul 2023; same file in `Example recipes from manufacturer/`, Nov 2022) and `Air Compliance Recipes R3 Information.pdf`. R4 lists recipe components, e.g. "CO2% (20) 191C (1of2) R4", "CO2 low% (4) 191C (2of2)", "CO2% autorange dry" (pdftotext lines ~1102-1313). Spanning note: "CO2% (20) should be spanned with a 14% to 20% cylinder" (line ~394). "More accurate CO2 readings in presence of % CO levels" (line ~255). Needs MG2000 >= 7.3. [Verified text, read by grep; context not read in full]
- `FTIR Manuals and Info/How to reprocess data with a new recipe.pdf`: recipe chosen on the MG2000 SETUP screen; "Make sure that pathlength is correct, T..." then REPROCESS. Confirms path length and T are user inputs at reprocess [Verified, 3 lines].
- `How to create and tune a MultiGas FTIR Calibration.pdf`: calibration name "usually includes Compound & Temperature"; temperature, pressure and pathlength come from the LAB file; calibration at pressure other than 1 atm can be entered [Verified by grep; not read in full].
- CO2 recipe bands in cm-1 and any explicit T/P compensation equation: not found in text searched; the "191C" in recipe names is the cell temperature 191 degC [High]. The MG2000 Software Manual 10.4 (not read) is the place to look [Guess].

## 2. Recipe-name tokens per day (CR; spectrum names inside PRN from first row)

Finding: the recipe token is "FAA_HFC" (underscore) wherever a token exists, but only from 2024-04 on. 2020-2022 PRNs and LABs carry no recipe token at all (`<day>.prn`, `<day>_0001.LAB`). The 2026-10-15 file has no date prefix, and 2026-10-15 onward uses a hyphen ("FAA-HFC") in the PRN FILE name while the LABs inside still say FAA_HFC.

| Day folder | PRN n | PRN file name(s) on crank | Token in file name | Token in LAB names inside PRN |
|---|---|---|---|---|
| 20200817 - 20220817 (17 days listed in CR with PRN) | 1 each | `<day>.prn` (20220929: `20220929-1.prn`) | none | none (`<day>_0001.LAB`) |
| 20220119, 20220228, 20220829 | 0 on crank (20220228 PRN exists on KA only; 20220119/20220829 have none) | | | |
| 20240419 | 1 | `20240419_Test_001_FAA_HFC.prn` | FAA_HFC | FAA_HFC |
| 20250930 | 1 | `20250930_Test_001_FAA_HFC.prn` | FAA_HFC | FAA_HFC (LABs dated 20240930) |
| 20251007 | 1 | `20251007_Test_001_FAA_HFC.prn` | FAA_HFC | FAA_HFC (LABs dated 20241007) |
| 20251022 | 1 | `20241022_TEST_001_FAA_HFC.prn` | FAA_HFC | FAA_HFC |
| 20251029 | 1 | `20241028_TEST_001_FAA_HFC.prn` | FAA_HFC | FAA_HFC |
| 20251110 | 1 | `20241110_TEST_001_FAA_HFC.prn` | FAA_HFC | FAA_HFC |
| 20251112 | 1 | `20241112_TEST_001_FAA_HFC.prn` | FAA_HFC | FAA_HFC |
| 20261012 | 1 | `20261012_Test_001_FAA_HFC.prn` | FAA_HFC | FAA_HFC |
| 20261015 | 1 | `Test_001_FAA-HFC.prn` | FAA-HFC (hyphen) | FAA_HFC (KA copy) |
| 20261019 | 1 | `20261019_Test_001_FAA-HFC.prn` | FAA-HFC (hyphen) | FAA_HFC |
| 20261022 | 2 | `20261022_Test_001_FAA-HFC.prn` and `... (2).prn` (byte-identical, `cmp`) | FAA-HFC (hyphen) | FAA_HFC |

Flags [Verified, file names]: (a) the filename-embedded recipe name is the same string, only the separator differs (underscore vs hyphen) - cosmetic, not a different recipe [Medium: assumes the recipe is not renamed]; (b) 2020-2022 have no token, so recipe identity per era cannot be read from names; (c) the day-folder year disagrees with the file-name/LAB year on 20251022, 20251029, 20251110, 20251112 (names say 2024) and 20250930, 20251007 (LAB names say 2024) - the instrument clock/year string was wrong or stale, so match PRNs by folder, not by name date; (d) 20220805 PRN's first LAB is `20220706_15189.LAB` (counter not reset since 2022-07-06) [Verified, KA copy]; (e) KA has `20241110`-style names too and `20241110_..._0000.LAB` as first spectrum. No token change at the 2025-10-29 step suggested by the drift work.

## 3. 2026-10-22 completeness

Sources: CR `20261022/Emissions/20261022_Test_001_FAA-HFC.prn` (14060 rows, read with pandas); `data/processed/cases.csv` (rows test_date 2026-10-22: 41); `references/FAA_TestSummary.xlsx` sheet `Inputs` (rows with Test Date 2026-10-22: 41).

- Test lists agree: sheet and cases.csv have the same 41 names (4 pre-test Ignition/Ramp, Test001-035 Emissions, Ramp2, MainShutoff) [Verified, set difference empty]. No sheet test lacks a PRN, and no PRN test is absent from the sheet: the PRN is ONE continuous file per day, not per test.
- PRN time coverage: 14:54:46 to 18:49:05, 14060 rows, 1 s each, zero gaps [Verified]. Last EmissionsInterval ends 10960 s (~17:57:26 by PRN clock), last DataLog start 18:01:54, both inside the PRN window. LAB files 13677 on disk vs last spectrum index 13673 in the PRN [Verified]; nothing visibly truncated. PRN file mtime 18:49:06 matches the last row.
- Each emissions window has 31 rows and CO2 about 4.55-4.57 % with no NaNs (spot-checked T001, T020, T021, T022, T035) [Verified].
- So by this evidence no 2026-10-22 FTIR data is missing on crank. If the user remembers missing data, candidates are other instruments (FID CSV: all `FID CSV Filename` NaN in the sheet for this day) or files not on crank; not testable here [Medium].
- Inconsistencies found (not missing data):
  1. `Test021` has `has_ftir=False` and empty basis in cases.csv although the sheet lists PRN `20261022_Test_001_FAA-HFC` and interval [8840,8870], and the PRN has valid CO2 there. Likely a wrongly dropped FTIR flag [Medium; cause not investigated].
  2. `Test003` sheet interval is `[6100,5130]` (end before start; probable typo for 6130); cases.csv carries a "added by user ruling 2026-12-11, verify" flag [Verified text].
  3. Test002 and Test003 share one LF file (DataLog 1636-59).
  4. The sheet's PRN name uses the hyphen form and no extension, and there is a duplicate `(2).prn` on crank.
