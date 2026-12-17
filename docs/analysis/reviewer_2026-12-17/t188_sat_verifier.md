# T188 verifier: saturating-share fit (2026-12-15_stageb_e1_sat)

Script `t188_sat_verifier.py`, output `t188_output.txt`. Fit files read: fit.json, identify.json, fit_trace.csv. Comparison fits: 2026-12-14_stageb_e1_rmfix (paper two-mode, r_m fixed, linear share), 2026-12-13_stageb_e1_lowS (free E1, r_m free, linear share). [Verified: read and computed]

## Verdict: reject as a converged result. Do not rerun for the paper.

The fit's own gate says not converged and the starts disagree (`starts_agree` False, `converged` False, reading "multimodal or not converged"). The saturation is not identified, and the fit is not better than the linear share it generalises.

## 1. Fit state

| quantity | sat | rmfix (two-mode) | free E1 (lowS) |
|---|---|---|---|
| J | 1.05242 | 1.06702 | 1.05170 |
| free parameters | 6 | 4 | 5 |
| n_resid | 104 | 104 (same CAL set, n_cal 52) | 104 |
| starts agree | no | no | yes |

Band rule 1/(2 n_resid) = 0.0048 in J. The four ends have J 1.0533, 1.0536, 1.0524, 1.0526, so all four are inside the J band (dJ at most 0.0012). They disagree in parameters: f_max 0.229, 0.195, 0.390, 0.385 and tau_d 277, 225, 595, 551 K. The 0.1 sigma test fails for f_max and tau_d on starts 0 and 1. S_366, S_589, L_e, r_m agree across all four.

Trace: no quantised J steps (smallest steps 3e-6 to 4e-4 in the late evaluations); cliff test clean (max |dJ| 0.0007, not cliff bounded). The disagreement is a flat valley, not a cliff. Best start (2) needed 100 evaluations and was still moving along the valley to the upper bound of tau_d.

Identify stage: passes (condition 82.7 under 100, collinearity 5.2 under 15 at the start point). At the fitted point the Jacobian condition is 285, which fails the 100 limit, and the weakest singular direction is f_max/tau_d. Gauss-Newton sigma is 0.63 for f_max (range 0 to 0.6) and 1128 K for tau_d (range 20 to 600 K), both wider than the whole box.

## 2. Bounds

`at_limit` is empty (flag not raised), but tau_d = 594.5 K sits 5.5 K below its 600 K upper bound (99 % of the unit box), and start 3 ends at 550 K. f_max = 0.39 is inside 0.6. In substance tau_d is at its bound: the fit is pushing toward tau_d large, which is the linear limit (f is about f_max/tau_d times the excess fuel temperature). The plenum rule (rejected if at a bound) applies in substance.

What is well determined is the share at the hot level: f(589 K) = f_max (1 - exp(-223 K / tau_d)) = 0.122 (best), 0.127, 0.122, 0.128 for the four ends. The linear fit gives kappa_d * 223 K = 0.109 to 0.128. So the data fix f at 589 K and say nothing about the shape between or beyond.

## 3. Model outputs

`model_final.csv` is absent in the sat run (the final stage did not run, the chain stopped on the gate). I did not run the model. The CAL table `residuals_cal_fit.csv` exists (52 Jet A pilot_and_main cases, phi 0.43 to 0.57). The lean band phi 0.35-0.40 is outside CAL (cal_phi_min 0.42), so the lean-end slope recovery, the lean-end CO sign and the main-only series fraction cannot be computed from stored files. They need the final stage. Reproduction check: the rmfix CAL table gives hot 19.80 and rise 4.69 g/kg at phi 0.47-0.51, identical to the earlier rebase table. [Verified: computed]

Available (Jet A, nearest of 366/589 K within 25 K, plain case means):

| band, CAL cases | measured cold -> hot NOx | two-mode | sat | recovery two / sat |
|---|---|---|---|---|
| phi 0.47-0.51 (21 / 4 cases) | 14.43 -> 18.81 | 15.10 -> 19.80 | 14.71 -> 19.79 | 1.07 / 1.16 |
| phi 0.42-0.47 (6 / 4 cases) | 12.46 -> 18.50 | 13.48 -> 16.54 | 12.75 -> 15.71 | 0.51 / 0.49 |

CO in the same CAL bands: sat and two-mode agree within 0.04 g/kg at both levels (phi 0.47-0.51 hot 2.47 vs 2.45 against 2.39 measured). The model-to-measured mean ratio over all 52 CAL cases: NOx cold 1.008 (sat) vs 1.037, hot 0.951 vs 0.974; CO cold 1.074 vs 1.089, hot 1.015 vs 1.007. Recovery above 1 at phi 0.49 is within the day offsets noted in the rebase (the measured 4.4 g/kg rise carries 3 days; smooth fits give 6.4 to 7.0).

## What the saturating form changes against the linear share

Almost nothing. J is 0.0007 worse than the free linear E1 fit despite one more parameter, and the improvement over rmfix (0.015) comes from freeing r_m, not from saturation (rmfix fixes r_m; the linear fit with r_m free reaches 1.0517). In the CAL range the share sits in the near-linear part of the curve for the best start and the data cannot tell a plateau of 0.2 from one of 0.4. The one place it could matter is the extrapolation above 589 K and below phi 0.42, which this fit does not constrain and the final stage was not run.

## Recommendation

Reject. Keep the linear two-mode share in the paper. If a saturation statement is wanted, it must come from a fit that pins f_max (for example a profile of f_max at fixed tau_d, or tau_d bound widened to 2000 K to see whether the valley closes), which is a new fit and not requested here. Not adopted, so no paper sentence for the saturating form. A defensible sentence that uses this result: "A saturating form of the two-mode share was tried; the data fix the share at the hot level (about 0.12 at 589 K) but not the plateau or the saturation scale, and the fit was no better than the linear form, so the linear form is kept."
