# Review 4 (insight), round 8 - GT2027-203162, 2026-12-16

Read: my round-7 review, main.tex (all 1176 lines, comments skimmed) and main.pdf (24 pp., checked with pdftotext for placeholders, restored text and page layout; figures not viewed as images). Arithmetic marked "mine" is mine. Memory is [unverified].

## 1. Three standing questions

**Conference verdict: accept after minor revision. The paper is now too long for what it claims.** The uncertainty budget is the best change since round 5. It splits the claims into the ones that stand (Jet A slope, the flattening, +48-69 %, the CO fall, Jet A n = 0.5-0.6) and the ones that do not (every fuel difference). The sensible-heat appendix closes the "a fifth to two fifths" claim with a shown derivation. All my round-7 wording requests are in. What remains for the conference version: one arithmetic inconsistency (Sec. 4.1), knee wording that the new per-day result has overtaken (Sec. 2.2), the three placeholders, and length (Sec. 4.5).

**Journal verdict: major revision.** The budget changes what a journal version needs.
1. **The circuit-specific unmixedness refit** is still the one compute run that turns "31 to 57 %, pilot channel too strong" into a number for the element alone. It has not been run. Its result decides the model headline.
2. **One same-campaign fuel comparison** (new rig day: Jet A and HEFA-SPK on the same day, same configuration, with a span check through the line). The budget shows the paper currently has no fuel-type result at all. One day would turn "observation" into a result for NOx level and CO. Nothing else would.
3. **Explain why the knee moves 45 K between two sweep days a week apart** (compute only, hours; Sec. 3 below). If a logged variable sets it, that is a mechanism discriminator the paper already holds.
4. kappa_d far points, leave-one-day-out, era term, and a saturating f(T) (unchanged from round 7).

Items 1, 3 and 4 give a solid JEGTP data-and-model paper on Jet A. Item 2 is needed for the title's "fuel type". A rig day for main-only/pilot-only across the knee (round 7) would make it a Combust. Flame mechanism paper.

**What it makes me think of; paths it opens.**
- *The knee is not a fuel property.* Same fuel, same campaign, one week apart: break at 400 K (68 % CI 397-403) and 444 K (438-446). The intervals do not overlap. A threshold set by viscosity, surface tension or the distillation curve would not move by 45 K at fixed fuel [Medium]. Something that depends on the operating state would: the 825 Hz instability that fuel heating suppresses (Hodge et al.) is the obvious candidate, since its suppression boundary depends on T3, phi and pilot split [Low; reasoned]. Compare the two days' T3, phi, pilot fraction, configuration and main/pilot temperature ratio first. If they differ where the knee differs, Table 8 row 3 gets evidence. If they do not differ, the knee is set by something unlogged.
- *The two-mode element has the wrong sign on lean CO.* Measured lean CO falls 42 % with heating and efficiency rises (99.36 to 99.63 %). The two-mode network raises lean CO by 59 %. That is a sign error, not a size error, in the very regime where NOx is also missed by a factor of two. One reading covers both lean observations: heating lets more lean main pockets burn completely (fewer extinguished or partially burned pockets). That raises NOx and lowers CO together. The network has the extinguished branch (App. C) but does not couple it to fuel temperature. A fuel-temperature-dependent extinguished fraction is a one-parameter alternative to the phi = 1 bin, and lean CO would discriminate between them [Low; testable with the existing network].
- *CO is the cleaner fuel-temperature observable at phi 0.49, but it does not discriminate.* Both networks match the -0.0021/K slope, so CO cannot separate them there. At the lean end it can (previous point).
- *The budget's cross-era check is an independent fuel-to-air estimate.* The 3-3.6 % phi offset implied by HEFA-SPK and GS190 matched across eras agrees in direction and roughly in size with the 4.6 % carbon step. That is a second line of evidence for the metering ruling, from emissions alone. It deserves one more clause in App. B.

## 2. Are the headline and claims right-sized after the budget?

Mostly yes. The abstract, Sec. 5.3 and the Conclusion now present the fuel differences as observations, and Table 2 is honest about which terms are bounds. Four places are still a size too large:
1. **Title.** "Effect of Fuel Type" now promises the one thing the budget says is unresolved. I accepted the title in round 7. The budget changes that, so I raise it once: "Fuel Temperature Effects on NOx and CO of Jet A and Paraffinic Fuels in a High-Pressure Piloted Swirl Combustor" or similar. This is the author's call.
2. **"The rise slows above about 450 K"** (abstract, contribution 1, Conclusion) and **Table 2 "break ±5 K, resolved".** The ±5 K is the spread of the pooled break over subsets, which are dominated by the same two 2026 days. The day-level spread is 400 vs 444 K, and the day bootstrap gives 409-458 K. Write "slows above about 400-450 K" and, in Table 2, "pooled 449 K, subsets ±5 K; per day 400 and 444 K". The flattening is resolved. Its location is not.
3. **Conclusion: "to about the full measured rise for HEFA-SPK and GS190".** Against slopes the budget calls unresolved (±0.02 on 0.024), this is no test. Cut it, or write "consistent with the unresolved paraffinic slopes".
4. **Abstract length.** About 215 words (my count of the source, 218 tokens). Shortening the network sentence fixes it: "... misses GS190 CO, 2 MPa NOx and pilot-only operation. A temperature-dependent near-stoichiometric main-fuel share raises the reproduced Jet A slope from 31 to 57 %, part of it through a pilot route ..."

