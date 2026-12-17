# D43 board, Reviewer 1 (experimental emissions), 2026-12-17

Basis: main.tex (640 lines) and supplement.tex read at the cited places, not in full. Word costs are my estimates, not measured.
Scores 0-3 = gain in quality and coherence for an experimental reader. Cuts are named by sentence in main.tex.

| # | Candidate | Score | Words | Pay for it by cutting |
|---|---|---|---|---|
| 1 | Pressure pairing tolerances (+ inlet-T sensitivity as a clause) | 3 | ~35 | Sec. 5.4: "The Jet A value lies inside the 0.46-0.60 ... earlier 0.4-0.8 on this rig" (~35 words, comparison with literature, Supplement can hold it) |
| 2 | Heat-capacity range (cp 2.0-2.6 kJ/kg/K) as a clause | 2 | ~12 | Sec. 5.2: "Even a lean flame at phi = 0.5 gives only +22 to +29 %" (~25 words, already in Supp. S5) |
| 3 | Cross-era fuel ratios, one sentence | 2 | ~25 | Sec. 3.2 closure paragraph: "2022 had no 0.5 MPa points, and its 2 MPa value (1.013) equals its 1 MPa value within 0.005" |
| 4 | Fitted-parameter table, remaining two parameters (S pair is back) | 2 | ~35 inline | Sec. 5.3 (line 464): "T3 co-varies with the fuel temperature on most of these days ..." (pilot-only; the Supp. S4 pointer survives in the next sentence's place) |
| 5 | Film-mixing geometry clause (287 mm, 3.4 D_h) | 2 | ~25 | Sec. 3.1: nothing cut if the paragraph repeats the point; else the "Combustion dynamics could not be tested ..." sentence in 5.1 (~15) |
| 6 | Steady-window summary, remaining sentences | 1-2 | ~30 | Sec. 2.4: one clause. Drift criterion (2 % CO2 / 5 % NOx trend) is the only part that matters; 54-143 s and median 31 spectra are already in line 242 |
| 7 | Sensible-heat equation | 1 | ~40 | Sec. 5.2: "From 300 to 480 K the pair is 12 to 16 % against 65 to 87 %" (~20) plus the straight-line 69 % parenthetical |
| 8 | Slope-robustness table (4 rows) | 1 | ~45 | Sec. 5.1: "The model comparisons use the 89 of the 92 ... within 0.001" (~20). The range 0.036-0.045 and the +-0.007 are already in the text |
| 9 | Lean-end measured and predicted levels | 1 | ~30 | Sec. 6.1 bullet on CO worsening is already pointed to Supp. S4; cut the "A concave share is the natural refinement, not tested here" sentence (~15) |
| 10 | Two sweep-day panels or their numbers | 1 | ~30 (numbers only) | "Its location, between about 400 and 450 K, is not resolved" is duplicated by the two breaks already quoted; cut it (~12) |

## Reasoning, candidly
- 1: the 0.5-0.6 exponent is an abstract claim and rests on how 1 and 2 MPa cases were paired. The reader asks first for the tolerances. The inlet-temperature term matters because T3 is 10-20 K higher at 2 MPa; the 0.05-0.10 correction is in the abstract comment, so the body should carry it.
- 2: "up to two fifths, or half for the highest heat capacity" cannot be checked without the range. A clause fixes that. The equation can stay in the Supplement, since the derivation is standard.
- 3: "lie inside the uncertainty budget" is an unsupported number claim today. Same-era ratios turn it into evidence.
- 4: "none at a range limit" is unverifiable without values. Two values and bounds inline are enough, not a table.
- 8 and 10: the text already says the conclusion; the table adds assurance, not content. Panels are the most expensive per unit of value.
- Scores 1 are nice to have, not repairs. I would not trade a sentence for them.

## Ranked list and cut-off
1 pressure tolerances, 2 cp range, 3 cross-era ratios, 4 parameter values, 5 film geometry, 6 drift-criterion clause, then 7, 8, 9, 10.
Recommended cut-off: after 6. Items 1-6 cost ~160 words restored against ~170 named cut. That is about one fifth of a column and the page count should hold.
Everything below 6 stays pointer-only, which matches option B's spirit and still answers the experimental half of Codex's list.

## Caveats
- Word costs and the "one fifth of a column" are estimates, to be checked by a compile.
- I did not verify whether line 198 or the film paragraph in Sec. 3.1 already carries the film geometry; if it does, item 5 drops to 0.
- Cut sentences were chosen for low experimental value, not checked against cross-references. Sec. 5.3's pilot-only sentence is cited from Sec. 6, so check the label before removing it.
