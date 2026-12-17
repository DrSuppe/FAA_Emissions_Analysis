# T194: UHC lean-end slope, CO/NOx coupling by phi band, premise truth table (2026-12-17)

Scripts: `t194_stats.py` (items 1-2; stored data `emissions_cases.csv` 2026-12-08_0f94eda joined to `cases.csv`), `scripts/mechanism_truth_table.py` with `premises.yaml` (item 3). No runs, no commits. Selection as in T191: Jet A, pilot_and_main, P4 0.5-1.5 MPa (the 1 MPa set), days with >= 2 cases in the band, day-offset dummies (pooled within-day OLS), day bootstrap B = 2000, seed 0. Slopes per 100 K. CSVs: `t194_band_coupling.csv`, `t194_uhc_slopes.csv`; raw print `t194_stats_output.txt`; figure `t194_band_slopes.png`.

## 1. UHC lean-end slope

| band | cut | n / days | slope of ln EI_UHC per 100 K | 95 % day bootstrap |
|---|---|---|---|---|
| phi < 0.42 | EI_UHC > 0 (3 of 21 cases dropped) | 18 / 4 | -0.30 | [-0.67, -0.04] |
| phi < 0.42 | EI_UHC > 0.05 g/kg | 16 / 4 | -0.27 | [-0.67, +0.32] |
| phi < 0.42 | EI_UHC > 0.10 g/kg | 9 / 3 | -0.46 | [-14, -0.41] (degenerate) |
| phi < 0.42 | linear, all 21 cases incl. negatives, g/kg per 100 K | 21 / 4 | -0.076 | [-0.154, +0.013] |
| 0.47-0.51 | EI_UHC > 0 (12 of 89 dropped) | 77 / 8 | -0.04 | [-0.45, +0.24] |
| 0.47-0.51 | EI_UHC > 0.05 g/kg | 30 / 4 | -0.02 | [-0.11, +0.18] |
| 0.47-0.51 | linear, all 89, g/kg per 100 K | 89 / 9 | +0.005 | [-0.009, +0.030] |

Levels: median EI_UHC 0.099 g/kg (3.1 ppm wet) at lean, 0.037 g/kg (1.5 ppm wet) in the matched band [Verified: computed].

**Detection-floor caveat.** The multigas spec note (`docs/data/mks_multigas_2030_specs.md`) gives detection limits for NO (3.6 ppm), NO2 (0.4 ppm) and CO (1.2 ppm) at 1 Hz but no UHC limit [Verified: grep]. T164 notes that measured EI_UHC scatters around zero with negative entries, and F57 says the R4 UHC column is not like-for-like. Here 12 of 89 matched cases and 3 of 21 lean cases are <= 0, and the matched-band median (1.5 ppm) is at the CO limit scale, so the matched band is floor-limited and its "flat" is really "no resolvable change". Log slopes need positive values, which drops the lowest points; those are mostly hot, so the log fall at lean is, if anything, understated, but the choice of cut moves the interval (above). The floor-free linear slope at lean is -0.076 g/kg per 100 K, i.e. about -75 % of the median level, and its interval touches zero.

