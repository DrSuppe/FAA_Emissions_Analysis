# T196: can stored data test the atomising-air velocity lever? (liner dP/P proxy)

Script `t196_liner_dp_proxy.py`; outputs `t196_per_day.csv`, `t196_cases_used.csv`, `t196_liner_dp_proxy.png`. Stored data only, seed 0.
Set: Jet A, pilot_and_main, P4 0.5-1.5 MPa, 12 days, n = 114 cases (all phi). Proxy: U_A ~ sqrt(dp/rho), dp = (dp/P) P4, rho ~ P4/T3, so U ~ sqrt((dp/P) T3); d ln U = 0.5 d ln(dp/P) at fixed T3 [Medium: assumes the full liner dP acts at the main swirler, as in the spray model].

## 1. Distribution of dp/P
- Range 2.93 to 3.74 % (mean 3.29, sd 0.12 %). That is +-12 % in dP, so about +-6 % in U_A, but spread over 2020-2026 [computed].
- Per-day range is small: 0.09 to 0.66 %; the two 2026 sweep days 0.097 and 0.090 % (sd 0.037, 0.024 %), i.e. about +-1.5 % in dP, +-0.7 % in U_A [computed].
- 35 % of the variance is between days (rig set-up), not within a day [computed].
- Correlations (all / within-day): fuel T 0.31 / 0.08; phi 0.01 / 0.10; air flow 0.27 / 0.09; T3 -0.16 / -0.14; P4 -0.71 / -0.84. dp/P is therefore not a free knob: within a day it is almost a function of P4 (pressure drift), uncorrelated with fuel T [computed]. The all-case correlation with fuel T is a between-day artefact.

## 2. Within-cell response
Cells = day x fuel-T level (gaps <= 15 K) x phi bin (width <= 0.01); cells with n >= 2: 14 cells, 66 cases. Within-cell dp/P sd is 0.021 %, largest cell range 0.14 % (about +-0.5 % in U_A). Slope of ln EI on dp/P with cell offsets, day bootstrap (2000):

| EI | slope per 1 % dp/P | 95 % CI (day bootstrap) | bootstrap se |
|---|---|---|---|
| NOx | -0.15 | -1.06 to -0.003 | 0.42 |
| CO | +0.12 | -0.64 to +2.21 | 0.93 |

Spray-model prediction: d ln NOx/d ln U_A = 0.9 x (d ln NOx/dT = 0.00263 /K from day-offset fit incl. phi) x 35 K / ln 1.1 = 0.87, i.e. +0.13 per 1 % dp/P [computed from the T196 fit and quorumA_spray_model.md section 6]. The data (-0.15, se 0.4) neither confirm nor exclude it: a prediction of +0.13 is 0.7 se from the estimate. The expected NOx change over the actual within-cell dp/P spread (0.02 %) is 0.3 %, far below the EI scatter. The NOx CI excludes zero only marginally and in the wrong sign; with 14 cells and dp/P tied to P4 drift (a pressure/phi/heat-soak confounder, not an air-velocity change) I do not read it as a response [Medium].

## 3. Is the range big enough?
No. Minimum detectable slope (2.8 x se, 80 % power at 5 %) is 1.2 per 1 % dp/P for NOx and 2.6 for CO. In velocity terms 1 % dp/P = 0.152 in ln U_A, so the NOx MDS is about 7.6 per ln U_A against a predicted 0.87, roughly 9 times too coarse; CO worse [computed]. The step needed to detect the predicted effect: a 10 % U_A step (21 % dP, dp/P about 3.3 to 4.0 %) is +9 % NOx under the atomisation lever, against a day-level ln EI scatter that the rig step controls by being within-day and at fixed T_fuel. Natural variation is 1/10 to 1/30 of that. The rig step (R1) is needed [High for the conclusion; Medium for the exact MDS since it rests on 14 cells].

## 4. 825 Hz instability
`cases.csv` has no rms, amplitude, oscillation, instability or Hz column (header grep for rms/amp/osc/instab/hz/dyn: only p_venturi_up_pa matched "p4"/"venturi"; no dynamic-pressure quantity). No overlay possible; the instability amplitude would have to come from the raw high-rate pressure files [Verified by header grep].

## Three sentences for the programme document
The liner dp/P of the Jet A pilot-and-main 1 MPa cases spans only 2.9 to 3.7 % overall (about +-6 % in atomising-air velocity) and 0.09 to 0.10 % within the two 2026 sweep days, and within a day it tracks P4 (r = -0.84) rather than fuel temperature, so it is not an independent velocity knob. At fixed fuel temperature and phi the within-cell response is -0.15 +- 0.4 per 1 % dp/P for NOx and +0.1 +- 0.9 for CO, against +0.13 predicted by the atomisation lever, and the minimum detectable slope is about 9 times the prediction, so the stored data neither support nor reject it. The deliberate atomising-air velocity step at fixed fuel temperature (R1) is therefore still needed, and no instability-amplitude column exists in cases.csv to test the 825 Hz hypothesis from stored data.
