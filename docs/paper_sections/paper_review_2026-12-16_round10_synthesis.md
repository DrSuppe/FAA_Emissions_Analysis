# Round 10 quorum (2026-12-16, the 12-page paper @ 29a4e3b + stage 5; WP27 applied after): synthesis and next batch

Reviewers: r1 experimental (Sonnet), r2 modeling (Opus), r4 insight (Opus), Codex (gpt-5.x, paper + supplement snapshots, 602 lines).

## Verdicts on the 12-page paper alone
| reviewer | Turbo Expo | straight to journal |
|---|---|---|
| r1 | accept with minor edits | major (unchanged: the experiment has not changed) |
| r2 | accept | minor-to-major (JEGTP) |
| r4 | accept after minor revision | major: the separate-pilot refit with the pilot share capped by F59; a competing element |
| Codex | major revision ("with a credible path to acceptance" including the supplement) | not direct |

## What the compaction did to the verdicts
In-family: unchanged (accept / accept after minor) and all three say the 12-page paper stands alone with pointers. Codex: unchanged (major)
and lists six supplement items it wants back in the paper (slope robustness as four rows, two sweep-day panels or their numbers, the
sensible-heat equation and heat-capacity range, the parameter table, a three-sentence window summary, the pressure pairing tolerances).
r2 also wants the parameter pair S_366/S_589 and two calibration rows back (WP27). The rest is a page-budget decision -> D43.

## Findings shared by several reviewers (fixed in WP27 unless marked)
- The headline "48 to 69 %" upper end is the straight-line fit; the curved day-offset fits give about 45-48 % (r4, Codex) -> "about 45 to 50 % (69 % for a straight line)".
- The N2O paragraph is not defensible as written (r1, r2, r4, Codex): no detection limit or interference check for N2O on record, the ambient
  background recalled and not applied -> provisional, one sentence, conditional limits row; T186 estimates the N2O noise from the data.
- Closure numbers inconsistent across paper and supplement (r1, Codex) -> one set (1.018 / 0.983 / 0.964; 3.4 and 5.3 %; up to 5 % in phi).
- Abstract: the 31 -> 57 % / 71 % sentence over-compressed; "half" vs "two fifths" (r2, r4, Codex).
- F59 (pilot share at most 15-25 %; the slope grows toward lean) missing from the paper (r4).
- Codex audit table (27 rows): wording and population statements (7 K definition, the five unexplained cases, 16 / 12 / 5 pressure cases,
  "fuels never shared a campaign" vs same-era Jet A, the softplus not exactly zero at 366 K, "mean log bias" vs RMS, the 71 % "captures about
  70 %", "evaluated portion begins at 427 K", "half to 70 % across the fitted forms") -> WP28 after WP27.

## New science this round (not from the reviews)
- F60: sensible heat alone gives a fifth of the NOx rise and a third of the CO fall; no network variant reproduces the N2O fall; the pocket
  element is a growing N2O source (conditional on the N2O measurement).
- F58: the closure step is a common 3.3 % plus 1.6 % at 1 MPa; cause not established; the pilot-only argument withdrawn.
- F59: pilot share at most 15-25 % (one day); the fuel-temperature slope grows toward lean.

## Next batch
Text: WP27 (running), WP28 (Codex audit rows), then D43 (user: which supplement items come back at what cost). Compute: queue (sat running;
reorder T182 is the user's call). User rows: T119, T131, T162, T167, T179, T180, T182, T187 (D43). Round 11 after WP28 and D43.
