# MATLAB ports of the paper's data figures (T214, 2026-12-18)

## Files
- `scripts/matlab_figures/export_figure_data.py` : assembles the plotted arrays, writes `data/processed/matlab_figures/*.csv` + `README.md` (column list, units). Imports the Python data selection where functions exist (t115, fig_ei_tfuel, fig_model_meas, run_pressure_exponent, _style), copies it for t164c and the zone figure. No model runs.
- `scripts/matlab_figures/style_paper.m` (fonts, palette, sizes, csv reader, figure open/save), `make_all_faa.m`, and one script per figure: `fig_t115_knee_jetA.m`, `fig_t164c_knee.m`, `fig_ei_phi.m`, `fig_pressure_exponent.m`, `fig_zone_mainonly.m`, `fig_closure.m`, `fig_matrix.m`, `fig_ei_tfuel.m`, `fig_model_meas.m`.
- Output: `docs/paper_ideal/Figures/matlab/<name>.pdf/.png` (same name as the Python figure).
- `data/processed/matlab_figures/_src/` : copies of `elements_rmfix.csv`, `cases_rmfix.csv` (r_m-held two-mode rows, Fig 7a) from the 2026-12-15 job folder, which is outside the repo.

## How to run
1. `.venv/bin/python scripts/matlab_figures/export_figure_data.py` (about 2-3 min, numpy only).
2. In MATLAB: `run('<repo>/scripts/matlab_figures/make_all_faa.m')` (use the full path: another `make_all_faa.m` in the LNG project shadows it by name on this machine's MATLAB path). Single figure: run its `fig_*.m`.
3. Layout lives in 2-3 variables at the top of each script (`figW`, `figH`, `nrow`, `ncol`; `widths` in Fig 7), so a compact variant is a one-line change.

## Status per figure
| Fig | CSV files | MATLAB script | Matches original | Known differences |
|---|---|---|---|---|
| 3 t115_knee_jetA | t115_knee_jetA_{points,curves,breakboot,meta} | fig_t115_knee_jetA.m | yes (viewed; break 449 K, 92 cases, 12 days) | tab10 colours, legend layout; histogram bin edges 330:8:572 as original |
| 4 t164c_knee | t164c_knee_{points_<day>,curves_<day>,breaks,breakboot} | fig_t164c_knee.m | yes, one number differs | break for 10-22 is 443 K here vs 444 K in the stored Python PNG (band 419-445 vs 438-446): the PNG of 2026-12-16 may predate a data change, or my copy of the hinge search differs; day 10-15 (400 K, 397-403) and the shape match. Not resolved |
| 5 ei_phi | ei_phi_{points,fits} | fig_ei_phi.m | yes after colour fix (viewed once before the fix; slopes 5.3/5.8/4.2 etc. identical to the original text) | y-limits free instead of tight, legend markers |
| 6 pressure_exponent | pressure_exponent_{pairs,fuel} | fig_pressure_exponent.m | probably (colour fix applied, not re-viewed) | marker P -> '+', X -> 'x', '*' -> pentagram; Jet A/GS190 legend order differs |
| 7 zone_mainonly | zone_mainonly_{a_zoneshares,b_mainonly,b_bothheated} | fig_zone_mainonly.m | probably (panel b and bars viewed; x tick labels fixed afterwards, not re-viewed) | Python original is a composed image whose composing script I could not find; (a) is reproduced from zone_plot_rmfix.py, (b) from t145_circuit_decoupled.py; panel widths and (a)/(b) tags are my choice |
| S closure | closure_{days,gaps,daylabels,counts} | fig_closure.m | not visually checked after fix | |
| S matrix | matrix_points | fig_matrix.m | not visually checked after fix | |
| S ei_tfuel | ei_tfuel_{points,fits,meta} | fig_ei_tfuel.m | yes before the colour fix (slopes 0.041 +/- 0.005, 0.006, 0.024, 0.004 as original) | legend box width; colours re-rendered after fix, not re-viewed |
| S model_meas | model_meas_{points,sigma} | fig_model_meas.m | rendered, not viewed | 'X' and 'P' markers are 'x' and '+' (unfilled) |

## Open points
- Visual check against the Python PNGs was done for Figs 3 (MATLAB only), 4, 5, 6, 7 and ei_tfuel; closure, matrix, model_meas were run but not compared side by side (turn budget; MATLAB was slow, 2-5 min per figure while the fit runs).
- Fix history worth knowing: hex literals in MATLAB are uint8 (wrong palette), literal-array indexing `["a","b"](k)` is illegal, and `run` shares the base workspace (a variable `mod` from fig_model_meas broke a later script; `make_all` now clears between figures, untested as a whole).
- `make_all_faa.m` as a whole was not run to completion in one go (the MCP call timed out); every figure was run individually without error.
- Fits, bootstraps and zone shares are exported, not recomputed in MATLAB, so the MATLAB figures are only as current as the Python outputs they were exported from.
- Fig 7a depends on copies of job-folder CSVs; if the zone budget is regenerated, update `_src/`.
- Fonts: Helvetica as in `_style.py`; MATLAB text uses TeX markup, not mathtext, so `\phi` renders upright-Greek rather than italic.
