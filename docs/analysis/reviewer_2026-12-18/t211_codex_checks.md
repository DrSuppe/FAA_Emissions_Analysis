# T211: three checks from the final Codex audit (2026-12-18)

Source items: docs/paper_sections/paper_review_2026-12-18_final_codex.md sec. 4.1, 4.3, 5.4 ("HyChem stoichiometry issue"), TOP 5 items 1 and 3.
Files: `t211_spilot_runs.py` (89 forward runs, log `t211_spilot_runs.log`, output `t211_spilot_model.csv`),
`t211_codex_checks.py` (all statistics, output `t211_codex_checks.csv`). Paper source checked: docs/paper_ideal/main.tex (690 lines, 2026-12-17 23:50).

## (a) Separate-pilot slope recovery on the 89 Jet A cases

Setup. Network configs/crn_stage_b_lowfloor_spilot.yaml (the one the 2026-12-15_stageb_e1_spilot chain used), theta from its fit.json
(S_366 0.1657, S_589 0.00213, L_e 0.713, r_m 0.0972 as override, kappa_d 5.759e-4, S_pilot 0.1453; q 2.0 fixed), 10 cells, fit
tolerances (rtol 1e-7, atol 1e-12), 2 workers. Cases: the 89 Jet A cases of scripts/slope_bootstrap.py selection on the baseline
model_final.csv (pilot_and_main, phi_metered 0.47-0.51). All 89 runs finished without error.
Mapping check: on the 34 calibration cases inside the 89, the run reproduces the fit's own residuals_cal_fit.csv model EI_NOx to
9e-8 relative [Verified].

Statistic exactly as slope_bootstrap.py (x = t_fuel_avg_k, OLS of EI_NOx on T, model slope / measured slope, day bootstrap B 2000,
seed 0, measured and model held per case; paired = same day draws for both networks, `slope_bootstrap.paired`).

