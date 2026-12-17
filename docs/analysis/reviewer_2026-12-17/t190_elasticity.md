# T190 Reconciling d ln CO / d ln NOx: as-run (t181) vs paired (t184), 2026-12-17

Script `t190_elasticity.py` (stored data only, no model runs), output `t190_elasticity.csv`. The extra covariate regressions are a scratch diagnostic whose numbers are quoted below (they are not in the csv). Inputs: `model_final.csv` of 2026-12-14_stageb_e1_rmfix (two-mode) and 2026-12-11_stageb (baseline); `t184_sensible_runs.csv`, `t184_counterfactual_runs.csv`.

## 1. Both numbers reproduce

| Network | t181 as-run, 89 cases, pooled within-day slope ratio | t184 paired, 11 cold cases re-run at 589 K, mean of per-case ratios |
|---|---|---|
| two-mode (e1_rmfix) | -1.843 (t181: -1.84) | -0.807 (t184: -0.81) |
| baseline | -2.997 (87 cases present in the model file; t181: -3.0) | -2.176 (t184: -2.2) |

Measured, same as-run definition: -0.79 [-1.45, -0.61].

## 2. Why they differ

Different definition and different experiment, not just a different population.

| Quantity (two-mode) | value | note |
|---|---|---|
| A as-run, 89 cases, within-day (t181) | -1.84 | slope ln CO -0.262, slope ln NOx +0.142 per 100 K |
| C as-run, only the 11 paired cold cases (10 usable, 4 days with n>=2) | -1.88 | **population is not the cause**: same steepness as the 89 |
| B as-run, the 18 t184 cases (16 usable, 8 days) | -2.23 | |
| D paired, mean of per-case ratios of ln endpoint changes (t184) | -0.807 | ln NOx +0.32, ln CO -0.256 over 222 K, i.e. -0.115 per 100 K |
| E paired, ratio of mean ln changes | -0.818 | **averaging convention is not the cause** |
| E2 paired, least squares through origin | -0.830 | |
| F as-run 89, endpoint bins 290-340 K vs 560-620 K | -1.38 | endpoint definition on as-run data |

Baseline: A -3.00, B -3.48, C -1.97 (10 cases, 4 days, noisy), D -2.18, E -2.19, F -2.67.

Where the gap sits [Medium-High]: the NOx response agrees (as-run +0.142 vs paired +0.144 per 100 K, from ln 1.378 / 2.22). The CO response does not: as-run -0.26 vs paired -0.115 per 100 K, about 2.3x. So the as-run slope is steeper because ln CO falls faster in the as-run data than fuel temperature alone makes it fall.

Day-specific inputs, checked on the 89 as-run cases (two-mode):
- Phi, air flow and pilot fraction do not drift with fuel temperature within a day: within-day slope of ln phi is +0.004 per 100 K, pilot fraction +0.001, x_water 0. Controlling for them leaves the ratio at -1.78 (phi) and -1.91 (phi and pilot fraction). Cold-vs-hot means differ by under 0.3 % in phi and air (0.0338 vs 0.0339; 0.591 vs 0.588 kg/s). So "phi or air differences" is **not** the explanation.
- The inputs that do move with fuel temperature within a day are T3 (+2.1 K per 100 K) and the film temperature (+5.5 K per 100 K, corr 0.56 with fuel T). Adding T3, humidity, ambient T leaves -1.73; adding film T and film flow as well drops the CO slope to -0.12 and the ratio to -1.05. So most of the excess CO fall is attributable to the film inputs that co-vary with fuel temperature in the as-run data. The paired runs hold them at their as-run values. [Medium: film T and fuel T are correlated (0.56) and n=89 over 9 days, so this is attribution by regression, not a clean experiment.]
- Nonlinearity also contributes: as-run within-day slopes are strongly T-dependent, ratio -3.0 for 290-450 K (62 cases) and +0.15 for 450-620 K (24 cases, CO flat). The paired run is one chord from 366 K to 589 K, so it averages both regimes. The pooled as-run slope is weighted toward where most cases are (cold half).
- The paired definition cannot be applied to the 78 other cases: no counterfactual run exists for them (cold or hot partner). That needs new runs (one per case, about 25 s each in the 12-16 logs) and was not done.

Which is the like-for-like comparison with the measurement: the measured -0.79 is an as-run within-day slope. The two-mode as-run counterpart is -1.84 [-2.5, -1.5], CI excludes -0.79. The paired -0.81 is a model-only experiment with no measured counterpart (the measurement cannot hold film temperature and day fixed).

## 3. What the paper may say

Do not write "only the two-mode fit hits the measured ratio" without qualification. As-run, no network hits it: baseline -3.0, two-mode -1.84, measured -0.79. Supported wording:

> Scored on the measured cases with the same within-day regression, the two-mode network gives d ln CO / d ln NOx = -1.8 (95 % interval -2.5 to -1.5) against -0.79 (-1.45 to -0.61) measured, and the baseline gives -3.0. The two-mode network is therefore much closer than the baseline but still about twice too steep. Raising only the fuel temperature of the eleven coldest cases to 589 K, with every other input unchanged, gives -0.81 for the two-mode network and -2.2 for the baseline, so the coupling it produces from fuel temperature alone matches the measured ratio. The steeper as-run value comes mainly from the CO falling faster across the data than fuel temperature alone explains.

The last sentence is a [Medium] attribution (film inputs, regression-based). If the paper does not want that claim, delete it and keep the first two sentences. The phrase "the two-mode network's CO/NOx coupling" may refer to -0.81 only if "fuel temperature alone, paired runs" is stated next to it, and -1.84 is the number to quote against the measured -0.79.

## 4. Baseline

-3.0 (as-run) vs -2.2 (paired). Same pattern but weaker: NOx slope +0.080 per 100 K as-run; paired ln NOx rise is smaller. The baseline is steep in both definitions because its NOx rise is small (+0.08 vs +0.14 per 100 K two-mode, measured +0.30), so the ratio is large whichever way it is formed. Ordering of networks is the same under both definitions (baseline steeper than two-mode by 2.2/0.81 = 2.7x paired, 3.0/1.84 = 1.6x as-run).
