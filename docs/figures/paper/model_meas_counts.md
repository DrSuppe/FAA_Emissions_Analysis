# Model vs measurement: counts and statistics (Stage B run 2026-12-11_stageb)

Source: data/processed/calibration/2026-12-11_stageb/residuals_final.csv (model EI vs the measured EI of each case, U3 run 2026-12-08_0f94eda), sets as in calibration/targets.py SET_NAMES; membership from the `set` column (H-ERA overlaps CAL and H-T; 'unassigned' = off-level Jet A cases in no set). Built by scripts/paper_figures/fig_model_meas.py (figure, CSV) and an inline recomputation (this table).

Ratio = model / measured. Bias = mean ln(ratio); RMS = sqrt(mean ln(ratio)^2) (unweighted, not clipped, not the fit's sigma-normalised residual). Within factor 2 = |ln ratio| <= ln 2.

| set | obs | n | within factor 2 | median ratio | bias (mean ln) | RMS ln error | n outside factor 2 |
|---|---|---|---|---|---|---|---|
| CAL | NOx | 52 | 1.000 | 1.001 | +0.004 | 0.127 | 0 |
| CAL | CO | 52 | 0.942 | 0.869 | +0.019 | 0.343 | 3 |
| H-T | NOx | 19 | 1.000 | 0.861 | -0.154 | 0.162 | 0 |
| H-T | CO | 19 | 1.000 | 0.883 | -0.094 | 0.159 | 0 |
| H-HEFA | NOx | 38 | 1.000 | 1.042 | +0.054 | 0.164 | 0 |
| H-HEFA | CO | 38 | 0.947 | 0.931 | -0.104 | 0.208 | 2 |
| H-GS190 | NOx | 19 | 1.000 | 0.751 | -0.301 | 0.324 | 0 |
| H-GS190 | CO | 19 | 0.842 | 1.575 | +0.501 | 0.561 | 3 |
| H-PO | NOx | 16 | 0.562 | 1.538 | +0.484 | 0.589 | 7 |
| H-PO | CO | 16 | 0.000 | 6.653 | +1.932 | 1.961 | 16 |
| H-LEAN | NOx | 43 | 0.721 | 0.600 | -0.528 | 0.645 | 12 |
| H-LEAN | CO | 43 | 0.860 | 1.028 | +0.055 | 0.470 | 6 |
| H-P20 | NOx | 5 | 1.000 | 0.631 | -0.436 | 0.440 | 0 |
| H-P20 | CO | 5 | 0.800 | 1.403 | +0.397 | 0.539 | 1 |
| H-ERA | NOx | 71 | 1.000 | 0.991 | +0.011 | 0.164 | 0 |
| H-ERA | CO | 71 | 1.000 | 0.861 | -0.142 | 0.159 | 0 |
| unassigned | NOx | 27 | 0.519 | 1.993 | +0.585 | 0.677 | 13 |
| unassigned | CO | 27 | 0.222 | 7.810 | +1.624 | 1.883 | 21 |

holdout.csv cross-check: its n and frac_inside_factor2 columns (set 'all' rows) were compared with the table above by hand; its rms_r is the sigma-normalised, clipped fit residual and differs from the RMS ln error here.
