# Spec: paper figures and the figure-to-source map (architect, 2026-12-08; plan unit U7)

Status: **ready for a coder** for figures 1-4 and 6 (data-only); figure 5 waits for the U6 final run (T58).
Implements the `[U7]` placeholders in `docs/paper_ideal/sections/*.tex` (PLAN.md section map; claims C1-C6) and
the figure-to-source map required by `~/.claude/standards/scientific-computing.md`.

## 1. Goal and definition of done

Six paper figures as vector PDF (plus a PNG preview for the dashboard), produced by one script per figure from
the tracked data products, with a map that names, for every figure, the script, the input file(s) with their run
hash and the date. Done means: the PDFs exist in `docs/paper_ideal/Figures/`, every `\fbox` placeholder is
replaced by `\includegraphics`, the paper compiles, `docs/figures/paper/SOURCES.md` lists every figure, and the
regression numbers each script writes agree with the text (section 4).

## 2. Common style (all figures)

- Width: one column = 3.25 in (`\columnwidth` of asmeconf); two-column figures 6.75 in. Height chosen per figure
  (section 3). Font 8 pt (Helvetica-like sans, matching the asmeconf `helvet` body); tick labels 7 pt. No in-figure
  titles (captions carry them). `matplotlib.use("Agg")`, `savefig(..., bbox_inches="tight")`, PDF + PNG at 200 dpi.
- Fuel colours, fixed and colour-blind safe, identical in every figure: Jet A `#1f77b4`, HEFA-SPK `#2ca02c`,
  GS190 `#d95f02` (as `scripts/make_matrix_figure.py`); mode markers: pilot-and-main circle, pilot-only triangle.
  Level markers where a level is a dimension: 366 K filled, 478 K half, 589 K open, or one panel per level.
- Axes: SI units; EI in g/kg; temperature in K; phi dimensionless. Log scale only for the model-vs-measured figure.
- Fit lines: ordinary least squares with the standard error of the slope (scipy.stats.linregress); drawn only over
  the x-range of the fitted points; the coefficients are written to a CSV next to the PDF (section 4).
- Every script: `python3 scripts/paper_figures/fig_<name>.py [--emissions <run dir>] [--out docs/paper_ideal/Figures]`,
  deterministic, no network, matplotlib + pandas + scipy only; `--check` prints the regression numbers and exits.
- Shared helpers in `scripts/paper_figures/_style.py` (rcParams, colours, markers, level assignment identical to
  `calibration/targets.py`: nearest of {366, 478, 589} K within 30 K, else off_level).

## 3. Figures

| # | Label | Section | Content | Inputs |
|---|---|---|---|---|
| 1 | `fig:matrix` | Experiment | `phi_metered` vs `t_fuel_avg_k`, colour fuel, marker mode; the three level bands (centre +/- 30 K) shaded light grey; n per fuel in the legend. One column, 3.25 x 2.4 in. Replaces the sheet-phi figure on the Data tab for the paper (F5: the sheet phi is era-dependent). | `data/processed/emissions/<run>/emissions_cases.csv` (phi_metered, mode, fuel) joined on `case` with `data/processed/cases.csv` (t_fuel_avg_k) |
| 2 | `fig:ei_tfuel` | Results 1-2 | Three stacked panels (EI NOx, EI CO, EI UHC) vs T_fuel; pilot-and-main at the matched phi band 0.47-0.51 (filled markers) and pilot-only (open triangles); OLS line per fuel and mode with slope +/- SE in the legend (g/kg per K). One column, 3.25 x 5.4 in. | emissions_cases.csv (ei_nox_g_kg, ei_co_g_kg, ei_uhc_g_kg, phi_metered, mode, fuel) + cases.csv (t_fuel_avg_k) |
| 3 | `fig:ei_phi` | Results 3 | Two rows (NOx, CO) x three columns (366, 478, 589 K); points by fuel; OLS line for NOx per fuel where n >= 4; slope in g/kg per 0.1 phi annotated. Two columns, 6.75 x 3.6 in. | as figure 2; level from t_fuel_avg_k |
| 4 | `fig:crn` | Model | Network schematic drawn with matplotlib patches: pilot primary (PP), pilot secondary (PS) and main (M) PSR banks (three bins each), recirculation PSR R with the two return arrows (to the pilot root, to the main reactants, `r_back_main`), adiabatic mixer, two-stream duct (core / N2 film with slot sets 1 and 2 and the entrainment e_C(x)), merge at the probe tip; label the four free parameters where they act (S0, S1 at the banks; q at R and the duct; L_e at the film). Element names and the flow split symbols exactly as in `docs/specs/crn_stage_a.md` sections 12-14. Two columns, 6.75 x 2.6 in. No numbers in the drawing. | `docs/specs/crn_stage_a.md` (topology); `configs/crn_stage_a.yaml` for element names |
| 5 | `fig:model_meas` | Results 4 | Measured vs model EI NOx and EI CO (log-log), colour by set (CAL, H-T, H-HEFA, H-GS190, H-PO as in `calibration/report.py`), 1:1 line, factor-2 band (dotted) and 2 sigma_ln band (dashed) with sigma_ln from `fit.json`; n per set in the legend. Two columns, 6.75 x 3.2 in. **Waits for T58** (`residuals_final.csv`, `fit.json` of the merged U6 run). | `data/processed/calibration/<run>/residuals_final.csv`, `fit.json` |
| 6 | `fig:closure` | Results 4 | Two panels sharing the x-axis (test days in date order, era boundaries marked): top `beta_n2` per day (median with the 16-84 % range as a bar), bottom `ei_nox_ratio_metered_cb` per day; colour fuel. The 0.85-1.15 closure band shaded in the top panel. Two columns, 6.75 x 3.0 in. | emissions_cases.csv (test_date, fuel, beta_n2, ei_nox_ratio_metered_cb) |

