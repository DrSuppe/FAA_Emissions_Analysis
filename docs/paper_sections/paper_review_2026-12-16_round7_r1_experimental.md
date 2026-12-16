# Reviewer 1 (experimental combustion and emissions), round 7, GT2027-203162, draft of 2026-12-16

Read: main.tex (lines 1-950 in full, appendices A-E skimmed, placeholders grepped); PDF checked by text extraction (22 pages, no "??" in the output), figures not re-rendered. Memory items marked [unverified].

## 1. Turbo Expo verdict: ACCEPT WITH MINOR REVISION (close to plain accept once three placeholders go)
The paper now says what it can defend, and the wording matches the evidence almost everywhere: heated Jet A raises NOx 48-69 % at matched phi, sensible heat explains a fifth to two fifths, the network ties a regression, the mechanism is "not demonstrated". The round-6 clean-up list was mostly done. Three visible leftovers a reviewer will see in a minute: "setpoint to be added" (line 249, PDF p. 4), "will be checked against the drawings" (line 206), "Acknowledgments to be added" (line 911). Those are the whole gap between this draft and a submittable one.
Strengths: heated-liquid data to 589 K at 1-2 MPa on three fuels; day-bootstrap slope with a leave-one-subset table; closure treated openly (CO2 span 0.997, O2 cell +1.2 %, +/-5 % across campaigns); negative results kept in the abstract; the main-only series now described at its true weight.
Weaknesses: (1) heat loss still sits at 79 vs 166 W/m2K because of the area slip; (2) the near-stoichiometric mechanism is one fitted number (kappa_d) and the main-side attribution rests on one day, four points; (3) one injector, one rig, one analyzer; (4) paraffin slopes on three days each.
Abstract: I count 203 words with math tokens as single words (the limit says 200). Cut four.

## 2. Straight to a journal: NOT yet, MAJOR (unchanged in kind, smaller in size)
Why: still two papers (measurement/reduction; network mechanism), one rig, no second instrument, closure step unresolved by an instrument record. Classified needs:
- Writing (cheap): split the papers; one uncertainty section; the network section is the part a combustion-measurement journal reader will find long.
- Data in hand: leave-one-day-out for slope and skill; mixed-effects slope (day random, fuel-specific T slope); the 23 same-day replicate groups as a repeatability number; EI across the 2022/2025 step where conditions overlap; modelled vs measured CO slope on the matched band; efficiency and CO vs fuel T at phi < 0.42; the continuous-sweep days alone for the knee; refit with the wall area fixed.
- New compute: saturating share f(T); finite-length quench mixer (n 0.29 vs 0.57, pilot-only CO x6.7); separate pilot unmixedness refit (the paper itself names it next); day-clustered covariance; ensemble over the four unfitted flow inputs; vapour-pressure curve at 1 MPa (see item 6.4).
- New experiment, my order: Jet A circuit-split series (main-only and pilot-only heated) at two phi, T3 held, covering 366-450 K where the effect is made; n at 366 K; a multi-point span (CO2 at 3-5 %, O2 at 8-15 %) plus a line-loss test; a second analyzer or a heated-line NO2/NO check; fuel PLIF through the knee; HEFA at 2 MPa.

## 3. What it makes me think of, and paths
- The paper's strongest transferable point is an engineering one: above about 450 K fuel pre-heat adds little NOx and keeps lowering CO (15-20 % per 100 K). One sentence in the Conclusion with the one-injector caveat would give a practitioner the take-away. Still missing.
- "Regression ties the network" plus "NOx formed in pilot and recirculation zone" says the useful object is a zone budget, not a predictor. A path: use the PIV that exists for this injector to pin r_p, b and the zone share, then the budget becomes a measurement-constrained statement.
- The main-only series plus the 2022 presentation make a clean experiment waiting to be repeated on Jet A. It is the single run that would turn "consistent with" into "shown" and it covers the steep 366-450 K segment.
- Pilot-only CO x6.7 and 2 MPa n suggest the missing element is a finite-length hot quench zone. That is a model paper by itself and could carry the second paper.
- Lean end: both networks miss a 4.4 g/kg rise at 1 MPa. Efficiency vs fuel T at phi < 0.42 would show whether the main flame simply burns out better when hot, which needs no near-stoichiometric pilot.

