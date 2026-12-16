# Review 4 (insight), round 7 - GT2027-203162, 2026-12-16

Read: my round-6 review, main.tex (all 1103 lines) and main.pdf (22 pp., text extracted with pdftotext to check placeholders and what reaches the page; figures not viewed as images). Arithmetic marked "mine" is mine. Memory is [unverified].

## 1. Three standing questions

**Conference verdict: accept after minor revision.** It is the same verdict as round 6, and the paper is now more honest. The measured result (+48-69 % NOx at matched phi, a fifth to two fifths from sensible heat, slowing near 450 K within days, robust to day weighting) is solid. Prior programme work is credited. The main-only series is now framed correctly: one circuit-isolation test, above the knee, frozen-model and not blind. Before submission: fix three sentences that never reach the PDF (Sec. 4 item 1, mechanical, and the most urgent item), adjust the headline weighting after the pilot-channel result (Sec. 2), and clear the three remaining placeholders.

**Journal verdict: major revision.** The pilot-channel result changes what a journal version needs, and it makes that version easier to build. The paper itself now says that about half of the modelled Jet A rise (+2.6 of +4.8 g/kg) comes through a channel that is too strong. So the 57 % headline is not yet a statement about the near-stoichiometric element. What would make it a journal paper now:
1. **The circuit-specific unmixedness refit** (pilot S fixed or separate, main S and kappa_d free). This is the one run that turns "31 to 57 %, attribution not unique" into a number for the element alone. It needs compute only and no new data. If the element alone carries roughly 30-40 % of the Jet A slope [Guess; see Sec. 2], the paper becomes "a near-stoichiometric main share explains about a third, and the rest is open". That is publishable and honest.
2. **A Jet A main-only / pilot-only pair across the knee with T3 held** (rig day, as in round 6). The GS190 series cannot test the steep part below 450 K, and the steep part is where most of the effect is.
3. **One discriminator among the main-side alternatives** (Table 8): high-rate pressure in the same runs, OH* or chemiluminescence flame position, or the 366 K pressure exponent.
4. Leave-one-day-out and a saturating f(T).
Items 1 and 4 alone make a solid JEGTP data-and-model paper. Adding 2 and 3 makes it a mechanism paper for Combust. Flame.

**What it makes me think of; paths it opens.**
- *The element is linear, but the effect saturates. The 71 % sits exactly where that mismatch flatters the element.* The bin adds about 1.71/176 = 0.010 g/kg/K on the main-only series (mine), a constant slope. Above the knee the measured slope is 0.0136. Below it the slope is several times larger (Jet A 0.058). A linear element sized to the full-range average will look good on the flat upper segment by construction. The 71 % therefore shows that the element produces a main-side rise of the right order where the baseline cannot. It does not confirm the element's size. With a saturating f(T), the test would bite harder.
- *Bin alone on Jet A: about 28 % of the endpoint rise* (2.0 of 7.1 g/kg, mine, from the zone split). That is close to the baseline's 31 %, which itself comes entirely through S narrowing. If the pilot channel is mostly spurious, the honest picture may be "pilot-S channel about a third, bin about a third, and a third missing", with the two thirds not additive [Low; this is what the separate-S refit decides].
- *The lean end is no longer special in relative terms.* At 1 MPa only, it rises by a factor of 1.5 (8.2 to 12.6 g/kg), about +53 % and similar to the +48-69 % at phi 0.49. In round 5 I called the lean end the puzzle. That was largely the 2 MPa mixing artefact. What remains is the model's lean deficit (hot ratio 0.46 / 0.59), not an anomalous measured response. Phrase it as a model limit and drop the "puzzle" tone.
- *The pilot may set a level, not a slope* (2.2 g/kg offset at 366 K, now in the paper). With the shared-S channel too strong, a model in which pilot heating acts early and saturates (or not at all) is the natural next form. A cold-pilot Jet A series would show it.
- *Closure ruling and the model.* If the 2025-26 metered fuel-to-air ratio is off by about 4.6 %, the model inputs for those days are off by about 0.02 in phi. At 5.5 g/kg per 0.1 phi that is about 1.2 g/kg, or 7 % of NOx (mine). The calibration mixes 2022 and 2025-26 days, so this enters as an era offset that the fit absorbs into r_m and S. A calibration with an era term, or one restricted to one era, would bound it.

## 2. Is the central claim right-sized after the pilot-channel result?

It is nearly right-sized, but the weighting is off. The wording is careful everywhere ("involves both pilot and main combustion ... not demonstrated"). The emphasis, however, still leads with a number half of which the paper now calls an artefact:
1. **Abstract** leads the model claim with "31 to 57 %" and gives the attribution caveat. It never says the main-only series exists, or that it shows the pilot part to be too strong. Suggested change (about 25 words, fits under 200 if the CO probe-plane clause is shortened): "On a series with only the main circuit heated, the network's pilot route proves too strong, and the near-stoichiometric element alone reproduces 71 % of the measured rise above the knee."
2. **Contribution 4 and the Conclusion** state 31 to 57 % and then, separately, that the pilot channel is too strong. Join the two in one sentence: "of the 57 %, about half comes through a pilot route that the main-only series shows to be too strong, so the element's own share is smaller and is set by the separate-unmixedness refit."
3. **"The data show no pilot contribution above about 430 K"** (Sec. 5.5 and Conclusion) is stronger than the evidence. The comparison slope 0.0139 comes from two cases on two other days and has no interval. The GS190 result is also applied to the Jet A network route. Write "no pilot contribution is resolved above about 430 K".
4. **"71 %" needs the linearity caveat** from Sec. 1 in one clause: "above the knee, where the linear element is closest to the measured slope".

