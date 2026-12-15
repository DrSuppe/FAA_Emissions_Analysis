# T145: circuit-decoupled fuel heating, the mechanism test

2026-12-15. Scripts: `t145_circuit_decoupled.py` (data, figure, model-vs-measured tables) and `t145_runs.py` (20 frozen-network
evaluations, 2 workers, 10 cells, rtol 1e-7 / atol 1e-12). Measured EI from
`data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv`, joined on case. Outputs: `t145_gs190_series.csv`,
`t145_per_day_regression.csv`, `t145_pooled_regression.csv`, `t145_per_day_curvature.csv`, `t145_model_runs.csv`,
`t145_model_vs_measured.csv`, `t145_model_rise.csv`, `t145_gs190_main_only.png`, logs `t145_*.log`.

## Bottom line

1. **Heating only the main circuit is enough to raise NOx.** On GS190 (2022-08-12, phi 0.52, P3 142 psia), the main fuel went from 366 K to 603 K while the pilots stayed at 310-345 K, and EI_NOx rose from 14.86 to 20.36 g/kg (+5.50). [Verified, data]
   Between 427 K and 603 K, where T3 and the pilot temperatures are both flat, the slope is 0.0136 ± 0.0008 g/kg/K. The both-circuits-heated GS190 cases at the same phi and P3 give 0.0139 g/kg/K over 486 → 589 K. So in that range, heating the main alone reproduces the whole fuel-temperature slope. [Verified, data; n = 4 and n = 2 points]
2. **The within-day regressions on the partially decoupled days cannot tell main from pilot.** T_main and T_pilot correlate at 0.91-0.999 within each day. The nominal fits put most of the coefficient on T_pilot, but that is an artefact: adding a curvature term in T_main moves the effect back to the main. [Verified, computed]
3. **Only the two-mode network reproduces the main-only rise.** Over 427 → 603 K it predicts +1.71 g/kg (slope ratio 0.71). The baseline network predicts +0.20 (slope ratio 0.07). [Verified, computed]
4. **The model uses a separate fuel temperature for each circuit**, so this test does discriminate between the two networks. [Verified, code]

## 0. Does the model use per-circuit fuel temperatures? Yes

`case_inputs.py` (`build_case_inputs`, lines ~100-102) passes `t_fuel_main_k`, `t_fuel_pilot_primary_k` and
`t_fuel_pilot_secondary_k` separately. `network.py` (lines ~365-388) then builds a `t_fuel[section]` dict, and each section takes its own value for three things:
- the unmixedness S = S0 + S1 (T_fuel,section − 366 K);
- the sensible enthalpy of the fuel in the mix (`_section_phi_ext`, ctx `t_fuel`);
- the stoichiometric bin-D fraction f = kappa_d softplus(T_fuel_main − 366 K), which is computed only for the main section. [Verified, code]

There is no averaged fuel temperature anywhere, so main-only heating isolates the main-circuit terms of both networks.

A caveat on GS190: both networks run it on the Jet A mechanism as a proxy (`fuel_proxy_jet_a_mechanism` flag), and none of the cases evaluated here is in either calibration set (checked against `cal_case_ids`, 52 cases each). [Verified]

## 1. Data

### 1a. GS190 main-only series vs both heated

| case | date | T_main K | T_pilot K (fuel-mass-weighted) | T3 K | EI_NOx g/kg | EI_CO g/kg |
|---|---|---|---|---|---|---|
| 284 | 08-12 | 366.5 | 312 | 752 | 14.86 | 1.67 |
| 285 | 08-12 | 427.5 | 338 | 767 | 17.95 | 1.03 |
| 286 | 08-12 | 477.2 | 345 | 769 | 18.81 | 1.02 |
| 287 | 08-12 | 531.7 | 344 | 769 | 19.51 | 0.98 |
| 288 | 08-12 | 602.9 | 342 | 767 | 20.36 (drift flag, std 0.34) | 0.86 |
| 266 | 08-05 | 367.4 | 367 | 756 | 17.04 | 1.59 |
| 272 | 08-05 | 486.0 | 459 | 772 | 20.54 | 1.13 |
| 295 | 08-16 | 588.7 | 567 | 772 | 21.97 | 1.16 |

- **Main-only, 366 → 603 K:** EI_NOx rises 5.50 g/kg, i.e. 0.0233 g/kg/K two-point and 0.0216 ± 0.0048 OLS (0.12 %/K in ln). EI_CO falls from 1.67 to 0.86 g/kg. [Verified]
- **The first step (366 → 427 K, +3.09 g/kg) is confounded.** Over that step T3 rose 15 K (894 → 921 °F) and the pilots warmed 26 K. Only 285-288 are a clean main-only series: **+2.41 g/kg over 175 K, 0.0136 ± 0.0008 g/kg/K**. [Verified]
- **Both heated, 367 → 589 K** (three days pooled): +4.94 g/kg, 0.0223 g/kg/K. Over 486 → 589 K it is 0.0139 g/kg/K, the same as the clean main-only slope. [Verified; mixes days]
- **Level offset:** at 367 K, main-only case 284 sits 2.2 g/kg below both-heated case 266. That gap may be the 55 K colder pilots, the 4 K lower T3, or a day-to-day offset, and one pair cannot separate these. [Medium]
- **Comparison with Jet A (F13):** the matched-phi Jet A slope is 0.041 g/kg/K over the same range. GS190 is about half of that whether the pilots are heated or not, so the difference is a fuel or day effect, not a circuit effect. [Medium: different fuel and day; the 0.041 value is taken from F13, not recomputed here]