## 3. Round-7 items

| Round-7 item | Status |
|---|---|
| Abstract main-only clause | Met (71 % vs 8 %, "part of the gain is pilot-side"). |
| Joined attribution (contrib. 4, Conclusion) | Met, but the numbers disagree (Sec. 4.1). |
| "No pilot contribution is resolved" | Met (Sec. 5.5, Conclusion). |
| 71 % plateau caveat | Met, with the 35-85 % range over the kappa_d band. Good. |
| Three swallowed sentences | Met; all three now in the PDF. Remaining `% src` run-ons: none found. |
| O2 used and disowned | Met ("diagnostic of the step"). |
| One-sided systematic, era term on the calibration | Met (0.10-0.12 in ln NOx, close to the calibration RMS). |
| ±5 % sentence three times | Not met. It now appears twice in Sec. 3.1 and once in the uncertainty paragraph, and the O2 disclaimer three times (Sec. 3.1 twice, App. B). |
| Conclusion split | Met. |
| GS190 101 % cross-reference | Not met; now overtaken by Sec. 2.3. |
| kappa_d far points | Not met ("interim" in Table 4, Sec. 5.5, App. C). |
| Placeholders | Not met: geometry "will be checked", vessel "setpoint to be added", Acknowledgments. |
| 16.3 sentence (three ideas) | Not met. |
| Separate-S refit | Not run. |

## 4. New problems

1. **Pilot arithmetic disagrees between contribution 4 and Sec. 5.5.** Contribution 4: "+2.0 of 2.6 g/kg, the rest a stronger pilot rise" (rest = 0.6). Sec. 5.5 and the Conclusion: pilot 2.6 - 1.7 = +0.9. 2.0 + 0.9 = 2.9, not 2.6 (mine), so another zone loses about 0.3 g/kg. State it: "+2.0 bin, +0.9 pilot, -0.3 recirculation and lean main".
2. **The lean-CO sign error is missing from Table 7.** It lists only the lean CO median (1.03 to 1.27). Add "Lean CO response to heating: measured -42 %, two-mode +59 %" as structural. It is the element's largest cost.
3. **The sensible-heat bound includes prompt NO.** The bound applies thermal-NO sensitivity to all exit NO, but about a quarter of the pilot NO is prompt in the network (Sec. 5.5), and prompt NO is less sensitive to temperature. That makes the bound an upper one, which strengthens the claim. Add one clause to the assumptions paragraph.
4. **Gain bounds of 5 %/10 % are [Low] in the source, "bounds" in Table 2.** That is fine, but "about the spread the choice of reference spectra produces" is the only support. Keep "not a measured figure" next to the number in Table 2's note as well.
5. **Length: 24 pages, about 18 of body.** Turbo Expo sets no hard page limit as far as I recall, but 10-14 pages is typical and reviewers tire [unverified]. The same facts recur. "Fuels never shared a campaign" appears in the abstract, Sec. 3, Sec. 5.3, Table 7 and the Conclusion. The main-only series is introduced in the Intro, twice in Sec. 2 and in Table 8. The O2 disclaimer appears three times. Candidates to move to appendices: the set bookkeeping paragraph (Sec. 4.5, case counts per set), the wall-area unit-slip paragraph, the Morris/start details already partly there, and the lower row of the knee figure (keep one panel). Cut the Intro's third-gap paragraph to two sentences. A target of about 20 pages is realistic without losing content (mine).
6. **Sec. 5.5 is the paper's bottleneck.** It holds the budget, the sensible heat, the hypothesis, the element, three bullets, costs, the main-only series, the lean end and the attribution, at roughly 4 pages. Split it at "We therefore test" into "5.5 Where the rise comes from" and "5.6 Testing the near-stoichiometric hypothesis".

## 5. Prioritised follow-ups

1. **Fix the pilot arithmetic and the knee wording (30 min).** Sec. 4.1, Sec. 2.2, Sec. 2.3, abstract length.
2. **Lean-CO sign error into Table 7, prompt-NO clause in App. F (15 min).**
3. **Length pass (half a day, author sign-off).** Sec. 4.5-4.6 plus the duplicate ±5 %/O2 sentences. Target about 20 pages.
4. **Placeholders and the 16.3 sentence (drawings).**
5. **Knee per-day diagnosis (compute, hours, read-only on logged data).** Compare the logged operating variables on 2026-10-15 and 2026-10-22. Cheap, and it may add a discriminator.
6. **Separate-S refit (compute, about 1 day, architect + verifier).** Still the single most valuable run for the model claim.
7. **kappa_d far points, then a fuel-temperature-dependent extinguished fraction as a rival element (journal).**
8. **Rig day (journal): same-day Jet A/HEFA-SPK with line span check; main-only/pilot-only across the knee with high-rate pressure.**
