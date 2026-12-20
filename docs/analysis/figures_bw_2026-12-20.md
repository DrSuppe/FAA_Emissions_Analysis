# Paper data figures: black-and-white pass (2026-12-20)

Goal: every series in main-text Figs. 3-7 separable without colour. Figure sizes, fonts, data and numbers unchanged
(one label change, T215). Colours kept for screen. Greyscale check: each PDF rasterised with
`gs -sDEVICE=pnggray -r300` (Fig. 3 PNG via PIL `convert("L")`) and inspected by eye.

Shared fuel style (`scripts/paper_figures/_style.py`): Okabe-Ito colours picked for distinct greyscale luma
(0.30R+0.59G+0.11B): Jet A `#0072B2` (87), GS190 `#D55E00` (119), HEFA `#E69F00` (163). Before: tab10
`#1f77b4`/`#2ca02c`/`#d95f02`, luma 99-121, which merged in grey. Each fuel also gets a marker (Jet A circle,
HEFA square, GS190 triangle) and a line style (solid/dashed/dotted). `fuel_handles()` uses the markers.
Supplement-only figures that use `_style` (fig_ei_tfuel, fig_closure, fig_matrix) pick up the new colours the next
time they are regenerated. They were not regenerated here.

| Fig. | file | script | md5 before -> after |
|---|---|---|---|
| 3 | t115_knee_jetA.png | scripts/paper_figures/fig_t115_knee.py (new) | ac9bb312 -> 0a29b7d3 |
| 4 | t164c_knee_compact.pdf (+.png) | fig_compact.py `knee` | 89dfaa9f -> a67a7331 (png 2fc5e227 -> 4ef9d38a) |
| 5 | ei_phi_compact.pdf | fig_compact.py `eiphi` | 862b9e86 -> f5e8f9a1 |
| 6 | pressure_exponent_right.pdf (+.png) | fig_compact.py `pexp_right` | 3e4e3cf1 -> beab75b0 (png 6a523bde -> 2ab0f319) |
| 7 | zone_mainonly_compact.pdf (+.png) | fig_compact.py `zone` | 8e1ea32f -> 2dbc4e1d (png 2606befb -> 97441c3c) |
| (not in main) | pressure_exponent_compact.pdf | fig_compact.py `pexp` | 4dffc975 -> f1fc34de |

Old versions are in git (HEAD).

## Fig. 3: t115_knee_jetA.png
- The original came from the 'Fig 1' block of `docs/analysis/reviewer_2026-12-15/t115_superheat.py`, which runs the
  whole analysis. The new `scripts/paper_figures/fig_t115_knee.py` redraws it at the same 13 x 4 in, 150 dpi (1950 x 600 px)
  with matplotlib defaults. Points, curves and the 449 K break come from `data/processed/matlab_figures/t115_knee_jetA_*.csv`.
- Bootstrap pitfall: `t115_knee_jetA_breakboot.csv` does NOT match the published histogram. The export called
  `knee_block` for Jet A only, but `main()` calls it for every fuel first, so the seeded RNG (seed 0) was at a different
  position. The script replays `main()`'s knee loop in order (B = 2000, ~35 s). Its histogram matches the old PNG
  (peak ~545 draws at 450 K). The MATLAB port `scripts/matlab_figures/fig_t115_knee_jetA.m` reads the mismatched CSV.
- 12 test days: tab10 reused colours (10-15 and 10-22 had the same colours as 2020-11-13 and 2021-04-01). Now
  each day gets its own marker (12 shapes, black edge), with colours sampled from cividis (0-0.9), so lightness goes
  dark (old) to light (recent).
- Legend: fontsize 6 in a 13 in figure printed at 6.75 in came out around 3 pt. The day legend is now a column to the
  right of the panels at 11.5 (~6 pt printed, markers x1.4). The fit legend stays upper left in the NOx panel at 11.
  The panels are narrower as a result (tight_layout rect to 0.885).