**Answer:** yes, main-only heating produces the rise. Above 427 K it produces the full both-heated slope. [High for 427-603 K, within one GS190 day]

### 1b. Partially decoupled days: within-day ln EI_NOx = a + b_m T_main + b_p T_pilot (+ c phi)

Model choices: main-on cases with T_main ≤ 585 K (above that, EI collapses on 2025-10-29 and 2025-11-10). T_pilot is the fuel-mass-weighted mean of the two pilot circuits. A phi term is included where phi spans more than 0.03. Coefficients are per K, with classical standard errors.

| day | fuel | n (plateaus) | corr(T_m,T_p) | VIF | b_main ± SE | b_pilot ± SE |
|---|---|---|---|---|---|---|
| 2021-05-12 | Jet A | 10 (3) | 0.999 | 2376 | −0.0158 ± 0.0112 | 0.0204 ± 0.0130 |
| 2025-09-30 | Jet A | 5 (5) | 0.997 | 143 | −0.0054 ± 0.0030 | 0.0095 ± 0.0028 |
| 2025-10-22 | Jet A | 8 (7) | 0.910 | 5.8 | 0.0013 ± 0.0013 | 0.0024 ± 0.0014 |
| 2025-10-29 | Jet A | 5 (5) | 0.974 | 19 | −0.0005 ± 0.0006 | 0.0028 ± 0.0011 |
| 2025-11-10 | HEFA | 12 (11) | 0.997 | 144 | −0.0002 ± 0.0025 | 0.0026 ± 0.0029 |
| 2025-11-12 | HEFA | 10 (3) | 0.994 | 300 | 0.0040 ± 0.0052 | −0.0019 ± 0.0056 |
| 2026-10-15 | Jet A | 27 (5) | 0.912 | 6.0 | 0.0011 ± 0.0001 | 0.0030 ± 0.0002 |
| 2026-10-22 | Jet A | 34 (11) | 0.991 | 56 | −0.0015 ± 0.0006 | 0.0051 ± 0.0008 |

- **Pooled Jet A** (four days with day fixed effects and phi, n = 74, within-day corr 0.96): b_main = 0.0004 ± 0.0003 and b_pilot = 0.0031 ± 0.0004 per K.
- **Pooled HEFA:** neither coefficient is resolved (corr 0.995).
- **Primary-pilot temperature instead of the weighted mean:** same picture, with larger standard errors. See `t145_per_day_regression.csv`.

**Why the nominal "pilot" answer cannot be trusted:**
- **Collinearity.** With corr ≥ 0.91 and VIF between 6 and 2400, the data identify the sum b_m + b_p (0.002-0.005 /K on every day) but not the split between the two. [Verified]
- **Pseudo-replication.** Repeat points on the same temperature plateau add rows but not information. On 2026-10-15, 27 cases sit on only 5 plateaus, so its small standard errors overstate the precision several-fold. [High]
- **Curvature masquerading as a pilot effect.** On these days the pilot temperature rises more slowly than the main at the hot end, so a linear T_pilot term can mimic the concavity of EI(T_main). Adding ((T_main − 450)/100)² as a regressor (`t145_per_day_curvature.csv`) changes the result:
  - 2026-10-22: b_main 0.0013 ± 0.0002, b_pilot 0.0011 ± 0.0002.
  - 2025-11-10: b_main 0.0038 ± 0.0007, b_pilot −0.0029 ± 0.0008.
  - 2025-10-22: neither coefficient is resolved.
  - The curvature term is significant on all four days tested.

  Which circuit gets the effect therefore depends on the functional form you assume, not on the data. [Verified, computed]

**What the data say about where the effect lives:** the only clean separation in the database is the GS190 main-only series. It shows the main circuit alone carries the fuel-temperature slope at 427-603 K. The partially decoupled days are consistent with that once curvature is allowed, but they cannot exclude a pilot contribution of similar size. [High for "the main carries a real effect"; Low for any main/pilot partition from the partial days]

## 2. Frozen-network predictions

Networks and parameters:
- **Baseline:** Stage B theta (`2026-12-11_stageb`) on `crn_stage_b.yaml`, with r_m = 0.0819 taken from theta and kappa_d = 0.
- **Two-mode:** theta of `2026-12-14_stageb_e1_rmfix` (kappa_d = 4.90e-4 /K) on `crn_stage_b_lowfloor_rmfix.yaml`, with r_m held at 0.0819.

