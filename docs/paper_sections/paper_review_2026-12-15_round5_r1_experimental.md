# Reviewer 1 (experimental combustion and emissions), round 5, GT2027-203162, draft of 2026-12-15

Read: main.tex (all 1089 lines); PDF pp. 8-13 rendered (Table 3-4, Figs. 4-7; I did not render pp. 14-20, appendix judged from source). Memory items marked [unverified].

## 1. Turbo Expo verdict: MINOR REVISION (close to accept after a clean-up pass)

The paper now makes one claim it can carry: heated Jet A raises NOx 48-69 % at matched phi, sensible heat explains a fifth to two fifths, a reactor network shows a hot near-stoichiometric main share is sufficient and not demonstrated. The negative results (regression ties the network, GS190 CO, 2 MPa, pilot-only) sit in the abstract. That candour is the paper's best asset. The robustness table (Table 4) answers my round-4 weakness 1. Remaining flaws are editorial and consistency errors, not science.

Strengths, ranked:
1. A rare data set (heated liquid fuel to 589 K, 1-2 MPa, staged swirl injector, three fuels) with a day-bootstrap slope, a leave-one-era-out table (0.036-0.045 in every subset of 8+ days) and a sensible-heat budget.
2. Closure-aware reduction and the regression baseline in Table 5: the paper tells the reader the network adds no NOx accuracy. Rare, and it makes the CO and mechanism statements credible.
3. The lean-end paragraph, split-by-fuel-temperature zone budget and the falsifier (n at 366 K) turn a fit into testable statements.
4. Fuel Table 1 with certificate provenance and flagged assumptions.

Weaknesses, ranked:
1. The knee. Fig. 4 shows the break is pinned by three fuel-temperature clusters (about 300-370, 480, 580 K); the bootstrap histogram is multimodal (peaks near 410 and 450 K). "449 K" in abstract-adjacent text is stated more sharply than 409-458 K and a three-level design allow. Slowing, yes; a location, only loosely. The headline slope is also an average over this bend, so "0.041 +/- 0.005" is a summary of a non-linear response and the paper says so, but the abstract does not.
2. The mechanism is carried by one fitted number (kappa_d = 4.9 +/- 1.7 on the iid scale, no day-clustered covariance for the r_m-held run, Table 3 caption). Total misfit gain is "not significant by day" (Table 6). Stated honestly; the abstract's 31 -> 57 % is as strong as it can go.
3. Heat-loss implementation: wall areas were 2.54 times too small ("a unit slip found after calibration"), so the model ran at 79 W/m2K where the paper's own estimate (166 + radiation) gives about 250. The paper argues only the product matters, which is true, but then the calibrated L_e and r_m belong to a heat loss 3 times lower than the stated design value. A reviewer will say "fix and refit". The sentence at line 435 ("q = 1 to 4 to 39 to 157") is garbled.
4. Sampling train and instruments: still no span or line test; CO2/NO/CO uncertainty is "not on record". The 4.6 % closure step is unresolved. Acceptable for a conference paper if it stays in the abstract's caveat; it does.
5. Paraffin comparisons: HEFA/GS190 slopes and the GS190 pressure exponent are 3 days / 1 day with no interval. Fig. 6 shows GS190 sits above Jet A at 366 K and 589 K at the same phi while having the smaller slope: fuel differences are as much offset (day, era) as slope. The ratio "0.3-0.6x" framing is gone; good.

Must change (all cheap): the consistency errors in section 3, the placeholders, and one sentence in the Conclusion that the 366-to-589 K comparison rests on three fuel-temperature levels.

## 2. Straight to a journal: NOT yet, MAJOR (unchanged in kind, smaller in degree)

