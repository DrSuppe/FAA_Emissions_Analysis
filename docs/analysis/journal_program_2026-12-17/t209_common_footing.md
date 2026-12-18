# T209 Alternatives screened, on common footing (2026-12-18)

For the "alternatives screened" table (board r2, `docs/paper_sections/paper_review_2026-12-17_d45_board_r2.md` item 1) and the
day-split clause (item 3). Folder `t209_common_footing/`: `t209_runs.py` (runs, 212 new + 28 reused rows -> `t209_runs.csv`, log
`t209_runs.log`), `t209_analysis.py` (-> `t209_table.csv`, `t209_analysis.txt`), `t209_day_split.py` (-> `t209_day_split.csv`,
`t209_day_split_cases.csv`, `t209_day_split.txt`). Forward evaluations only, no fits, no src/ changes.

## Common footing
- Network: areafix (`configs/crn_stage_b_lowfloor_rmfix_areafix.yaml`, element variants `..._e2`, `_m3`, `_m3_postflame`, `_e6`,
  `_smain`; E6 recirc feed = `_e6` with `e6_interface.feed: recirc_outflow`; E3 = base with `r_back_main` = b(T_fm) per case,
  sigmoid through b(366) 0.5, as `e3_screen_runs.py`). 10 cells, rtol 1e-7, atol 1e-12.
- Theta: run `2026-12-14_stageb_e1_rmfix` (S_366 0.1573, S_589 0.0362, L_e 0.696); kappa_d 0 except the two-mode row (4.90e-4 /K).
  The baseline row is therefore the E1-rmfix theta with the bin switched off, not the 2026-12-11 Stage B fit.
- Cases: the 11 t184 cold cases (28, 29, 244, 429, 452, 555, 558, 561, 631, 633, 635) as run and with all three fuel circuits at
  589 K (paired); lean pair = case 14 as run (366 K, phi 0.39) and at 589 K.
- Reused rows (28, same config/theta/case/temperature): base, E2 0.01, M3 film 0.01, M3 post-flame 0.1, E6 pilot 0.03, E6 recirc
  0.03, S_main 0.25 from `e6_smain_screen/`, `m3_screen/`, `k6_screen/`. Two reused rows were re-run at tip 9418a09 and match to
  the printed digits (baseline 28; M3 film 14 at 589 K). 240 rows, 0 errors, max |element-C closure| 3.6e-7 [Verified: runs].

## Table
Paired = geometric mean over the 11 cases of EI(589 K)/EI(as run), range in brackets. Share = ln(model)/ln(1.49).
Measured: paired NOx 1.49 and CO 0.62 are the pooled bin means 340-390 -> 560-620 K (t184 / F60; not a paired measurement);
lean CO about 0.65 and lean NOx 1.35-1.43 are the three same-day pairs of 2021-05-12 (F77).

| element | setting | paired NOx (1.49) | share of ln rise | paired CO (0.62) | lean-pair CO (~0.65) | lean-pair NOx (1.35-1.43) | status |
|---|---|---|---|---|---|---|---|
| Baseline (kappa_d 0) | S(T) only | 1.260 (1.22-1.29) | 0.58 | 0.616 (0.42-0.69) | 0.930 | 1.007 | fitted |
| Two-mode bin E1 | kappa_d 4.9e-4 /K, f(589) 0.11 | 1.391 (1.34-1.44) | 0.83 | 0.753 (0.55-0.83) | 1.550 | 1.246 | fitted |
| Sensible heat only | S_589 = S_366, kappa_d 0 | 1.105 (1.09-1.11) | 0.25 | 0.875 (0.84-0.89) | 0.991 | 1.127 | screened |
| Flame position b(T) E3 | b(589) 0.3 | 1.235 (1.15-1.32) | 0.53 | 0.598 (0.43-0.66) | 1.237 | 0.727 | screened |
| Late burnout E2 (film sink) | g_366 0.01 | 1.267 (1.22-1.30) | 0.59 | 0.315 (0.29-0.33) | 0.807 | 1.011 | screened |
| Film-side draw M3 (film sink) | g_366 0.01 | 1.276 (1.23-1.31) | 0.61 | 0.318 (0.29-0.34) | 0.849 | 1.028 | screened |
| Film-side draw M3 (post-flame sink) | g_366 0.1 | 1.401 (1.35-1.44) | 0.84 | 0.452 (0.28-0.55) | 1.301 | 1.213 | screened |
| Interface fuel E6 (pilot feed) | h(589) 0.03 | 1.320 (1.23-1.46) | 0.70 | 0.854 (0.57-0.97) | 1.336 | 1.381 | screened |
| Interface fuel E6 (recirc feed) | h(589) 0.03 | 1.330 (1.29-1.42) | 0.72 | 0.775 (0.54-0.86) | 1.458 | 1.357 | screened |
| Main unmixedness S_main(T) | S_main(589)/S_366 0.25 | 1.260 (1.22-1.29) | 0.58 | 0.617 (0.42-0.69) | 0.941 | 1.007 | screened |

