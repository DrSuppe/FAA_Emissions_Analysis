# Spec: consolidation after the GT2027 draft submission (2026-12-28, D52)

Goal: with the draft submitted (Overleaf a170a38, tagged submitted-2026-12-22 in the paper repo), consolidate the
project so that (1) the record of what exists, what was done and what is open is accurate and on the dashboard,
(2) the knowledge base holds every noteworthy script, insight, lesson and the paper itself, (3) the likely reviewer
feedback is anticipated and turned into prework, (4) a frozen, documented bundle of the submitted state lives in the
repository, and (5) the cut to the follow-up paper is prepared.

Facts the agents start from: the submitted text is a170a38 and does NOT contain the last correction diff
(docs/paper_ideal/diff_for_overleaf_2026-12-22e.diff); those corrections are camera-ready items. The repo is public
(github.com/DrSuppe/FAA_Emissions_Analysis). The board files are docs/paper_tracking/todo.md (controlled status word,
one-line last column), decisions.md (D-blocks), findings.md (F-rows), docs/dashboard/changes.yaml; the dashboard
scaffold itself is owned by another session (do not edit scripts/fit_dashboard.py or docs/dashboard.toml).

## Workstreams, owners, deliverables
| # | Workstream | Owner | Deliverable | Guard |
|---|---|---|---|---|
| A | Consolidation audit | Opus auditor | docs/paper_tracking/consolidation_2026-12-28.md: inventory (artifacts, scripts, results folders, docs), timeline (WP1-WP56 by week), open items with current truth; a patch list for todo.md statuses; additions to changes.yaml and findings.md where a result has no card or row; draft docs/paper_tracking/goals.md (goal state: GT2027 submitted, camera-ready list, follow-up paper) | may edit changes.yaml and findings.md (append only), goals.md (new); todo.md changes go to the architect as a list |
| B | Anticipated reviews | 3 Opus reviewers + 1 Codex, then 1 synthesiser | docs/paper_sections/anticipated_reviews_2026-12-28/{experimentalist,modeller,editor,codex}.md and synthesis.md with ranked likely comments, each mapped to prework (compute, recompute, text) | read-only on the paper; review a170a38 (papers/2027_TurboExpo_Kayser_Emissions/main.tex), not the ideal |
| C | KB filing | 2 Sonnet filers via the kb-add skill | KB entries for: scripts (by family), specs, analysis insights (findings F1-F93 grouped by theme), the paper (tex + bib), lessons (what worked / did not: merge discipline, quorum method, page-count trims, supplement decision) | dedupe against the ~180 existing FAA entries; pointers only, no copies |
| D | Bundle | Sonnet builder | releases/gt2027_submitted_2026-12-22/: README (what this is, how to rebuild the paper, how to rerun the analyses in order, environment), MANIFEST (every file with a one-line purpose and md5), copies of main.tex (a170a38), references.bib, the corrected ideal + diff e + CHANGES e, snapshots of decisions.md, todo.md, findings.md, the spec list, scripts/paper_figures/, docs/analysis list; no PDF until the user answers the public-repo question | copies, never moves; nothing under papers/ modified |
| E | Migration prep | architect after A and the user's answer | docs/specs/migration_followup_paper.md: what stays (data, model code, reduction), what is frozen (GT2027 tracking), what moves (open mechanism items), proposed structure | waits for the user's repo decision |

## Invariants
- Nothing in papers/ is written. The ideal (docs/paper_ideal/main.tex) is not edited in this round.
- Board discipline: status is one controlled word (done, doing, waiting, parked); the last column is replaced, not appended; history goes to todo_log.md.
- No internal IDs in KB entry titles; entries carry pointers (path, commit, tag), not content copies.
- Every agent reports what it did not do and why.

## Acceptance
A: every open row has a current one-line truth; every result folder under data/processed/analysis and calibration has a findings row or a changes card. B: synthesis lists at most 15 ranked comments with a prework owner each. C: `grep -c` of new entries in the KB index equals the agent's count; no duplicates by title. D: `releases/.../MANIFEST.md` md5s match; README rebuild instructions verified by the builder on a fresh copy. E: written after the user's answer.

## Questions for the user (rows T276-T278)
1. Public repo: may the submitted PDF go into the bundle and a GitHub release? 2. Follow-up paper in this repo (new tracking namespace) or a new repo? 3. Confirm a170a38 is the submitted text (diff e not merged).
