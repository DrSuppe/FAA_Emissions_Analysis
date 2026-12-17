# D40 closure-step debate, round 2: judgment (2026-12-16)

Judge's ruling on the three round-2 cases (`_case_venturi.md`, `_case_pt.md`, `_case_sampling.md`) against the round-1 ruling (`closure_debate_2026-12-16.md`, F46), F19, F26, F45, F48 and the user's position (D40 update: venturi heating + PT calibration + uneven probe sampling; the probe does not leak, tested). Read-only. Checks run in `.venv/bin/python` on `cases.csv` + U3 `emissions_cases.csv` (run 2026-12-08_0f94eda) + Stage B `model_final.csv` (2026-12-14_stageb_e1_rmfix); throwaway scripts in /tmp/judge2, nothing saved to the repo except this file.

Metric: **Cd** = dry carbon (CO2+CO+UHC) measured / dry carbon predicted by complete combustion of the metered fuel, air and film flows (F19 definition, `t51_drift_2026-12-11/noO2_dry.py`). It is condensation-immune and needs no model. phi_cb/phi_metered gives the same numbers to +/-0.001. Non-condensing cases unless stated. Tags: [Verified] = computed here or read from a file.

## 1. Situation
The 2025-09-30 step (Cd 1.018 -> ~0.97, F19/F26) is real, fuel-independent and persists into 2026-10. Round 1 put ~55 % on a metered fuel/air error and ~20 % on a probe in-leak. Round 2 tested the user's three ingredients one at a time, and each advocate found its own ingredient too weak alone: heating ~2 %, PT 10-15 %, sampling 15-20 %. The PT advocate added a new fact: within 2025-26 the deficit seemed to appear at 1 MPa and not at 0.5 MPa. Pressure, air flow, phi and pilot-only form one collinear block, so the round-1 argument "pilot-only recovers, so the main fuel path is clean" cannot be used.

## 2. Complication: the pressure split, re-measured

### 2.1 By era and pressure (Cd, non-condensing)
| era | p4 | n cases | days | Cd | O2 m/p | phi_met | air kg/s | T3 K | mode |
|---|---|---|---|---|---|---|---|---|---|
| 2020-21 | 1 MPa | 30 | 3 | 0.993 | 1.037 | 0.43 | 0.586 | 756 | P+M |
| 2020-21 | 2 MPa | 6 | 1 | 1.047 | 1.047 | 0.39 | 1.177 | 763 | P+M (2021-05-13 only) |
| 2022 | 1 MPa | 43 | 5 | **1.018** | 1.042 | 0.45 | 0.586 | 758 | P+M |
| 2022 | 1 MPa, phi < 0.42 | 16 | 4 | 1.016 | 1.039 | 0.39 | | | P+M |
| 2022 | 2 MPa | 7 | 2 | 1.013 | 1.033 | 0.42 | 1.178 | 783 | P+M |
| 2025-26 | 0.5 MPa | 36 | 5 | **0.983** | 1.035 | 0.30 | 0.411 | 653 | all pilot-only |
| 2025-26 | 1 MPa | 112 | 7 | **0.964** | 1.104 | 0.51 | 0.590 | 758 | all P+M (main share 0.70) |

With condensing cases included: 0.983 (38 cases, 6 days) vs 0.965 (129, 9 days). These are the advocate's case and day counts [Verified]. The cross-tab is complete: no 2025-26 pilot-only case at 1 MPa and no P+M case at 0.5 MPa [Verified].

**Correction to the PT case: the 0.5 MPa points carry a deficit.** It is -3.4 % against 2022, and -3.3 % against 2022 at matched low phi (1.016) [Verified]. The 1 MPa points carry -5.3 %. The PT advocate's r = 1.036 at 0.5 MPa used the Stage B model's dry CO2 as the denominator. That model predicts 8.5 % less dry CO2 than complete combustion of the metered flows at 0.5 MPa (model/complete 0.915), but 0.997-0.999 at 1 MPa [Verified]. The measured CO/CO2 at 0.5 MPa is only 0.9 %, so the model's low-load CO2 deficit is a model property and not an emissions fact. The model inflates r by ~7 % at the low-load point. **Model-referenced closure must not be used to date or size the step at off-nominal points.** With the advocate's denominator I get r_model 1.055 vs 0.964. The advocate's 1.036 came from a slightly different selection, and the sign and size of the artefact are the same.

