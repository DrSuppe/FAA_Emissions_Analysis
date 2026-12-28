# Reviewer response plan (overnight 2026-12-15): address the four-reviewer read of the draft

Source: docs/paper_sections/paper_review_2026-12-14_{r1_experimental,r2_modeling,r3_editor_fuels,r4_insight,synthesis}.md.
Goal: by morning, every must-fix item and every "insight" item that can be done with data in hand has either a finished analysis
(docs/analysis/reviewer_2026-12-15/) or proposed paper text (docs/paper_draft/addition/, integrated into docs/paper_ideal/main.tex),
and a second reviewer round has judged the result. Items needing new experiments or multi-day compute are listed, not attempted.

## Work packages (one agent each; all read-only on data volumes; model runs only in WP7, at most 2 workers, because the S_589 profile and
then the D37 refit use 8 cores all night)
| WP | item(s) addressed | agent | output |
|---|---|---|---|
| WP1 model section text | synthesis 2, 5; r2 items 1, 5, 6, 7; r4 "state the mechanism" | writer (Opus) | docs/paper_draft/addition/model_section.md: replacement passages with anchors |
| WP2 mechanics + figures | synthesis 4, 9, 10; T116 | coder/editor (Sonnet) | docs/paper_ideal/main.tex edits (mechanical only), regenerated model_meas numbers/figure, docs/paper_draft/addition/abstract.md |
| WP3 knee / superheat / circuits / sensible heat | synthesis insight 1-3; T115 | analyst (Opus) | docs/analysis/reviewer_2026-12-15/t115_superheat.md + figures |
| WP4 instability covariate | r4 insight 4 | analyst (Sonnet) | docs/analysis/reviewer_2026-12-15/instability_covariate.md |
| WP5 fuel properties table | synthesis 8; r3 fuels | scout (Sonnet) | docs/paper_draft/addition/fuel_table.md |
| WP6 literature verification | all [unverified] citations in r1-r4 | scout with web (Sonnet) | docs/literature/reviewer_citations_2026-12-14.md + bib entries |
| WP7 per-zone NO budget + model phi slope | r2 item 2, "forthcoming" budget; r4 | analyst (Opus) | docs/analysis/reviewer_2026-12-15/zone_no_budget.md + figure |
| WP8 data-reduction / uncertainty text | synthesis 1, 6, 7; r1 items 1, 5 | writer (Sonnet) | docs/paper_draft/addition/reduction_section.md |
| WP9 integration | all addition files into docs/paper_ideal/main.tex | editor (Sonnet), after WP1-8 | main.tex |
| WP10 second reviewer round | judge the result | r2 + r4 personas (Opus) | docs/paper_sections/paper_review_2026-12-15_round2_*.md |

## Rules for every agent
- Paper text: plain prose a newcomer can follow, no internal IDs ([U6], F25, T93, D35), few semicolons, casual tone, change the user's
  sentences only for factual errors or misleading phrasing; write new or corrected passages only, each with an anchor (the exact existing
  sentence it replaces or follows). Every number traceable to a file named in a comment line of the addition file.
- Confidence tags on reasoned numbers; no invented values or citations; literature from memory marked [unverified] until WP6 confirms it.
- No commits by agents except where the brief says so; the architect merges and commits.

## Not attempted tonight (journal-level or new experiments)
Leave-one-day-out refits (11 x 5 h), PIV/CFD-derived flow inputs, model-error term, paraffinic surrogate, competing network layout,
main-only / pilot-only heating tests, probe traverse, line test, second analyzer. Listed in the synthesis for the journal path.