Figure 1 may reuse code from `scripts/make_matrix_figure.py` but must not change that script (the Data tab keeps it).

## 4. Regression numbers (checked against the text)

Each script writes `docs/figures/paper/<name>_numbers.csv` and prints them with `--check`. The writer who fills
the `[U7]` placeholders quotes from these files. The numbers that already appear in the text and must agree:

- Figure 2: NOx slope with T_fuel at matched phi: Jet A 0.040 +/- 0.002 g/kg/K (n = 90), HEFA 0.024 +/- 0.006,
  GS190 0.016 +/- 0.005 (n = 3) [`docs/paper_ideal/abstract_number_check.md`, D20 item 3]; the coder reports if the
  figure's band selection (phi 0.47-0.51) gives different values than the check's control set and does NOT change
  the text (the architect decides which selection the paper uses).
- Figure 3: NOx vs phi 5.5 +/- 0.2 g/kg per 0.1 phi pooled, 4.2-6.6 per fuel and level [same file, item 4].
- Figure 6: EI_metered/EI_cb medians Jet A 0.973, HEFA 0.954, GS190 1.006; beta per era as in F6/F7.
- Replicate scatter for `reduction.tex` (placeholder at line 58): pooled sigma_ln 0.017 (NOx) and 0.059 (CO) over
  23 replicate groups of >= 2 cases, from the U6 context (`calibration/targets.py`, run 2026-12-08_c1fc4e6); the
  reduction text quotes them as "the replicate scatter is below the floors used in the fit".

## 5. Files and interfaces

- `scripts/paper_figures/_style.py`, `fig_matrix.py`, `fig_ei_tfuel.py`, `fig_ei_phi.py`, `fig_crn.py`,
  `fig_model_meas.py`, `fig_closure.py`; `scripts/paper_figures/make_all.py` runs them in order (skips figure 5 if
  the calibration run folder is absent, and says so).
- Outputs: `docs/paper_ideal/Figures/<name>.pdf` and `.png` (tracked; the Overleaf project has a `Figures/` folder
  of the same name, the user copies the PDFs there), `docs/figures/paper/<name>_numbers.csv`,
  `docs/figures/paper/SOURCES.md` (table: figure label, file, script, inputs with run hash, date, git hash of the
  script).
- `sections/*.tex`: each `\fbox{...[U7]...}` becomes `\includegraphics[width=\columnwidth]{Figures/<name>.pdf}`
  (or `width=\textwidth` inside `figure*` for the two-column figures); captions unchanged; the `[U7]` text
  placeholders in results.tex lines 149-151 and model.tex line 185 are NOT figures (they wait for U5) and stay.
- `scripts/assemble_paper.py`: no change needed if the Figures folder sits next to main.tex; the coder verifies.
- Tests `tests/test_paper_figures.py`: each script runs on the current data into a temp dir and produces a PDF and
  a numbers CSV; the level assignment matches `calibration/targets.py` on 20 synthetic temperatures; the fuel
  colour map is the same object in every script.

## 6. Invariants

1. Measured values come from the U3 run folder's `emissions_cases.csv` (carbon-balance basis); the sheet's EI and
   the sheet's phi are never plotted (F5, F6).
2. No number is typed into a figure or caption by hand; every annotated number is computed in the script and
   written to the numbers CSV.
3. The fuel colour map and the level rule are shared, not copied.
4. The text placeholders that depend on U5 or U6 are left in place; a figure that cannot be produced yet is not
   faked with a sketch.

## 7. Acceptance

Figures 1-4 and 6 compiled into the paper (page count reported); `make_all.py` runs clean; `--check` numbers in
section 4 agree with the text or the disagreement is reported; `SOURCES.md` complete; tests green; the dashboard's
paper tab still renders (the `\includegraphics` lines must not break `assemble_paper.py`).

Roles: architect owns this spec; coder (Sonnet, worktree, ~25 turns, loads the `dataviz` skill before writing
chart code); verifier (Sonnet is enough: this is plotting, not physics) checks invariants 1-2 by reading two
numbers back from the CSVs against the data, and the colour/level sharing; merge after the pass.
