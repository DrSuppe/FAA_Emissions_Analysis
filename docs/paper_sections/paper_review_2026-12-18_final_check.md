# Final check before the Overleaf diff (2026-12-18)

Read-only pass over docs/paper_ideal/main.tex (708 lines; main.pdf 15 pp, same timestamp as the .tex, no `??`), supplement Sec. S3.7 (`sec:spilot`, Table `tab:spilot`) and Table S10 (`tab:screened`). Line numbers are main.tex unless marked S.

## 1. Internal contradictions

Checked and consistent: 31 % (23-46) at L112/183/587/607/619/687. 57 % (43-79) at L112/183/593/619/665/687. 40 % (29-60) at L112/183/619/665/687. 71 / 81 % at L112/183/603/619/687. The zone split +3.0 / +1.9 / -0.1 of +4.83, and 2.2 of 3.05 / pilot 3.0 -> 0.9 (2.2 baseline), at L538/607/619/665/687 agrees with S tab:spilot (38/63, 72/28 %). 44-48 % and 68 % at L112/183/446/485/685, with 70 % (51-83) explained once at L446. 7.0 / t(10) 1.24 / p 0.24 / 75 % at L398 and L644, with no 7.1 / 1.20 / 79 % left in visible text (the L607 "+7.1 g/kg" is the one-day measured rise, not the old chi2). HyChem +0.7 / -1.9 / -1.8 % gives a 2.5 % difference (L378), consistent, and no other 2.5 % appears in either file. Lean: 42 / 45 / 35 % -> 34 / 38 / 26 % after the 0.883 deduction, 20 % -> 9 %, and 0.7f about 8 % all check out (L493). Abstract and Conclusion carry 35-45 %.

Remaining items:
1. **57 vs 58 %.** S tab:spilot row "Slope recovery, 89 Jet A cases" gives the shared pilot 58 %, while L593/619/665/687 say 57 % "on the same 89 Jet A cases". Fix: set S tab:spilot to 57 %, or say in its caption why the statistic differs.
2. **"Paired rise ... +49 % measured" (L619).** S tab:spilot computes it on *three* re-run cases. S10 and the L637 caption call the 1.49 an *unpaired bin mean* over 11 cases. A reader also sets +40 % (82 % of 49) against the 57 % slope recovery, and +49 % against the 44-48 % headline. Fix at L619: "on three re-run cases ... +49 % measured (unpaired bin mean, Supplement Table S7/spilot)".
3. **Two-mode lean CO +59 % (L647) vs 1.55 (+55 %) in S10** (and "30 to 55 %" in the S10 text). Same element, different network (as-configured vs corrected wall areas). Fix: add "(as-configured areas)" at L647 or quote the S10 value.
4. **Screened rows run on a different network.** The L637 caption and L659-663 say "forward screen on the fitted network". S10 says the corrected-area network at the two-mode parameters, with a bin-off baseline of 1.26 (not the baseline fit). Fix: L637 caption, add "(network with corrected wall areas, two-mode parameters, bin off)".
5. **Δχ² placement (L398).** "1.124 and 1.067 on the 10-cell fit grid; Δχ² = 7.0" reads as if 7.0 came from the 10-cell J values (those give 5.9). Fix: "Δχ² = 7.0 on the 20-cell grid".
6. **Placeholders (2).** L239 "(setpoint to be added)" and L697 "Acknowledgments to be added." Both need user input before submission. They are fine for the diff if flagged.
7. Minor (verify, not necessarily edit): L485 says 0.012-0.013 /K × 12-16 K gives "15 to 19 %". The extreme pairing gives 14-23 % (the src gives 0.0129 at 2400 K, 0.0118 at 2500 K). Confirm that Supplement S5 states the pairing. A stale src comment at L494-499 still reads "42 % regression, 38 % level means, 26 % pairs". It is invisible in the PDF but contradicts the 34/38/26 two lines above it.

## 2. Prose hidden behind %

None. Every line starting with % is a `% src`/`% note`/`% CITE-NEEDED`/template comment. None holds a paper sentence with ~ or \ref. The paragraph at L297 that WP34 restored is visible.

## 3. Over-claims against the paper's own caveats

1. **Abstract L112:** "CO falls ... at the lean end by 35 to 45 %, more than the fitted near-stoichiometric share alone could remove" is unconditional. The body (L493) makes it conditional on uniform yield and the fitted f, says the margin vanishes at 20 %, and rests it on one day of pairs. The Conclusion (L685) keeps the condition. Fix: add "if its CO yield is typical" (abstract is 187 words, so this fits under 200).
2. **Abstract L112:** "differ from Jet A only within the cross-campaign uncertainty". The comparisons are same-era (L297, Table unc_budget "same era ... not resolved"). Fix: "within the measurement uncertainty".
3. **L607:** "The pilot part arises because the shared unmixedness law also narrows the pilot distribution". The baseline already has a 2.2 g/kg pilot part (L619), so the shared law only adds about 0.8. Fix: "The pilot part, 2.2 g/kg already in the baseline, grows because ...".
4. **L624:** "The data favour a hot main fuel that is partly near stoichiometric" is stronger than the objective gain allows (t 1.24, p 0.24, one day 75 %) and stronger than the 40 % under the other pilot treatment. Fix: "The data are consistent with ...".
5. **L619:** "The two fits therefore bracket the attribution" with only two pilot treatments, and intervals that overlap (29-60 vs 43-79). Fix: "span" instead of "bracket" (optional).
6. **Abstract/Conclusion vs L655:** the limits table calls all network numbers provisional pending the wall-area recalibration. Neither the abstract nor the Conclusion says so. Fix: add "(provisional, wall-area recalibration pending)" after "71 to 81 %" in the Conclusion (L687). The abstract has no room, which is acceptable if the Conclusion carries it.

## 4. Verdict

Nearly ready for the diff. The numbers that WP33/WP34 changed are consistent across the abstract, Introduction, Sec. 5.5-5.7, the limits table and the Conclusion. Edits needed first (one line each):
- S tab:spilot: shared-pilot slope recovery 58 % -> 57 % (or explain).
- L619: mark the +26/+40/+49 % paired rise as three re-run cases against an unpaired bin mean.
- L637 caption: screened rows use the corrected-area network at the two-mode parameters with the bin off.
- L647: label the +59 % as the as-configured network (S10 gives +55 %).
- L398: "Δχ² = 7.0 on the 20-cell grid".
- L112: "... could remove if its CO yield is typical"; "within the measurement uncertainty".
- L607: "The pilot part, 2.2 g/kg already in the baseline, grows because ...".
- L624: "favour" -> "are consistent with".
- L687: add "provisional, wall-area recalibration pending".
- Leave L239 and L697 flagged for the user. Optional: L619 "bracket" -> "span", L485 pairing check, L494-499 stale src comment.