| Network (89 common cases, 11 days) | Recovery | 95 % day-bootstrap | within-day |
|---|---:|---|---:|
| Baseline | 31.1 % | 22.8-45.8 % | 27 % |
| Two-mode (shared pilot law) | 58.3 % | 43.8-83.1 % | 52 % |
| Two-mode on its own 92 cases (the paper's 57 %) | 56.7 % | 43.5-79.0 % | 51 % |
| **Separate pilot** | **40.3 %** | **29.4-60.1 %** | 35 % |

Paired differences (same day draws, 89 cases):
- separate pilot - baseline: +9.1 pp (5.6 to 14.6), no draw at or below zero;
- separate pilot - two-mode: -18.1 pp (-25.5 to -13.8), every draw below zero;
- two-mode - baseline: +27.2 pp (19.9 to 39.6) (reproduces the paper's 27 (20-40));
- share of the two-mode gain kept by the separate pilot: 34 % (27-39 %), against 36 % (24-49 %) on the 34 calibration slope cases.

Reading [Verified, computation]: the mapped "about 40 %" is confirmed by direct evaluation (40.3 %), so no number in the paper moves; the
label "mapped from the 34 calibration cases" is replaced by the directly evaluated value with its interval. Note the paper's 57 % is the
two-mode network on its own 92 slope cases; on the 89 cases common to all three networks it is 58 % (44-83 %). Either can be quoted,
but the three-network comparison is cleanest on the 89.

Paper sentence (replaces the parenthesis in the separate-pilot paragraph, Sec. model two-mode):
> ... but the slope recovery falls to 40 % (95 % interval over resampled test days 29-60 %, on the same 89 Jet A cases as the other two
> networks). Resampling the test days jointly, it is 9 percentage points (6-15) above the baseline and 18 (14-26) below the shared-law
> network, and it keeps about a third (27-39 %) of the shared network's gain.

Abstract / conclusions / limitations table: "about 40 %" stays; drop any "mapped" wording; where an interval fits, "40 % (29-60 %)".

## (b) Interval on the fitted 366 -> 589 K rise

Day-offset fits on the 89 cases (t169 join and fit functions, executed unchanged), rise = (f(589) - f(366)) / f(366) of the
average-day curve; day bootstrap of the 9 days, B 2000, seed 0, the same draws for each form.

| Form | Rise | 95 % | f(366) -> f(589) g/kg |
|---|---:|---|---|
| Exponential (saturating) | 48 % | 35-60 % | 14.47 -> 21.46 |
| Quadratic | 44 % | 22-60 % | 14.40 -> 20.77 |
| Straight line (reference) | 70 % | 51-83 % | 13.97 -> 23.79 |

[Verified, computation.] The straight line here gives 70 %, the paper says 68 %; the difference is the reference level (this script
evaluates the centred line at 366 K); check which computation the paper's 68 % came from before quoting both.

Raw level means (F52): 14.56 g/kg at 366 K (20 cases) and 18.81 g/kg at 589 K (4 cases from 3 days: 2021-05-12, 2022-07-01, 2025-10-29),
+29 %. With day offsets the level means are 14.45 and 20.48 g/kg, +42 %. The raw 29 % is low because the four hot cases sit on days
whose overall level is below the average day, so the raw difference mixes the temperature effect with day-to-day offsets
(the paper reports day-to-day slope variation of 44 %).

Paper sentence:
> At matched equivalence ratio, heating Jet A from 366 to 589 K raises NOx by 44 to 48 % in fits with a separate offset for each test
> day (95 % intervals over resampled test days 22-60 % quadratic, 35-60 % exponential). The raw means of the two levels differ by only
> 29 % (14.6 to 18.8 g/kg) because the four 589 K cases come from three days whose level lies below the average day; with day offsets
> the level means rise by 42 %.

Abstract variant: "by 44 to 48 % (95 % interval about 20 to 60 %)".

## (c) HyChem stoichiometry

Code. `src/faa_emissions_analysis/model/case_inputs.py`: `stoich_far(cfg.mechanism, cfg.fuel_species)` sets phi = 1 for the mechanism
fuel species (POSF10325, C11H22, H/C 2.00, M 154.3) in O2/N2 air (0.2095/0.7905), giving FAR_st = 0.06791. Every section phi
(`phi = fuel/air/far`) and every bin (network.py `bank_bins`, `split_quadrature`) uses this value with the metered mass flows. So the
model uses the surrogate's composition for all three fuels, not the measured H/C. The reduction (`reduction/fuel_props.py far_stoich`)
uses each fuel's H/C and air of M = 28.965 g/mol (argon lumped into the air), while the mechanism's O2/N2 air has M = 28.85, so a kg of
model air carries 0.40 % more O2. Both differences act on model phi for the same metered flows [Verified, computation]:

| Fuel (H/C) | FAR_st reduction | model phi / reported phi - 1 | H/C part only (Codex) | NOx effect at phi 0.49 [Medium] |
|---|---:|---:|---:|---:|
| Jet A (1.89) | 0.06835 | **+0.65 %** | +1.06 % | +1.1 % |
| HEFA-SPK (2.16) | 0.06664 | **-1.88 %** | -1.48 % | -3.1 % |
| GS190 (2.15) | 0.06670 | **-1.79 %** | -1.39 % | -3.0 % |

(NOx effect: 5.5 g/kg per 0.1 phi times the phi shift, over the 16.3 g/kg matched-band median; an estimate, not a rerun.)
Codex's +1.06 / -1.50 / -1.41 % is the H/C part alone and reproduces (to 0.1 pp, from atomic masses); the air-basis part adds -0.40 % for every fuel.
Secondary: the model's EI uses the surrogate's carbon per kg (C11H22), 0.8 % less than Jet A at H/C 1.89 and 1.1 % more than the paraffins;
this does not change the carbon-balance EI ratios beyond these levels.

What the paper says now (main.tex line 371): "HEFA-SPK and GS190 run on the Jet A mechanism at their own metered flows, so their model
equivalence ratio is about 2.5 % below the reported value (about 4.5 % less NOx)." This implies Jet A is exact and overstates the
paraffinic offset: 2.5 % is the paraffin-vs-Jet-A difference in H/C, not the offset from the reported phi.

Correct sentence:
> The network computes the stoichiometric fuel-air ratio of the surrogate (C11H22, H/C 2.0) in nitrogen-oxygen air for all fuels at their
> metered flows, so its equivalence ratio differs from the reported one by +0.7 % for Jet A and by -1.9 and -1.8 % for HEFA-SPK and GS190
> (about +1 % and -3 % in NOx). The Jet A offset is the same for every case and is absorbed by the calibration; relative to Jet A, the
> paraffinic fuels run about 2.5 % leaner in the model.

Effect on the Jet A slope results: a constant +0.65 % phi on every Jet A case shifts the level (absorbed by the fitted parameters) and
leaves the fuel-temperature slope essentially unchanged [Medium: reasoned, not rerun].