| case | T_main K | measured | baseline | two-mode |
|---|---|---|---|---|
| 284 | 366.5 | 14.86 | 13.52 | 13.35 |
| 285 | 427.5 | 17.95 | 14.80 | 15.13 |
| 286 | 477.2 | 18.81 | 14.98 | 15.74 |
| 287 | 531.7 | 19.51 | 15.02 | 16.23 |
| 288 | 602.9 | 20.36 | 15.00 | 16.84 |
| 646 | 485.7 | 19.43 | 16.90 | 18.30 |
| 650 | 502.1 | 19.77 | 17.01 | 18.59 |
| 651 | 546.7 | 20.79 | 17.57 | 19.78 |
| 653 | 558.0 | 20.93 | 17.64 | 19.96 |
| 655 | 566.8 | 21.13 | 17.69 | 20.11 |

Rise over each series (g/kg), with the OLS slope ratio model/measured in brackets:

| series | measured | baseline | two-mode |
|---|---|---|---|
| GS190 284-288 (366 → 603 K) | 5.50 | 1.47 (0.25) | 3.49 (0.64) |
| GS190 285-288 (427 → 603 K, clean main-only) | 2.41 | 0.20 (0.07) | 1.71 (0.71) |
| Jet A 2026-10-22 646-655 (486 → 567 K, pilots 454 → 506 K) | 1.70 | 0.79 (0.49) | 1.81 (1.11) |

**Reading the results:**
- **Baseline above 427 K.** The baseline is flat once the pilots stop warming (+0.20 g/kg over 175 K of main heating). Its only response to fuel temperature comes through S(T_fuel) in the pilot sections, plus a small main-section term that saturates. It cannot produce a main-only rise. [Verified, computed]
- **Baseline 284 → 285 step.** Most of the baseline's +1.28 in this step comes from the T3 and pilot changes. That fact is a useful model-based estimate of the confound in the measured +3.09 step. [Medium: model-dependent]
- **Two-mode network.** Its main-only rise comes from the bin-D term acting on T_main, and it recovers 71 % of the clean slope. On the Jet A decoupled cases it matches the measured rise (ratio 1.1) and lands within 1.0-1.3 g/kg of the measured level. [Verified, computed]
- **Absolute level on GS190.** Both networks sit 3-4 g/kg low on GS190. These cases are held out and run on the Jet A proxy mechanism, so the level offset is a fuel and mechanism issue, not part of this test. [Medium]

## 3. Paper paragraph (draft, plain prose)

> Because the main and pilot circuits have separate fuel heaters, the database contains a direct test of which circuit carries the fuel-temperature effect. On one GS190 test day the main-circuit fuel was heated in steps from 366 K to 603 K at an overall equivalence ratio of 0.52, while both pilot circuits stayed between 310 and 345 K. NOx rose by 5.5 g/kg over the series. Above 427 K, where the inlet air temperature and the pilot fuel temperatures were constant, the slope was 0.014 g/kg/K. That matches the slope measured at the same condition with all circuits heated, so main-circuit heating alone accounts for the full response there. On days where the pilot fuel was only partly decoupled from the main, the two temperatures remained too strongly correlated (r ≥ 0.91) to split the effect between circuits. A calibration-frozen network in which main-fuel temperature raises only the mixedness of the main bank predicts almost no NOx change for main-only heating (7 % of the measured slope). The network in which a temperature-dependent fraction of the main fuel burns near stoichiometric recovers 71 % of the measured slope on the held-out GS190 series, and the full rise on the held-out Jet A cases.

(The 0.014 slope rests on four points from a single day. Keep "accounts for the full response there" restricted to 427-603 K.)

## 4. What a new test day needs

A Jet A main-only series at phi 0.49 (config 8, P3 ~148 psia), designed as follows:

- **Fuel temperatures.** Hold both pilots at ~310 K. Step the main through 310 / 370 / 430 / 490 / 550 / 590 K with at least 3 repeats per plateau, and randomize or reverse the step order to break the time trend.
- **Mirror leg.** Run a pilot-only-heated leg on the same day (main at 310 K, pilots stepped to ~500 K), so the pilot coefficient is identified directly rather than by regression.
- **Logging.** Log T3 (held within ±3 K), P3, and the per-circuit fuel manifold and heater pressures, because the GS190 first step shows how a T3 drift confounds the step. Log dynamic pressure as well, so the high-temperature knee can be checked against instability.
- **Benchmark.** Bracket the series with a both-heated point at 490 K and 590 K, so the main-only slope can be compared directly with the 0.041 g/kg/K Jet A matched-phi slope. [High that this design separates the circuits; feasibility of holding the pilots cold with the main at 590 K is for the rig team]

## Notes

- **EI source.** The EI values used here come from the emissions run file. They differ slightly from the copy in `cases.csv`: case 646 is 19.43 g/kg here vs 19.08 g/kg in `cases.csv`. This does not change any conclusion, but the two copies should be reconciled.
- **Case 288.** It carries `drift_flag = True` (EI_NOx std 0.34 g/kg). Dropping it gives a 427 → 532 K slope of 0.0149 g/kg/K (OLS on 285-287), so the result does not depend on it. [Verified, computed from the table above]
