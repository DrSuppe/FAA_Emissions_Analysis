# T210: zone split of the 363 -> 588 K rise on the NOx-equivalent basis

Analyst, 2026-12-17. No model runs (all stored outputs present). Script: `t210_zone_nox_basis.py` (copy of the scratch
script; run from the repo root with `.venv/bin/python`). Answers Codex final audit, "Critical issue with NO-to-NO2
bookkeeping" (`docs/paper_sections/paper_review_2026-12-18_final_codex.md` l. 734).

## 1. How WP20's numbers were made [Verified: reproduced to 0.01 g/kg]

contribution(zone) = `share` x `EI_NOx`, differenced 245 minus 244. `share` is the **NO-basis** share (NO formed in the
zone / NO at the sampling plane, `zone_no_budget.md` Method bullet 1), while `EI_NOx` is NO2-equivalent (NO + NO2).
That mixes the two bases. On the NO basis the film (and the cold unburnt main panel) has a *negative* share because it
converts NO to NO2: film -0.143 at 363 K, -0.076 at 588 K (baseline). The smaller conversion at 588 K then shows up as
a film "gain" of +0.68 g/kg (baseline), +0.44 (two-mode, r_m held), plus +0.21/+0.24 from the unburnt main panel,
which was folded into "other zones". The same NO-basis method is in d37a_verifier.md sec. 5 ("shares on the NO basis,
`share` column, contributions = share x EI_NOx") and in the t207 zone table (65/25 %, 36/59 %, 0/80 %, column
"film + unburnt main" 17/10/26 %). On the NOx basis (`share_NOx`, (NO+NO2 formed)/(NO+NO2 at the plane)) pure NO -> NO2
conversion is zero, as Codex says; the film's NOx share is -0.0005 / -0.0002.

The total per fit is the same on both bases (it is EI_245 - EI_244); only the attribution moves, almost all of it to
the pilot, which is where that NO (and the NO2 it later becomes) was formed.

## 2. Split on the NOx basis, cases 244 -> 245 (363 -> 588 K, one day; measured 12.75 -> 19.84, +7.08 g/kg)

g/kg of EI_NOx; percent of the fit's modelled rise in brackets. NO-basis (WP20 method) value after the slash.
Sources: baseline and free E1 `docs/analysis/reviewer_2026-12-15/zone_budget_{zones,cases}.csv` (tags StageB, E1);
r_m held `/Users/timkayser/.claude/jobs/c4ca384d/tmp/d37a_zone/{elements,cases}_rmfix.csv`; separate pilot
`docs/analysis/reviewer_2026-12-17/t207_zone_elements.csv` + `t207_spilot_runs.csv` (kind = budget). Element-level
shares were aggregated by zone; the aggregation reproduces `zone_budget_zones.csv` to 1e-8.

| zone | baseline (12.77 -> 15.03) | two-mode, r_m held (12.76 -> 17.59) | separate pilot (12.41 -> 15.46) | free E1 (12.25 -> 17.11), info |
|---|---|---|---|---|
| modelled rise | +2.25 | +4.83 | +3.05 | +4.86 |
| pilot | **+2.22 (99 %)** / +1.67 | **+3.04 (63 %)** / +2.59 | **+0.86 (28 %)** / +0.26 | +2.75 (57 %) / +2.28 |
| near-stoich. bin D | 0 / 0 | **+1.85 (38 %)** / +2.01 | **+2.20 (72 %)** / +2.40 | +2.18 (45 %) / +2.36 |
| lean main bins (burning) | -0.04 (-2 %) / -0.04 | -0.13 (-3 %) / -0.18 | -0.13 (-4 %) / -0.17 | -0.14 / -0.20 |
| unburnt main panel | 0.00 / +0.21 | 0.00 / +0.24 | 0.00 / +0.24 | 0.00 / +0.22 |
| recirculation R | +0.06 (3 %) / -0.08 | +0.03 (1 %) / -0.10 | +0.07 (2 %) / -0.01 | +0.03 / -0.06 |
| post-flame core | +0.01 (0 %) / -0.19 | +0.04 (1 %) / -0.16 | +0.05 (1 %) / -0.15 | +0.04 / -0.14 |
| film stream | **+0.00** / +0.68 | **+0.00** / +0.44 | **+0.00** / +0.48 | +0.00 / +0.40 |

