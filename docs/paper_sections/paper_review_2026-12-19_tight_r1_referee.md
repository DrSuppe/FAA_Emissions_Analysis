# Reviewer 1 (referee lens, experimental emissions) on the 12-page draft, 2026-12-19

Read: main.tex (md5 per handoff f934b303..., 671 lines), main.pdf pp. 1-12, supplement.tex where pointed to, handoff_2026-12-19.md, todo rows T215/T218/T219/T220, the two 2026-12-18 reviews (none of the items below are in them, except where I vote on a T row).

## 1. Verdict

**Minor revision (accept after minor changes).** The data contribution (heated Jet A vs two paraffinic fuels at about 1 MPa, matched phi, with a per-comparison uncertainty budget and day-level statistics) is original for GT and unusually honest. No reject trigger. The risk is a referee who stumbles on visible typesetting slips and on network numbers the paper itself calls provisional, then reads the dense Sec. 5.3/5.7 with suspicion. One day of tightening removes most of that.

Possible major-revision triggers for a strict referee (cannot be fixed by new work, only framed): (a) the network recoveries are self-declared provisional (wall-area slip, Table 5) yet stated bare in the abstract; (b) analyzer gains and O2 have "no span on record" (l.282, l.288), disclosed and bounded, which is the right treatment; (c) the near-stoichiometric share is zero by construction below 366 K, where the measured response is steepest (l.353), and the limits table does not say so.

## 2. Ranked items

Size in column lines (+ adds, - saves). Score 0-3 = gain in acceptance odds per minute. Confidence on the diagnosis.

