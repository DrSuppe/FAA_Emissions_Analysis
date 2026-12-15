# Reviewer 1 (experimental combustion and emissions), round 6, GT2027-203162, draft of 2026-12-15

Read: main.tex (all 1095 lines); PDF p. 16 rendered (Fig. 9, the main-only figure). Other pages judged from source. Memory items marked [unverified].

## 1. Turbo Expo verdict: ACCEPT WITH MINOR REVISION
The paper carries one claim it can defend: heated Jet A raises NOx 48-69 % at matched phi, sensible heat explains a fifth to two fifths, and a main-side share is sufficient in a network but not demonstrated. Negative results (regression ties the network, GS190 CO, 2 MPa, pilot-only) stay in the abstract. The round-5 fix pass removed most numerical contradictions. What remains is a short clean-up list, not science.

Strengths: (1) rare heated-liquid-fuel data (to 589 K, 1-2 MPa, three fuels) with a day-bootstrap slope and a leave-one-era-out table; (2) closure-aware reduction and an honest regression baseline; (3) prior work now cited correctly (ASCENT 67) and the novelty restated as the quantitative network test plus the matched-phi three-fuel series; (4) falsifiers stated (n at 366 K, fuel PLIF).
Weaknesses: (1) the knee rests on three fuel-temperature levels plus two continuous days, "449 K" is sharper than the data; (2) the mechanism rests on one fitted number (kappa_d, iid scale, interim profile) and a non-significant by-day misfit gain; (3) heat loss still runs at 79 W/m2K against a 166+ design estimate, with the area slip unfixed; (4) instrument chain unverified (no span, no line test, 4.6 % closure step); (5) paraffin slopes on three days each, GS190 exponent on one day.
Must change before submission: the placeholders (5 hits: probe hole diameter, vessel setpoint, "will be checked against the drawings", Acknowledgments, plus two CITE-NEEDED appendix refs), the Table 4 "(0.039)" cell, the Sec. 2.1 / Sec. 3 "fully mixed film" sentences, the abstract length (I count about 205-210 words against the stated 200; recount), and the main-only wording below.

## 2. Straight to a journal: NOT yet, MAJOR (smaller than in round 5)
Why: two papers in one (measurement/reduction and network mechanism), one injector, one rig, no independent instrument, closure step open.
- Writing (cheap): split into measurement paper and mechanism paper; one uncertainty section; drop duplicated sampling text.
- Data in hand: leave-one-day-out for slope and model skill; mixed-effects model (day random, fuel-specific T slope); the 27 cross-day groups as a repeatability number; EI comparison across the 2022/2025 step where conditions overlap; modelled vs measured CO slope on the matched band; refit with the wall-area slip fixed; lean-end efficiency vs fuel temperature (item 3 below); T3-corrected first step of the main-only series.
- New compute: saturating share f(T) (the 478 K residual asks for it); finite-length quench mixer (explains n = 0.29 vs 0.57 and pilot-only CO x6.7); ensemble over the four unfitted flow inputs; vapour-pressure/flash check at 1 MPa; day-clustered covariance for the r_m-held fit.
- New experiment, my order: repeat the circuit-split series on Jet A (and a pilot-only-heated series, which the paper still lacks), at two phi and two days, with T3 held; n at 366 K; span gas and line test; second analyzer; spray diagnostics (PLIF) through the knee; HEFA at 2 MPa.

## 3. What it makes me think of, and paths
- The network now answers "which circuit" better than "which physics": any main-side mechanism that scales with main fuel temperature would score about as well as the near-stoichiometric bin. The honest next step is to give the network a saturating, main-only spray law and see whether the knee, the 478 K residual and the main-only series fall out together.
- For an engineer: above about 450 K fuel pre-heat adds little NOx and keeps lowering CO. One sentence in the Conclusion with the one-injector caveat is still missing.
- Regression-ties-the-network plus unmeasured flow fields is a publishable lesson by itself; PIV exists for this injector and could pin r_p, b and the zone share.
- Lean end (+96 % rise at phi 0.35-0.40, CO falling twice as fast) suggests a better-burning main flame, not only a stoichiometric share. Efficiency vs fuel temperature at phi < 0.42 tests it with data in hand.
- n = 0.57 vs regression 0.48 vs T3 correction: "0.5-0.6" is the defensible abstract wording, and it is there.

