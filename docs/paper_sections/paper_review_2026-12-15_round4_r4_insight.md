# Review 4 (insight), round 4 - GT2027-203162, 2026-12-15

Read: my round-1 and round-2 reviews, the round-3 verdict, main.tex (all 1043 lines), main.pdf (19 pp.; pp. 9-12 viewed as images), docs/paper_tracking/future_testing.md, findings F32-F35. No analysis folders opened, so numbers are judged for internal consistency. Tags per the project ladder; anything from memory is [unverified].

## 1. Three standing questions

**Conference verdict: accept after minor revision.** Three things decide it.
1. The finding is now real and in the abstract: +48-69 % NOx at matched phi for 366 -> 589 K, sensible heat a fifth to two fifths of it, and a slowing above ~450 K that is shown within single test days (Fig. 4). That is a new, transferable observation for a staged liquid injector [High, internally consistent].
2. The paper is now honest about what the network is for. "Adds no NOx accuracy over a two-variable regression" is the sentence that makes the rest credible. Very few CRN papers say this. Keep it.
3. What still blocks is editorial, not scientific: four placeholders (follow-on citation, geometry "will be checked", vessel setpoint, acknowledgments), a Conclusion that has lost the finding (Sec. 3 below), and the pending F32 refit, which changes Table 3, Table 5 and three numbers in the text.

**Journal verdict: major revision; not yet a journal paper, and the data in hand cannot make it one.** The paper now lists its own open alternatives (Table 6: spray property, flame anchoring, dynamics, pilot share) and the data close none of them. A journal paper needs one discriminating data set. In order of value: X1 circuit-selective heating with X2 dynamic pressure logged in the same runs (one day), then X3 the exponent at 366 K. With X1+X2, the paper becomes "where the heated-fuel NO forms in a staged injector, and why the response saturates". That is a Combust. Flame / PROCI-class question. Without them it stays a high-quality JEGTP data-and-model paper at best. My recommendation from round 2 stands: conference = data + reduction + network; journal = the knee and its mechanism, built on X1/X2.

**What it makes me think of now that X1-X7 are registered.**
- The register is the right list, but X6 misses the cheapest discriminator the rig already has: GS190 is a narrow cut (IBP 187, FBP 205 C, Table 1), HEFA is wide (143-268 C). A volatility-controlled knee should be sharp and fuel-specific for GS190; a viscosity-controlled one should be smooth and similar across fuels. A GS190 temperature series at fine steps 400-500 K on one day separates volatility from viscosity without new optics [Medium].
- The engine question: at take-off T3 is ~850-900 K and P3 3-4 MPa [unverified, typical cycle values]. Droplet heat-up and evaporation are already fast there, so the knee should move to lower T_fuel or shrink. If so, the heated-fuel NOx penalty is a part-power (cruise, approach) issue, not an LTO-cycle one. That is the sentence a program manager needs, and the paper can say it as a hypothesis.
- Fuel-cooled thermal management then carries a NOx cost that saturates: most of it comes with the first ~100 K of heating. Engine cycle studies that trade fuel temperature against heat-exchanger mass should see a cost curve, not a slope [Medium; follows from Fig. 4 if it transfers].
- Instability-NOx coupling: Hodge 2025 reports suppression of an 825 Hz mode with heating. A progressive suppression is exactly what produces a smooth saturating curve. The register is right to make X2 co-located with X1.
- Diesel analogy is cited now (mueller2009, siebers2001). The lift-off analogue here is Philo's inward flame shift. Combining X1 with OH* or OH-PLIF flame-base position at 366/478/589 K would test whether the knee is an anchoring knee.

## 2. Round-2 conditions

