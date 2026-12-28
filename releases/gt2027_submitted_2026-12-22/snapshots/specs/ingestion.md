# Spec: case table ingestion and the Data tab (architect, 2026-12-07; plan units U1, U2)

## Rule that overrides everything
`/Volumes/crank/data/FAA-HFC` is raw campaign data and is READ-ONLY: never write, move, rename, delete, or
open for writing anything under it. Outputs go to `data/processed/` in this repo (git-ignored except the
schema) and, when the user asks, to `/Volumes/kaysert/Projects/EMISSIONS/FAA`.

## Goal
One table, one row per test case, that every later unit (reduction, model, figures, Data tab) reads. Source
of truth: `references/FAA_TestSummary.xlsx` (local only, not in git), tabs `Inputs` (identity, files, windows,
ambient, venturi diameters) and `Results` (rig conditions and the already-reduced emissions), joined on
`Case #`. Details of every column, the value ranges, the file-name pitfalls and the TDMS channel names are in
`coordination/notes/2026-12-07_data_inventory.md` (read it first; it is the scout's inventory).

## U1: `scripts/build_cases.py` -> `data/processed/cases.csv` + `data/processed/cases_schema.md`
1. Join Inputs and Results on `Case #`; keep every case (657); add `has_ftir` (EmissionsIntervals present),
   `test_type` (from Test Type), `config`.
2. Units to SI in new columns, originals kept: T3, T4, fuel temperatures (degF -> K), P3, P4 (psia -> Pa),
   mass flows (lbm/s, lbm/hr -> kg/s). Column names snake_case with unit suffix (`t3_k`, `p3_pa`, `mdot_air_kg_s`,
   `mdot_film_kg_s`, `t_fuel_avg_k`, `t_fuel_main_k`, `t_fuel_pilot_primary_k`, `t_fuel_pilot_secondary_k`,
   `phi_total`, `phi_pilot`, `phi_main`, `pilot_fuel_split`, ...). Sentinel values (anything < -1e6) -> NaN.
3. Fuel: a `fuel` column from `/Volumes/kaysert/Projects/EMISSIONS/FAA/metadata/FAA_TestMetadata.xlsx`
   sheet TestDays (by date). Days not in that sheet get `fuel = "UNMAPPED"` and are listed in the run log; do not
   guess from LHV (the architect will ask the user; 2026-10 days are the open ones).
4. Diagnostics flags: `is_lii_day` etc. from the Test Type values present on the same date; `simultaneous_lii`
   = an LII-type row with the same Test Date and overlapping CropIntervals or the same Test Name stem (document
   the rule you implement in the schema; it is an approximation until the user confirms).
5. Emissions columns from Results as given (wet basis per the inventory): CO2, O2, H2O, CO, NO, NO2, UHC,
   EI_CO, EI_NOx, EI_UHC, eta_b, carbon balance; with a `basis = "wet"` column.
6. Sample-line extraction (U1b, separate function, optional flag `--tdms`): for cases whose LF TDMS exists on
   crank and whose date is >= 2025-09-30, read the channels `pt-em-cd-001` (venturi upstream pressure),
   `tc-em-cd-001`, `tc-em-cd-005`, `pt-ftir-104`, `tc-ftir-104` with nptdms over the CropIntervals window, and
   write mean/std per case as `p_venturi_up_pa`, `t_line_*_k`, `p_ftir_pa`, `t_ftir_k`. Missing channel -> NaN,
   (Pressure channels are raw signals, not psia: finding F3, tasks T42/T43; the `_pa` columns of the 2026-12-07 pass
   are not pascals. Window rule validated 2026-12-07, finding F2: an empty CropIntervals means the case's own 54-143 s LF file is
   the steady window, so `tdms_window = whole_file` is correct, not a fallback.)
   logged. Channel-name-to-meaning mapping is the scout's inference: put it in `configs/tdms_channels.yaml` so
   the user can correct it. Read TDMS lazily (one file at a time, only the needed channels).
7. Emissions venturi: `vn_em_diameter_in` from Inputs; a derived `line_residence_proxy` = p_venturi_up / p_ftir
   is NOT computed here (model unit).
8. `cases_schema.md`: every column, unit, source column, transformation; plus the run log: cases per day per
   fuel, UNMAPPED days, missing TDMS, and the file-name pitfalls hit (PRN names with wrong years, duplicate
   PRNs on 2025-11-10, bare dates in Inputs).
9. Determinism: running twice gives identical CSV. Runtime target: seconds without `--tdms`; `--tdms` may take
   minutes and must print progress per day.
10. Case overrides (user rulings, T63/T73): `configs/case_overrides.csv` with columns `case, field, value, source`,
    read by `build_cases.py` (`read_overrides`, `apply_overrides`) right after `has_ftir` is derived, so `basis` and
    the fuel-temperature rule see the result. Allowed fields: `has_ftir` (bool), `user_flag` (free text; column
    exists on every row, '' = none), `fuel` (string, normalised by `norm_fuel`; applied AFTER the sheet/day fuel mapping and `fuel_days_override.csv`, so it wins; T160: 78 cases of 2024-03-29/04-04/04-15 = Jet A, user ruling 2026-12-16 (T158)), and `emissions_k1` / `emissions_k2` (integer PRN spectrum numbers; replace the
    sheet window, e.g. case 623: sheet 6100/5130 is a typo, user ruling 2026-12-14 (T104) sets 6100-6130). An unknown field, an unknown case, a non-boolean, or a row without `source`
    stops the build. Generated tables are never hand-edited; a new ruling is a new row. Rows 2026-12-11: cases
    295, 297 (GS190 2022-08-16), 449 (Jet A 2025-10-22, PRN name says 20241022 = typo; the U3 reduction matches by
    the PRN's internal date, so no name fix is needed), 615, 623 -> `has_ftir = true`; 615 and 623 also
    `user_flag = "added by user ruling 2026-12-11, verify"` so sensitivity runs can drop them. Case 641 (empty summary
    row) stays out. U3 (`reduce_cases`) selects on non-empty EmissionsIntervals, not on `has_ftir`, so these cases
    were already reduced; the overrides change `has_ftir`-filtered consumers (e.g. `calibration.targets.build_targets`).
11. Fuel-temperature rule (user ruling 2026-12-09/11), FTIR cases only: `t_fuel_avg_k` = sheet value if listed
    (`t_fuel_source = measured`), else the main fuel-line reading (`main_line`, cases 5-8 at ~291 K), else `tamb_k`
    (`ambient`). Non-FTIR rows keep the sheet value, `t_fuel_source` = '' where NaN.

## U2: Data tab on the dashboard (`/data`)
- New `scripts/data_page.py` + route and sixth tab "Data" in `scripts/fit_dashboard.py` (after ToDo).
- Reads `data/processed/cases.csv` (pandas is allowed in data_page only if import is lazy and failure gives a
  "run scripts/build_cases.py" message; stdlib csv is fine).
- Layout: one card per test day (newest first): date, fuel, config, counts by test type, FTIR cases count,
  simultaneous LII count, then a table of that day's FTIR cases: case, test name, P3 (MPa), T3 (K),
  phi_total, phi_pilot, phi_main, t_fuel_avg (K), mdot_film, EI_NOx, EI_CO, EI_UHC, flags. Filter chips by fuel
  and by test type; a summary strip at the top (cases, FTIR cases, days, fuels).
- Matrix figure: `scripts/make_matrix_figure.py` (matplotlib, standalone, not imported by the server) writes
  `docs/figures/data/matrix_phi_vs_tfuel.png` (phi_total vs t_fuel_avg, one colour per fuel, marker by
  test type, FTIR cases only); the Data tab shows it via `/img`. Commit the PNG.
- Tests in `tests/test_ingestion.py` (synthetic 5-row sheet in tmp: join, unit conversion, sentinel -> NaN,
  UNMAPPED fuel, schema written) and `tests/test_dashboard.py` extended (Data tab 200 with and without the
  CSV).

## Acceptance
- `python3 scripts/build_cases.py` runs on the real sheet: 657 rows, 256 with FTIR, 21 FTIR days; fuel
  mapped for every day up to 2025-11-12, UNMAPPED only for days the metadata lacks.
- `--tdms` on one 2026-10 day fills p_venturi_up for its cases and logs the rest.
- Data tab renders; matrix PNG committed; tests pass; `git grep crank` shows only read-only usage (no open(...,'w'), no shutil to that path).
- README gets a "Data" section (sheet path, build command, what cases.csv is).
