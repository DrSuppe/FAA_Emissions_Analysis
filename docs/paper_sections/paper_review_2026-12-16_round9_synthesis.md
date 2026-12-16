# Round 9 quorum (2026-12-16, text @ WP23 9ec7f1e; WP24-WP26 applied after): synthesis and next batch

Reviewers: r2 modeling (Opus), r4 insight (Opus), Codex (gpt-5.x, verified snapshot, 558 lines). r1 skipped this round (its round-8 list was
exhausted except the placeholders).

## Verdicts
| reviewer | Turbo Expo | straight to journal |
|---|---|---|
| r2 | accept (two text fixes before camera-ready) | minor-to-major (JEGTP); Combustion and Flame not yet |
| r4 | accept after minor revision | major: S_pilot refit; a same-day Jet A / HEFA rig day or the fuel part as a bound; a saturating f(T); LOO |
| Codex | major revision | not direct: wall-area error unfixed; assumed bounds; sensible-heat authority; mechanism; statistics; length |

Four in-family rounds at accept or accept-after-minor. Codex's structural items are compute (queued) plus length (D42, user).

## What round 9 found and what was done
- The knee is gone from the text (WP23) and r4 closes its "operating state sets the knee" path: the knee was a fit artefact on a smooth curve.
- r2/r4: the 75 % by 478 K vs 53 % by 450 K basis clash -> T172: the 75 % "from level means" is unsupported (four 589 K cases, no resolved
  rise above 478 K); the day-offset fits give two thirds to three quarters (F52) -> WP26. T172 also found the 6.6 g/kg phi-0.49 measured
  rise quoted against the models includes a 2 MPa case (30 g/kg); re-based at 1 MPa in WP26.
- r4's viscosity path -> T170: no viscosity or drop-size proxy removes the curvature; the response is linear in 1/T on the pooled sweep
  days, which is both ln viscosity and ln vapour pressure, so atomisation and volatility cannot be separated by the shape (F51); one
  paragraph in Sec. 5.1 (WP25) and future-test X11.
- WP24: flattens not saturates; the main-only series starts at 427 K in the flattening part; the three rises labelled by population; the
  film's +0.68 is NO-to-NO2 bookkeeping (the editor checked the CSV: the film forms no NO; the brief's premise was wrong); element inactive
  below 366 K; sensible heat "up to two fifths, or half for cp 3.0"; bare names cited or reworded; Sec. 5.5 retitled.
- WP25: Codex's 28-row audit applied; three of its rows showed real errors in the paper: the film correction bound (now 0.2-0.5 % by
  phi), the "7-10 sd to stoichiometric" (holds at 366 K only; 14-19 at 589 K), and one 2 MPa case inside the "1 MPa" slope set (0.041 with,
  0.039 without). Log-to-percent conversions made consistent (14 %, 26 %, 36 %). Softplus form of f(T) printed. P3 and P4 defined.

## Open after this round
Text: WP26 (in progress). User: D42 length pass + title (T171); placeholders (T119); D3343 constant (T159); test-team questions (T161);
deciding closure test (T162); span check (T167); PT/DAQ records (T113). Compute (queued, automatic): D37 chain (hpo running), S_pilot,
LOO x2, r_m + S_589 held; then the wall-area refit (D38). Codex's remaining asks that need data: NO/NO2/CO span (T167), same-campaign
fuel day (X-items). Round 10 only after compute results or the user's length decision: the text items are exhausted.
