# T193: forward screen of competing element E3 (flame position), 2026-12-17

**Verdict: E3 is killed. It does not go into the competing-element fits.** No admissible lambda_b gives slope recovery
>= 50 % (quorumA_logic.md rule 1). Moving the exchange share b toward the main bank with fuel heating (b(589 K) 0.6/0.7/0.8,
the direction the spec's physics argues for) *lowers* the modelled NOx rise, from 26 % to 3 % of measured. Moving it the
other way (b(589 K) 0.3) adds about one point (26 -> 27 %). [High for this base, forward runs; Medium that a refit would not
change it, see Caveats]

## What was run
- Element (docs/specs/competing_elements.md sec. 2, E3): b(T_fm) = sigmoid(logit 0.5 + lambda_b (T_fm - 366 K)) is the share of
  the recirculation PSR outflow returned to the main bank (r_back_main, crn_stage_b.md 14.1). r_m is unchanged (0.0819).
- No code change. `r_back_main` is already a config override key (`calibration/overrides.py`), and the worker builds the config
  per case, so b was set per case from its main fuel temperature. src/ is untouched.
- Base: baseline network `crn_stage_b.yaml` at the 2026-12-11_stageb theta, kappa_d = 0, 10 cells, fit tolerances. This is the
  t184 `StageB` variant. lambda_b = 0 rows are reused from t184 (a sanity re-run of case 28 matches to 2e-8).
- Cases (t184): 11 cold (~366 K) as run, the same 11 with all three fuel temperatures at 589 K, 5 hot as run, budget 244/237/245.
  4 lambda_b values x 28 runs + 1 sanity = 113 case-runs, 2 workers, 0 failures, ~40-60 s per run.
- lambda_b values: b(589 K) = 0.6, 0.7, 0.8 (the requested range) plus 0.3. The spec says the NOx sign is open, so I added the
  opposite direction. All four are inside the spec's falsifier bracket b(589 K) in [0.1, 0.9].

## Scores (paired = cold case as run vs the same case at 589 K, everything else held)

| b(589 K) | lambda_b [1/K] | ln NOx slope /100 K (paired) | recovery vs +0.30 | d ln CO /100 K | CO falls | d ln CO/d ln NOx paired | as-run proxy | d(NO2/NOx) /100 K | rule 1 |
|---|---|---|---|---|---|---|---|---|---|
| 0.3 | -0.0038 | +0.082 | 27 % | -0.181 | yes | -2.34 | -3.1 | -0.0093 | fail |
| 0.5 (base) | 0 | +0.079 | 26 % | -0.173 | yes | -2.18 | -3.2 | -0.0091 | fail |
| 0.6 | +0.0018 | +0.065 | 22 % | -0.156 | yes | -2.35 | -4.2 | -0.0086 | fail |
| 0.7 | +0.0038 | +0.041 | 14 % | -0.132 | yes | -3.09 | -19 (ill-posed) | -0.0077 | fail |
| 0.8 | +0.0062 | +0.009 | 3 % | -0.102 | yes | +11.6 (NOx rise ~0) | +2.2 (NOx falls) | -0.0064 | fail |

Measured: ln NOx +0.30 per 100 K (t181 within-day); d ln CO/d ln NOx -0.79 [-1.45, -0.61] (as-run, within-day); NO2/NOx
-0.012 per 100 K.

- **Slope (paired def.):** mean over the 11 pairs of ln(EI_NOx,589 / EI_NOx,cold) / (589 K - T_cold) x 100 K. [Verified: runs]
- **CO/NOx:** the paired value is "from fuel temperature alone" (F65). It is not the number to set against measured -0.79.
  The as-run proxy (hot-set mean minus cold-set mean of ln CO over ln NOx, 5 vs 11 cases, no day structure) is closer to the
  comparable definition but is not the F65 within-day regression on 89 cases. It blows up when the NOx difference goes to zero
  (b 0.7, 0.8). [Low for the proxy] Either way, every setting is steeper than measured, and E3 never moves it into the band.
- **Lean CO:** skipped. All cases are in the phi 0.47-0.51 matched band, so the set has no lean case.
- **NO2/NOx:** falls at every setting (right sign). Its size shrinks as b(589 K) rises (-0.009 -> -0.006 vs -0.012 measured). [Verified: runs]
- **N2O:** not scored (DQ).
- **Rule 1 (slope >= 50 % with CO falling):** no setting passes. CO falls everywhere, but the best slope is 27 %.
  The other rule-1 tests (CO/NOx in band, main-only >= 70 %) were not needed and were not evaluated.

Budget cases (`e3_screen/e3_screen_budget.csv`): 245 (588 K) EI_NOx 15.03 at b 0.5 vs 14.67 / 13.92 at b 0.7 / 0.8, and 14.11
at b 0.3. Both directions lower NOx at 589 K a little. Case 244 (363 K, b ~ 0.5) is unchanged.

## Why E3 fails (mechanism)
The model's NOx response to b has its maximum near b ~ 0.3-0.5: both arms lower the 245 NOx. A temperature-dependent b can
therefore only subtract from, or add almost nothing to, the fuel-temperature NOx rise. [Medium: inferred from 4 points + base]
Extrapolating the 0.5 -> 0.3 step (+0.0035 per 100 K) to the spec bound b(589 K) 0.1 adds at most a few more points. 50 % needs
+0.07 per 100 K beyond the base. [Medium, extrapolation; not run]

## Caveats
- This is a forward screen at the baseline theta, not a refit. In a fit, S_366/S_589/L_e can re-adjust. But those are the same free
  parameters the base already has, and the base reaches 26 %. The element itself contributes between -23 and +1 points over its
  admissible range, so a refit cannot plausibly reach 50 % through lambda_b. [Medium]
- The base here is `crn_stage_b.yaml` (the t184 StageB variant, per the brief), not the spec's common base
  `crn_stage_b_lowfloor_rmfix_areafix.yaml`. The b response comes from the recirculation closed form, which the area fix does not
  touch. [Medium that the conclusion carries over]

## Files
- `e3_screen/e3_screen_runs.py` (runs), `e3_screen/e3_screen_runs.csv` / `.log` (113 rows)
- `e3_screen/e3_screen_analysis.py` -> `e3_screen/e3_screen_scores.csv` (table above), `e3_screen/e3_screen_budget.csv`