**Result.** Lean UHC falls, ln slope -0.30 [-0.67, -0.04] (matches the memo's -0.31), but this holds only for the EI > 0 cut, on 4 days, and the linear and floor-cut variants include zero. Claim confidence: sign fall [Low-Medium]; size [Low]. The matched band is consistent with flat [Low: floor].

Paper sentences. (a) Unburnt hydrocarbons at the lean end (phi below 0.42) fall with fuel temperature, with a log slope of -0.30 per 100 K (95 % day-bootstrap interval -0.67 to -0.04, 18 cases on four days). (b) The result depends on excluding non-positive readings, and a linear fit that keeps them has an interval that includes zero, because no detection limit for unburnt hydrocarbons is documented for this instrument. (c) At the matched phi of 0.47-0.51 the emission index sits near zero and no change can be resolved.

## 2. CO/NOx coupling by phi band (Jet A, 1 MPa)

Coupling = (ln CO slope)/(ln NOx slope), both within-day against fuel temperature, each interval from the same day resample. "Direct" = within-day regression of ln CO on ln NOx across cases (also shown, because it mixes in phi and noise variation).

| phi band | n / days | ln NOx per 100 K | ln CO per 100 K | coupling (ratio) | direct d ln CO / d ln NOx |
|---|---|---|---|---|---|
| 0.51-0.60 | 8 / 2 | 0.41 [0.40, 0.88] | -0.13 [-3.2, -0.07] | -0.32 [-3.7, -0.19] | -0.54 [-3.7, -0.27] |
| 0.47-0.51 | 89 / 9 | 0.29 [0.21, 0.36] | -0.24 [-0.41, -0.16] | -0.83 [-1.63, -0.65] | -0.87 [-1.74, -0.70] |
| 0.42-0.47 | 12 / 5 | 0.17 [-4.6, 0.23] | -0.03 [-0.10, +11.9] | -0.20 [-2.6, +2.0] | -2.27 [-3.4, -0.93] |
| < 0.42 | 21 / 4 | 0.20 [0.15, 0.31] | -0.25 [-0.48, +0.14] | -1.23 [-1.57, +0.91] | -2.11 [-2.57, -2.00] |

Reading. [Verified: computed] numbers; interpretation [Low-Medium].
- Matched band reproduces the earlier -0.79 [-1.45, -0.61] to within the population difference (-0.83 [-1.63, -0.65]).
- The rich (0.51-0.60, 2 days) and 0.42-0.47 (5 days, 12 cases) bands have degenerate bootstrap intervals (a resample of 2 days can contain one day twice, or none with T spread); treat them as no information beyond the sign.
- **The memo's claim "the steepening comes from CO while the NOx response holds" is not supported as stated.** The ln CO slope at lean (-0.25 [-0.48, +0.14]) is the same as at the matched band (-0.24 [-0.41, -0.16]); what changes is the ln NOx slope (0.20 vs 0.29) and the interval, which at lean includes both. The lean coupling -1.23 has an interval that spans zero. The steeper coupling in the direct regression (-2.1) reflects CO moving with NOx across cases at fixed T, not the fuel-temperature response (its tiny interval is an artefact of 4 days).
- What does hold: the ln NOx response persists at lean (lower bound 0.15 > 0), so the NOx response does not collapse where the pilot zone runs lean. The matched-band coupling is firm; the lean coupling is "at least as steep, undetermined".
- Consistency with T191: its within-day band slopes are 0.206 (< 0.40), 0.245, 0.289 [0.213, 0.356] and 0.409; mine at 0.20 (< 0.42), 0.29 and 0.41 agree within 0.03 (band edges differ). T191 concludes the phi dependence of the NOx slope is undetermined (interaction +0.003 [-0.058, +0.072]); this analysis agrees: the lean NOx slope is positive and sits at 0.7 of the matched slope with overlapping intervals, so neither "grows toward lean" nor "collapses" is shown.

Paper sentences. (a) Within days, the log NOx emission index rises with fuel temperature at all equivalence ratios resolved, by 0.29 per 100 K at phi 0.47-0.51 (interval 0.21 to 0.36) and 0.20 per 100 K below phi 0.42 (0.15 to 0.31). (b) The ratio of the CO and NOx responses is -0.83 (-1.63 to -0.65) at phi 0.47-0.51 and at least as large in magnitude, but statistically undetermined, below phi 0.42 (-1.2, interval -1.6 to +0.9). (c) The CO response per 100 K is the same at lean and matched phi (-0.25 and -0.24), so any steepening of the coupling toward lean rests on a smaller NOx slope and on four days of data, not on a demonstrated faster CO fall.

![bands](t194_band_slopes.png)

## 3. Premise -> rule -> conclusion truth table

`premises.yaml` holds P0-P14 and the auxiliaries A1-A5, AN as booleans with confidence tags; `scripts/mechanism_truth_table.py` encodes the exclusion rules (derivations D0-D8 of the logic note). P11 (slope grows toward lean) is set to undetermined (false) per T191 and is used by no rule. P8, P10, P11, P13, A4, A5 are not used by any rule (they constrain nothing that is currently eliminated). AN (trust in network N2O) defaults false, so N2O does not count against pockets (the Duhem-Quine point of the logic note); `--flip AN` shows what changes if it is trusted. M3 and M6 are reported OPEN (no rule can exclude them), not SURVIVES.

Run: `.venv/bin/python scripts/mechanism_truth_table.py [--flip P12 --hefa-shift 22]`. Output of the baseline run:

```
Premises (value, confidence)
  P0   True   [Medium-High] Rise is a fuel-temperature effect, not drift of T3, phi, P4 or closure step
  P1   True   [Verified] At fixed phi EI_NOx rises with T_fuel by 44-69 % over 366-589 K
  P2   True   [High] Response is concave (line rejected within sweep days)
  P3   True   [Medium] Linear in 1/T is the best one-parameter shape; density/momentum, SMD, p_v-linear fit worse
  P4   True   [High] Sensible heat through flame temperature gives at most +29 % thermal NO
  P5   True   [Medium] CO falls with T_fuel at phi 0.49 (verified) and at least as fast at the lean end (medium)
  P6   True   [Verified] Added NOx is almost all NO; NO2/NOx falls
  P7   True   [Low-Medium] FTIR N2O falls with T_fuel (indicative; half tied to CO)
  P8   True   [Verified] d ln CO / d ln NOx = -0.79 [-1.45, -0.61] at the matched band
  P9   True   [Medium] Main-only heating reproduces the both-heated slope above 427 K
  P10  True   [Medium] Pilot-only flame responds at most about a quarter as strongly
  P11  False  [Undetermined] phi x T: slope grows toward lean. T191: undetermined over 12 Jet A days (d +0.003 [-0.058, +0.072] per 0.1 phi per 100 K); no rule uses it
  P12  False  [Low] Fuel contrast is informative (HEFA/GS190 resolve a shift); currently silent
  P13  True   [Medium] n = 0.5-0.6 at 589 K; n(366 K) absent
  P14  True   [High] CO rises steeply as phi falls; efficiency < 99.8 % at every phi <= 0.41
  A1   True   [High] Equilibrium thermochemistry + Zeldovich (convex in flame T)
  A2   True   [Medium] Global CO-phi relation holds locally for a lean main sub-stream
  A3   True   [Medium] GS190 main-only result transfers to Jet A
  A4   True   [Low-Medium] Isolated pilot flame represents the pilot zone
  A5   True   [Medium] NO increment is thermal
  AN   False  [Low] Network N2O chemistry is trustworthy (skeletal, no NNH, no sampling line); default untrusted per Duhem-Quine

Mechanisms
  EXCLUDED M0 artefact (drift)                                  P0: slope survives T3/phi/P4/closure controls
  EXCLUDED M1 sensible heat only                                A1+P4+P1: rise >= 44 % exceeds the <= 29 % bound
  EXCLUDED M2 pilot zone, pilot fuel T                          A3+P9: main-only heating gives the full slope above ~430 K
  OPEN     M3 main fuel diverted into pilot zone                untested (CO prediction from network only)
  EXCLUDED M4 near-stoich pockets, rest unchanged (as built)    A2+P14+P5: leaner remainder raises lean CO, measured falls
  SURVIVES M4' pockets + better burnout                         no contradiction
  SURVIVES M5 flame position / residence                        no contradiction
  OPEN     M6 dynamics change (825 Hz)                          silent (no fast pressure record)
  SURVIVES Q1 atomisation (ln nu ~ 1/T)                         no contradiction
  SURVIVES Q2 volatility (ln p_v ~ 1/T)                         no contradiction
  EXCLUDED Q3 placement by density/momentum                     P2+P3: not linear, and density/momentum fit 15-37 AICc worse

Survivors (incl. open): M3, M4', M5, M6, Q1, Q2
Excluded: M0, M1, M2, M4, Q3
```

Example flips [Verified: run]: `--flip P9 --flip P5` revives M2 and M4 and eliminates M4' and M5 (CO no longer falling); `--flip P12 --hefa-shift 22` removes Q1 and leaves Q2.

Paper sentences. (a) Of the candidate explanations, a measurement artefact, sensible heat alone, a pilot-fuel-only effect, as-built near-stoichiometric pockets and density-driven placement are each contradicted by at least one measured result. (b) What survives is pockets with better burnout of the remainder, or a shift of the flame position and residence, with either atomisation or volatility as the fuel property. (c) Two further explanations, main fuel diverted into the pilot zone and a change in combustor dynamics, are untested rather than refuted.
