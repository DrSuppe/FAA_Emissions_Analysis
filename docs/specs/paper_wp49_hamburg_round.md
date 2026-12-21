# Spec: WP49, Hamburg half-read round (2026-12-21, D48)

Goal: answer the user's seven questions on the GT2027 paper by targeted edits to
docs/paper_ideal/main.tex (and supplement.tex where content moves), then produce a diff
against the Overleaf commit 25e8618 that the user merges by hand.

## Source of truth and guards
- Edit only docs/paper_ideal/main.tex and docs/paper_ideal/supplement.tex. Never touch
  papers/ (Overleaf clones). references.bib changes go through the architect.
- Before the first edit: `wc -l` = 528, `md5 -q` = 909f99b93176f89c9b40bdb4c9c00727, and the
  marker sentence "Tests in this test article show" is present once. Stop if any check fails.
- Build: `cd docs/paper_ideal && latexmk -pdf -interaction=nonstopmode main.tex`; check
  `pdfinfo main.pdf` pages and `grep -c undefined main.log` = 0. Same for supplement.tex.

## Invariants (the architect's map)
1. First half frozen: lines 1 to 333 (Secs. 1 to 4) keep the user's wording. Allowed there:
   typo fixes, the sentences named in T242, T244, T245, T246, and the citation removals of T243 (architect sign-off 2026-12-21).
2. Numbers: every number in a rewritten passage appears unchanged in the result (same
   value, same precision, same unit). Nothing is recomputed. Verifier diffs the number
   multiset of each touched paragraph before and after.
3. Style (user rules): no rewording for its own sake, few semicolons, plain tone, no
   internal IDs (T-, F-, D-, WP-) in paper text, "Supplement Table S8" form for pointers.
4. Supplement numbering stays S1 to S11 (tables) and S1 to S5 (figures). Content moved out
   of Table 5 lands in Supplement Table S8 (tab:limits_full) as rows, not as new tables.
5. Floats: no float after the references; FloatBarrier before the acknowledgments stays.
6. Target length: 13 pages, reached in this order: (a) Sec. 5.7 compaction and Table 5
   sparsening, (b) then reference cuts (T243) only as far as still needed.
7. Labels and \ref targets keep their names (tab:limits, sec:results_model, eq:fd, eq:entrain,
   fig:zone_mainonly, tab:holdout).

## Items and owners
| Item | Where | Owner | Deliverable |
|---|---|---|---|
| T242 growth-law source | l.299 "The growth law of Eq. (entrain) is our assumption." | sources agent + Codex | verified reference(s) with DOI, one clause of text; architect inserts |
| T245 pre-vaporised fuel | l.322 "The fuel enters pre vaporised ... 15 K on the flame temperature." | sources agent + Codex | precedent reference(s), a vaporization-time bound with shown inputs, two or three sentences; architect inserts |
| T244 softplus | l.311 "The Soft-plus approaches ..." | coder | one or two sentences defining softplus = ln(1+exp(x)) as the smooth ramp, what f does above and below 366 K |
| T246 definitions | first use of "two-mode network" (l.324) and "20-cell grid" (l.332) | coder | one sentence each: baseline = four free parameters (S366, S589, Le, rm), no main fuel near stoichiometric; two-mode = kappa_d free, rm held, adds the phi = 1 bin; grid = reactors per duct segment, 10 in the fit, 20 in the final evaluation (Supplement Sec. S3.6) |
| T247 Table 5 | l.441-463 | coder | shorter cells (target: no cell above three lines at the current widths), detail moved to Supplement Table S8 |
| T248 Sec. 5.7 | l.465-488 | coder | a table (table*, label tab:mechanism) holding: per network (baseline, two-mode shared pilot, two-mode separate pilot) the Jet A slope recovery with its interval, paired gain, share f at 589 K, zone budget (pilot, bin, other) between the budget cases, main-only series rise reproduced, both-circuits slope ratio, pilot-only NOx ratio; prose reduced to the argument |
| T243 references | whole file | coder, last | remove \cite of duplicates only where another reference carries the same claim; list every removal with the reason |

## Acceptance (verifier)
- Build passes, 13 pages, 0 undefined references, no float after the references.
- Number multiset per touched paragraph unchanged (new table included).
- `git diff 3284391 -- docs/paper_ideal/main.tex` shows no change in lines 1 to 333 except the listed sentences and typos.
- Every new citation has a DOI or document verified by the sources agent (Crossref or file in references/).
- Codex read of the diff: findings triaged by the architect.

## Open decisions for the user (board rows)
T239 abstract length, T240 wall-temperature wording, T241 three changed facts, T250 (to be opened) the pre-vaporised answer.
