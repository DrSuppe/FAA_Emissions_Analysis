# GT2027-203162, round 6: Reviewer 2 (reactor networks, calibration, uncertainty)

Reviewed: docs/paper_ideal/main.tex (1095 lines, all, with source comments), main.pdf (21 pp.), against my round-5 report, t145_circuit_decoupled.md and rmfix_kappa_band_interim.csv. [Medium] marks my own arithmetic on rounded paper numbers.

**Bottom line.** The round-5 writing fixes are in, and they are done well. The main-only paragraph is honest about n = 4 and the 3-4 g/kg offset. Its weight is slightly off, though, in two directions. It is used as support for the near-stoichiometric element when its sharper content is evidence *against* the network's own pilot channel. And the Conclusion calls it "the most direct test of the mechanism" when it tests circuit attribution, not near-stoichiometric pockets versus the other main-side alternatives in Table 8.

## 1. Conference verdict: accept, minor revision
Every remaining item is writing, plus one cheap compute (Sec. 4, item 1) that I would like to see but would not block on. The paper is now unusually candid for a CRN paper: no NOx skill over a regression, a pilot share of the modelled rise, an interim band labelled as interim.

## 2. Journal verdict (JEGTP): major revision (unchanged). Combustion and Flame: not yet
- **Writing:** reframe the main-only result (Sec. 3). Drop "consistent with the low model exponent" for the 2 MPa NOx deficit or quote the decomposition (still l. 659). Make the 85 % pilot share in the budget explicitly conditional on a_pilot, b, r_p. Add one clause saying "same parameter count" is not strict, because r_m is held at a value estimated on the same data.
- **Data in hand:** finish the kappa_d far points and replace the interim band (the quadratic misfit 0.015 in J still exceeds the band threshold 0.0096). Day-clustered covariance for the r_m-held fit. Main-only slope ratio also in ln EI (Sec. 3). Reconcile the two EI copies (case 646: 19.43 vs 19.08).
- **New compute:** (a) frozen networks on the 285-288 conditions with the pilots set equal to the main temperature, which gives the model's pilot share at this exact condition (about 10 evaluations); (b) S_589 held with r_m held; (c) separate pilot and main S laws, refitted; (d) leave-one-day-out over model forms; (e) budget cases with an NNH / full-N2O mechanism; (f) saturating f(T).
- **New experiment:** the Jet A main-only / pilot-only design in t145 sec. 4 is right. Add a plateau at 400 K, because the clean GS190 window misses the steep part of the response (Sec. 3). Also n at 366 K, and fuel PLIF.

## 3. Is the main-only test used with the right weight?
**What it establishes.**
- **Data.** On GS190, φ 0.52, one day, above about 430 K, main-circuit heating alone gives a slope (0.0136 ± 0.0008) indistinguishable from the both-heated slope. [High within that window.] This is not new: the 2023 programme presentation drew the same conclusion from the same five cases, and the Introduction now says so.
- **Model.** The comparison is clean in the model. Pilot S follows T_pilot, which is flat here, so the shared-unmixedness pilot channel is switched off. The baseline's +0.20 shows the main-bank S term is negligible, so the two-mode +1.71 is almost entirely the bin-D term. The test therefore isolates the element and checks its calibrated *magnitude* out of sample: κ_d was fitted on Jet A with both circuits heated, and it lands at the right order on a different fuel and circuit configuration. That is a real check. It is worth more than the 106 / 101 % paraffinic slopes, which the paper rightly calls weak.
- **What 7 % vs 71 % does not establish.** The baseline's 7 % was predictable without running anything: Sec. 3.2 already shows that the baseline cannot respond to main heating except through lean-bin width. So the contrast confirms the structural argument rather than discriminating two plausible models. The test also does not separate near-stoichiometric pockets from the main-side alternatives in Table 8. A saturating spray property, an inward-moving main flame and suppressed dynamics are all main-circuit effects and would all pass it. "The most direct test of the mechanism the data allow" (Conclusion) should read "of which circuit carries the effect".

