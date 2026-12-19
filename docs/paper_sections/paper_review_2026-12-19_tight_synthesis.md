# Pull-tight quorum on the 12-page draft, synthesis (T221, 2026-12-19 evening)

Readers: R1 referee (paper_review_2026-12-19_tight_r1_referee.md), R2 clarity (…_r2_clarity.md), R3 modelling (…_r3_modelling.md), R4 strategy (…_r4_strategy.md), Codex independent read (…_tight_codex.md, high reasoning, 125k tokens). Base: main.tex md5 f934b303 (tag paper-12pp-night-2026-12-19), 12 pages, about 16 column lines (cl) free. Constraint set given to all: one working day, no new compute, 12-page cap, house style, no invented numbers.

## Verdicts
| Reader | Verdict |
|---|---|
| R1 referee | Minor revision. Nothing triggers reject. Risks: unqualified network numbers in the abstract, a subscript typesetting bug, the share being zero below 366 K where the data are steepest. |
| R2 clarity | First column gives question and answer but not the data; 22 terms used before definition; about ten overloaded sentences; abstract and conclusion differ in three qualifiers. |
| R3 modelling | Numbers hold up (recomputed against fit folders). Weak spots: uneven hedges, three status sentences made stale by this week's compute, one robustness claim contradicted by Table 5. |
| R4 strategy | Accept about 55-65 % as is, 70-78 % after a day [Low]. No quotable one-sentence claim; placeholders visible; Fig. 3 is the paper's figure but sits on p. 7 with a result-free caption. |
| Codex | Accept after revision. Experimental contribution carries the paper; network interpretations stated more firmly than the evidence permits. |

Common thread, all five: the draft must separate (1) the repeatable measured response, (2) the sensible-heat estimate, (3) the conditional network reading, and label each as what it is in the abstract and conclusion.

## A. Applied now as WP42a (claim-neutral, zero decisions, 12 pages kept)
Verified before applying; every item reversible by `git diff paper-12pp-night-2026-12-19 -- docs/paper_ideal/main.tex`.
1. Subscript rendering bug [Verified on the page image]: every `_\mathrm{...}` printed as plain text (apilot, xslot, Tfuel, EImodel/EImeas, sigma_model). Braced to `_{\mathrm{...}}`: 15 sites in main.tex, 18 in supplement.tex. 0 cl.
2. l.384 "A leave-one-day-out test was not run" was false (11 rmfix folds finished 2026-12-19 07:19) -> "is not reported here". 0 cl.
3. Table 5 wall-areas row (l.624) "a recalibration ... is in progress" -> "has not yet converged" (F84, F85: both area-corrected fits failed the gate). Supplement S3.5 l.345 "will be repeated" -> "has run but has not yet passed the convergence check". 0 cl.
4. PLIF expanded at first use (l.597). 0 cl.
5. The pressure exponent n was never defined (R2, Codex): "With EI proportional to P_4^n, from pairs matched ..." at l.495. 0 cl.
Also fixed outside the paper: findings F86 compared kappa_d against the area-corrected 4.7e-4; against the paper's two-mode fit (4.9e-4) the shrink is 3.8-fold, not 3.6 (R3; recomputed from the three fit.json files).

Not applied although mechanical: the two placeholders (l.235 setpoint, l.660 Acknowledgments) are the user's; Fig. 7b grey series caption is T220 item 8.

## B. Pending user rows, with the quorum's votes (decide these first, they are the cheapest wins)
| Row | Item | Votes | Recommendation |
|---|---|---|---|
| T220-1 | "provisional" at first mention of network recoveries (abstract, 5.7) | 5 of 5 yes | Yes. One word in the abstract, one in the first sentence of 5.7. +1 cl. |
| T220-2 | 0.883 carried over; delete "about 0.7 f" | R1, R3, R4 yes | Yes. -1.5 cl. |
| T220-3 | 57 % (92) vs 58 % (89) | R1: keep 57 %, add 58 % once with the 89-case population; R3: settle | Keep 57 %, one clause naming the 89-case 58 % where Table S5 is cited. |
| T220-4 | HEFA CO "about 1.5 standard errors, not statistically resolved" | R1, R3, R4 yes | Yes. +0.5 cl. |
| T220-5 | "numerically close to", "in both fits" | R1, R3, R4 yes | Yes. R3: this alone does not fix the "either pilot treatment" over-claim; see T225. |
| T220-6 | 2 MPa case and the 44 % denominator | R1: leave body; R3: yes | One clause for the 44 % denominator (sd of the day slopes as a share of the pooled slope); leave the 2 MPa case. |
| T220-7, 8 | "for NOx"; Fig. 7b grey series | R1, R4 yes; R2 flags 7b | Yes to both. |
| T219 H1 | lean CO 35-45 % vs 20-45 % | R1, R3, R4: qualify, do not pick | "about 35-45 %, with the margin vanishing at a 20 % fall" in abstract and conclusion. |
| T219 H2 | one more "provisional" | all | Covered by T220-1. |
| T219 M8 | separate-pilot fit's pilot-only cost | R1, R3: add "its pilot-only NOx is not evaluated here" | Yes, no number exists for the cost; say so. |
| T218 | citations | R1, R4: cite Ballal and Lefebvre 1973 beside the textbook; drop the McDonald draft pointer | As voted. |
| T215 | 444 vs 443 K | split: R1 text to 444, R4 keep 443 (R4 would move Fig. 4 out, T226) | Keep 443 K in the text unless Fig. 4 stays and the user prefers one number; then relabel the figure. |

