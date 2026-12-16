# Round 8 quorum (2026-12-16, text @ WP21 b5452a4; WP22 applied after): synthesis and next batch

Reviewers: r1 experimental (Sonnet), r2 modeling (Opus), r4 insight (Opus), Codex (gpt-5.x, verified snapshot, 579 lines).

## Verdicts
| reviewer | Turbo Expo | straight to journal |
|---|---|---|
| r1 | accept with minor edits | major, closer than round 7 (wall-area refit, clustered covariance, pilot comparator interval; then the exhaust-level span) |
| r2 | accept with minor revision | major (JEGTP), closer to minor on the writing; none of the round-7 compute run yet |
| r4 | accept after minor revision | major: the decoupled-unmixedness refit, a same-campaign Jet A / HEFA day with a span check, a knee diagnosis |
| Codex | major revision | not direct: budget entries are assumed bounds presented as established; model unfinished; non-identifiability; sensible-heat interpretation; length |

Three in-family rounds in a row at accept-after-minor. Codex's items are now: (1) label the assumed bounds as assumed (text), (2) compute
(wall area, S_pilot, LOO, clustered covariance, kappa_d far points; all queued), (3) length.

## What round 8 found and what was done
- Pilot arithmetic (r2, r4): 2.0 + 0.9 > 2.6; the film and lean zones lose 0.3; Intro said 0.6. Fixed exactly from the zone CSVs (WP22).
- Abstract (r1): slope differences between fuels are day scatter, the campaign term cancels in slopes. Fixed (WP22).
- Budget table vs text (r1, r2): knee "resolved +/-5 K" contradicted the text; gain cancels only in relative slopes; GS190 NOx implies
  0.8 % not 3-3.6 %; 0.005 vs 0.007. Fixed (WP22).
- Knee (r2, r4 path): the break moves 45 K between the two sweep days -> T168: no logged operating variable explains it; the break is
  range-dependent (truncation moves it 30-60 K) (F49) -> T169: a saturating form does not beat the hinge, a quadratic beats both, the
  asymptote is not identified; stable quantities: the initial slope 0.072 g/kg/K and the fraction of the rise done by 450 K (0.53) (F50).
  -> WP23 rewrites the knee as a concave, flattening response with the transition in a 400-450 K band.
- Lean CO (r2, r4): the two-mode network raises lean CO where the data fall: now a limits-table row (WP22).
- Codex reproduced the sensible-heat appendix independently (Cantera 3.0.1: 12.2-15.8 K, 14.7-19.3 %, 22.1-29.5 %): the numbers stand;
  its interpretation point (a local rate sensitivity vs an integrated EI) goes into the appendix as a clause (WP23).
- Codex on the budget: the 5 % / 10 % gains, 2 % sampling, 3 % phi, 0.002 linearity are assumed bounds: the table marks them as such;
  WP23 makes the marking explicit in the caption and the text.
- Codex on independence (item 5): list the ways the model test depends on calibration in one place (WP23).

## Next batch
Text: WP23 (knee rewrite, Codex clauses), then the placeholders (user, T119). Compute (queued, automatic): kappa_d far points, D37 B,
saturating f, S_pilot, LOO x2, r_m + S_589 held; then the wall-area refit (D38). User: T119, T159, T161, T162, T167 (span check), T113.
Round 9 after WP23 (light: r2, r4, Codex). After that the quorum pauses until compute results land; the text items are exhausted.