| # | What | Where (main.tex) | Size | Why it raises acceptance odds | Effort | Score | Conf. |
|---|------|------------------|------|-------------------------------|--------|-------|-------|
| 1 | **Subscript rendering bug.** Every unbraced `_\mathrm{...}` prints as plain text in the PDF: "apilot" (p.4), "xslot" in Eq. 1 (p.4), "sigma model", "ln(EImodel/EImeas)" (p.5, Table 4 caption), "m_air/P4" and "Tfuel" (p.7, Fig. 6 caption). Wrap the argument: `_{\mathrm{fuel}}`. The braced forms (`\sigma_{\ln}`) render fine, so the class option `subscriptcorrection` is the likely cause. Same pattern 18 times in supplement.tex. Recompile and look at pp. 4, 5, 7, 8, 9. | 327, 330, 336, 374, 386, 419, 495, 505, 522, 523 | 0 | First thing a referee sees on p.4-5; reads as careless and makes Eq. 1 look wrong. Zero risk. | 10 | 3 | [Verified] rendered pages vs source |
| 2 | **One "provisional" where the network numbers first appear** (= T220 #1, T219 H2). Abstract network sentence and the first sentence of 5.7 carry one qualifier; conclusion and Table 5 already do. | 112, 560 | +0.5 | Removes the abstract-vs-Table-5 inconsistency a referee would cite as overclaiming. | 10 | 3 | [High] |
| 3 | **"Sensible-heat bound" is not a bound.** The third-to-two-fifths share rests on the stoichiometric sensitivity, the network gives a quarter, the lean sensitivity half to two thirds (l.458). The abstract (l.112) and conclusion (l.648) state "a third to two fifths of it from sensible heat" without the condition. Add "at near-stoichiometric conditions" (or "by the stoichiometric estimate") in abstract and conclusion; optionally title 5.2 "The Sensible-Heat Estimate". No new number. | 112, 455, 648 | +0.3 | A combustion referee knows the relative thermal-NO sensitivity is larger in leaner, cooler gas and will ask why the smallest estimate is headlined as fact. | 10 | 2 | [High] |
| 4 | **Engineering implication in the Conclusion** (GT committee values relevance). One sentence after "flattens above": for fuel-cooled thermal management, half to 70 % of the NOx penalty of heating to 589 K is already incurred by 450 K, and the level means do not resolve a further rise between 478 and 589 K, while CO keeps falling. All numbers are in Sec. 5.1 (l.421, l.446). Keep it descriptive, no design advice beyond that. | 648 | +2 | Gives the "so what" for engine designers that the paper now lacks; uses 2 of the ~16 free lines. | 15 | 2 | [Medium] on wording, [Verified] numbers |
| 5 | **Lean-end CO claim in abstract and conclusion** (= T219 H1 with T220 #2). The body says the margin vanishes at the low end of the transferable range (20 %, l.467) and that the argument is conditional on three assumptions; the abstract says "more than ... could remove". Either add "probably" / "likely" or drop the comparison clause from the abstract and keep it in the conclusion with "if". Apply T220 #2 (0.883 carried over, delete the "about 0.7 f" clause): saves about 1.5 lines in 5.3. | 112, 467, 648 | -1 | Abstract claims a referee can falsify from the paper's own Sec. 5.3 are the classic "conclusions not supported" box on the form. | 20 | 3 | [High] |
| 6 | **Share is zero below 366 K by construction**, where the data are steepest (0.072 g/kg/K over 300-350 K, l.421; l.353 says this). Add one "structural" row to Table 5: "Share zero below 366 K by construction / the steepest measured part (300-366 K) is carried by the baseline elements only". | 617-619 | +2 | Pre-empts the obvious referee question "your mechanism is off where the effect is largest"; stating it yourself turns an attack into a disclosed limit. | 10 | 2 | [High] |
| 7 | **Fig. 2 notation does not match the text**: figure says "S0, S1: bin spread" and "r_back,main", text uses S_366, S_589 and b; bin labelled "D". Cheapest fix is a caption clause: "In the figure S_0, S_1 are S_366, S_589, r_back,main is b, and D is the near-stoichiometric bin." Regenerating the figure is better if the source is at hand. | 363 | +1 | Method clarity for a reader who never saw the 15-page version; a mismatched schematic makes the model look unreviewed. | 10 (caption) | 2 | [Verified] p.5 |
| 8 | **Fig. 3 centre: day-adjusted CO goes negative** (down to about -2 g/kg). Add to the caption: "Day offsets are removed additively, so some adjusted CO values fall below zero." | 433 | +0.5 | A negative emission index is the first thing an experimentalist circles. | 5 | 2 | [High] on cause (additive offsets), verify in the script |
| 9 | **Abstract jargon**: "The share's part holds under either pilot treatment, the pilot's does not." and "shared pilot unmixedness" are opaque without Sec. 5.7. Fold T220 #5 and #7: "The share adds about 2 g/kg of the modelled rise in both fits, the pilot's part does not hold." and "no better than a two-variable regression for NOx". | 112 | 0 | The abstract is what the committee scores first; two sentences a reader cannot parse cost more than they carry. | 10 | 2 | [High] |
| 10 | **"A leave-one-day-out test was not run."** Folds have since been run (handoff: LOO rmfix 11 folds complete, summary not run). Make it "is not reported here". | 384 | 0 | Keeps the paper true against the repo; no claim either way. | 2 | 1 | [Verified] handoff |
| 11 | **Separate-pilot fit frees r_m** (T219 M8), which 5.7 rejected for its pilot-only cost. No pilot-only number for that fit found in supplement.tex or t207/t211. If none exists, add "its pilot-only NOx is not evaluated here". Do not invent one. | 592 | +0.5 | A careful referee spots the reversal; one honest clause defuses it. | 5 | 2 | [Medium] (search was not exhaustive) |
| 12 | **Table 3 layout**: first column is justified with wide gaps ("Jet A    NOx    slope,") and the fuel-differences row packs three comparisons into semicolon lists. Use ragged-right p-columns (`>{\raggedright\arraybackslash}p{..}`, needs `array`; check it is loaded) and, if it fits, split the last row in three. | 299-306 | 0 to +2 | The uncertainty table is the paper's strongest asset; make it readable. | 15 | 1 | [Verified] p.5 |
| 13 | **Nomenclature**: "mass-fraction-weighted" (l.144) vs "mass-flow-weighted" (l.196, 229); `\phi_{total}` (l.145) unused beside `\phi` (l.160), two definitions of one quantity. Fix the word, delete the phi_total row. | 144-145 | -1 | Small consistency signal. | 3 | 1 | [High] |
| 14 | **Fig. 1** shows LII and OH* fields of view but no probe. Caption clause: "optical fields of view are from companion studies [14,15], the probe is 506 mm downstream (Fig. 2)." | 192 | +1 | Emissions reader otherwise wonders where the sample comes from. | 3 | 1 | [Verified] p.2 |
| 15 | **Abstract "near 1 MPa"** then a pressure exponent: add "and 2 MPa" (187 words now, limit 200). | 112 | 0 | Avoids "where did 2 MPa come from". | 2 | 1 | [Verified] wc |

Net size of items 1-15 if all applied: about +8 lines against ~16 free. Re-check page count after each batch.

## 3. Top five one-day items, in order

1. #1 subscript bug (main + supplement), recompile.
2. #5 lean-CO claim in abstract/conclusion with T220 #2 (net saves space).
3. #2 provisional once in abstract and 5.7 opener (T220 #1).
4. #3 sensible-heat share conditioned on stoichiometric estimate (abstract, conclusion).
5. #6 Table 5 row "share zero below 366 K" plus #9 abstract jargon (same abstract pass as #2, #3, #5).
Then, if time: #4 implication sentence, #7 Fig. 2 caption, #8 Fig. 3 caption.

## 4. Do not touch

- Table 3 content and the "resolved / not resolved" column, and the statement that gain errors cancel in relative slopes (l.288). It is what makes the measurements credible.
- The day-level honesty: 44 % day-to-day spread, "61 of the 92 cases" from two sweep days and the robustness range 0.036-0.042 (l.406); t(10) = 1.24, p = 0.24 (l.390). Removing these would invite the very criticism they pre-empt.
- Table 4 with the regression column and the sentence "The baseline network's value is thus not predictive skill ..." (l.517). It disarms the "over-parameterised model" objection.
- The film-balance paragraph (l.275) with the 0.56 / 0.68 counterfactual ratios. Elegant and convincing.
- The carbon-closure step paragraph (l.282): observed, cause not established, bounded. Keep as is.
- The main-only series paragraph (l.576) including "frozen-model test on held-out cases, not a blind test".
- "The network does not show that this is what happens in the flame" paragraph and the PLIF proposal (l.597).
- Fig. 4 and Fig. 7 compact layouts (apart from captions); Fig. 5 and Fig. 6 are fine.
- Intro "three contributions" paragraph structure (l.181).

## 5. Votes

- **T215**: change the text (l.421, Fig. 4 caption l.441) to 444 K to match the label the reader sees; the 1 K is grid. [High]
- **T218 (a)**: cite Ballal and Lefebvre 1973 beside the textbook, for slot-film physics only; Eq. 1 stays "our assumption". (b): no venue, no year means do not cite; drop the pointer unless submitted to a named journal before Sunday. [High]
- **T219 H1**: keep 35 to 45 % as the measured fall, qualify the comparison ("probably more than", or drop it from the abstract). H2: one "provisional" in the abstract and 5.7 opener. M8: add the clause of item 11, no number unless one exists. Lows: leave.
- **T220 #1** yes, abstract + 5.7 only. **#2** yes, it also saves space. **#3** keep 57 % and add "(58 % on the 89 common cases)" once in 5.7, no headline churn. **#4** yes, restore "about 1.5 standard errors, not statistically resolved" (supports the not-resolved conclusion). **#5** yes ("in both fits"). **#6** leave the body (it already names the mixed-model denominator), skip the 2 MPa case note. **#7** yes ("for NOx"). **#8** yes, caption clause.