## C. New forks (owner=user rows T223-T226)
- T223 Intro last paragraph (l.181, about 16 cl, repeats the abstract). Codex: replace by the three questions the paper asks (frees about 10 cl). R4: keep, add a "so what" sentence (+2 cl). Recommendation: the questions version with the so-what folded in; this funds everything below.
- T224 Claim-precision pass in abstract and conclusion (Codex 2, 3, 4, 5, 6; R1 4; R2 5): (a) "44-48 %" labelled as the day-adjusted fitted rise, straight line 68 %; (b) "a third to two fifths" labelled as a stoichiometric thermal-NO estimate (network a quarter, lean sensitivity half to two thirds); (c) the main-only test named as the four-point GS190 rise on one day above 427 K, two-point reference slope; (d) pressure exponent "at 589 K"; (e) screen sentence l.597: the baseline already gives 1.26 (Table S10 verified), so "only those ... add NO" becomes "raise the ratio above the baseline's 1.26 to 1.32-1.40"; (f) restart disclosure at l.390: two starts from earlier optima reached the minimum, two random starts did not; the profile band is local and provisional (+3 cl, displaces the 10-cell objective values). Recommendation: all six; net 0 to +4 cl after T223.
- T225 F86 clause (R3): in 5.7 after "holds under either pilot treatment": "but shrinks to about a quarter when the unmixedness at 589 K is held at its baseline value (Table 5)". Uses only the paper's 0.03 vs 0.11; F86 reproduces the 0.03 with r_m held; no gate call needed. Recommendation: yes, +1 cl; abstract and conclusion unchanged.
- T226 Space: R4 moves Fig. 4 to the supplement (about 13 cl, makes T215 moot); Codex moves Table 5 (30-35 cl). Recommendation: keep Table 5 (R1 adds a row to it, R3's clause and R4's honesty argument rest on it); move Fig. 4 only if the 12 pages overflow after T223-T225.

## D. Editor items after sign-off, no decision needed but care required (WP42b)
1. R2's 22 undefined-before-use terms (its section 3) and the "pilot's part does not" elision (abstract, intro, conclusion): body says the pilot part changes 3.0 to 0.9 g/kg, so "survives ... changes with it" after the user confirms the meaning.
2. Codex's five length-neutral rewrites: l.282 closure, l.374 screening sentence, l.406 robustness subject, l.421 fraction by 450 K (-1 cl), l.592 recovery comparison.
3. Caption work: Fig. 2 key (S0/S1, r_back,main vs S_366/S_589/b in the text; three burning nodes plus an extinguished one), Fig. 3 note on negative day-adjusted CO and 90 vs 92 cases, Table 4 n column (common cases or not), 363/588 K vs 366/589 K at l.580.
4. Emission-index basis sentence (NOx as NO2, UHC as CH4) if the supplement l.170 confirms it; +2 cl.
5. Checks before touching: UHC "0.03-0.08 g/kg" at l.446 against Fig. S3 (Codex sees 0.4-0.5 values); "about 11 %" vs 10.9/12.8 at l.650; the 68 % comparator labelled "day-offset linear fit"; bib note slides 6, 8 and 25 for the ASCENT deck; Tables S1 and S5 overflow their columns (supplement only).
6. R1's Table 5 row: the share is zero below 366 K by construction, where the measured slope is steepest (0.072 g/kg/K); +2 cl.
7. R4: a conclusion sentence for fuel-cooled designs (half to 70 % of the rise is incurred by 450 K, numbers from l.421); Fig. 3 caption stating the finding.

## E. Do not touch (R1, R4 agree)
Sec. 2 measurement and uncertainty treatment, Table 3, the day-bootstrap evidence, Sec. 5.1 slope robustness, the fuel comparison paragraph, Table 5's disclosure content.

## F. What was verified by the architect, not taken on trust
- Subscript bug: page 4 image before and after. Abstract length: 187 words (R2 right, R4's 208 wrong). l.384 LOO sentence: present and false. Table S10 baseline ratio 1.26: present at supplement l.729. kappa_d: 4.898e-4 (rmfix), 4.708e-4 (areafix), 1.298e-4 (S_589 held) from the fit.json files.
- Not verified: Codex's UHC 0.4-0.5 reading of Fig. S3, the 68 % straight-line figure, the ASCENT slide numbers, the restart-criterion statement in S3.2. Each is flagged in D5 as a check before editing.

## G. Day plan (about 4 h of editing plus the user's decisions)
1. User: decide B and C on the dashboard (30 min reading, the votes are above).
2. Editor A: T220/T219/T218 wording plus T223-T225 as agreed (90 min).
3. Editor B: D1-D4 and D6-D7 (90 min), D5 checks first.
4. Verifier: diff against this file, recompile, 12 pages, page images of every equation page (30 min).
5. User: placeholders, Overleaf diff Sunday morning.
