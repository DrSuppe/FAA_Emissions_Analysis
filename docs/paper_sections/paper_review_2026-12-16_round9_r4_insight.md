# Review 4 (insight), round 9 - GT2027-203162, 2026-12-16

Read: my round-8 review, main.tex (all 1179 lines, `% src` comments skimmed), main.pdf (25 pp.; page map and placeholders via pdftotext, figures not viewed as images). Arithmetic marked "mine" is mine. Memory is [unverified].

## 1. Three standing questions

**Conference verdict: accept after minor revision.** The knee diagnosis was done properly and it changed the claim in the right direction. The paper now reports a concave response with an initial slope, a fraction by 450 K and an unresolved transition. That is what the data support. The remaining conference work is editorial: three placeholders, two internal inconsistencies left over from the knee era (Sec. 4.1-4.2 below), and length.
**Journal verdict: major revision.** What would make it a journal paper now, in order:
1. **The separate-pilot-S refit (queued).** It is still the one run that turns "31 to 57 %, pilot channel too strong" into a number for the element alone.
2. **Decide what the fuel part is.** Either one same-day Jet A/HEFA-SPK rig day with a span check through the line, or reframe the fuel comparison as a bound: "same-era NOx within 2 % (budget ±3-7 %)" is a usable null result. Right now the Intro sets up the fuel comparison as a gap and the paper then cannot close it.
3. **A saturating element.** The element is linear in T_fm and zero below 366 K, while the measured response is steepest at 300-350 K (0.072 g/kg/K). The steepest part of the effect lies where the element is switched off by construction. A saturating f(T) is now motivated by the data, not just a refinement.
4. kappa_d far points, leave-one-day-out, a day-clustered profile band (all unchanged from round 8).
**What it makes me think of; paths it opens.**
- *My round-8 path is closed, and the result is better than my hypothesis.* I suggested the 45 K day shift came from the operating state. It does not. The logged variables agree, and the break moves 30-60 K under truncation, so the "knee" was a fit artefact on a smooth concave curve. Retire the operating-state reading of the instability alternative (Table 8 row 3) accordingly. Progressive suppression is still open, but it no longer has the day difference as evidence.
- *The sign of the curvature is a discriminator the paper does not use yet.* The response is concave in T_fuel. Kerosene viscosity falls roughly exponentially with temperature. Most of its 300-589 K drop happens below about 450 K [Low; recall, Walther/ASTM D341 form], so an atomisation route scaled on viscosity would be concave. Vapour pressure and the approach to flashing grow faster and faster with temperature (convex). They would give the opposite curvature. Density and surface tension fall roughly linearly. So the shape already argues for viscosity or droplet heat-up over volatility [Low; reasoned]. Cheap test (hours, logged data plus a D341 fit to the Table 1 viscosities): plot EI_NOx against ln nu(T_fuel) per sweep day. If it is linear, write one sentence and give Table 8 row 1 evidence. Side check: HEFA-SPK has the lower viscosity (3.8 against 5.9 mm2/s at -20 C), so it has less absolute viscosity to lose, which fits its smaller point slope [Low; the slope itself is unresolved].
- *The main-only series begins inside the unresolved band.* It starts at 427 K, and the flattening was measured on Jet A, not GS190. "Where the response has flattened" transplants a Jet A shape onto a GS190 series. The test is still valid as a main-versus-pilot split. Its "flat part" label is not.

