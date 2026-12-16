# D40 closure-step debate: judgment (2026-12-16)

Judge's ruling on the two advocate briefs (`closure_debate_2026-12-16_case_metering.md`, `_case_analyzer.md`). Evidence read: `closure_debate_2026-12-16_plots.md` and fig1-fig4, findings F19/F24/F26/F27/F33/F34/F45, T51 notes (o2_signature, ftir_calibration_2026-12-15, film_bias_era, recipe_comparison), `docs/data/o2_sensor.md`, todo T97/T98/T113/T131, decisions D40. Read-only. Checks were run in .venv python on `cases.csv` and `emissions_cases.csv` (U3 2026-12-08_0f94eda); nothing was saved and no model was run.

## 0. Arithmetic the advocates disagree on (judge's checks)
1. **Metered-phi signature, done exactly.** Both briefs use the 1-phi shortcut. I redid it as a dry equilibrium-free product balance: CH1.92, film N2 = 0.47 of the air mass, metered phi 4.6 % high. CO2 m/p comes out 0.955 at every phi. O2 m/p is phi-dependent: **1.035 / 1.043 / 1.053 at phi 0.45 / 0.50 / 0.55** [Verified, computed]. The predicted dry O2 at phi 0.5 (7.24 %) matches the model's 7.28 % implied by the data. Observed: +4.8 % over all fuels, +5.1 % Jet A 2022->2025, +6.9 % Jet A 2022->2026. So metering explains the O2 step to within **+0.5 points (all fuels), +0.8 (2025 Jet A) and +2.6 (2026 Jet A)**. A small O2 excess beyond metering is real, and it grows into 2026.
2. **Admixture.** Checked: w = 0.046 with a stream at 15.5 % O2 and no CO2, i.e. **3.4 % air + 1.2 % N2** of the sample, gives -4.6 / +4.8 exactly. Pure air gives +8.1 % [Verified]. This fit has two free parameters (w and the air:N2 ratio) against two observations, so its exact match carries no weight. The metering fit has one parameter.
3. **Fuel shunt/range arithmetic.** 0.0142 kg/s = 112.7 pph. With pph = 150 (V-1), a shunt or gain change e amplifies by 2.33, so 2.0 % gives +4.66 % [Verified]. But the same change puts a zero offset of 150 e pph = **+1.36 kg/h** at zero flow. The metering report fitted -0.35 kg/h, so the shunt variant is disfavoured. A URV reset (600/573 = 1.047) is a pure gain, but the user states the range was never changed (T97). **The metering brief's own numbers count against its shunt variant.**
4. **Air flow function air·sqrt(T3)/p4 (nominal-setpoint medians).** cfg 2 (2021) 16.49; cfg 3/5 (2022) 17.08; cfg 7 (2024) 16.31; cfg 7/8 (2025-26) 16.49 [Verified, nominal table]. **No step at 2025-09-30, and none between 2024 and 2025 at config 7.** The -3.4 % against 2022 lines up with cfg 5->7. The 2021 cfg-2 days sit at the 2025 level while their closure was 0.98-1.07. So the flow function moves ±4 % with configuration and nothing else, and it neither shows nor excludes an air-meter error.
5. **Pilot-only cases (new check).** Pilot-only cases exist only in 2025-26. Medians of phi_cb/phi_met, non-condensing: 2025 pilot-only 0.987 (n 18) vs P+M 0.959 (35); 2026 0.971 (18) vs 0.963 (77); 2022 P+M 1.018 [Verified, computed]. A pure main-coriolis gain error predicts that pilot-only cases recover to about the 2022 level. They recover only partly in 2025 and almost not at all in 2026. **This counts against a main-fuel-only cause** [Medium-Low]: no pilot-only baseline exists before 2025, and pilot-only sampling may differ.
6. **CO2·O2 product, a phi-error-invariant check.** Jet A: 1.078 (2022) -> 1.085 (2025) -> 1.092 (2026). The same holds within a fuel. The "same-sign fuel contrast" the analyzer brief cites (HEFA/Jet A) also exists in 2022 (GS190/Jet A: CO2 0.981, O2 0.988). It is an era-invariant fuel-modelling term and not evidence of a 2025 instrument change [High].
7. **Config 7->8 on 2025-11-10** coincides with the switch from Jet A to HEFA (11-10 and 11-12 are HEFA). The HEFA deficit of ~-1.7 % appears in both campaigns. Jet A cfg 8 (2026) against Jet A cfg 7 (2025) is -0.7 %, which is part of the creep. **The "second shift" is mostly fuel confounding, not a config effect** [Medium].

