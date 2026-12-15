# T148: pilot channel in the model vs the GS190 data (cases 285-288)

Script `t148_pilot_channel.py`, output `t148_heated_runs.csv` (8 evaluations), table `t148_table.csv`. Cold-pilot model values and the measured series come from `t145_model_runs.csv` and `t145_gs190_series.csv`. Counterfactual: `t_fuel_pilot_primary_k` and `t_fuel_pilot_secondary_k` of each case row set equal to `t_fuel_main_k`; everything else (phi, T3, P3, flows, theta, network) unchanged. Two-mode = `crn_stage_b_lowfloor_rmfix.yaml` with the 2026-12-14 rmfix theta; baseline = `crn_stage_b.yaml` with the 2026-12-11 theta. [Verified: computed]

## 1. Table (EI NOx, g/kg)

| case | T_main (K) | measured | two-mode, pilots cold | two-mode, pilots heated | baseline, cold | baseline, heated |
|---|---|---|---|---|---|---|
| 285 | 427 | 17.95 | 15.13 | 16.37 | 14.80 | 15.65 |
| 286 | 477 | 18.81 | 15.74 | 17.77 | 14.98 | 16.37 |
| 287 | 532 | 19.51 | 16.23 | 19.24 | 15.02 | 17.11 |
| 288 | 603 | 20.36 | 16.84 | 21.01 | 15.00 | 18.10 |
| **rise 427 to 603 K** | | **2.41** | 1.71 | 4.65 | 0.20 | 2.44 |
| slope, 4 points (g/kg/K) | | 0.0136 | 0.0096 | 0.0265 | 0.0010 | 0.0139 |
| pilot channel (heated minus cold rise) | | n/a | 2.94 | | 2.25 | |
| share of heated-pilot model rise | | n/a | 63 % | | 92 % | |
| ln(EI_603/EI_427) | | 0.126 | 0.107 (0.85 of measured) heated: 0.250 (1.99x) | | 0.013 (0.10) heated: 0.145 (1.15x) | |

Ln-ratio recovery (model/measured, cold pilots as run in the data): two-mode 0.107/0.126 = **0.85**, baseline 0.013/0.126 = **0.10**. [Verified: computed]

## 2. Comparison with the data

- Data: both-circuits-heated slope 0.0139 g/kg/K (cases 272 to 295, other days: 20.54 to 21.97 over 486 to 589 K) vs main-only 0.0136. The pilot contribution above ~430 K is statistically zero. [Verified from t145_gs190_series.csv; different days, so T3/P3 offsets add noise, [Medium]]
- Two-mode model in the same 427-603 K window: pilot channel +2.94 g/kg, 63 % of the heated rise; the model's both-heated slope is 0.0265 vs 0.0139 measured, 1.9x too steep. The data say ~0 % pilot share, so the model **overstates** the pilot channel by about 2.9 g/kg over this window. [Verified: computed; the data side is [Medium]]
- Same picture in the baseline: pilot channel 2.25 g/kg, 92 % of its heated rise (its main channel is almost flat, 0.20). Its heated slope (0.0139) coincides with the measured both-heated slope, but there the whole rise comes from the pilot channel, so the match is accidental and the main-only series (0.20 vs 2.41) falsifies it. [Medium]
- Reviewer r2's suspicion is supported: the large pilot share in the model comes from the shared S law (pilot-section unmixedness follows pilot fuel temperature), and S_589 is unidentified, so the pilot-channel magnitude is set by an extrapolation the data do not constrain, and the data say it should be near zero. This identifies the model's pilot-channel as too strong, not its cause uniquely; the alternative (a saturating S above ~430 K for pilot sections) was not tested. [Medium]
- The 63 % here is for the 427-603 K window with the pilots moved from cold (342 K) to hot; the earlier 54 % Jet A figure refers to a different comparison (full-range Jet A rise) and is not reproduced here. [Low: not rechecked]

## 3. Without case 288 (drift-flagged), 427 to 532 K

| series | slope 3 points (g/kg/K) | rise 427 to 532 (g/kg) | slope 4 points |
|---|---|---|---|
| measured | 0.0149 | 1.56 | 0.0136 |
| two-mode cold | 0.0105 | 1.10 | 0.0096 |
| two-mode heated | 0.0276 | 2.88 | 0.0265 |
| baseline cold | 0.0021 | 0.22 | 0.0010 |
| baseline heated | 0.0140 | 1.46 | 0.0139 |

The pilot channel over 427-532 K is 1.78 g/kg in the two-mode model (62 % of the heated rise) and 1.24 g/kg in the baseline (85 %), so the conclusion does not depend on case 288. Two-mode cold recovers 1.10/1.56 = 0.71 of the measured rise without 288 (0.71 with it: 1.71/2.41); the cold-pilot slope ratio is 0.71 (0.0105/0.0149) vs 0.71 (0.0096/0.0136). Dropping 288 changes no conclusion. [Verified: computed]

## 4. Two sentences for the paper

In the main-only fuel-temperature series (GS190, 427 to 603 K) the two-mode network recovers 85 % of the measured NOx rise in log-ratio terms (baseline: 10 %). Setting the pilot fuel temperatures equal to the main temperature in the model would add roughly 2.9 g/kg to that rise (1.9 times the measured both-circuits-heated slope), whereas the data show no pilot contribution above about 430 K, so the model's pilot channel is too strong in this range.