- Greyscale: all 12 days separable by shape; the fit lines are black solid/dashed. Pass.
- Caption: no colour mention. Optional: "Marker shape identifies the test day."

## Fig. 4: t164c_knee_compact.pdf (T215)
- Days: 10-15 `#0072B2` filled circles; 10-22 `#D55E00` open squares. Histogram line styles: 10-15 solid,
  10-22 dashed, pooled `#009E73` dotted. Legend: 2 columns, inside the panel with longer handles (the old
  3-column legend overlapped the y spine).
- T215: the script computes 444 K (`tb` of the t164 set, n = 33, `docs/analysis/reviewer_2026-12-16/t164c_knee_sweepdays.csv`).
  The text uses 443 K from `docs/analysis/reviewer_2026-12-16/t168_knee_diagnosis.md`, which has n = 34 (one more case
  with valid NOx). The t168 note says the two agree within the t164 bootstrap band (438-446 K). The label is overridden
  explicitly (`tb_label = {"2026-10-22": 443}`, commented, citing t168). Fit line, band and histogram are still the
  n = 33 fit, so the line's kink sits at 444 K under a 443 K label.
- Greyscale: days separable by marker fill and shape, histograms by line style. Pass.
- Caption: no colour mention, no change needed. Optional: "filled circles 10-15, open squares 10-22".

## Fig. 5: ei_phi_compact.pdf
- Fuel markers and fit line styles as above. Scatter size 5 -> 7 pt^2, so the shapes can be read.
  Open markers (outside the p4 band) keep the fuel shape.
- Greyscale: three fuels separable by shape and fit line style. The coloured slope text is lighter for HEFA but the
  fuel is named in the text. Pass.
- Caption: no colour mention. Optional: "Marker shape and line style identify the fuel (legend)."

## Fig. 6: pressure_exponent_right.pdf
- Jet A circles with a solid mean line; GS190 triangles with a dotted mean line. Bands unchanged (alpha 0.12).
- Data source unchanged: `data/processed/analysis/2026-12-09_pexp` (GS190 N = 3). See "Not done" below.
- Greyscale: pass.
- Caption change needed. "Colour indicates the fuel. The dashed line gives the fuel mean" should become something like
  "Marker and colour indicate the fuel. The horizontal line (solid Jet A, dotted GS190) gives the fuel mean and the
  band gives the formal uncertainty."

## Fig. 7: zone_mainonly_compact.pdf
- (a) The Okabe-Ito zone colours fall in two greyscale clusters, so white hatches were added: recirculation `////`,
  main near-stoich. bin `\\\\`, post flame core `xxxx`, film stream `....`. Legend patches carry the same hatches.
- (b) Baseline `#0072B2` up-triangles, solid. Two-mode `#D55E00` down-triangles, now dash-dot (was solid). Measured main-only: black
  circles. Both circuits heated: grey dashed open squares (unchanged). All lines also carry direct labels.
- Greyscale: (a) every zone that appears in the bars is separable by grey level or hatch. The 300 dpi check
  shows hatches clearly; they are fine at print size. (b) Pass.
- Caption: if it refers to the grey series in (b), "grey" still holds (open squares, dashed). Optional: "the hatched
  segments in (a) follow the legend" and "two-mode dash-dotted".

## Not done: switching the pressure-exponent source to 2026-12-20_pexp
Requested mid-task: point `pexp`/`pexp_right` at `data/processed/analysis/2026-12-20_pexp` (GS190 5 pairs) and
regenerate the supplement's `Figures/pressure_exponent.pdf` (layout of `figure()` in `scripts/run_pressure_exponent.py`).
The auto-mode classifier blocked the command, presumably because it changes the data in paper figures against the
original "no new data, no changed numbers" brief. No part of it was applied. Fig. 6 still shows the 2026-12-09 data
(GS190 N = 3, mean 0.4313); the 12-20 per_fuel.csv gives GS190 N = 5, 0.4278 +- 0.0464, and Jet A is unchanged at
0.5718 +- 0.0279. This needs the user's go-ahead.