**The unused half: the shared-unmixedness channel.** In the two-mode network, 54 % of the modelled Jet A rise comes through the pilot (+2.6 of +4.8 g/kg), via an S_589 the fit does not identify. The data say main-only ≈ both-heated above 430 K, i.e. pilot heating adds about nothing there. For GS190 the two-mode network gives roughly 0.026 g/kg/K with both circuits heated (101 % of measured) but about 0.010 main-only, which implies a pilot share near 60 % in the model at a condition where the data show about 0 [Medium: the model's both-heated value is a full-range average, the measured one an above-knee value, so this is suggestive, not a like-for-like comparison]. Compute (a) makes it like-for-like in minutes. If it confirms the gap, the main-only series is evidence that the pilot half of the modelled budget is a fitting artefact. That would argue directly for the decoupled-S refit, and it strengthens the main-side reading more than the 71 % does. The paper should say this in one sentence rather than leave "part of the rise still comes through the pilot" unchallenged.

**The 71 % itself.**
- **Four points, one day.** The ±0.0008 is a within-day OLS error. There is no day-level uncertainty, and the comparison slope 0.0139 comes from two cases on two different days (266/272/295 pool) with no interval. "Equals" and "accounts for the full response" overstate it. Write "is indistinguishable from, within one day and two comparison points".
- **κ_d band.** If the bin's contribution scales roughly with κ_d, the band 2.5-5.9e-4 maps to about 35-85 % [Medium, linearity assumed]. Quote that range, not a point.
- **Above the knee only.** The clean window lies where the Jet A slope is already flat (0.015 above the break vs 0.058 below). Three quarters of the Jet A rise happens below about 478 K, and the GS190 step that covers it (366 → 427 K) is the confounded one. So the test does not show that the main circuit carries the steep part of the effect. Removing the baseline's model-estimated confound (+1.28 of +3.09) would leave about +1.8 g/kg over 61 K for that step [Low: model-dependent correction]. Say explicitly that the steep part is untested.

**The 3-4 g/kg offset.** It matters, but not fatally. In ln terms the offset is −0.17 to −0.19, which matches the GS190 set bias (−0.21 two-mode, Table 4), so it is the known GS190 level failure and not new. But NOx responds roughly multiplicatively, so a model running ~17 % low will also give an absolute rise ~17 % low. On endpoints in ln EI the recovery is 0.107/0.126 = **85 %** for the two-mode network and 11 % for the baseline [Medium, endpoint ratios, not OLS]. Report the ln ratio next to the 71 %, as the paper already does for Jet A (53 % in ln). Also note that the GS190 stoichiometry shift explains only about 4.5 % of the level, so most of the offset has no explanation.

**Is it a hold-out?** Yes, in the narrow sense. The cases were in neither calibration, the networks were frozen (12-14) before the test was run (12-15), and f depending on T_main only was specified in the E1 spec beforehand. It is not blind, though. The hypothesis and the main-flame conclusion came from the same programme, and the 427 K window was chosen after looking at the series (with good reason: the T3 step). The full-range numbers (5.50 / 1.47 / 3.49) are reported, which is the right safeguard. Call it a "frozen-model test on held-out cases", not independent validation.

## 4. Status of my round-5 items
| Item | Status |
|---|---|
| Intro 64 %, lean bias −0.48, "11 %" twice | Resolved |
| Three objectives / grids | Resolved (l. 479: 10 vs 20 cells, both Δχ²) |
| κ_d quote and band | Resolved as quoted. Band still interim (far points pending) |
| Δχ² iid; paired gain leading | Resolved (scale stated; paired gain named as the robust evidence) |
| Free-fit limits rows | Labelled. S_589-held with r_m held **not rerun** (open, new compute) |
| 57 / 68 / 76 % | Resolved (l. 702) |
| Pilot-only as a non-cost; "otherwise well mixed" | Resolved |
| Override note App. C.3 | Resolved (one-sided warm starts, S_589 = 0.6 branch, interim profile) |
| Conclusion "consistent with" | Resolved |
| 2 MPa "consistent with the low exponent" | **Open** (l. 659) |
| Lean NOx: regression beats network structurally | Numbers given, point not named. Minor |
| 85 % pilot share conditional on assumed inputs | Open (l. 695) |
| q / wall area, q = 1, 4 not reported | Open (journal) |
| Stale source comments (l. 125, 532, 820-826: 64 %, f 0.13, Δχ² 7.6, lean CO 1.19 vs table 1.27) | Open, not printed. Clean before integration |

## 5. New problems
1. "Five-case GS190 series" (l. 174, 254) vs four clean cases used. Say "five cases, four clean".
2. Table 8, row "Part of the effect belongs to the pilot": the status cites only the presentation. Cite the paper's own result, and add that the partially decoupled days cannot split the circuits (r ≥ 0.91, form-dependent).
3. l. 761 "equals ... accounts for the full response": overstated (Sec. 3).
4. Conclusion: "the most direct test of the mechanism" should be "of circuit attribution" (Sec. 3).
5. The paper does not confront the tension between the main-only data (pilot ≈ 0 above 430 K) and the network's 54 % pilot share. One sentence, plus compute (a).

## 6. What it makes me think of (paths opened)
- **Circuit-resolved inputs as a free experiment on any staged rig.** Per-circuit heaters turn a collinear covariate into a designed factor. A 2×2 (main hot/cold × pilot hot/cold) at two φ is a factorial design that identifies main effects and their interaction, and it costs no more than one sweep. That is a methods point worth one sentence.
- **Model attribution must be scored on interventions, not on observational slopes.** The Jet A fit balanced the slope between two channels. One intervention (main-only) exposes which channel is spurious. This generalises: calibrate CRNs on observational data, then validate on do-type series. It links to the causal-inference idea of interventional data [unverified framing for the CRN literature].
- **The knee and the circuit test interact.** If the steep sub-450 K part were pilot-side and the plateau main-side, both the knee and the 54 % pilot share would have one explanation. Only the 400 K plateau in the new experiment can tell.

## 7. Three most valuable remaining improvements
1. **Compute (a) plus one sentence** (minutes plus writing): run the frozen networks on 285-288 with the pilots heated to the main temperature, and report the model's pilot share against the measured ≈ 0. This turns the main-only series from "71 % support" into a test of the network's own attribution. It is the most informative cheap addition left.
2. **Re-weight the main-only text** (writing, an hour): give the 71 % with its κ_d range (~35-85 %) and the ln ratio (~85 %); "indistinguishable" instead of "equals"; state that the steep sub-450 K part is untested; "circuit attribution" in the Conclusion; four clean cases; Table 8 row updated; fix l. 659.
3. **Decoupled pilot/main S refit with S_589 held for the pilots** (new compute, about two fits; journal). If the main-only data hold, κ_d should rise and the pilot share fall. That is the clean answer to whether the near-stoichiometric share can carry most of the slope on its own, which is the paper's central interpretive claim.
