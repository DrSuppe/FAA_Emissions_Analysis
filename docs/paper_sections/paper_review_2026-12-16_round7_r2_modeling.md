# GT2027-203162, round 7: Reviewer 2 (reactor networks, calibration, uncertainty)

Reviewed: docs/paper_ideal/main.tex (1103 lines, all, including source comments), main.pdf (22 pp., built from the same tex, 2026-12-15 20:21), against my round-6 report. [Medium] marks my own arithmetic on rounded paper numbers. [unverified] marks what I recall and did not re-check.

**Bottom line.** Compute (a) was run and reported, and it gives the result I expected: in the model the pilot channel is too strong where the data show none. The paper now says so in Results and in the Conclusion, with the right caution. What it has not yet done is draw the consequence for its own headline. The shared-S pilot channel is not specific to the two-mode network. It is also where the *baseline's* 31 % comes from (Sec. 5.5: "the baseline network can only raise NOx ... through the pilot"). So "31 to 57 %" is a gain on top of a base that the paper's own main-only result calls too strong above the knee. The increment, by contrast, is probably cleaner than the "no unique attribution" sentence admits (Sec. 3). Both points are writing plus numbers the paper already has.

## 1. Conference verdict: accept (minor revision)
Nothing blocks. The remaining items are wording and one table cell, and the paper is more candid than most CRN papers I review: it says the network has no NOx skill over a regression, gives a pilot share, and labels the band as interim. One sentence on the base of the 31 % (Sec. 3) is the only change I would ask for before the camera-ready.

## 2. Journal verdict (JEGTP): major revision (unchanged). Combustion and Flame: not yet
- **Writing:** draw the consequence of the pilot-channel result for 31 % and 57 % (Sec. 3). Give the 71 % with its κ_d range. Say that "same number of free parameters" is not strict, because r_m is held at a value estimated on the same data. Name why the regression wins on the lean branch: it is structural, since the network has no lean-side NO source.
- **Data in hand:** the baseline's own pilot rise on the three budget cases (Fig. zone_no already holds it). The κ_d far points, then replace the interim band. Day-clustered covariance for the r_m-held fit. Reconcile the two EI copies (case 646) [unverified whether done].
- **New compute:** (i) a decoupled refit, with a separate pilot S law (S_p,366 and S_p,589, or pilot S held) and κ_d; (ii) the same refit with a saturating f(T) and a saturating pilot S(T), the comparison that decides the knee (Sec. 6); (iii) the wall-area refit with L_e and CO reported, because film warm-up sets CO freeze-out, so the heat-transfer area is not obviously inert for CO; (iv) S_589 held with r_m held; (v) leave-one-day-out; (vi) budget cases with NNH / full-N2O chemistry.
- **New experiment:** the 2×2 circuit factorial (main hot/cold × pilot hot/cold) at two φ, with a plateau near 400 K. Also n at 366 K, and fuel PLIF.

## 3. Are the attribution and the pilot-channel result stated with the right weight?
**The pilot-channel result is correct and correctly hedged, but one sentence is ambiguous.** "Would add 2.9 g/kg ..., a slope 1.9 times the measured both-circuits slope": the 1.9 is the *total* (1.71 + 2.9 = 4.6 g/kg over 176 K = 0.026, against 0.0139) and not the added part (0.0165, or 1.2×) [Medium]. Write "would raise the modelled rise to 4.6 g/kg, 1.9 times ...". The reference slope 0.0139 is still two cases on two other days with no interval, so write "no pilot contribution resolvable above 430 K" rather than "no pilot contribution". The direction is safe anyway: the main-only slope 0.0136 (±0.0008) is itself half the model's 0.026.

**The 71 % is a match to the plateau slope, not to the effect.** Per kelvin, the element alone gives 1.71/176 ≈ 0.0097 g/kg/K. The measured slope is 0.0136 main-only, 0.0139 both-heated GS190 and 0.015 for Jet A above the break [Medium]. These all describe the flat part. The bulk of the Jet A rise (75 % reached by 478 K, slope 0.058 below the break) is where the element, which is linear in T, is too weak. In the model, the only thing that adds slope there is the shared-S pilot channel. The paper says the steep part is untested, which is good. It does not say that the steep part is, in the network, carried mostly by the channel it now calls too strong.

**Consequence for the headline (the main gap).**
- *Base.* The baseline's 31 % comes entirely through pilot S narrowing. The main-only series says that channel is too strong above the knee. Below the knee it may be real: the 366 K main-only case sits 2.2 g/kg under a both-heated case with pilots 55 K colder, a day offset included. So the 31 % is not a "structural floor". It is a channel of uncertain size whose linear-in-T form cannot match a pilot effect that the data hint is confined to low T.
- *Increment.* The two-mode pilot part is +2.6 g/kg. If the baseline pilot rise on the same three cases is about the same (my estimate is about 2.6, from 31/57 × 4.8 [Low: mixes slope and endpoint ratios]), then the 31→57 gain *is* the bin, and the paired-bootstrap gain of 27 pp is cleaner evidence for the element than "prevents a unique attribution" concedes. S_589 also moved, from 0.092 to 0.036, so the two pilot parts may differ. Fig. zone_no already holds both networks, so this is one number to read off.
- *Suggested formulation* (Results and Conclusion; in the Abstract if the word count allows): "Both networks raise pilot NOx through a shared unmixedness law that the main-only series shows to be too strong above the knee. Against that common pilot part, the element adds +2.0 g/kg of the measured 7.1, and on the main-only series it reproduces 71 % of the rise above the knee." The current text (31→57, "both change, no unique attribution") is safe, but it is *less* informative than what the paper has measured. That is under-weighting, not over-claiming.
- **Abstract.** It does not mention the main-only test, which is the most discriminating result in the paper. It is worth swapping in for "and the mechanism is not demonstrated", which the body already states.
- **Fuel slopes.** The paraffinic 106 / 101 % also include the pilot channel. Add "and include the pilot channel" to the existing "weaker test than it looks".