## 3. Round-6 items

| Round-6 item | Status |
|---|---|
| 2.1 Conclusion "test of the mechanism" | Met ("the one direct circuit-isolation test ... does not distinguish"). |
| 2.2 0.0139 = two cases on two days, "above the knee" | Met. |
| 2.3 Contribution 1 "quantifies" | Met. |
| Abstract "mechanism is not demonstrated" | Met. Main-only test still absent from the abstract (Sec. 2.1). |
| 4.1 Shared-S route vs main-only, put together | Met (Sec. 5.5 last paragraph, Conclusion). |
| 4.2 GS190 101 % vs 71 % | Partly. The fuel-blind caveat stands, but no cross-reference. Now explained by the pilot channel: say so in one clause. |
| 4.3 Case 288 drift flag | Met (71 % without it). |
| 4.4 2.2 g/kg offset at 366 K | Met, with the day caveat. |
| 4.5 "heated together or nearly so" | Met (Sec. 2.4). The collinearity sentence was lost (Sec. 4.1 below). |
| 4.6 Main-only in contribution 4 | Met. |
| Follow-up 2: kappa_d profile far points | Not met. Still "interim" in Table 3, Sec. 5.5 and App. C. The gating override still rests on it. |
| Follow-up 3: placeholders | Partly: the hole diameter is done. Three remain in the PDF: geometry "will be checked" (p. text line 321), vessel "setpoint to be added", Acknowledgments. |
| 16.3 sentence (three ideas) | Not met (Sec. 5.1, "about 9 g/kg ... although the slope falls ..."). |
| Line-test sentence | Met (cut). |
| Lean end as a measured result | Partly. In the Conclusion now (4.4 g/kg, 1 MPa). Not in Sec. 5.1. |
| Title | Unchanged by the author's decision. Accepted, not re-raised. |

## 4. New problems

1. **Three sentences are commented out and never reach the PDF.** In each case the text continues on the same line after a `% src:` comment (checked against the pdftotext output):
   - l. 615: "The near-stoichiometric main share tested below does not supply it either: ... ($-0.53$ ... $-0.38$ ...)".
   - l. 767: "Over the full 366 to 603 K range the measured, baseline and two-mode rises are 5.50, 1.47 and 3.49 g/kg. Both networks sit 3 to 4 g/kg below ... On the test days where the pilot fuel was only partly decoupled ... collinear ...". This is the round-6 item 4.5 content.
   - l. 780: "At phi = 0.47-0.51 the same element does its work ... 2.3 to 5.0 against 6.6 ... the lean branch stays under-predicted ... by about a factor of two. The hot and cold lean groups ... different days ...". Without it, Sec. 5.5 states the lean deficit but never contrasts it with the matched band.
   Fix: move each `% src` to its own line. Then grep the file for `% src:.*[a-z]\. [A-Z]` and similar run-ons.
2. **Closure ruling: the O2 channel is used and disowned.** Sec. 3 says the O2 channel "is not used as a constraint" and "is not used". Sec. 3 (the consequences paragraph) and App. B, however, cite the O2 rise of "about the same amount" as part of the pattern that supports the fuel-to-air ruling. Either say "the O2 channel, though unreliable, moves consistently" or drop it from the evidence. Also: a one-off error is a directional offset of one era, not a symmetric ±5 %. Say which era it would shift, or that this is unknown.
3. **The ±5 % closure systematic and the model calibration.** "Trends within a campaign ... are unaffected" is true for the measurement. The model, however, is calibrated across eras on metered phi (Sec. 1 above). One sentence acknowledging an era-dependent input offset of about 0.02 in phi is enough.
4. **The ±5 % sentence appears three times** (Sec. 3 twice, almost word for word, and App. B). Keep it once in Sec. 3 and refer to it from App. B.
5. **Sec. 5.3 lean-end sentence and Sec. 5.5 lean paragraph now carry the same numbers** (5.9 vs 12.6). That is fine, but the "points to a source that does not need a near-stoichiometric pilot" inference rests on 4 + 5 cases on different days. Keep the caveat in both places (it survives only in Sec. 5.3 and the Conclusion after item 1).
6. **The Conclusion's model paragraph** now holds five ideas (31/57, fuels, zone split, main-only, pilot channel, open alternatives, lean end). Split it after "not demonstrated" and open a new paragraph at the main-only test.

## 5. Prioritised follow-ups

1. **Un-comment the three swallowed sentences and grep for others (15 minutes).** Mechanical, and highest priority because the PDF silently lacks content that reviewers asked for.
2. **Wording pass (one hour, author sign-off):** Sec. 2 items 1-4, Sec. 4 items 2, 4 and 6, the 101 % cross-reference, and the 16.3 sentence split.
3. **Circuit-specific unmixedness refit (compute, about 1 day; spec change, so architect + verifier).** This is now the single most valuable run. The paper names it as "the next test", and its result decides what the 57 % means. If it is verified before the draft deadline, it should replace the headline. If not, keep the present wording plus Sec. 2.
4. **kappa_d profile far points (compute, under a day, when no fit runs).** Removes "interim" from three places and backs the override. Run it after item 3 if item 3 changes the element.
5. **Placeholders (drawings):** geometry, vessel setpoint, acknowledgments. Cut what cannot be sourced.
6. **Era-term check on the calibration (compute, hours):** refit, or score the residuals by era, to bound the effect of the metered fuel-to-air offset on r_m, S and kappa_d.
7. **Rig day (journal):** a Jet A main-only / pilot-only pair across the knee, T3 held, phi 0.37 and 0.49, with high-rate pressure. Add the 366 K pressure pair if time allows.
8. **Leave-one-day-out and a saturating f(T) (journal), after 3.**