Gain between the networks (two-mode r_m held minus baseline, +2.58 g/kg) on the NOx basis: bin +1.85, pilot +0.82,
lean main -0.10, recirculation -0.02, post-flame core +0.03, film 0.00. In words: **1.9 bin + 0.8 pilot - 0.1 lean
main = 2.6** (was 2.0 + 0.9 - 0.3 on the NO basis).

What changes in the message: the bin's part is ~2 g/kg on either basis (1.85-2.20), so "the share's contribution holds
under either pilot treatment" stands. The pilot part grows (shared 2.6 -> 3.0, baseline 1.7 -> 2.2, separate 0.3/0.8 ->
0.9). The baseline's rise is then entirely pilot (99 %), and the shared-law split moves from 54/42 % to 63/38 %
(pilot/bin). Note the t207 table "0 / 80 %" etc. used a third variant (share of the molar NO increase); on NOx it
becomes 0 / 99 %, 38 / 63 %, 72 / 28 % (bin / pilot).

## 3. Paper sentences, `docs/paper_ideal/main.tex` (md5 6fa2ed16182c3ff248b9d74781a54d3d, 690 lines, 2026-12-17 23:50)

Grep hits: "bookkeeping" l. 528, 596 (l. 512 is the unrelated case-set bookkeeping); "two budget cases" l. 596, 608;
"36 %" in prose l. 608 is the slope-recovery 36 % (unrelated, keep); "65 %" and "offset by 0.3" no prose hits.

**l. 528** old: "The film's +0.7~g/kg in the baseline rise is NO-to-NO\textsubscript{2} bookkeeping, not formation."
new: "The film converts NO to NO\textsubscript{2} but forms no NO\textsubscript{x}, so it adds nothing to the baseline rise."

**l. 596** old: "..., +2.6~g/kg comes through the pilot, +2.0~g/kg through the near-stoichiometric bin, and the remaining
0.2~g/kg is the film's NO-to-NO\textsubscript{2} bookkeeping (+0.4) net of the other zones ($-0.2$)."
new: "..., +3.0~g/kg comes through the pilot, +1.9~g/kg through the near-stoichiometric bin, and the other zones
together give $-0.1$~g/kg."

**l. 608** old: "Between the two budget cases, counted by the zone where the NO forms, the bin forms about 2~g/kg of the
modelled rise in both fits (2.0 of 3.05~g/kg here, 1.7 of 4.83 with the shared law), while the pilot part falls from
2.9 to 0.8~g/kg (1.8 in the baseline)."
new: "Between the two budget cases, counted by the zone where the NO\textsubscript{x} forms, the bin forms about 2~g/kg
of the modelled rise in both fits (2.2 of 3.05~g/kg here, 1.9 of 4.83 with the shared law), while the pilot part falls
from 3.0 to 0.9~g/kg (2.2 in the baseline)."

Gain sentence (2.0 + 0.9 - 0.3 = 2.6): not in the current prose (only in `% src` l. 598; it was in
`main_long_2026-12-16.tex` l. 859). If it is restored: "of the 2.6~g/kg gained between the networks, 1.9 is the
near-stoichiometric bin and 0.8 a stronger pilot rise, less 0.1 in the lean main bins."

`% src` lines to update: l. 116 (+2.6 pilot / +2.0 bin), 596-599 (film +0.68 / +0.44, gain 2.0/0.9/-0.2/-0.1,
"remaining 0.2"), 600 (keep the shares, change the conclusion to "NOx-basis film contribution 0.00"), 609 (65/25, 36/59,
80 %). Point them to this file.

Unaffected: l. 528 "about 85 % ... pilot zone and 10-15 % in the recirculation zone" (already NOx shares); l. 648
limits table "The share's contribution, about 2~g/kg, holds under either treatment" (1.9 / 2.2 g/kg, still true).
`main_12pp_2026-12-18.tex` carries the same l. 596 sentence at l. 557 ("on the three budget cases"); same fix.

## 4. Supplement, `docs/paper_ideal/supplement.tex`

No "bookkeeping" (except the case-set subsection title l. 406) and no film/0.7 statement. One affected line:

**l. 395** (Table, shared vs separate pilot) old: "Zone shares of the rise, bin / pilot & 0 / 80~\% & 36 / 59~\% & 65 / 25~\% \\"
new: "Zone shares of the rise, bin / pilot & 0 / 99~\% & 38 / 63~\% & 72 / 28~\% \\"
(If the caption defines the row, add "NO\textsubscript{x}-equivalent basis".)