## 1. Scorecard
Facts: (a) equal-and-opposite CO2/O2; (b) one-off jump in dry metrics at 2025-09-30; (c) 2025-10-29 date in wet metrics; (d) cfg 7->8 shift; (e) Jet A = HEFA step; (f) 2026-12-15 span results; (g) 2020-21 day swings; (h) -1 %/yr creep.

| cand. | for (source) | against (source) | fails to explain | likelihood |
|---|---|---|---|---|
| **A** air metering (PT/scaling; Cd 0.9999 and heating) | One parameter fits (a) within 0.5-0.8 pt (§0.1). Jump shape fits a transducer swap, and the user suspects a PT change (D40, T113). Pilot-only shows the deficit too (§0.5), which an air error predicts | No record of a change. Flow function uninformative (§0.4). Cd and heating are constant biases (1-2 %) and cannot make a step | (g); 2026 O2 excess (+2.6 pt); (h) only if the transducer drifts | **Medium-Low** |
| **B** fuel metering (coriolis gain/range/shunt) | Same (a) fit. Invisible in stored data by construction, since operators set fuel from phi_met (plots.md) | Range unchanged (T97). Shunt variant contradicted by the zero offset (§0.3). Pilot-only cases keep the deficit (§0.5) | (g), pilot-only, 2026 O2 excess | **Low-Medium** |
| **C** FTIR CO2 at 3-5 % alone | 3-5 % is unbracketed (F45). (g) shows CO2-only day swings of ±3.5 % with O2 flat in 2020-21 (fig1a-b), so the CO2 path can move this much alone | Cannot move O2: fails (a). 2 % span 0.997 (F45). Recipe effect -1.4 % and wrong sign (F33). sBeam does not map onto CO2 (analyzer brief §4.2) | (a), (b) date (no optics event dated) | **Low** alone |
| **D** O2 cell alone | Unreliable part (F27). Reads +1.25 % today. Pre-existing 3-6 % excess | Cannot move CO2 or the carbon closure: fails (b) and (e) | everything except the O2 excess | **Very low** alone; **Medium** as the source of the extra 0.5-2.6 pt O2 |
| **E1** N2 film bias (hole clogging) | Right CO2 sign | O2 sign wrong, -4.6 % predicted (o2_signature). Holes open (photos) | (a) | **Excluded** [High] |
| **E2** probe-body in-leak (casing air into the probe) | Fits (a) exactly with a 3:1 air:N2 stream (§0.2). Casing is above liner pressure, so the drive exists. A crack is a one-off event and persists, so (b) holds. Cell-inlet spans cannot see it, so (f) holds | Two free parameters. No drawing or physical evidence. A pure casing-air leak gives +8.1 %, so it needs an extra N2 source in the same stream | (g); no reason for an exact 3:1 mix | **Low-Medium** |
| **F** H2O/condensation | Explains (c): wet metrics lag because H2O on 09-30..10-22 is 0.32-0.66 of expected | Dry metrics step too (F19, Welch t -16) | (a), (b), (e) | **Excluded as cause**; it is the dating artefact [High] |
| **G** C+D (CO2 nonlinear at 4-5 % plus O2 gain) | Each part individually plausible | Needs two independent errors of matched size and opposite sign in the same gap, both persisting while today's spans read right (analyzer brief §4.1) | (b) coincidence; (g) | **Low** |
| **G'** metering + D residual | Metering for the step, O2-cell drift (+1.25 % today) for the excess and part of the 2026 creep | - | (g) | best composite, see §2 |

Common to all candidates: (c) is the condensation artefact (agreed by both sides), (e) excludes only fuel-property causes, and (g), the 2020-21 CO2-only swings, is unexplained by every candidate except C. It shows that the 2020-21 baseline itself is noisy at ±3-4 %.