## 2. Is the story coherent now?
**The result, in two sentences (mine):** At matched equivalence ratio, heating Jet A from 366 to 589 K raises NOx by about half, along a concave curve that does half its rise by about 450 K, while CO falls about 19 % per 100 K. The fuel's sensible heat supplies at most two fifths of the rise, so it has to come from where the fuel burns. A network that burns part of the main fuel near stoichiometric recovers most of the rise, including on the main-only series, but this is consistent with that mechanism rather than proof of it. Fuel-type differences are inside the cross-campaign budget.
**Does the front and back say that?** Mostly:
- **Abstract:** yes, but it gives equal space to things that are not the result. These are the paraffinic point slopes, the film sentence and the GS190 exponent. Lead with the Jet A rise, the sensible-heat bound and the shape. Then the network. Fuels last, as one bound clause.
- **Conclusion:** the result is there, but paragraph 2 repeats the pilot arithmetic for the third time (Intro contribution 4, Sec. 5.5, Conclusion). The reader loses the headline in the bookkeeping. One sentence in the Conclusion is enough: "about four fifths of the gain is the bin, the rest a pilot channel that the main-only series says is too strong" (mine: 2.0/2.6 = 0.77).
- **Title:** "Effect of Fuel Type and Temperature" promises a fuel-type effect the paper says it cannot resolve. I raised this in round 8 and still hold it: "Fuel Temperature Effects on NOx and CO in a High-Pressure Piloted Swirl Combustor with Jet A and Paraffinic Fuels" or similar. This is the author's call.
- **Intro:** the first paragraph frames the HEFA-SPK comparison as the gap. Reframe it as fuel temperature first, with three fuels as the context.

## 3. Round-8 items

| Round-8 item | Status |
|---|---|
| Pilot arithmetic (2.0 + 0.9 - 0.3 = 2.6) | Met, and consistent in all three places. It now repeats three times (cut, Sec. 5). |
| Knee wording / per-day diagnosis | Met in abstract, Sec. 5.1, Table 2, Fig. 5 caption, Conclusion. Residue in Sec. 5.5 bullet 3 (Sec. 4.1). |
| Abstract length | Met (about 180 words of source by my count). |
| Paraffinic "full rise" sentence (Conclusion) | Met ("this is not a test"). |
| Lean-CO sign error in Table 7 | Met. |
| Prompt-NO clause, App. F | Met. |
| Gain bounds labelled assumed | Met (text, Table 2 caption). |
| Calibration dependence collected | Met (Sec. 5.5 paragraph). Good. |
| O2 disclaimer three times | Not met (Sec. 3.1 twice, App. B). |
| Split Sec. 5.5 | Not met. It is now about 6 pages (pp. 12-18), worse than in round 8. |
| Placeholders | Not met: geometry "will be checked" (p. 3), vessel "setpoint to be added", Acknowledgments. |
| 16.3 / 9 g/kg sentence | Not met. See Sec. 4.3. |
| kappa_d far points, separate-S refit | Not met (queued). |

## 4. New problems

1. **53 % versus 75 %.** Sec. 5.1 has "0.53 (0.48-0.65) of the rise complete by 450 K". Sec. 5.5 bullet 3 has "about 75 % of the measured rise ... reached by 478 K", and also "the measured response saturates". With the 449 K hinge slopes (0.058/0.015), 75 % by 478 K implies about 70 % by 450 K, not 53 % (mine: 83x0.058 = 4.8; 140x0.015 = 2.1; 4.8/6.9 = 0.70). Either the two numbers come from different estimators (level means against a fit), or one is stale. Give both the same basis, and replace "saturates" with "flattens".
2. **The main-only "flattened region" label** (Sec. 5.5, Conclusion, abstract "above 427 K"). See Sec. 1, third path. Write "over 427-603 K" without "where the response has flattened", or add "on Jet A".
3. **Three rises for one quantity.** A linear-fit rise of "about 9 g/kg" (Sec. 5.1), 7.1 g/kg on the budget cases and 6.6 g/kg on the level means (Sec. 5.5) all describe the 366-589 K rise. The 9 g/kg is a linear fit over a concave curve, so it overstates the 366-589 K rise. Cut it, or say so in one clause.
4. **"Indistinguishable"** (main-only slope 0.0136 ± 0.0008 against 0.0139 from two cases on two other days). The comparison value has no interval, so "close to" is the honest word.
5. **Uncited names in the body:** "Ballal and Lefebvre" (Sec. 4.1, no cite), "Xu et al. 2015, NJFCP report" (Table 1 caption, plain text). Fletcher and Heywood and Ballal and Lefebvre are flagged CITE-NEEDED in Table 9.
6. **The Sec. 5.5 title** "Model-Consistent Combustor-Exit Composition" no longer describes its content, which is mostly the mechanism test.