### 2.2 Paired within-day split (the clean comparison)
Five 2025-26 days ran both pressures with the same instruments on the same day. Cd at 0.5 MPa minus Cd at 1 MPa [Verified]:

| day | fuel | 0.5 MPa (n) | 1 MPa (n) | difference |
|---|---|---|---|---|
| 2025-10-29 | Jet A | 0.982 (7) | 0.966 (6) | +0.016 |
| 2025-11-10 | HEFA | 0.984 (2) | 0.964 (13) | +0.020 |
| 2025-11-12 | HEFA | 0.991 (9) | 0.971 (15) | +0.020 |
| 2026-10-15 | Jet A | 0.986 (7) | 0.974 (27) | +0.012 |
| 2026-10-19 | HEFA | 0.966 (11) | 0.955 (16) | +0.011 |

Mean +0.016, sd 0.004, t = 8.3 on 5 days, same sign on every day [Verified]. The day-to-day level moves together at both points (10-19 is low at both). **The 2025-26 deficit therefore splits into a common part of ~3.3 % present at both operating points and an operating-point part of ~1.6 % (range 1.1-2.0) present only in the 1 MPa / P+M / phi 0.5 block** [High].

### 2.3 Variation inside the 1 MPa block
- **phi** (0.39-0.52; 100 of 112 cases at 0.48-0.52): binned Cd 0.971 (phi < 0.45, n 9, one day), 0.969 (0.45-0.48, n 3), 0.963 (0.48-0.52, n 100). The within-day slope is -0.046 +/- 0.030 per unit phi (n 112, 7 days, within-day phi sd only 0.015). The pooled slope is -0.108, driven by the one HEFA day at phi 0.44 [Verified]. 2022 has the opposite within-day sign, +0.056 +/- 0.020. **The 1 MPa data can neither confirm nor exclude a phi lever.** The slope needed to make the 1.6 % split from phi alone (about -0.08 per unit phi over 0.30 -> 0.51) lies inside the 1-sigma band [Medium].
- **fuel**: Jet A 0.965 (68 cases, 4 days) vs HEFA 0.964 (44, 3) at 1 MPa. At 0.5 MPa it is Jet A 0.984 vs HEFA 0.976, and the HEFA figure is pulled down by the single low day 2026-10-19. **No fuel dependence** [High].
- **day**: day medians at 1 MPa run from 0.955 to 0.977 (sd ~0.008). The early 2025 days (09-30, 10-07: 0.977-0.978) sit highest and 2026-10-19/22 sit lowest (0.955-0.960). This is the -1 %/yr creep of F19, now seen at both pressures in parallel [Medium].
- **old era, pressure alone**: in 2022 the closure at 2 MPa (1.013, 7 cases, 2 days, P+M) equals the 1 MPa level (1.018). Doubling pressure and air flow under the old instrumentation did nothing [Verified]. Correction to the PT case: 2022-08-17 also holds 2 MPa cases (5, of which 3 condensing), and the 1.054 it quotes for 2 MPa is pulled up by the odd 2021-05-13 day (1.047 alone).

