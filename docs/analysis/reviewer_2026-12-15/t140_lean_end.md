# T140: does the two-mode element move the lean branch?

Script: `t140_lean_end.py` (table: `t140_lean_end.csv`). Jet A, `mode` = pilot_and_main. Model EI = `EI_NOx_model` in
`data/processed/calibration/2026-12-13_stageb_e1_lowS/model_final.csv` (two-mode) and `.../2026-12-11_stageb/model_final.csv` (baseline);
measured = `ei_nox_g_kg` and `phi_metered` from `emissions_cases.csv` (run 2026-12-08_0f94eda); T = `t_fuel_avg_k` from `cases.csv`.
Level = cases within 25 K of 366 K or 589 K (and nearer to that level than the other). Values are case means in g/kg; ratio = mean model / mean measured. [Verified: computed]

| phi_metered band | level | n | T mean K | measured | baseline | two-mode | ratio base | ratio two-mode |
|---|---|---|---|---|---|---|---|---|
| 0.35-0.40 | 366 K | 5 | 369 | 8.22 | 7.01 | 6.33 | 0.85 | 0.77 |
| 0.35-0.40 | 589 K | 8 | 582 | 16.13 | 7.21 | 8.13 | 0.45 | 0.50 |
| 0.47-0.51 | 366 K | 21 | 369 | 14.43 | 15.04 | 14.69 | 1.04 | 1.02 |
| 0.47-0.51 | 589 K | 5 | 575 | 21.07 | 17.38 | 20.29 | 0.83 | 0.96 |

Hot-minus-cold NOx rise (589 K level minus 366 K level, g/kg):

| band | measured | baseline | two-mode |
|---|---|---|---|
| lean 0.35-0.40 | 7.90 | 0.20 | 1.80 |
| 0.47-0.51 (phi 0.49) | 6.64 | 2.33 | 5.59 |

Per-case lean values (18 cases, 7 days) are printed by the script. Caveat [Medium]: hot and cold groups at the lean end come from different days (2021-22) and sit at different phi within the band (n = 5 and 8), so the group-mean rise carries day and phi offsets of unknown size; no uncertainty was computed.

## Paragraph for the paper

At phi_metered 0.35-0.40 the measured Jet A NOx rises by 7.9 g/kg from the 366 K to the 589 K fuel level (8.2 to 16.1 g/kg), while the baseline network predicts a rise of only 0.2 g/kg and the two-mode network 1.8 g/kg. The two-mode element therefore moves the lean branch in the right direction but recovers only about a quarter of the measured rise (1.8 of 7.9 g/kg) and leaves the hot lean cases at about half the measured value (model/measured 0.45 baseline, 0.50 two-mode). The cold lean cases are slightly worse with the two-mode network (0.85 to 0.77). At phi 0.49 the same element does its work: the modelled rise grows from 2.3 to 5.6 g/kg against 6.6 measured, and the hot ratio goes from 0.83 to 0.96. So the two-mode element is a stoichiometric-side fix and does not remove the lean-end deficit; the lean branch remains under-predicted at high fuel temperature by about a factor of two [Medium: n = 5-8 cases per cell, single-network comparison, no uncertainty].

Note: the expected result "barely" holds for the ratio at the lean hot level (0.45 -> 0.50) but not for the rise (0.2 -> 1.8 g/kg): the rise is small in absolute terms and still far below the measurement.
