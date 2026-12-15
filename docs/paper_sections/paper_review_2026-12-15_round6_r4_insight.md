# Review 4 (insight), round 6 - GT2027-203162, 2026-12-15

Read: my round-5 review, main.tex (all 1095 lines), main.pdf (21 pp., text extracted for placeholders and section pages; figures not viewed as images, so float placement is not re-checked), and `docs/analysis/reviewer_2026-12-15/t145_circuit_decoupled.md` with `t145_gs190_series.csv` to check the new main-only paragraph. Arithmetic marked "mine" is mine; memory is [unverified].

## 1. Three standing questions

**Conference verdict: accept after minor revision.** Three things decide it.
1. The measured finding stands and is now honestly attributed. +48-69 % NOx at matched phi over 366-589 K, a fifth to two fifths from sensible heat, slowing near 450 K within single days, robust to day weighting (Table 4). The Intro now says plainly that the near-stoichiometric hypothesis, the 72 % figure and a main-only series predate this paper. That removes the largest referee risk of round 5 (a programme reviewer recognising uncredited prior work).
2. The model claim is right-sized ("carries more than half ... not demonstrated"), the regression baseline is stated, and the main-only series is a genuine frozen-model hold-out that separates the two networks (+0.20 vs +1.71 against +2.41 g/kg measured). That is the best new result of this round.
3. What remains is small but must be done: four placeholders in the PDF (geometry "will be checked", hole diameter, vessel setpoint, acknowledgments), the interim kappa_d profile band ("far points pending") in Table 3 and App. C, and the wording of the main-only paragraph (Sec. 4 below). None needs new data.

**Journal verdict: major revision, but the path is now shorter and different.** The main-only series answers "which circuit" for one fuel, one day, four clean points (cases 285-288), and only above the knee (427-603 K), where the response is weakest (0.0136 g/kg/K). The steep part of the curve (366->427 K, +3.09 of +5.50 g/kg) is confounded by a 15 K T3 rise and 26 K of pilot warming. Rough size of the T3 confound, from the paper's own coefficients (mine): 0.8 g/kg from the pressure-regression T3 term (0.35 per 100 K in ln), 2.0 g/kg from the standardised 1 MPa term (0.06 per 7 K). So the first step cannot be split. More important: the series localises the effect to the main circuit, but every open alternative in Table 8 (spray property, anchoring shift, dynamics) also acts through the main circuit. It narrows *where*, not *how*. A journal paper needs (a) a clean main-only / pilot-only pair on Jet A across the knee, with T3 held and phi at 0.37 and 0.49, and (b) one discriminator among the main-side mechanisms: high-rate pressure in the same runs (dynamics), main-flame position from chemiluminescence/OH* (anchoring), or the 366 K pressure exponent (pocket vs post-flame NO). With (a) plus one of (b), plus leave-one-day-out and a saturating f(T), it is a Combust. Flame / JEGTP mechanism paper. Without them, JEGTP as a data-and-model paper.

**What it makes me think of; paths it opens.**
- *The main-only data contradict half of the network's own Jet A route.* In the two-mode network, +2.6 of the +4.8 g/kg modelled rise goes through the pilot, via the shared unmixedness law and an unidentified S_589 = 0.036. The GS190 main-only slope equals the both-heated slope above 427 K, i.e. pilot heating adds no slope there. That points to a circuit-specific S (pilot S independent of pilot fuel temperature). The same number of free parameters, so the refit is cheap, and it would show whether the bin can carry the rise on its own. I expect kappa_d to rise and the 57 % to move [Medium, guess at direction]. Either outcome is informative.
- *Pilot heating may still set a level, not a slope.* Main-only case 284 sits 2.2 g/kg below both-heated case 266 at 366 K (pilots 55 K colder), and the hot ends differ by 1.6 g/kg (20.36 vs 21.97). That is the size of the presentation's "pilot about 2 g/kg" [t145 sec. 1a; day offset not separable]. If real, the pilot effect is a step that saturates early, which a cold-pilot series would show directly.
- *The GS190 knee looks sharper and earlier than Jet A.* 3.1 g/kg in the first 61 K, then about 0.8 g/kg per 50-70 K. If the T3 confound is at the low end of the estimate above, GS190 saturates below ~430 K against ~450 K for Jet A. With a narrow cut (187-205 C) that is a usable volatility-vs-viscosity discriminator [Low; one day, confounded step].
- *Lean end is still the puzzle* (round 5): the main-only series is at phi 0.52, so it says nothing about where the largest relative rise (+95 %, phi 0.35-0.40) comes from. A main-only step at phi 0.37 would.
- *Existing optics.* Philo 2023 and Murdock 2026 ran heated fuel on this injector. If any of those days have FTIR windows [guess; check the day lists], flame position vs NOx on matched days would test the anchoring alternative without rig time.

## 2. Is the central claim right-sized now?

Mostly yes. Abstract, contribution 4, Sec. 5.5 and Conclusion all say "carries more than half ... not demonstrated". Three exceptions:
1. Conclusion: "the most direct test of **the mechanism** that the data allow". It tests the circuit and discriminates the two networks; it does not test near-stoichiometric pockets against anchoring or dynamics. Write "the most direct test of where the effect acts".
2. Sec. 5.5: "That equals the slope of 0.0139 measured at the same condition with all circuits heated, so heating the main circuit alone accounts for the full response in this range." The 0.0139 is two cases (272, 295) on two different days over 486-589 K (t145 sec. 1a). Say so in a clause, and say "in this range above the knee".
3. Contribution 1 claims the slowing above 450 K as new. The Intro now credits the 2023 presentation with a larger gain 366->478 than 478->589 K. The contribution is the quantification (Jet A, within-day, break 443-452 K in 8 of 9 subsets), and the sentence should say "quantifies".
Abstract last sentence: "The share carries more than half ... but is not demonstrated" reads as if the share is undemonstrated. Suggest "... but the mechanism is not demonstrated" (as in the Intro). The abstract does not mention the main-only test. One clause would fit if the model-failure clause is shortened.

