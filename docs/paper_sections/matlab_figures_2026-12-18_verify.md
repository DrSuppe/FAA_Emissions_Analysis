# Verification of T214 MATLAB figures (2026-12-18)

Verdict: PASS with one fix applied (zone_mainonly tick labels) and one exporter defect to hand back (Fig 4 case set). All nine scripts run without error; the data in the figures match the Python originals except where the original PNG is stale (matrix) or the exporter selection differs (Fig 4).

## 1. Exporter
`.venv/bin/python scripts/matlab_figures/export_figure_data.py` from the repo root: exit 0, 2 min 30 s wall (105 s user). The d37a_zone path (docs/analysis/reviewer_2026-12-15/d37a_zone) works; all CSVs in data/processed/matlab_figures/ rewritten (e.g. ei_tfuel_points 155 rows, model_meas_points 252 rows).

## 2. Scripts (run one at a time with run_matlab_file, full paths)
All nine PASS: fig_t115_knee_jetA, fig_t164c_knee, fig_ei_phi, fig_pressure_exponent, fig_zone_mainonly, fig_closure, fig_matrix, fig_ei_tfuel, fig_model_meas. Only output was the harmless "Column headers ... modified" table warning. (fig_zone_mainonly also run 4 more times during the fix below.)

## 3. Side by side (MATLAB png vs Python png in docs/paper_ideal/Figures/)
- closure: data, panels, n labels (166/66/30), shaded 0.85-1.15 band, group separators match. Differences: panels touch with no gap, so the top panel's lowest y tick label "0.8" collides with the bottom panel's top tick label; heavier grid; y-limits top panel 0.8-1.2 vs about 0.78-1.16.
- matrix: panels and colours match, but legend n differs: MATLAB Jet A n=165, Python PNG n=161. The Python PNG is dated 2026-12-08 and predates the data now in emissions_cases/cases; the exporter uses the same selection code (S.load_measured, dropna, FUELS) as scripts/paper_figures/fig_matrix.py, so I judge the Python PNG stale (re-render it to confirm). The 4 extra Jet A points are at T about 295-305 K. Also MATLAB x-axis runs to 700 K (wasted), Python ends near 620 K.
- model_meas: matches (counts 52/19/38/19/16/43/5/33/27, 1:1, factor 2, +/-2 sigma_ln lines, point clouds). Differences: legend entry "off-level, in no set (n=27)" runs to the legend box edge; tick labels (5/10/20 vs 10/20) differ; lean markers are thin 'x'.
- zone_mainonly: panel (b) matches (all four curves, error bar on 603 K point, legend). Panel (a) matched in data but had a real bug, see fix below. After the fix the 7 bar labels read baseline/two-mode 363, 478, 588 K and baseline pilot only, as in the original. Remaining: (a) legend/axes sizes differ, tag letters (a)/(b) positions, Python has a smaller title font.
- ei_tfuel: matches (slopes 0.041 +/- 0.005, 0.006, 0.024, 0.004; same points). x-range 250-600 vs 280-610, NOx y 0-50 vs 3-48.
- t164c_knee (viewed after re-export): panels as the report says, see check 4.
- Not re-compared this time (already viewed in the report): t115, ei_phi, pressure_exponent.

### Fix recorded verbatim (scripts/matlab_figures/fig_zone_mainonly.m)
Bug: `sprintf('%s\n%s', ...)` inside XTickLabel is split at the newline, so each two-line label became two separate tick labels and only the first 7 of 14 showed, as "baseline, 363 K, two-mode, 363 K, baseline, 478 K, two-mode" (wrong labels on bars, last bar mislabelled "two-mode" instead of "baseline pilot only"). Nested cell labels and compose() strings were tried and also fail or split.
Old line 25:
`set(a, 'XTick', za.x, 'XTickLabel', arrayfun(@(i) sprintf('%s\n%s', za.network(i), za.label_t(i)), (1:n)', 'UniformOutput', false), 'FontSize',8, 'TickLabelInterpreter','none');`
New line 25:
`set(a, 'XTick', za.x, 'XTickLabel', repmat({''}, n, 1), 'FontSize',8, 'TickLabelInterpreter','none');`
Inserted after the `xlim(a, ...); ylim(a, ...)` line (so YLim is final):
`for i = 1:n, text(a, za.x(i), a.YLim(1), {char(za.network(i)); char(za.label_t(i))}, 'HorizontalAlignment','center', 'VerticalAlignment','top', 'FontSize',8, 'Clipping','off'); end  % multi-line labels via text(): a newline inside an XTickLabel entry is split into separate ticks`
Inserted immediately before the line `lg = legend(a, h, zl, 'Location','southoutside', ...)` (reserves room so the legend does not overlap the text labels):
`xlabel(a, {' ';' ';' '}, 'FontSize',8);  % blank lines reserve room under the text() tick labels so the southoutside legend does not overlap them`
Backup of the pre-fix script: /tmp/fig_zone_mainonly.m.bak.

## 4. Fig 4 break 443 K vs 444 K
MATLAB does NOT recompute anything. fig_t164c_knee.m reads `S.csv('t164c_knee_breaks')` (columns tb_k, tb_p16, tb_p84) and plots/labels from it; the hinge search is in the Python exporter (a copy of t164_co_lean_knee.py block (c)). The exported t164c_knee_breaks.csv says 443 (band 419-445), the 2026-12-16 stored CSV says 444 (438-446), so the difference is created in the exporter, not MATLAB. Not a RNG or grid difference: running the same hinge grid on the exported points gives RSS 0.41492 at 443 K vs 0.41540 at 444 K (near tie).
Root cause: different case set. Exporter points for 2026-10-22 have 34 rows, the stored sweepdays CSV has n=33 (10-15 matches: 27 = 27). Extra case is 623 (T 307.95 K, EI_NOx 11.06). Original takes `mode` from calibration/2026-12-11_stageb/model_final.csv via a left merge, so cases without a model row (including 623) have mode NaN and drop out at `d["mode"] == "pilot_and_main"`; the exporter takes `mode` from emissions_cases.csv, where 623 is pilot_and_main. (10 cases differ this way: 5, 6, 7, 8, 295, 297, 449, 615, 623, 641; only 623 lands in the sweep sets.) Fig 4 in MATLAB therefore plots 34 points on 10-22 and the pooled bootstrap also uses it.
Recommended exporter fix (not made, Python is out of scope): in fig_t164c, take `mode` from model_final.csv of 2026-12-11_stageb (inner join on case) as the original does, or state in the paper which selection is wanted. The user decision: which is right, 33 (as the reviewer analysis and any numbers in the text) or 34. The MATLAB script needs no change.

## 5. make_all_faa.m
clearvars line `clearvars -except names failed k here;` is correct (keeps the loop state; `S` etc. are rebuilt per script; `close all` before it). Not run end to end, as instructed. Shadowing is real: /Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/LNG/matlab/afrl_figures/make_all_faa.m exists. In the current session `which -all make_all` finds only the FAA one (the folder is on the path via addpath/cwd), so it depends on which folder is on the path first. Recommend renaming to make_all_faa.m (and updating the report's How-to-run line); the LNG one should get a similar rename on its side.

## Remaining differences / open
- Fig 4 case set (check 4), decision needed.
- matrix.png and closure.png Python originals are dated 2026-12-08; re-render before the final side-by-side for the paper.
- closure: tick label collision between the stacked panels, wide gridlines.
- Style-only: fonts, marker glyphs, axis limits, legend layout.