## 4. Status of my round-6 items
| Item | Status |
|---|---|
| Compute (a): pilots heated to main T on 285-288 | **Done** (2.9 g/kg; channel too strong). Ambiguity in the 1.9× sentence (Sec. 3) |
| Five cases / four clean | Resolved (Intro, Matrix, Results) |
| "equals / full response" → indistinguishable | Resolved. "gives the full measured response" kept, with the knee caveat; acceptable |
| Steep sub-450 K part untested | Resolved (stated) |
| Conclusion: circuit attribution, not mechanism | Resolved |
| ln ratio next to 71 % | Resolved (0.85 / 0.10) |
| κ_d range on the 71 % (~35-85 %) | **Open** |
| Frozen-model hold-out, not blind | Resolved (wording exact) |
| Table 8 pilot row | Partly: cites the paper's own result. The partially decoupled days (r ≥ 0.91) are still missing |
| 2 MPa "consistent with low exponent" | Resolved: "explains about half of the deficit" (0.28 × ln 2 ≈ 0.19 of 0.44 [Medium]) |
| 85 % pilot share conditional | Resolved ("conditional on the assumed flow-field inputs") |
| "Same parameter count" not strict | **Open** |
| κ_d band interim | Open, honestly labelled (asymmetric, 3 points + optimum, far points pending) |
| Override note App. C.3 | Resolved, now complete (one-sided warm starts, S_589 = 0.6 branch, profile follows the ridge) |
| q / wall area | Partly: the 2.54× slip is disclosed and the refit announced. q = 1, 4 still not reported (CO caveat, Sec. 2) |
| S_589 held with r_m held; day-clustered covariance | Open (journal) |
| Lean NOx: why the regression wins | Open (minor). The lean end is now well reported: 1 MPa only, 4.4 g/kg, pressure split of the hold-out |
| Stale source comments | Mostly cleaned. Still present: l. 335 ("3 % per era, 4.6 % offset", superseded by the ±5 % ruling), l. 318 (pending O2 clause instruction), l. 337 ("CO2, NO and CO" span note, now moot). Unprinted |

## 5. New problems
1. The 1.9× sentence (Sec. 3): total or added slope.
2. The closure-step ruling appears verbatim twice, in Sec. 3.1 and App. B. Keep it once and cross-reference. Sec. 3.1 dates the shift "from October 2025 on", while App. B says the dry metrics step on 2025-09-30 and "from the first 2025 test day on". Make the three consistent.
3. The "±5 % across campaigns" statement says carbon-balance EIs are unaffected. The FTIR span check is one point on a 2 % bottle against exhaust CO2 of 3-5 %, and the paper says so. Fine. But the cross-campaign model bias (era set, +0.01) and the calibration pooling across eras inherit the ±5 % in φ: about ±0.05 × d ln EI/dφ ≈ ±0.09 in ln NOx at φ ≈ 0.48, using the measured 3.8 [Medium]. That is the size of the calibration RMS. One clause in the hold-out section.
4. The H/C ±0.03 (φ 0.3 %) checks out [Verified by derivation: d ln FAR_st / d(H/C) ≈ −0.097]. The source comment says the D3343 constant is still "under confirmation (T159)". Close that before submission, or soften "estimated by ASTM D3343" to "estimated from".
5. The wall-area slip: the paper argues from the old screening that the EIs hardly respond to q. In this network CO is set by when the film warms near the probe, so q × A acts on the CO mechanism directly. Say "NOx hardly; CO through L_e, to be checked in the refit", rather than "the emission indices hardly at all".

## 6. What it makes me think of (paths opened)
- **A two-regime picture becomes testable.** Pilot heating matters below the knee (the 366 K offset of 2.2 g/kg), and main heating carries the plateau (main-only 0.0136 = both-heated). That would explain the knee *and* the failure of one linear shared-S law. The model test is the decoupled refit with a saturating pilot S(T) and a linear f(T). If it fits the Jet A curve and the main-only series together with one more parameter, that is a stronger paper than the current one.
- **Interventional calibration.** Score CRN attribution on do-type series (circuit isolation), not only on observational slopes. This series is a clean, publishable example of an intervention falsifying one channel of a calibrated model [unverified framing for the CRN literature].
- **Per-circuit heaters as a designed factor.** The 2×2 factorial costs one sweep and identifies the interaction. For staged-injector programmes, this is a methods recommendation worth a sentence.

## 7. Three most valuable remaining improvements
1. **Draw the headline consequence** (writing plus one number from Fig. zone_no): the baseline's pilot rise on the budget cases; then the formulation in Sec. 3 (common pilot base, too strong above the knee; the element's +2.0 of 7.1 and 71 % of the plateau). Put the main-only result in the Abstract.
2. **Tidy the weight of the 71 %** (an hour): add its κ_d range (~35-85 % [Medium, linearity]); clarify the 1.9× sentence; state that the element's 0.0097 g/kg/K matches the plateau, not the steep part; add r ≥ 0.91 to Table 8; add the "not strict" clause on the parameter count.
3. **Decoupled pilot/main S refit with saturating forms** (journal compute, about two to four fits). This is the direct answer to whether the near-stoichiometric share can carry the plateau and the pilot the steep part. Run it on the corrected wall area, with L_e and CO reported.