## 3. Round-5 items

| Round-5 item | Status |
|---|---|
| 4.1 "sufficient" -> "more than half" | Met everywhere. |
| 4.2 stale free-fit numbers (64 %, -0.48, two thirds, 1.053/1.067, Table 6 rows) | Met. 64 % is labelled as the r_m-free fit; -0.38 matches Table 5; three recovery figures explained (57/68/76); grid difference explained; Table 6 rows labelled "fit with r_m free". |
| 4.2 "11 % of exit NOx" vs f = 0.11 | Met ("about a tenth of the exit NOx"); still a near-collision, acceptable. |
| 4.3 two lean-end levels | Met (7.2 vs 16.1 in both places). |
| 4.4 gating override | Partly. Disclosed with a reason (profile follows the S_589-kappa_d ridge from both sides), but the profile itself is interim. Finish the far points or no reason remains. |
| 4.5 lean end as a measured result in Sec. 5.1 and Conclusion | Not met. Still only as a model deficit (Secs. 5.3, 5.5). |
| 4.6 Fig. 7 float placement | Not re-checked (no page images this round). |
| Old "285 K / 16.3" sentence | Partly. Numbers fixed; the sentence ("about 9 g/kg ... against a median of 16.3 ..., although the slope falls ...") still joins three ideas. Split it. |
| Sampling-train remnant | Mostly met (Sec. 5.5 retitled, App. stub gone). The "line-test candidates for the sampling-train check" sentence in Sec. 3 points to nothing; cut it. |
| Wall heat-loss text | Met. |
| Placeholders | 4 of 5 remain (follow-on citation removed). |
| Title / pdftitle | Not changed. Still generic; my round-5 suggestion stands. |

## 4. New problems

1. **Shared-S route vs main-only data (Sec. 1 above).** The paper reports both facts (pilot carries +2.6 g/kg in the network; main-only reproduces the full slope above 427 K) in different paragraphs and never puts them together. One sentence: "the main-only series suggests the pilot route in the network is an artefact of the shared unmixedness law".
2. **GS190 two-mode recovery: 101 % vs 63-71 %.** Sec. 5.5 bullet says the two-mode network gives 101 % of the GS190 slope; the main-only test gives 71 % (427-603 K) and 63 % (3.49/5.50, full range, mine). Different phi and range, so not a contradiction, but it supports the paper's own caveat that 101 % is a coincidence of a fuel-blind element. Say it.
3. **Case 288 carries a drift flag** (std 0.34 g/kg, t145 table) and is one of the four clean points. Note it in the figure caption or check the slope without it.
4. **The 2.2 g/kg level offset at 366 K** (main-only vs both-heated) is in the analysis file but not in the paper. It is the paper's only evidence on the size of the pilot effect, and it is consistent with the cited "about 2 g/kg". One sentence with the day caveat.
5. **Sec. 2.2 / 2.4 wording.** "In these tests the circuits were heated together, except in one GS190 series" sits beside "Apart from the five-case GS190 series ... the data cannot say". Consistent, but Sec. 5.5 also mentions partially decoupled days with collinear circuit temperatures (r 0.91-0.999). Sec. 2.4 should say "heated together or nearly so".
6. **Buried result.** The main-only test is the most direct evidence in the paper and appears only in Sec. 5.5 and one Conclusion sentence. Add it to contribution 4.

## 5. Prioritised follow-ups

1. **Wording pass (one hour, no runs).** Sec. 2 items 1-3, Sec. 4 items 1, 2, 4, 5, 6, abstract last sentence, split the 16.3 sentence, cut the line-test sentence. Needs: author sign-off only.
2. **Finish the kappa_d profile far points (compute, < 1 day, when no other fit runs).** Removes "interim" from Table 3 and backs the gating override. Needs the rmfix config and a verifier check.
3. **Placeholders (days; drawings).** Geometry, hole diameter, vessel setpoint, acknowledgments. Cut any that cannot be sourced by submission.
4. **Case-288 check and main-only slope without it (minutes, existing t145 script).**
5. **Circuit-specific unmixedness refit (compute, ~1 day; spec change, so architect + verifier).** Pilot S fixed, main S(T_main) and kappa_d free. Tests whether the bin alone carries the Jet A rise and removes the contradiction in Sec. 4.1. Journal scope; could go in the GT paper only if finished and verified in time.
6. **Rig day: Jet A main-only and pilot-only heating across the knee (366, 400, 427, 478, 589 K), T3 held, phi 0.37 and 0.49, >= 5 kHz pressure aligned to FTIR windows.** Answers the confounded first step, the lean-end source and the dynamics alternative in one day. Add the 366 K pressure pair if time allows (X3).
7. **Check optical-campaign days for FTIR overlap (hours, data lists only).** If present, flame position vs NOx tests the anchoring alternative without rig time.
8. **Leave-one-day-out (compute, 11 refits), after 2 and 5.**