## 2. Verdict
1. **Metered fuel/air ratio, any channel (A or B), for the main step: [Medium], ~55 %.** Within that, air side or a common-mode DAQ error is ahead of main-fuel-only (~60:40), mainly because of the pilot-only check (§0.5) and the shunt zero offset (§0.3). This reverses the advocates' 2:1 for fuel. Confidence in the split: [Low].
2. **Probe-body in-leak (E2): ~20 % [Low-Medium].**
3. **Two-instrument coincidence (G): ~10 % [Low]**. Other or unknown: ~15 %.
4. **A residual O2-cell contribution of +0.5 to +2.6 points on top of the step is likely [Medium]** (§0.1; F45 +1.25 % today).

**Established:** the step is real, fuel-independent and condensation-immune, and it dates to the first 2025 FTIR day (F19). N2 film bias, fuel lot, recipe and H2O are excluded as its cause. Today's analyzer reads right at 2 % CO2 and 22 % O2. The cfg 7->8 "second shift" is mostly the fuel switch.

**Open:** which metering channel, or whether a measurement-chain path (probe in-leak, CO2 nonlinearity at 4-5 %) is involved instead. No record shows any constant changing, so the metering case is still inference by elimination.

Key point for the test design: the step persists through 2026-10. **Today's measurement chain is therefore the relevant one**, and clearing it today is a valid test, not just a statement about today.

## 3. The deciding test (top two: metering vs probe/sampling)
**ONE test: clear the whole measurement chain at exhaust level.**
- Run an old span bottle near exhaust composition (the lab's earlier verification gas was 6.03 % CO2 / 7.99 % O2, EmissionReport p.6, if that bottle or a similar one exists) through the probe-mount fitting, the heated line and the analyzer.
- Do a bench pressure-decay test of the removed probe body at about 10 bar with the holes plugged. The probe is already out, per the photos.
- Cost: hours, no fired rig time.
- Reading: CO2 and O2 within ±1-2 % and a tight probe body clear C, D and E2 in today's state, and the step persists today, so this leaves metering [High].
- A leak or a 4-5 % span error decides for the measurement side.
- An O2 reading of 1.01-1.03 at 8 % sizes the residual in §2.4.

**Cheapest first look (free; decisive only if positive):** the PT calibration records and the DAQ scale constants (air-venturi PTs and T0 channel, coriolis K/URV, shunt), 2022 vs 2025.
- A 4-5 % change in any constant, or a gauge/abs swap, settles the case for A or B.
- A null result does not refute metering, because unlogged swaps are possible.

**Second-best:** gravimetric main-fuel check at a 2026 nominal point (rig time). It decides B only. Given §0.5, I would run it after the two tests above, not before.

## 4. What the paper should say now
Between the 2022 and 2025 campaigns the measured CO2 fell by about 4.6 % against the prediction from the metered flows, and the measured O2 rose by about the same amount, for both fuels and from the first 2025 test day on. The pattern matches a one-off error in the metered fuel-to-air ratio, but this is not yet confirmed by an instrument record, so results that compare absolute equivalence ratios or emission levels across campaigns carry a ±5 % systematic, while trends within a campaign and the carbon-balance emission indices are unaffected.

## 5. Next analysis with data in hand
1. **Pilot-only vs P+M per day.** Use dry Cd and both fuels, per day, with a bootstrap CI. If the pilot-only deficit equals the P+M deficit, main-fuel-only (B) drops to Low. Cost: minutes, cases.csv only.
2. **O2 step vs phi within 2025-26 vs 2022.** Metering predicts a slope of +1.8 points of O2 m/p per 0.1 phi (§0.1). Admixture predicts a similar slope, so this test only checks the consistency of the metering model and does not discriminate.
3. **When PT/DAQ constants arrive:** recompute mdot_air with the corrected constant, then check that CO2 and O2 m/p both return to the 2022 values. A rerun of NOx and CO m/p at phi_met/1.046 (model run, owner's call) should bring NOx from ~0.95 back toward the 2022 level [config-confounded, Low weight].