| Round-2 condition | Status |
|---|---|
| Within-day slope | Met (day bootstrap 0.041 +- 0.005; knee within two single days). |
| Placeholders filled or cut | Mostly. Sampling train cut correctly. Still open: follow-on study "(citation to be inserted)" (Intro), geometry "will be checked against the drawings", vessel "setpoint to be added", acknowledgments. Probe hole diameter is gone from the text; check it is intended. |
| Flash-boiling contradiction | Resolved. Alternative 1 is now "a spray or atomisation property ... without any flashing". |
| One slope with knee caveat | Mostly. 0.041 is the only Jet A slope and Fig. 5 says it averages over the bend. But Sec. 5.1 para 2 still has "a rise of about 12 g/kg over the 285 K heating range" in a garbled sentence ("... compared with a median of 16.3 g/kg in the matched set"). Replace with the 48-69 %. |
| Abstract carries the finding | Met. |
| Finding as a contribution | Partly. Contribution 4 is the *mechanism test*, not the *finding*. The knee and the 4x-over-sensible-heat result are not a listed contribution. |
| Dynamics in the alternatives | Met, as "could not be checked" (100 Hz channels). See 3.3 on the argument used. |
| Two-mode linear vs saturating | Met (bullet 3, "signature of the knee"). |
| n at 366 K as falsifiable test in the Conclusion | Not met. It sits only in Appendix E, last sentence. |

## 3. New problems from the restructuring

1. **The Conclusion has lost the headline.** It opens "NOx is controlled by equivalence ratio and fuel temperature" and moves straight to the network's 31 %. No 48-69 %, no sensible-heat fraction, no saturation above 450 K. A reader of abstract + conclusion gets the finding once. Add one paragraph at the top of Sec. 6 with those three numbers.
2. **Does the main text carry the argument without the appendices? Mostly yes, with two leaks.** (a) The pressure section's explanation of the low model exponent and the n-at-366 K prediction live only in App. E. The prediction is the paper's sharpest falsifiable statement; it belongs in Sec. 5.4 and the Conclusion. (b) Sec. 4.1 cites beta 0.84-0.88 / 1.07-1.14 to "Sec. 3.1"; those numbers are only in App. B. Conversely, Sec. 4.4 still carries screening mu* values that duplicate App. C. The reduction appendix works well; the closure history in App. B is the right move.
3. **The dynamics dismissal argues the wrong way.** Table 6 says "the smooth, step-free NOx trend over 304 to 549 K argues against a switch-off of an instability". It argues only against an abrupt switch-off. A progressive suppression gives a smooth saturating curve, which is what Fig. 4 shows. Write "argues against an abrupt switch-off; a progressive suppression would give the observed bend and cannot be excluded".
4. **The best mechanism clue and the mechanism are not connected.** Sec. 5.3 puts the missing hot-fuel NOx at the lean end (phi 0.37: ~5 vs 12 g/kg) where the pilot is lean. Yet the two-mode network barely moves the lean branch (Table 4: -0.53 -> -0.48). So the element does not recover the residual that is cited as pointing to it. Either report the two-mode value at phi 0.37, 589 K, or say plainly that the element is fitted where the pilot is rich and does not explain the lean-end residual. As written, a careful referee will find this tension himself.
5. **Intro claims contradict each other.** (a) Para 1: gaseous emissions of paraffinic fuels vs fuel temperature at engine pressure "have not been reported", while para 3 cites McDonald 2021 measuring GS190 (a paraffinic GTL) vs fuel temperature at 1 and 2 MPa on this rig. Restrict the claim to HEFA-SPK. (b) "The data set addresses three gaps" then lists only "First". (c) The sampling-train paragraph (para 4) motivates a question the paper no longer answers, and the Sec. 5.5 title still promises "the Sampling Train".
6. **Wall heat loss text is inconsistent after F34.** Sec. 4.4 justifies q = 2 from a pipe-flow h of 166 W/m2K, then says q = 2 corresponds to 79 W/m2K on the real area. The pipe-flow argument now supports a q x A twice the one used. Also a sentence fragment follows: "a day, so a fixed q does not hide a fuel-temperature effect." Rewrite: q x A is fixed, the emission indices are insensitive to it (mu* on EI small), and the 79 W/m2K is below the pipe-flow estimate.
7. **Leftovers from round 3.** HEFA "H/C awaits the lot certificate" (Sec. 5.3) contradicts Table 1 (2.162). The Conclusion repeats "about the full measured rise for HEFA-SPK and GS190, which were not in the calibration" without the "weaker test than it looks" qualifier that Sec. 5.5 gives. "Sensible heat a fifth to two fifths" in the abstract takes the generous range; the 300-480 K pair gives a quarter or less. State both or one, not one in the abstract and both in the body.
8. **F32 will change the story for the better, and the text must follow it consistently.** If the final stage confirms kappa_d ~4.9e-4 with r_m held at 0.082, then: the pilot-only cost row in Table 5 goes away; f(589 K) becomes ~0.11 [my arithmetic, 4.9e-4 x 223 K]; S_589 moves from "<= 0.043, box limit" to an interior ~0.04, so the "+2.8 g/kg through the pilot because S_589 falls to 0.014" paragraph must be recomputed; Table 4's two-mode pilot-only +0.87 must be redone. The r_m-held version should become the primary two-mode result, because it adds one parameter and moves nothing else. Do not publish a mix of the two fits.