## 5. Cut list to about 20 pages (for author sign-off)
The body runs pp. 1-19, references pp. 19-21 and appendices pp. 21-25. Moving text to an appendix does not lower the page count, so real cuts are needed. Estimates are mine [Medium; from the page map], given in pages, with source-line counts where the cut is a block.

| # | Section | Cut / move | Est. saving |
|---|---|---|---|
| 1 | Sec. 5.5 | Split at "We therefore test" into 5.5 "Where the rise comes from" and 5.6 "Testing the near-stoichiometric hypothesis". Keep the pilot arithmetic only here. Cut the "three recovery figures" sentence to one clause. | 0.3 pp |
| 2 | Sec. 5.5 | Move the lean-end paragraph (8.2 to 12.6 g/kg, group means) and the lean-CO paragraph to App. D, leaving one sentence each. | 0.5 pp (about 4 source lines of long paragraphs) |
| 3 | Sec. 5.5 | Drop Fig. 10 (model vs measurement scatter). Table 6 carries the same information per set. | 0.5 pp |
| 4 | Intro | Cut contribution 4 to three sentences (no zone arithmetic). Cut the third-gap (pressure) paragraph to two sentences. Cut the roadmap paragraph. | 0.5 pp |
| 5 | Conclusion | Halve it: remove the arithmetic repeat, the sampling-line paragraph (already in Sec. 5.5) and the parameter-identification sentences. | 0.6 pp |
| 6 | Sec. 3.1 | Remove the duplicate O2 disclaimer. Condense the four-assumption film paragraph to two sentences. Move the cross-era ratio arithmetic (0.98/1.16/0.91/1.64/1.02/0.61, phi-offset 3-3.6 %) to App. B. | 0.7 pp |
| 7 | Sec. 4.4-4.5 | Move the set bookkeeping paragraph (case counts per set), the wall-area unit-slip paragraph and the fit-grid objective numbers to App. C, leaving one sentence each. | 0.6 pp, net about 0.3 after the appendix grows |
| 8 | Sec. 5.1 | Keep one row of Fig. 5: the top row, with the per-day breaks given in the text. Remove the duplicated paraffinic-slope sentence (stated twice). Trim Table 3 to 5 rows. | 0.5 pp |
| 9 | Appendices | Compress C.3 (numerical closure) to two sentences and App. E to the pair rule and the T3 term. Shorten the Table 1 caption (move the certificate provenance to a footnote). | 0.4 pp |
| | | **Total** | **about 4.5-5 pp** |

Not cut: Table 2 (budget), Table 7 (costs), Table 8 (alternatives), Fig. 9 (main-only), App. F. They carry the paper's honesty.

## 6. Prioritised follow-ups
1. **Fix 4.1-4.5 (1 h).** 53/75 %, the main-only label, the three rises, "indistinguishable", the uncited names.
2. **Length pass to about 20 pp (half a day, author sign-off on Sec. 5).** Items 1-6 first.
3. **Title and abstract order (author).** Jet A fuel-temperature result first, fuels as a bound.
4. **Placeholders (drawings, vessel setpoint, Acknowledgments; user).**
5. **Viscosity-collapse check (compute, hours, read-only).** EI_NOx against ln nu(T) per sweep day. It may turn Table 8 row 1 from "open" into "favoured".
6. **Separate-S refit (queued), then kappa_d far points.** These decide the model headline.
7. **Journal: a saturating f(T) element, leave-one-day-out, a same-day Jet A/HEFA-SPK rig day with a line span check, and the exponent at 366 K.**