## 4. Status of round-5 items
- 31 -> 64 % in the Introduction: FIXED (57 % at line 182).
- Lean two-mode bias -0.48: FIXED (-0.38, Table 5 agrees).
- kappa_d 5.9 vs band edge: FIXED (band 2.5-5.9 explicit, asymmetric, interim, override note completed).
- Claim weight: FIXED ("carries more than half", not demonstrated); abstract, Introduction, Conclusion agree.
- McDonald follow-on citation: FIXED (replaced by ASCENT 67 presentation; 72 % from it).
- Sampling-train remnants: FIXED as far as I can see (one appendix remains, acceptable).
- 2 MPa case sensitivity 0.039 and GS190 15 of 21: FIXED.
- Garbled q sentence: rewritten and readable (39 to 157, 79); the underlying slip is NOT fixed (refit not done).
- Table 4 "Without 2025: 0.045 (0.039)": NOT DONE. A bootstrap sd 6x its neighbour still sits unexplained, and "0.036-0.045 with or without offsets" hides it. Flag as unstable.
- Table 6 (limits) per-era shares 49/81/58/148 %: NOT DONE for the 2021 value; call it "not determined".
- Sec. 2.1 line 203 "consistent with a fully mixed film" and Sec. 3 "is that of a fully mixed film": NOT DONE; the paper itself says the test cannot distinguish.
- Placeholders (probe hole, vessel setpoint, geometry check, Acknowledgments, Fletcher-Heywood and Ballal-Lefebvre bib entries): NOT DONE.
- Matched-band modelled CO slope: NOT DONE. Knee honesty / continuous-sweep days alone: PARTLY (Table 4 and 68 % interval added; the sweep days alone not shown).
- "+0.10 at matched phi" for HEFA is still in the body as a result (Medium estimate, not a rerun).

## 5. The main-only series as evidence
What it is: one day (2022-08-12), GS190 only, phi 0.52, pilots cold (310-345 K), main heated 366-603 K, five cases, four usable. The first step comes with +15 K in T3. The text handles this correctly by judging from 427 K (cases 285-288): measured +2.41, baseline +0.20 (7 %), two-mode +1.71 (71 %).
Judgement: valuable and the best new addition, because it is the only direct circuit isolation in the database and it separates two model structures cleanly. It is not a strong test of the near-stoichiometric mechanism for these reasons:
1. It discriminates main-side from pilot-side, not near-stoichiometric from any other main-side effect. Both networks put all the response in the main circuit; the baseline fails because S only moves lean bins, the two-mode passes because f is linear in main T. A saturating spray law would pass too.
2. It covers 427-603 K, which is the shallow part of the knee (Jet A 0.015 above 450 K). The steep 366-450 K segment, where most of the effect is made, is confounded by T3 in this series. So "heating the main circuit alone accounts for the full response" holds for the saturated range only. Also the T3 coefficient of Sec. 5.1 (0.06 per 7 K in standardised ln) implies roughly 1.5-2 g/kg of the first step's +3.1 is T3 [Medium, my arithmetic]; the models track part of that step, which the figure shows.
3. "0.0136 +/- 0.0008 equals 0.0139": the +/- is a four-point fit error, not a between-day error; the comparison series is on other days and sits 2-3 g/kg higher (Fig. 9). "Equals" is too strong; say "is within the scatter". Readers will also set 0.0136 against 0.026 (GS190 slope in the text); add "over 427-603 K".
4. 71 % has no interval, n = 4, one fuel, and both networks are 3-4 g/kg low in level. The two-mode network was not fitted to GS190, which helps, but it was tuned to the Jet A slope that this series then "confirms" only in the main-side attribution.
5. It agrees with the ASCENT 67 presentation (main flame carries most; pilot about 2 g/kg), so it is a consistency check on prior work, not new independent evidence.
Weight and wording: treat as a supporting consistency test. Keep the paragraph and the figure. Change the Conclusion sentence "the most direct test of the mechanism that the data allow" to "the one direct circuit-isolation test in the data; it supports a main-side attribution over 427-603 K, one day, four points". Do not add it to the abstract numbers. Add: the series cannot test the 366-450 K steep range, and a Jet A repeat is the experiment that would.

## 6. New problems
- Sec. 2 and the Table 7 row now say the main circuit carries "most" of the rise while Sec. 5.5 says "the full response in this range"; harmonise (most overall, all above 427 K).
- Table 7 row 1 refers to "Sec. 5.1" for flashing being excluded; Sec. 5.1 argues superheat from an atmospheric distillation curve. Say "unlikely" rather than "excluded".
- Intro cites "five GS190 cases", Sec. 5.5 uses four plus the first. State once which is which.
- Section 5.3 still reads the lean-end deficit as "a source that does not need a near-stoichiometric pilot" from hot and cold lean groups on different days; one sentence of hedge is present, keep it in the Conclusion too.
- 21-page length with appendices after the bibliography: check the ASME author kit [unverified].

## 7. Three most valuable remaining improvements
1. One clean-up pass (an hour): fill or cut every placeholder; fix Table 4 "(0.039)" and Table 6 2021 share; remove the two "fully mixed film" sentences; recount the abstract; reword the main-only Conclusion sentence as in Sec. 5.
2. Fix the wall-area slip and re-run the baseline (and, if cheap, the two-mode fit); report the modelled CO slope on the matched band. If L_e, r_m or the 31/57 % change you must know before submission; if not, one sentence kills the obvious question.
3. Use data in hand to test the lean-end reading: efficiency and CO vs fuel temperature at phi < 0.42, and the continuous-sweep days alone for the knee. It turns two open worries (knee location, lean-end deficit) into stated evidence and costs no rig time.
