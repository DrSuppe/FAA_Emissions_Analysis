# Round 4 quorum (2026-12-15, afternoon) on the proposal text after the restructuring: synthesis and next batch

Reviewers: r1 experimental (Sonnet), r2 modeling (Opus), r4 insight (Opus), and Codex (gpt-5.x, out-of-family) on a verified snapshot.
Text reviewed: docs/paper_ideal/main.tex @ 2127fe7; fixes applied since (WP15/WP16 @ 7e120cf) are listed below.

## Verdicts
| reviewer | Turbo Expo | straight to journal |
|---|---|---|
| r1 experimental | minor revision | major: two papers, circuits never heated separately, closure step unresolved |
| r2 modeling | accept after minor revision | major for JEGTP, not yet for Combustion and Flame |
| r4 insight | accept after minor revision | major: the data in hand cannot close any of the four open alternatives; needs X1 + X2 on one day, then X3 |
| Codex | major revision | not in its present form |

The gap between the in-family trio and Codex is mostly items the trio had already seen fixed in earlier rounds plus two things Codex
caught that the trio did not: the degenerate regression baseline (now F36) and the population inconsistencies (now F37). Both are fixed.

## Fixed in this batch (committed)
F35 Codex math checks (film insensitivity 0.4 %, beta flag wording, node clipping, pilot crossing, pair matching); F36 regression CO bug
(the network is no more accurate than a two-variable regression on NOx and about as good on CO; its value is the per-zone budget and the
mechanism test; abstract, results and Conclusion reweighted); beta per era; richest main bin 0.54; F37 populations (34 of 92, pairs 12
of 16, HEFA 66, pilot-only 38, 2 MPa 16, GS190 30); the finding in the Conclusion and as the first contribution; the 366 K pressure test
in the body; dynamics left open (a progressive suppression would give the same saturating rise); S_589 <= 0.043; thermal-NO citations;
fuel-table provenance; wall-area slip (q = 2 is 79 W/m2K on the real area); appendix pointers and duplicate stubs; abstract 199 words.
Compiles: 20 pages (main text about 14; the rest references and appendices A-E).

## Still open in the text (by hand or pending results)
- "(to be inserted)": heated-vessel setpoint, probe hole diameter, acknowledgments, the McDonald follow-on citation (user, T119).
- The r_m-held two-mode fit (F32) becomes the primary two-mode result once its final stage and the verifier are in: f(589 K) ~ 0.11,
  S_589 interior, the pilot/bin split and the hold-out table recomputed, the pilot-only cost row removed (T126).
- The two-mode value at the lean end (phi 0.37, 589 K) stated from the model output rather than the bias range (T140).
- Unresolved by one or two cases: 203 vs 204 pilot-and-main cases at 0.91-1.03 MPa, 90 vs 92 Jet A cases for CO.

## What "accept straight to journal" needs, by what all four reviewers say
All four name the same decisive step: heat the main and pilot circuits separately at fixed phi on one day, with dynamic pressure
logged (future-testing X1 + X2), and the pressure exponent at 366 K (X3). Without it the mechanism stays "sufficient, not demonstrated",
and no amount of model work changes that verdict. The user has said another test day is unlikely before GT2027; the honest plan is
therefore: make the conference paper as strong as it can be (done to minor-revision level), and build the journal paper around the knee
plus X1-X3 when a test day exists. What can still be done locally raises the journal verdict from "major" toward "minor", not to accept.

## Next batch (toward the journal verdict), in priority order
Compute (D39 chain, after the T127 merge and the D37 final stage; sequential on 8 cores):
1. D37 (B): H-PO cases in the calibration set, NOx residuals only (T127 mask).
2. Saturating two-mode share f = f_max (1 - exp(-(T - 366)/tau)) (the knee; r4, r2).
3. Separate pilot unmixedness S_pilot (r2's "half the rise rides on the pilot").
4. Leave-one-day-out refits of the baseline and the two-mode network, one warm start each (r2, Codex) (T125).
5. Corrected wall areas with window radiation (D38; F34), then the q bracket reported (Codex 2).
Analysis with data in hand:
6. Flagged-case and campaign-perturbation sensitivity of the headline slope; per-era measured slopes stated (r1, Codex 3) (T139).
7. The two-mode value at the lean end from the existing model output (T140).
8. Recirculation flux from the existing PIV, if the PIV files are found (T88 open with the user).
Writing:
9. Adopt F32 as the primary two-mode fit after verification; rewrite the mechanism and novelty paragraphs as "quantitative test of a
   hypothesis that predates this paper" (Codex 4); plan the two-paper split for the journal (T141).
Experiments (future-testing register): X1, X2, X3 decisive; X6 (fine fuel-temperature steps 400-500 K with a fourth fuel) for the knee.
