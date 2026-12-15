# Review 4 (insight), round 5 - GT2027-203162, 2026-12-15

Read: my round-4 review, main.tex (all 1089 lines), main.pdf (20 pp.; pp. 10 and 13 viewed as images; text grepped for placeholders). No analysis folders opened, so numbers are judged for internal consistency only. Anything from memory is [unverified].

## 1. Three standing questions

**Conference verdict: accept after minor revision.** Three things decide it.
1. The finding is now carried end to end: abstract, contribution 1, Sec. 5.1 with the robustness table, and the Conclusion. +48-69 % NOx at matched phi for 366 -> 589 K, sensible heat a fifth to two fifths, slowing above ~450 K within single days, slope 0.036-0.045 in every subset with >= 8 days, break at 443-452 K in 8 of 9. That is a solid, transferable observation [High, internally consistent]. Table 4 answers the "is it one campaign?" objection before a referee raises it.
2. The model is now framed honestly. The regression baseline is correct (no NOx skill, CO about equal, better only at 2 MPa), the r_m-held two-mode fit removes the pilot-only cost, and the lean-end paragraph says plainly that the element recovers less than a quarter of the lean-end rise. A referee has little left to "catch".
3. What still blocks is editorial: five placeholders in the PDF (follow-on citation p. 2, geometry "will be checked", hole diameter "will be added", vessel setpoint, acknowledgments) and a set of stale numbers left from the free two-mode fit (Sec. 3 below: 64 % in the Intro, -0.48 lean bias, "two thirds of the rise", 1.067 vs 1.053). These are exactly the "mix of the two fits" I warned about in round 4, item 3.8. One consistency pass fixes them.

**Journal verdict: major revision; the data in hand cannot make it a journal paper.** Nothing since round 4 changes this, and the round-5 numbers sharpen why. The mechanism the network tests (near-stoichiometric main share) explains the stoichiometric side (phi 0.49: modelled rise 2.3 -> 5.0 of 6.6 g/kg) but not the lean end, where the measured effect is relatively largest (8.2 -> 16.1 g/kg, about +95 %, against ~+40 % at phi 0.49) [my arithmetic on Sec. 5.5 numbers; lean groups from different days]. So the paper's best clue points to a second mechanism the model does not have. A journal paper needs the discriminating data: X1 circuit-selective heating with X2 high-rate pressure in the same runs, then X3 the 366 K exponent. With those it becomes "where heated-fuel NO forms in a staged injector and why it saturates" (Combust. Flame / PROCI class). Without them, the best home is JEGTP as a data-and-model paper, with the knee as the headline.