## 4. Status of my round-6 items
FIXED: probe hole diameter (0.38 mm); Table 4 sd cell ("--" with caption explanation); per-era 2021/2022 "not determined" (Table 6); "fully mixed film" reworded to "mean composition of a fully mixed film" with the mixing caveat stated; flashing now "unlikely"; main-only Conclusion sentence reworded (one direct test, 427-603 K, above the knee, "frozen-model test on held-out cases, not blind", case 288 flagged, "indistinguishable"); five vs four GS190 cases stated once; "most overall / full above 427 K" harmonised (Table 7 row); lean end restricted to 1 MPa with the pressure split; Jet A H/C given as 1.89 +/- 0.03 with footnote; FTIR span result stated; closure-step ruling wording is in.
NOT DONE:
- Placeholders: vessel setpoint, "will be checked against the drawings", Acknowledgments (3 left; the two CITE-NEEDED bib flags are now only source comments and the PDF shows no unresolved citations).
- Wall-area refit: the slip is described honestly (79 vs 166, "final calibration will be repeated"), but a submitted paper that promises a repeat is a flag for the reader. Either do it or say what changes if q x A doubles.
- Modelled CO slope on the matched band: absent (only the lean-branch modelled slope +0.03 vs -0.42 per 100 K). The headline CO claim (15-20 % per 100 K) therefore has no model counterpart, and the film-sets-CO argument is never tested on the one trend the paper measures best.
- Lean-end efficiency vs fuel T and the continuous-sweep-days-alone knee: not shown (the knee does say it appears within the two largest single days).
- HEFA "+0.10 at matched phi": still in the body, still an estimate, labelled "would be about"; acceptable as worded.

## 5. New problems
1. Footnote e of Table 1 says the D3343 estimate for the two paraffinic fuels "agrees within 0.04", but the quoted Jet A uncertainty is +/-0.03. If the method misses by 0.04 on fuels with measured H, the Jet A band should be at least 0.04. Sensitivity is small (0.3 % per 0.03 in phi, my check: O2 demand +0.5 %, fuel mass +0.2 %), so widen the band; do not drop the footnote.
2. "The data show no pilot contribution above about 430 K" (Sec. 5.5 and Conclusion) rests on a main-only slope of 0.0136 +/- 0.0008 (four-point fit error) against a both-circuit slope of 0.0139 from two cases on two other days, and that comparator has no uncertainty. "Indistinguishable" is true because nothing constrains the comparator. Write "no pilot contribution resolved", and say the shared-unmixedness pilot channel (+2.9 g/kg) looks too strong, not that it is.
3. The phi labels carry a +/-5 % systematic across campaigns, and 0.1 in phi is about 5.5 g/kg. At phi 0.49, 4.6 % is 0.023 phi, about 1.3 g/kg. The slope sets are dominated by two 2026 days, and the day-offset column of Table 4 (0.044 vs 0.041) is the answer; state that sentence where the +/-5 % is introduced.
4. "100-190 K below its saturation temperature range" uses atmospheric D86 as a proxy and no vapour-pressure curve (comment line 837 says so); the body should say "estimated from distillation points" in the same sentence as "unlikely" (it does, but only in the first part). A single Antoine-type check at 1 MPa would close it.
5. Sec. 5.5 states pilot-only NOx stays at 1.54 x the measurement "with r_m held" and in the same breath that the pilot-only set informed holding r_m; correct, but a reader will count it as a result. Keep the caveat adjacent.
6. Reading load: Sec. 5.5 is one paragraph of about 330 words on the main-only series with six numbers in it. Split it (measurement, then model).
7. Length and layout: 22 pages with five appendices after the bibliography. ASME author-kit page limits [unverified]; check before submission.

## 6. Three most valuable remaining improvements
1. Close the three placeholders and widen the Jet A H/C band to +/-0.04 (30 minutes). Without this the paper reads as unfinished on page 4 and page 22.
2. Run the modelled CO slope on the matched band and, in the same pass, refit with the wall area fixed (report whether L_e, r_m and 31/57 % move). The CO slope is the best-measured trend in the paper and the only one the network is never confronted with; the refit removes the one open instrument-independent defect.
3. Use data in hand for the two soft spots: efficiency/CO vs fuel T at phi < 0.42, and the knee from the continuous-sweep days only. Then soften "no pilot contribution" to "not resolved" with an interval from the two-case comparator. This converts the lean-end deficit and the knee location from open worries into stated evidence at no rig cost.