### 2.4 O2 at the two points
O2 m/p is 1.035 at 0.5 MPa against 1.039 for 2022 at phi < 0.4: no O2 step at the low point. At 1 MPa it is +6.0 % against 2022. A metered phi over-read of 3.3 % at phi 0.3 predicts O2 about +1.3 % (scaled from F46's +1.8 % per 4.6 % at phi 0.3). The observed value is -0.4 %. The cell's stated accuracy at 10.4 % O2 is +/-0.25 % absolute = +/-2.4 % relative (F27), so the low-point O2 does not discriminate [Low]. The O2 data alone weakly favour a cause for the low-point CO2 deficit that leaves O2 alone (a carbon-only loss or an analyzer CO2 effect) over an air-derived one.

## 3. Ruling on what the split means
1. **No single fixed gain error explains the data** [High]. A gain error in any channel that is active at both points (air venturi PT, pilot Coriolis, a DAQ-wide constant, an analyzer CO2 span) gives the same Cd deficit at 0.5 and 1 MPa. The paired days show 1.6 % more at 1 MPa, five days out of five. Venturi heating is a near-constant level offset of the same kind (section 4A).
2. **A fixed gain error in the main-fuel Coriolis fits the split part naturally** [Medium]. The main Coriolis carries 0.70 of the fuel at 1 MPa and nothing at 0.5 MPa (pilot-only). A main over-read of 1.6/0.70 = 2.3 % reproduces the split with no operating-point scaling at all. This reverses the round-1 use of the pilot-only cases (F46 §0.5). Pilot-only "recovering" by 1.6 % is exactly what a ~2 % main gain predicts. Pilot-only not recovering to 2022 shows only that a main-only error cannot be the whole step. The collinearity means this is one reading among several, not evidence for it.
3. **An air-meter error that scales with pressure fits only with implausible parameters** [Medium]. Using the corrected numbers (air under-read 3.4 % at P0 = 9.9 bar, 5.3 % at 15.7 bar) in e = g + d/P0 gives g = -8.5 % and d = +0.51 bar (+7.4 psi). That is less extreme than the advocate's -15 % / +24 psi, but no certified UNIK5000 behaves like it. A non-linear sensor or a gain change in the high range only would be needed. The air flow function and Ae index (-1.0 to -2.0 %) bound any air-side step to well under the full 5.3 %.
4. **A CO2-concentration-dependent analyzer error** would also follow the block: dry CO2 is 2.7 % at 0.5 MPa and 4.7 % at 1 MPa. But the 2026-12-15 bottle (F45) reads 0.997 at 2.00 % CO2 at the analyzer, while 2026 pilot-only cases at 2.7 % show -3.3 %. An analyzer-only common part would need the error to jump from -0.3 % at 2.0 % to -3.3 % at 2.7 %. **That excludes the analyzer as the common part** [Medium; caveat: the bottle entered at the analyzer, not through the probe and line]. A non-linearity between 2.7 and 4.7 % CO2 for the split part is not excluded (unbracketed).
5. **Flame-dependent sampling** (pilot-only vs P+M exit profiles seen through a strip probe) can make the split [Low-Medium], and it can make the common part too through lean-side weighting (sampling case §3). It has the same CO2/O2/H2O signature as metering and cannot be told apart in the data.
6. **What the split favours or excludes, summarised.** It excludes every single-cause fixed gain. It favours a two-part cause: a common ~3.3 % plus a block-tied ~1.6 %. For the block-tied part it favours a fixed main-Coriolis gain or a flame/phi-dependent effect (sampling, CO2 non-linearity) over a pressure-scaling air error. It says nothing new about the common part. **It does not support the PT case.** The one datum the PT advocate read as pressure dependence comes mostly from the model denominator, and the true 1.6 % split is what a PT needs least (equal deficits, or a larger one at low P0).

## 4. Hypotheses: evidence, posterior
The posterior is the share of the 2022 -> 2025-26 step (common part plus split part) that each mechanism most probably carries, summed to 100 % with "unknown" explicit. Shares are judgment on the evidence above [Low as numbers, Medium as ordering].

**A. Venturi heating (throat growth, Cd 0.9999, no correction).**
For: right sign (computed air < true air) [High]. The arithmetic holds: 2 alpha dT = 1.6 % at a full soak of 460 K, 0.034 %/10 K (venturi case §1, re-checked [Verified]).
Against: era-invariant (T3 ~757 K in 2022 and 2025-26 at 1 MPa), so it sets a level and cannot make a step. Wrong sign for the 2022 level (Cd 1.018). No warm-up signature within days (slopes positive). Even if the venturi saw T3, the 653 vs 758 K difference between the two points gives at most 0.36 % of the 1.6 % split [Verified arithmetic; venturi gas temperature not logged].
**Posterior 2 %.**

**B. Air-venturi chain: PT calibration or scaling, T0 channel, or a common-mode DAQ constant.**
For: right sign. A swap is a step-shaped event. The user suspects a PT change. Ae falls -2.0 % at constant configuration 7 between 2024-04 and 2025-09 (venturi case §4), an independent partial signal of the right sign that is specific to the main-air chain [Low-Medium]. It explains a common part present at both points.
Against: no record of a change. Slope 100 psi/V and the zero are unchanged 2024 -> 2025-26. The PT is absolute with a stable zero [High], so the gauge/absolute variant is out. The P4-referenced flow function moves only -1.0 to -1.6 % (config floor +/-3 %). It cannot produce the split without a non-linear fault (section 3.3). O2 at the low point does not show the air-derived rise (weak).
**Posterior 25 %** (most of it for the common part).

**Fuel metering (main and/or pilot Coriolis gain, DAQ scaling).**
For: right sign for both parts. A fixed main gain of ~2.3 % explains the paired split with no operating-point scaling, the most economical reading of section 2.2. A pilot or DAQ-wide fuel constant could carry the common part. Invisible by construction (operators set fuel from phi_met).
Against: range unchanged (T97). The shunt variant is contradicted by the zero offset (F46 §0.3). Two separate fuel constants changing in the same gap is a coincidence, unless they share a DAQ scaling.
**Posterior 20 %** (split part favoured, common part possible).

**C. Uneven probe sampling (lean or air-rich weighting, a degraded hole, flame-dependent profile).**
For: lean weighting reproduces CO2/O2/H2O exactly like a metering error (sampling case §3, [Verified]). One hole seeing gas 18 % richer than the mean, if lost, gives -4.6 %. The photos show four visible holes where five were described. A profile effect naturally differs between the pilot-only and P+M flames, so it can make the split.
Against: the same probe read the area-mixed value to 2 % in 2020-22 (F1). No record of a probe change. Film-excess is dead on O2 (a = -0.2 %). Equal deficits at matched phi would be a coincidence under C. The sampling case's "0.974 vs 0.973" is wrong in the pooled data, see section 6.
**Posterior 15 %.**

**Analyzer (FTIR CO2 non-linearity at 3-5 %, O2 cell).**
For: CO2 at 4.7 % is unbracketed, and a non-linearity could carry the split part. The O2 cell probably adds part of the 1 MPa O2 excess (F46 §2.4).
Against: excluded as the common part by the 2.0 % bottle against the -3.3 % at 2.7 % (section 3.4). It cannot move O2 by itself.
**Posterior 8 %.**

**Probe-body in-leak (round-1 E2).** The user reports the probe tested tight. The round-1 20 % falls to **3 %**: only the line or fittings downstream of the tested part remain [Medium].

**Unknown or other** (an undocumented rig change, combinations not listed, a cause sitting in the 2022 baseline rather than in 2025): **27 %**. This is large because every surviving mechanism rests on an undocumented change and the data cannot separate the survivors.

| hypothesis | posterior | carries mostly |
|---|---|---|
| A venturi heating | 2 % | level, not step |
| B air chain (PT, T0, DAQ common-mode) | 25 % | common part |
| fuel metering (main/pilot Coriolis, DAQ) | 20 % | split part (main gain ~2.3 %) |
| C uneven probe sampling | 15 % | either part |
| analyzer (CO2 at 3-5 %, O2 cell) | 8 % | split part, O2 excess |
| probe in-leak | 3 % | - |
| unknown / other | 27 % | - |
| **sum** | **100 %** | |

**On the user's combination** (heating + PT + sampling): compatible with the data, but not favoured by them. Heating supplies at most a constant 1-2 % level that is the same in both eras. A PT gain can carry the common part. Sampling can carry the split. Taken together these leave 2 + 25 + 15 = 42 % [Low]. Leaving out fuel metering is not justified: the paired split is the one piece of new evidence, and a fixed main-Coriolis gain explains it most simply.

## 5. Recommendation

### 5.1 What the paper must say
Replace the round-1 wording with:

> Between the 2022 and 2025-26 campaigns the carbon closure of the metered flows fell by 3-5 % (Cd 1.018 to 0.983 at the low-load pilot-only points and 0.964 at the nominal points), for both fuels and from the first 2025 test day on. The step is observed, but its cause is not established: the instrument records show no change, and pressure, air flow, equivalence ratio and pilot-only operation varied together in 2025-26, so the data cannot separate an air-metering, fuel-metering or sampling cause. Cross-campaign comparisons of absolute equivalence ratio or emission levels therefore carry a one-sided systematic of up to 5 % in phi. Trends within a campaign and the carbon-balance emission indices are unaffected unless the cause is an analyzer CO2 error, which a 2 % CO2 bottle check makes unlikely.

The F48 one-sided treatment stands unchanged (4.6-5 % in phi in the step's direction). Its size is now bracketed by 3.3 % (low-load) and 5.3 % (nominal), and every paper comparison sits at the nominal point. Do not write that pilot-only operation clears the fuel path, and do not write that the deficit is absent at low pressure. The paper should not cite model-referenced closure at off-nominal points. (Paper text style: no F-numbers in the text, casual tone; the user owns the wording.)

### 5.2 January test plan (priority order, with predictions)
1. **Span gas through the probe tip, line and analyzer at exhaust levels.** Use two bottles, or a blend, near 2.7 % and 4.7 % CO2 with 8-10 % O2. This clears the analyzer and line at both operating points in one go. Reading: within 1 % at both concentrations -> analyzer and line out, including the CO2-non-linearity variant of the split. A deficit growing from 2.7 to 4.7 % -> analyzer carries the split.
2. **Break the collinear block: a 1 MPa pilot-only point and a 0.5 MPa main+pilot point** (2 repeats each, same day as one nominal point). Predictions: deficit follows **pressure/air** (1 MPa pilot-only ~0.964, 0.5 MPa P+M ~0.983) -> air chain, PT non-linearity. Deficit follows **main-fuel share or flame mode** (1 MPa pilot-only ~0.983, 0.5 MPa P+M ~0.964) -> main Coriolis, flame-dependent sampling or CO2 level. Test 1 removes the CO2-level option, and tests 3-4 split the rest. Add a pilot/main split sweep at fixed phi and pressure if time allows: a main gain scales linearly with the main share.
3. **PT dead-weight check** on PT-MA-CD-001 (and PT-TA-002, plus the throat PT) at 100, 150, 225 psia. Note that the 0.25 % FS spec equals 1.1 % of reading at 227 psia and 1.7 % at 144 psia. The check resolves the 3-5 % the air case needs, but not a 1 % effect. B predicts an under-read of ~3 % at 144 psia and ~5 % at 227 psia. Agreement within 1 % at both kills B as a cause above ~1 %.
4. **Hole-by-hole sampling** (bench conductance of the five holes first, then each hole to the FTIR at phi 0.3 / 0.4 / 0.5). A spread above 3 %, or holes closing to 1.0 at some positions -> C. Five holes agreeing at ~0.96 -> sampling cleared.
Alongside, at no rig cost: PT-MA-CD-001 and Coriolis certificates, serials and the DAQ scale constants 2022 vs 2025 (decisive only if positive). Log probe serial, hole count, depth and rotation on every run.

## 6. Arithmetic errors in the advocate cases
1. **PT case §2.3 and §3, material.** "The 38 cases at 0.5 MPa read r = 1.036, no deficit." The denominator is the Stage B model's dry CO2, which sits 8.5 % below complete combustion at the low-load point and not at 1 MPa. With the metered complete-combustion reference the low-load points show -3.4 %, not +1.5 % [Verified]. Its two-point PT fit (g -15 %, d +24 psi) is built on that number. The corrected fit is g -8.5 %, d +7.4 psi (section 3.3), still implausible. "No deficit at 0.5 MPa" should be withdrawn. The collinearity point and the cross-tab remain correct and important.
2. **PT case §2.5, minor.** The 2 MPa days are 2021-05-13, 2022-07-06 and 2022-08-17. The 2022 2 MPa closure is 1.013, equal to 1 MPa. "1.054 vs 1.019" mixes in the odd 2021 day.
3. **Sampling case §5.1, material for the argument.** "Matched phi <= 0.43: pilot-only 0.974 (n 18) vs P+M 0.973 (n 6), no recovery." The n = 18 subset is the 2026 pilot-only cases only (0.971). The full 2025-26 pilot-only set is 36 cases at 0.982 (Cd 0.983). At matched phi the pilot-only cases sit ~1 % above P+M, and the same-day pairs show +1.6 % [Verified]. The deficit is therefore not flame-independent, and its weakest-point item 2 ("equal deficits are a coincidence under C") loses its premise. The P+M value 0.973 (n 6) is reproduced.
4. **Venturi case:** heating numbers re-checked and correct (1.6 % at 460 K, 1350 K for 4.6 %, 1.0 %/10 K for T0 at 480 K) [Verified]. One labelling point: the T3 difference between the two load points (653 vs 758 K) was not used. It bounds any heating contribution to the split at 0.36 %.
5. **Round 1 (F46 §0.5), for the record:** the pilot-only numbers (0.987 / 0.971) are right [Verified], but the inference "against main-fuel-only" compared different pressure, air, phi and flame mode. It holds only as "main-only cannot be the whole step", not as evidence for the air side.

## 7. Confidence summary
The step exists at both load points, -3.3 % low-load and -5.3 % nominal [Verified]. The 1.6 % paired split is real [High]. No single fixed gain explains it [High]. The PT's "no deficit at 0.5 MPa" is a model-denominator artefact [Verified]. The analyzer is excluded as the common part [Medium]. A main-Coriolis gain of ~2.3 % is the simplest reading of the split [Medium-Low, collinear]. The posterior shares are [Low] as numbers. The cause is not established [High].