Reading [Verified: runs; interpretation High within this network]:
- No row reaches the measured 1.49; the highest are M3 post-flame 1.40 and the two-mode bin 1.39 (0.84 / 0.83 of the ln rise).
- The rows that add NO above the baseline's 1.26 are exactly those that burn a share of the main fuel near stoichiometric
  (two-mode bin, M3 post-flame via bin D, E6 at phi_I 1.0: 1.32-1.40). Sensible heat, b(T), E2, M3 film at 0.01 and S_main(T) stay
  at or below 1.28 (S_main(T) is inert for NOx: identical to the baseline to 3 decimals).
- Every NO-adding row raises lean-pair CO (1.30-1.55 against a measured fall to ~0.65). The film-sink rows (E2, M3 film) overshoot
  the paired CO fall (0.32 vs 0.62). b(T) at 0.3 lowers lean NOx (0.73) and raises lean CO (1.24).
- The baseline reproduces the paired CO (0.616 vs 0.62) and lowers lean CO only weakly (0.93), but leaves NOx at 58 % of the ln
  rise and has no lean NOx response (1.007 vs 1.35-1.43). E6 is the only row near the measured lean NOx, with lean CO wrong.
- Footing differences against the earlier screens: E3 here runs on the areafix network at the E1-rmfix theta (e3_screen.md used
  crn_stage_b at the 2026-12-11 theta); all screens previously used 1-3 cases, now all use the same 11 + lean pair.
- Caveat: "measured 1.49 / 0.62" are unpaired bin means; the model columns are paired. The t181 within-day slope gives a larger
  rise (t184 table A), so the gap to the measurement is if anything understated [Medium].

## Day split of the paper's delta chi2 (20-cell grid)
chi2 = sum of Huber rho over the 104 CAL residual elements (`calibration/objective.py huber_rho`, delta 2, sigma_fit = sqrt(sigma_ln^2
+ 0.2^2): NOx 0.2062, CO 0.2236) = 104 J. Recomputed from `model_final.csv` of `2026-12-11_stageb` and `2026-12-14_stageb_e1_rmfix`
against the measured EI: J 1.120640 and 1.053392, identical to `final_run.json` J_cal_20_cells; per-case rho identical to
`residuals_final.csv` [Verified: t209_day_split.txt].

- Total delta chi2 = 104 x 0.06725 = **6.99**. The paper's 7.1 is 104 x (1.121 - 1.053) from the rounded J values; quote 7.0.
- 11 days: per-day mean **0.64**, sd **1.70**, **t(10) = 1.24, p = 0.24** (two-sided).
- Largest day 2022-07-01 (5 cases): 5.22 = **75 %** of the total; without it 1.78, t(9) = 0.69. Four days are negative
  (2026-10-15 -1.36, 2025-10-22 -0.49, 2021-04-21 -0.38, 2025-10-07 -0.10).
- This replaces the 10-cell pair of F63/F75 (5.99, t 1.20, 79 %) so the paper carries one consistent set: delta chi2 7.0 on the
  20-cell grid, t(10) 1.24, p 0.24, one day 75 %.

## Sentences for the paper
Of the elements screened in this network on one footing (same theta, same 11 paired cases and lean pair), only those that burn a
share of the main fuel near stoichiometric add NO above the baseline, and the best of them reaches 1.40 against the measured 1.49
[Verified: runs; measured basis unpaired, Medium]. Each of them raises the lean-pair CO by 30-55 % where the measurement falls by
about 35 % [Verified: runs; measurement one day of pairs, Medium]. Sensible heat alone, a shift in flame position, late burnout
into the film and a narrowing of the main-bank unmixedness leave the NOx rise at or below the baseline's 1.26 or move the paired
CO far past the measured fall [Verified: runs]. No screened element reproduces the full signature [High within this network].
The bin's improvement of the calibration fit (delta chi2 7.0 on 104 residuals) is not significant at the day level, t(10) = 1.24,
p = 0.24, with one test day carrying 75 % of it [Verified: computation].