**What it makes me think of; paths it opens.**
- *The lean end is the real puzzle now.* Heated fuel nearly doubles NOx where the pilot is lean and the main is far from stoichiometric. Candidates that act there: main-flame anchoring moving inward to the IRZ (Philo 2023), so lean main gas meets hot pilot products earlier and longer; and reduced local extinction of lean main pockets as the spray evaporates faster (the network's lean bins sit near the extinction cut). Both are "where/when the main burns" effects, not "how rich it burns". A one-line Conclusion statement that the two-mode element is a stoichiometric-side fix and the lean-end rise needs another source would make the paper more interesting, not weaker.
- *Saturation shape as a diagnostic.* 75 % of the rise by 478 K. A viscosity- or heat-up-limited spray saturates smoothly; a volatility threshold is sharper and fuel-specific. GS190 (narrow cut, IBP 187 / FBP 205 C) vs HEFA (wide cut) at 25 K steps 400-500 K separates them without optics (my round-4 X6 variant, still the cheapest discriminator).
- *Engine relevance.* At take-off T3 ~850-900 K, P3 3-4 MPa [unverified, typical], droplet heat-up is fast, so the knee should move down or vanish: the heated-fuel NOx cost would be a part-power issue. Worth one hypothesis sentence.
- *Thermal management.* A saturating cost means most of the NOx penalty comes with the first ~100 K of heating. Cycle studies trading fuel temperature against heat-exchanger mass should use a curve, not a slope [Medium; follows from Fig. 4 if it transfers].
- *Dynamics.* Table 7 now says progressive suppression would give the same saturating rise. Correct. It also means the dynamics alternative is as well supported by Fig. 4 as the spray one; X2 is not optional for a mechanism paper.

## 2. Round-4 items

| Round-4 item | Status |
|---|---|
| 3.1 Conclusion carries the finding | Met (para 2 of Sec. 6). |
| 3.2a n-at-366 K in the body and Conclusion | Met (Sec. 5.4 end, Conclusion para 4). |
| 3.2b beta numbers cited to Sec. 3.1 | Met (now App. B, per-day medians). |
| 3.3 Dynamics dismissal | Met (Table 7, "excludes only an abrupt switch-off"). |
| 3.4 Lean-end residual vs element | Met in Sec. 5.5 (lean-end paragraph). But Sec. 5.3 still quotes the old -0.48 (see 3.2 below). |
| 3.5a Paraffinic claim, 3.5b "three gaps" | Met. |
| 3.5c Sampling train | Not met: Intro para 4 still motivates it, Sec. 5.5 title still "and the Sampling Train", App. C.3 is a two-sentence stub. |
| 3.6 Wall heat-loss text | Partly. Fragment fixed. Still "q = 1 to 4 to 39 to 157 W/m2K" (garbled), and q is justified by a 166 W/m2K estimate while the model effectively uses 79. Say: q x A is about half the pipe-flow estimate; EIs are insensitive to it (mu* 0.07). |
| 3.7 HEFA H/C, Conclusion qualifier, fifth/two-fifths | Met (all three). |
| 3.8 r_m-held fit primary, no mixing | Mostly; four stale numbers remain (3.2 below). |
| 5.1 old Sec. 5.1 sentence "12 g/kg over 285 K ... median 16.3" | Not met. Still garbled, and 285 K is not the 366-589 K range (223 K). |
| Title | Not changed (see Sec. 3). |

## 3. Headline and title

The headline now matches the finding in abstract, contributions, results and Conclusion. The title does not: "Effect of Fuel Type and Temperature on Emissions in High-Pressure Swirl-Stabilized Flames" would fit any paper on this rig, and the pdftitle metadata is a third wording. Suggestion: "Heated Fuel Raises NOx Beyond Its Sensible Heat, With a Saturating Response, in a Staged Swirl Injector" or shorter "Fuel Heating and NOx in a Piloted Swirl Injector: A Saturating Rise Beyond Sensible Heat" [suggestion; authors' call]. The abstract's last sentence still spends its strongest words on the model ("sufficient but not demonstrated"); end on the knee or on the open mechanism instead.

## 4. New problems

1. **Overreach, "sufficient".** Sec. 5.5 says the element "is sufficient to carry the fuel-temperature rise across three fuels"; abstract and Conclusion say "sufficient mechanism". For Jet A, the only calibrated fuel, it carries 57 % (43-79), and of the modelled +4.8 g/kg only +2.0 goes through the bin (28 % of the measured 7.1); +2.6 comes through the pilot via S_589 falling to 0.036, a value the fit does not identify. Write "can carry more than half of the Jet A rise", not "sufficient". Contribution 1 is fine; contribution 4 and the abstract need the change.
2. **Stale free-fit numbers (mixing fits).**
   - Intro contribution 4: "from 31 to 64 %"; abstract, Sec. 5.5 and Conclusion say 57 %.
   - Sec. 5.3: lean bias "-0.53 baseline, -0.48 two-mode"; Table 5 gives -0.38 for two-mode.
   - Sec. 5.5 zone paragraph: "recovers about two thirds of the rise" (68 %, one case pair) next to 57 % (slope). Either give both with what each is, or drop the case-pair number. Also "11 % of exit NOx in the main stream" sits beside "f = 0.11 of the main fuel": same number, different quantity; a reader will conflate them.
   - Table 3 objective 1.053 / 1.121 vs App. C "objective 1.124" baseline and "1.067" two-mode. If these are different cell counts, say so in one clause.
   - Table 6 rows "total misfit ... not significant by day" and "S_589 held: f 0.03, 35 %" still rest on the free-fit analyses (source comment says TO CHECK). Recompute or mark them as from the earlier fit.
3. **Two measured lean-end levels.** Sec. 5.3: hot lean "about 5 against 12 g/kg" at phi 0.37. Sec. 5.5: 16.1 g/kg measured, ratio 0.45 (7.2 modelled) at phi 0.35-0.40. Reconcile or say the bins differ.
4. **Gating override on the primary mechanism fit.** App. C says the starts-agree rule failed (two warm starts agree, two cold starts stopped at bounds) and was overridden. Disclosed, good, but a referee will ask why two random starts ended at bounds with J 2-3. Two more cold starts from a space-filling design, or a sentence on why the cold starts fail (extinguished-branch basin?), would close it.
5. **Buried result: the lean end has the largest relative fuel-temperature effect.** Stated only as a model deficit. It is a measured result and a mechanism clue; give it one sentence in Sec. 5.1 (with the different-days caveat) and the Conclusion.
6. **Float placement.** Fig. 7 (pressure) prints on p. 13, three pages after Sec. 5.4. Minor, but move it.
7. **Abstract says "a fifth to two fifths"; body gives "a quarter or less" for 300-480 K.** Acceptable now that the body explains both; no change needed.

## 5. Prioritised follow-ups

1. **Consistency pass on the r_m-held fit (hours, no runs).** Fix 4.2 items, the 285 K sentence, 4.3; recompute or relabel the two Table 6 rows. Needs: one integrator, the F39/F40 files, a grep for 64 %, 0.48, 0.13, 7.6, 1.067.
2. **Soften "sufficient" and add the lean-end sentence (minutes).** Abstract, contribution 4, Sec. 5.5 first line of the closing paragraph, Conclusion para 2. Needs: author sign-off on the wording.
3. **Fill or cut the five placeholders and the sampling-train remnant (days, depends on drawings and the follow-on citation).** If the follow-on study is not citable by submission, cut the 72 % sentence rather than leave it.
4. **Two extra cold starts for the two-mode fit (compute, ~1 day, after no other fit runs).** Removes the gating override. Needs: space-filling start design, the rmfix config, verifier check.
5. **X1 + X2 on one test day (rig).** Main-only vs pilot-only heating at 366/478/589 K, fixed phi and split, >= 5 kHz pressure time-aligned to FTIR windows; include phi 0.37 and 0.49 so the lean-end and stoichiometric-side effects are separated. Decides pilot vs main and dynamics vs spray, the two largest open alternatives.
6. **X3 366 K pressure pair (half day, can share the X1 day).** Tests the paper's own falsifiable prediction.
7. **GS190 25 K series 400-500 K (half day).** Volatility vs viscosity as knee driver.
8. **Leave-one-day-out (compute, 11 refits).** Still the honest out-of-sample test for day-grouped data; run after 4.
