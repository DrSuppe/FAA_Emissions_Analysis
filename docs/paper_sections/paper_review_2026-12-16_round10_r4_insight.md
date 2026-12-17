# Review 4 (insight), round 10 - GT2027-203162, 2026-12-16

Read: my round-9 insight and compaction reviews, docs/paper_ideal/main.tex in full (621 lines; the file changed between 20:38 and 20:42 while I read it, so Sec. 3.1 wording may differ slightly), main.pdf (12 pp.), supplement.tex skimmed (S1-S8), docs/findings.md F59 and docs/analysis/reviewer_2026-12-16/t183_discriminators.md. Arithmetic marked "mine" is mine. Memory is [unverified].

## 1. Three standing questions

**Conference verdict (12-page paper alone): accept after minor revision.** The compaction worked. The paper now reads as one argument, and the caveats came along with it. What is left is a headline-number issue (4.1), a garbled abstract sentence (4.2), the three placeholders, and integrating F59, which is computed but is not in the paper or the supplement (4.3).

**Journal verdict: major revision.** What would make it a journal paper now:
1. **Use F59 as a constraint and refit.** The pilot-only day at flat T3 bounds the pilot circuit at about 15-25 % of the response. The network's pilot channel carries far more than that. In the two-mode network it carries 2.6 of the +7.1 g/kg measured rise, i.e. 37 %, and in the baseline nearly all of the 31 % (mine). The separate-pilot-S refit is no longer only "the next test". It now has a measured target, and its outcome decides whether the bin explains about a quarter or about half of the slope.
2. **Test a competing element, not only the programme's.** See the paths below. A journal reviewer will ask why only one mechanism was given a network element when the data lean toward another.
3. The standing list: a saturating f(T) (the element is still zero where the response is steepest), leave-one-day-out, a day-clustered kappa_d band, a same-day Jet A/HEFA-SPK day with a span check (or the fuel part framed as a bound in the title), and the exponent at 366 K.

**What it makes me think of; paths it opens.**
- *The four concurrent trends point to one picture, and it is not the near-stoichiometric pocket.* With heating, NOx rises, CO falls (-42 % at the lean end), the NO2 share falls (0.10 to 0.07), N2O falls, and the slope grows toward lean (F59: about 0.04 per 100 K for each 0.1 decrease in phi). The supplement's lean-branch section adds that the NOx the network misses sits where the pilot is lean. NO2 forms where NO meets cool, HO2-rich gas. N2O is favoured in lean, cool, high-pressure regions. CO survives where burnout is late or quenched [Medium; textbook NOx chemistry, e.g. Glarborg et al. 2018 review, recall]. All four falls read as "less fuel burns late, lean and cool when it is hot", i.e. faster evaporation moves fuel out of the film-quenched, lean late zone into the hot flame. That fits the inward flame shift (Philo 2023) and the slope growing toward lean. A pocket share that does not depend on phi raises lean CO in the network (Table 7: +59 % against -42 % measured), which is the opposite [Low-Medium; reasoned].
- *This is testable in the existing network at low cost.* Add a "late" main fraction that evaporates late, mixes in the post-flame or film region and shrinks with T_fm, and score it on NOx slope, lean CO, N2O, NO2 share and the phi x T interaction together. Four species and an interaction against one or two parameters is a stronger discrimination than anything the paper has now. It turns the "every network gets N2O wrong" row from an embarrassment into the discriminator.
- *1/T and the quadratic.* My round-9 viscosity test came back with "linear in 1/T is the best one-parameter shape, but a quadratic is still better". Since ln(viscosity) (Andrade) and ln(vapour pressure) (Clausius-Clapeyron) are both about linear in 1/T, the shape cannot separate atomisation from volatility. That is the correct reading, and the supplement states it well. The convex "linear in vapour pressure" form is rejected, as I predicted. The remaining step is a run that moves viscosity and volatility apart, for example a blend or the HEFA shift test with more days. The HEFA shift test (dT interval ±80 K) is uninformative with three days, so leave it out of the paper.
- *N2O needs a floor before it carries weight.* The measured N2O is 0.8 to 0.6 ppm on a 0.34 ppm ambient background, while the film (pure N2, about one third of the exhaust) dilutes the ambient share. A fall of 0.08 ppm/100 K is close to what an FTIR resolves at this level [Low; MG2030 detection limit for N2O not checked]. State the detection limit and the replicate scatter, and give the trend on an EI basis, before "every network predicts N2O the wrong way" goes into Table 7 as structural.

## 2. One story, and does it stand alone?

**One story: yes, nearly.** The sequence is the Jet A rise and its shape, then the sensible-heat bound, then where NO forms, then the mechanism test. Two places break the line. (a) Sec. 5.3 (fuels, phi, pilot-only) and 5.4 (pressure) sit between the bound and the network. That is defensible, but the reader carries the "where does the rest come from" question across 1.5 pages. (b) The concurrent-species paragraph in 5.1 raises a question that only Table 7 answers, in one row. Either give it one interpretive sentence (the picture above, flagged as a reading) or move it next to the mechanism test.
**What a reader without the supplement cannot judge:**
- *That the flattening holds within single days.* This is the claim that rules out a campaign artefact, and the body figure pools days with offsets. Its only evidence is Supplement Fig. S3. Put the two per-day breaks (400 and 443 K) and "a straight line is rejected on each day (Delta AICc ...)" in the text in one sentence.
- Parameter values: S_366 is never given. S_589 = 0.036, L_e = 0.71 m and r_m = 0.082 are scattered through the text. One sentence with all four would do.
- The lean-branch finding (the missed NOx sits where the pilot is lean). It bears on the mechanism and is supplement-only.
- The heat-capacity choice behind "two fifths, or half". The abstract quotes the "half" (4.1).
The fuel bound, the regression verdict, the assumed gain bounds and "not demonstrated" are all in the body. Risk 1 of my compaction review is met.

