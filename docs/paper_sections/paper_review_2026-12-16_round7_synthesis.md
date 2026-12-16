# Round 7 quorum (2026-12-16, text @ T163; WP20 applied after): synthesis and next batch

Reviewers: r1 experimental (Sonnet), r2 modeling (Opus), r4 insight (Opus), Codex (gpt-5.x, verified snapshot).

## Verdicts
| reviewer | Turbo Expo | straight to journal |
|---|---|---|
| r1 | accept with minor revision | major (two papers in one; no independent instrument) |
| r2 | accept with minor revision | major (JEGTP); not yet for Combustion and Flame |
| r4 | accept after minor revision | major: the decoupled-unmixedness refit is now the single most valuable run |
| Codex | major revision | not direct (model error unfixed, structural non-identifiability, uncertainty budget) |

## What round 7 changed (applied in WP20, fb6af9e)
- A real defect found by r4: three sentences sat behind "% src:" comments on the same line and never printed (lean bias, the full-range
  main-only rises, the phi 0.47-0.51 sentence). Restored; every long comment line checked.
- The attribution made exact (r2): the baseline's pilot rise on the budget cases is +1.7 g/kg, the two-mode's +2.6; of the 2.6 g/kg
  gained between the networks, 2.0 is the near-stoichiometric bin and 0.9 a stronger pilot rise; the shared pilot channel is too strong on
  the main-only series, so the 31 % base is itself uncertain. Main-only test in the abstract. The 71 % matches the plateau only (element
  0.0097 vs measured 0.0136 g/kg/K), kappa_d range 35-85 %. One-sided cross-campaign systematic (up to 5 %, 2025-26 vs 2020-22).
  O2 as a diagnostic only. H/C +/-0.04. Conclusion split.

## Codex's remaining items, with owners
1. Model implementation error (wall areas) and unfinished calibration (interim band): compute, queued (D39 chain, then the wall-area refit D38).
2. Structural non-identifiability of the mechanism: the S_pilot and the r_m + S_589-held fits (queued) decide what 57 % means; LOO queued.
3. Uncertainty budget beyond repeatability (NO, NO2, CO calibration; campaign effects; phi; sampling): T166 (data in hand + what exists).
4. Sensible-enthalpy derivation: T165 (appendix from the existing arithmetic).
5. Main-only experiment overinterpreted: WP20 reweighted it; re-read next round.
6. Pressure-scaling interpretation: already softened (0.5-0.6, one-sided T3 correction); re-read.
7. Length (23 pages): the page limit is the user's (T119); the cut list exists (round 3).

## Next batch
Data in hand: T164 (modelled CO slope on the matched band; efficiency and CO vs fuel temperature at phi < 0.42 at 1 MPa; the knee from
the two continuous-sweep days alone), T165, T166. Compute: as queued. User: T119 placeholders, T159 (D3343 constant), T161 (test-team
questions), T162 (deciding test), T113 (PT/DAQ records). Then round 8.