**Is the headline now the finding?** In the abstract, yes. In the title, Intro contributions and Conclusion, no. Title "Effect of Fuel Type and Temperature on Emissions ..." is generic. Something like "Fuel heating raises NOx far beyond its sensible heat in a staged swirl injector" would tell the reader what is new [suggestion; title choice is the authors'].

## 4. Results that deserve the headline

1. **The saturating rise, 4x the sensible-heat effect, within single days.** Already in the abstract. Needs the Conclusion and a contribution line.
2. **The pilot-stoichiometric crossing is visible in the data.** The within-day NOx-phi slope breaks at global phi ~0.45, where the metered pilot crosses phi = 1 (F35 item 4 confirms 2.21 phi). This is direct evidence that the pilot sets NOx below that point, independent of the model. It is buried in Sec. 5.3.
3. **The missing hot-fuel NOx sits where the pilot is lean** (Sec. 5.3), with the caveat of 3.4.
4. **The regression baseline result.** A four-parameter CRN adds no NOx skill over ln EI ~ phi + T_fuel, but transfers CO out of range where the regression is two to three hundred times low (Sec. 5.5). That is a useful, general methodological finding for anyone calibrating CRNs on rig data.
5. **Opposite CO behaviour of two paraffins** (GS190 0.83, HEFA 1.30 of Jet A). Interesting for certification, but confounded with era; keep it as a reported observation, as now.

## 5. Prioritised follow-ups

1. **X1 + X2 together (one test day).** Main-only and pilot-only heating at 366/478/589 K, fixed phi and split, with a >= 5 kHz pressure transducer time-aligned to the FTIR windows. Needs: heater control per circuit (exists), one Kulite/PCB port, one day. Decides pilot vs main and dynamics vs steady spray in one go; the paper's two largest open alternatives.
2. **Finish F32 and make it the primary two-mode fit (data in hand, days).** Needs: final stage + verifier, recompute zone split and Table 4/5, and report the two-mode NOx at phi 0.37, 589 K (item 3.4). Cheapest step that removes a stated cost of the mechanism.
3. **X3 with a 366 K pair (half a day, can share the X1 day).** Matched 1/2 MPa pairs at 366 K. Needs: air flow 1.2 kg/s at 2 MPa at low fuel temperature. Tests the paper's own falsifiable prediction (n falls if NO is in-pocket, rises if post-flame).
4. **GS190 fine-step temperature series 400-500 K (X6 variant, half a day).** Needs: GS190 stock, 25 K steps, same phi. Narrow cut vs wide cut separates volatility from viscosity as the knee driver, without optics. Add PDPA at the injector exit if available.
5. **Leave-one-day-out validation (data in hand, compute only).** Stated as not run. With 11 calibration days, it is the honest out-of-sample test for day-grouped data and would replace the interpolation-only 478 K argument. Needs: 11 refits; run only after F32 settles and no other fit occupies the machine.