## 3. Status of my compaction suggestions

| Suggestion | Status |
|---|---|
| 12 pp., appendices to a numbered supplement | Adopted (S1-S8, close to my S1-S7). |
| Three contributions, no roadmap | Adopted. |
| Pilot arithmetic once (Sec. 5.6) | Adopted. The Conclusion no longer repeats it. |
| Sensible-heat bound as its own Sec. 5.2 | Adopted. Good. |
| fig:knee top row; drop ei_tfuel, model_meas, closure, matrix | Adopted. pressure_exponent kept, as my optional figure. |
| Merged limits/alternatives table | Adopted. It is now the paper's honesty in one place. |
| Hold-out table cut to the core columns | Partly. It is kept fuller, which is fine at this width. |
| Keep caveats in the body (risk 1) | Adopted. |
| 9 g/kg linear rise cut | Replaced by "6.4-7.0 against 9.8 for a straight line". Better than a cut, but see 4.1. |
| Main-only "flattened" label | Fixed ("where the Jet A response is flattening"). |
| 53 % against 75 % | Resolved: 0.53/0.62/0.70 by 450 K in the body, 0.66-0.77 by 478 K in S4. |
| Cross-era ratios once (Sec. 5.3) | Not adopted. They appear in Sec. 3 and Sec. 5.3. |
| Paraffinic point slopes at most twice | Not adopted: abstract, Sec. 5.1, Table 2, mechanism bullet. |
| Abstract structure (Jet A first, fuels as one clause) | Not adopted. See 4.2. |
| Title; Intro opening on fuel temperature | Not adopted (third round). Author's call, but it is the one place the paper over-promises. |
**Net: better than my outline in the Results** (the 5.5/5.6 split and the limits table work), **worse in the abstract**, the same in the Intro.

## 4. New problems

1. **The headline's upper end is the estimate the paper calls wrong.** "48 to 69 %" is "two-segment and linear fit" (Sec. 5.2). Sec. 5.1 says the straight line overstates the concave rise (9.8 against 6.4-7.0 g/kg). On the implied base (9.8/0.69 = 14.2 g/kg, mine) the smooth fits give 45-49 %. Write "about 45 to 50 % (69 % for a straight line)" in the abstract, Intro, 5.2 and Conclusion, or justify keeping 69. The sensible-heat share then becomes about 1/3 to 2/5, which is still the same conclusion.
2. **Abstract, over-compressed to ungrammatical:** "raises its reproduced Jet A slope from 31 to 57 % and 71 % (baseline 8 %) of the rise above 427 K with only main fuel heated". Also: "at most about half" (abstract) against "up to about two fifths" (Intro, 5.2, Conclusion); the orphan film/CO sentence; and "misses GS190 CO, 2 MPa NOx and pilot-only" placed before the result it qualifies. At 181 words it can take the result first and the misses after.
3. **F59 is missing from both documents.** The pilot bound belongs in Sec. 5.6 next to "the shared pilot channel appears too strong". It is independent evidence for that sentence, and it upgrades the Table 7 row "part of the effect belongs to the pilot" from "partly addressed" to "addressed from both sides, with the isolated-pilot caveat". The phi x T sign belongs in one sentence of 5.3, tagged as a lean rather than a detection.
4. **Possible clash, Sec. 5.3:** "[phi slope] steepest at 478 K for every fuel" (g/kg) against F59's ln phi slope falling monotonically with heating (0.53 to 0.34). Both can hold, but say "in g/kg" so a reader does not see a contradiction.
5. **Pilot-only reduced to "cannot be separated from T3".** F59 found one flat-T3 day. The sentence is now stale in the less useful direction.
6. **Dead nomenclature:** nvPM, PAHs, beta, Z and P_0 do not appear in the body (my grep). Drop them, or point them to the supplement.
7. **Sec. 3 last paragraph** ("The closure step matters at a labelled phi") packs the phi sensitivity, the era ratios and the verdict into one block. It is readable, but it is the densest paragraph of the paper. Split it after the factor of 1.7.
8. **Placeholders** remain: geometry "will be checked against the drawings", vessel "setpoint to be added", Acknowledgments.

## 5. Prioritised follow-ups
1. **Headline 45-50 % / 69 % and abstract repair (1 h, author sign-off on the number).** Items 4.1 and 4.2.
2. **Put F59 in the paper (1 h):** the pilot bound in 5.6 and Table 7, the phi x T sign in 5.3, the pilot-only sentence (4.3-4.5). Add the within-day-break sentence to 5.1.
3. **N2O floor (read-only, hours):** FTIR detection limit, replicate scatter, EI basis. Keep or soften the Table 7 N2O row accordingly.
4. **Placeholders and nomenclature (user, 30 min).**
5. **Number freeze and one consistency pass over main and supplement** (the source changed during this review).
6. **Separate-pilot-S refit with the pilot share held to at most 25 %** (compute). This decides whether "57 %" survives.
7. **Journal: a late-burning main fraction element scored on NOx, CO, N2O, the NO2 share and phi x T.** Then a saturating f(T), leave-one-day-out, the exponent at 366 K, and a run that separates viscosity from volatility.
