# Pre-review: GT2027 / journal claims (reviewer B, 2026-12-10)

## 1. Five claims most likely attacked

**C1. "The network attributes the fuel-temperature NOx rise" (results.tex sec. results_model, conclusion [U6]; intro frames McDonald's open question).**
Attack: "The model does not reproduce the effect it claims to explain."
Evidence: I computed it from `data/processed/calibration/2026-12-09_d21/residuals_final.csv` (P+M, |phi-0.49|<=0.02). Jet A measured slope 0.042 +/- 0.002 g/kg/K, model 0.0033 +/- 0.0015 (8 % of it, n=89). HEFA 0.024 measured vs 0.011 model. CAL level medians: NOx 1.11 at 366 K and 0.87 at 589 K, so the residual trends with T_fuel. S1 is weakly identified (D27). [Verified]
To survive: add a measured-vs-model dEI/dT_fuel table, then either (a) drop the attribution claim or (b) show that U9 (r_m and flame-zone free) recovers at least 50 % of the slope. [High]

**C2. "The NOx pressure exponent rises with phi" (abstract_proposed.tex; F10, D26 "interpretive thread").**
Attack: "Pressure is fully confounded with test day, configuration and T3. The phi trend comes from a pooled regression, not from the matched pairs."
Evidence: in the scout, the |dT3|<=40 K pairs give n-vs-phi slope 0.29 +/- 0.68, which is null. With |dT3|<=25 K it is 1.97 +/- 0.84, and that is driven by pair 256/471: cfg 4 against cfg 7, 2022 against 2025, n = 0.84. Partners come from other days and sometimes other configurations (2022-07-06 cfg 4 against 2022-07-01 cfg 3). 4 of the 9 Jet A pairs are at phi < 0.42. [Verified]
To survive: restrict to same-configuration pairs. Give a leave-one-day-out n and a per-day intercept. State the interaction only if it survives in the pairs. Report n with the realistic +/- 0.05-0.10, not +/- 0.03. [High]

**C3. "Reproduces NOx within a factor of two for every calibration and hold-out case, CO for 89-95 %" (abstract).**
Attack: "Factor two is loose when the model-form allowance is x1.22. And the CO figure leaves out GS190."
Evidence (holdout.csv): inside the measurement's own 2 sigma_ln band, NOx is 42 % (CAL), 37 % (H-T), 39 % (HEFA) and 11 % (GS190). GS190 CO is 68 % within a factor 2, and the abstract omits it. H-T is biased low: NOx median 0.85, CO 1.47. Only 10 % of H-T CO falls inside its band. [Verified]
To survive: report both bands for every set, include GS190, and state the H-T bias as an interpolation failure. Fix model.tex 157-159 (stale CAL 77, H-T 27). [Verified]

**C4. "HEFA-SPK emits more CO (1.30x Jet A); GS190 less (0.83x)" (abstract, results.tex).**
Attack: "Two eras, an open H/C, a carbon-closure residue, and GS190 on 1-2 days. This is a day comparison, not a fuel comparison."
Evidence: F6 gives a HEFA residue of +0.02-0.05, D7 is open, and the comparison uses cell medians in 0.04 phi bins. [Verified]
To survive: run a mixed model with a day random effect (ln EI_CO ~ fuel + phi + T_fuel + (1|day)) and report the fuel coefficient's CI. Add a check restricted to the same era. Until D7, call it "observed ordering". [High]

**C5. "The lean branch is a structural network limit, not chemistry" (F9, crn 16.2).**
Attack: "One parameter set from an unconverged fit, 17 cases, and no independent exit temperature."
Evidence: T65 ran at the first-fit theta*, not the converged D21 theta*. The exit-temperature check (16.2 iv) is open. [Verified]
To survive: re-run the 17-case T65 table at the D21/U9 theta* and add a lean-only L_e fit, to show that the lean optimum differs from the nominal one by more than the band. [High]

## 2. Methodological weaknesses

- **phi floor chosen from residuals** (calibration.md 3b). The floor 0.42 was placed where the first fit's CO ratio stops being high. Pre-register a physical criterion (the D20 efficiency < 99.8 % lean boundary, about 0.41). Show that the conclusions hold with floors of 0.40 and 0.45. [High]
- **Huber delta 2 and sigma_model 0.2** are conventions. Give a sensitivity table (sigma_model 0.1/0.2/0.3) with theta* and the hold-out fractions. 11 of 57 CAL CO residuals sit on the linear branch. [Verified count; sensitivity High]
- **Parameters at limits.** q sits at 3.0 (its upper limit). S1's band is "<-0.005 to -0.00137", so it is open-ended. Morris ranks every fitted parameter below the five fixed [Guess] inputs for NOx (F12). U9 is necessary, not optional. [Verified]
- **Rough objective.** A 1e-5 change in theta moves J from 1.58 to 1.8-1.9 (D27). Profile bands built from 7-9 points on such a surface are not credible. The likely cause is the S0-dependent ignition switch or the steady-state solver tolerance (crn 13.6). Quantify J noise by re-evaluating theta* repeatedly and at +/-1e-5. If noise is above about 0.1, the J_min+1 band definition is meaningless. [Medium on cause]
- **Replicate uncertainty.** The sigma floors (5 %, 10 %) are [Guess] and exceed the pooled values (0.017, 0.059), so the floors set every weight. The day-to-day scatter is not included. The pressure exponent rests on 2+1 high-pressure days. [Verified]
- **Era drift (F6) and O2 excess (T53).** beta moves from 0.85-0.98 to 1.10-1.14 between eras with no explanation (T51 open). O2 reads 3-7 % high. If the fuel meter is the cause, phi_metered (the x-axis of every trend) shifts by up to about 10 % per era. Bound phi_metered against an O2-based phi per era. [High]
- **Fuel comparison on one mechanism.** HEFA and GS190 run on HyChem Jet A (model.tex 118). Any model-based fuel statement is untestable. The 0.71-0.85 GS190 NOx bias may be the mechanism, not the network. [Verified]
- **H-ERA overlaps CAL** by construction, so it is not a hold-out. [Verified]

## 3. Strongest honest paper

A measurement paper. At about 1 MPa, heating liquid Jet A from 366 to 589 K raises EI_NOx by about 0.04 g/kg/K, as strongly as +0.1 in phi. It also lowers CO by about 20 %/100 K, in a staged injector, with HEFA and GS190 responding at roughly half the NOx slope. The network serves as a stated-limits consistency check (phi trends, lean and pilot-only failure localized to quench structure), not as an explanation. Carrying figure: EI_NOx and EI_CO against T_fuel at matched phi per fuel, day-coloured, with the model overlaid, which shows the effect and the model's missing slope. [Medium]

## 4. Reject outright

- Any mechanistic attribution of the fuel-temperature NOx rise from the network while the model reproduces 8 % of the slope. [Verified]
- "n rises with phi" or zone-attributed pressure scaling as a headline (D26 B) on the current pairs. [Verified]
- Fuel effects on CO stated as fuel chemistry without D7 and an era-controlled test. [High]
- Fitted values of q or S1 quoted as identified. [Verified]
- A uniqueness claim beyond "to the authors' knowledge", given that the survey read mostly abstracts (positioning_sources.md, search limits). [Verified]