Why: still two papers (reduction/measurement and network mechanism), one injector, one rig, no independent instrument, circuits heated together, closure step unresolved.
- Writing: split in two; one uncertainty section; drop duplicated sampling-train text (now once in the body and once in App. C: acceptable).
- Data in hand: leave-one-day-out for slope AND model skill (the paper admits not run; Table 4 now covers the slope half); mixed-effects model (day random, fuel-specific T slope) replacing pooled OLS plus bootstrap; the 27 cross-day groups as a repeatability number; compare EI where conditions overlap across the 2022/2025 closure step (EI is safe if they agree within about 5 %); measured against modelled CO slope on the matched band (the model's lean CO slope is already known to be wrong, +0.03 vs -0.42); refit with the area slip fixed; ICAO LTO mapping.
- New compute: saturating share f(T); finite-length quench mixer (ties to both n = 0.29 vs 0.57 and pilot-only CO x6.7); ensemble over the four unfitted flow inputs for a NOx band; vapour-pressure/flash model (Table 6 still says "flashing is excluded" from an atmospheric distillation curve at 1 MPa).
- New experiment, my order: X1 circuit-split heating; n at 366 K (one-test falsifier); span gas and line test; film-rate and probe traverse; second analyzer on a subset; spray diagnostics through the knee; HEFA at 2 MPa.

## 3. Status of my round-4 items

- Per-era and cross-day slopes: DONE (Table 4: 2025 0.038 (0.011), 2026 0.046 point, leave-one-era-out). Cross-day scatter of the 27 groups not reported. 2021/2022 per-era slopes omitted (fine, undetermined).
- Regression column in Table 4/5: DONE, and corrected (network no better on NOx, similar on CO). Regression in-sample RMS 0.09 vs network 0.13 is not remarked on.
- Population definitions: DONE (92/89/34/52, 60 of 89, 61 of 92 now consistent by my check).
- CO story vs model: PARTLY. "CO is set by the film" is now "in the model" in abstract and Conclusion, and the lean CO slope miss is reported; the matched-band modelled CO slope is still not shown. "200-300 times too low" line is gone.
- Abstract length: DONE (about 199 words by my count of the source line).
- Film/probe plane caveat in abstract: DONE.
- McDonald follow-on citation, probe hole diameter, vessel setpoint, geometry "will be checked": NOT DONE (see below).
- Stale HEFA H/C sentence, beta pointer, Appendix B opening, stub subsections: DONE.
- Sec. 2.1 "consistent with a fully mixed film" vs "cannot tell mixing": NOT DONE (line 202, and "is that of a fully mixed film", line 298).
- Fig. 5/ei_tfuel caption GS190 ambiguity: DONE (3 cases in band, 9 cases outside, stated). Zone budget negative share: explained in caption.
- "As strong a lever as phi": softened to coefficients 0.16 vs 0.18; acceptable.
- Number drift 0.040/0.041/0.042: DONE (0.041 throughout).
- Sec. 4.2 limits table and pilot-share-open caveat: DONE.

## 4. New problems

1. Number disagreements.
   - Introduction, fourth contribution (line 181): "31 to 64 %"; abstract, body, Conclusion say 57 %. 64 % is the retired free-r_m fit.
   - Sec. 5.3 (line 610): two-mode lean NOx bias "-0.48"; Table 5 gives -0.38 (median ratio 0.69 gives ln = -0.37). Text is stale.
   - Sec. 4.3: "setting kappa_d = 0 raises chi2 by 5.9", while the profile band and Table 3 describe 2.5-5.9e-4. Consistent, but 5.9 is also the upper band edge: a reader may conflate. Say once which is which.
   - Table 4: "Without 2025, day offsets 0.045 (0.039)": a bootstrap sd 6 times its pooled neighbour. Either explain (a one-day-driven offset fit) or flag as unstable. The text sentence "0.036-0.045 with or without offsets" hides it.
   - Table 6 per-era shares (49, 81, 58, 148 %) are model/measured ratios; the new Table 4 gives the measured slopes. A 148 % share on 2021 (not determined) is noise and Table 6 should say "not determined".
2. Claims separated from evidence.
   - "At matched phi the HEFA bias would be about +0.10" (line 411) is a [Medium] estimate from a slope, not a rerun, but is in the body as a result. GS190's -0.30 is not explained by the 2.5 % phi offset.
   - "The near-stoichiometric share ... points to a source that does not need a near-stoichiometric pilot" (Sec. 5.3) is built on 589 K lean cases from different days with "offsets of unknown size" (lean-end paragraph). That is a one-day-pair inference carrying a mechanistic sentence. Soften.
   - The wording "flashing is excluded" in Table 6 against 589 K above the 562 K atmospheric final boiling point and no vapour-pressure curve: still two-sided.
   - Zeldovich rate citation is a placeholder in the source comment.
3. Remaining "(to be inserted)" items: McDonald follow-on citation (line 173, it also supplies the "72 % higher" figure and the motivation); probe hole diameter; heated-vessel setpoint; "geometry will be checked against the drawings" (the model volume 4.681 L rests on it); Acknowledgments; two CITE-NEEDED appendix references (Fletcher-Heywood, Ballal-Lefebvre) with no bib entries. About the unpublished follow-on: if it cannot be cited, remove "72 %" and reword the motivation.
4. Appendix B and others still state the O2 sensor is "of doubtful condition" and that "the analyzer manufacturer has noted the sensor type was discontinued". Keep, but it reads as hearsay in an archival paper; cite the manufacturer note or shorten.
5. Page count: 20 pages with appendices after the bibliography; check the ASME length rule in the author kit [unverified].

## 5. What it makes me think of; paths it opens

- The lean-end numbers carry a story the paper does not tell. Measured rise at phi 0.35-0.40 is +7.9 g/kg on 8.2 (about +96 %), against +6.6 on about 13 (about +50 %) at phi 0.49. Heating helps most where the main flame is closest to blow-out, and CO falls twice as fast there (-0.42 vs -0.20 ln per 100 K). That reads like a main flame that burns better as the spray improves (more main-flame heat release), not only a stoichiometric share. Efficiency against fuel temperature at phi < 0.42 (data in hand) would test it.
- n = 0.57 may be 0.47-0.52 once the T3 rise is removed (Appendix E gives the arithmetic); the regression gives 0.48. The abstract quotes 0.57 for Jet A. Say "0.5-0.6".
- For an engine designer: fuel pre-heat beyond about 450 K adds little NOx and keeps lowering CO. One sentence in the Conclusion, with the one-injector caveat.
- The regression-ties-the-network result is publishable on its own as a lesson on reactor networks whose flow fields are unmeasured. PIV exists for this injector; using it to fix r_p, b and the flame-zone share would make the network a test.
- Paths: X1 (circuit split) decides main vs pilot in one rig day; SAF/composition story (HEFA CO +30 %, GS190 -17 % at similar H/C) needs chemistry that the network cannot supply [unverified: literature on iso-paraffin effects on CO and NOx at engine scale].

## 6. Three most valuable remaining improvements

1. Fix the consistency set in one pass: 64 -> 57 % in the Introduction, the -0.48/-0.38 lean bias, the "(0.039)" cell, Table 6 per-era shares, the garbled q sentence, the Sec. 2.1 mixed-film sentence. Fill or cut every "(to be inserted/added)" item, above all the McDonald follow-on citation and the geometry check. About an hour, removes every obvious reviewer hit.
2. State the knee honestly and add its test: the break rests on three fuel-temperature levels plus a few continuous-sweep days. Report the continuous-sweep days alone (2026-10-15 and 10-22), say the 366-to-589 K claims use three levels, and add the lean-end efficiency/CO-slope comparison above. Data in hand.
3. Close the model's weakest honest gap: refit (or at least re-run the baseline) with the wall-area slip fixed, and show the modelled CO slope with fuel temperature on the matched band. If either changes L_e, r_m or the 31/57 % shares, you want to know before submission; if not, the paper gains a sentence that kills the obvious question.
