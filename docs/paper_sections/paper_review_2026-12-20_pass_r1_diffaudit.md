# Pass R1: substantive diff audit, A (docs/paper_ideal/main.tex, Overleaf import with "MB changes V2") vs B (main_wp42d_annotated.tex, tag paper-13pp-wp42d-2026-12-20)

Reader 1, 2026-12-20. Read-only audit. Line numbers are A's unless marked B.

## Method

- Both files read in full. B's `%` comment lines were stripped before comparing.
- Number check [Verified, computed]: every numeric token from `\begin{abstract}` to `\end{document}` was extracted from both files (with `\%` protected) and the two multisets compared. The **only** differences are (a) the acknowledgment grant numbers (A: 13-C-AJFE-PU-038, FA9550-23-1-0403, "Project 67"; B: placeholders, "project 067") and (b) the numbers inside B text that A dropped (wall-area row "10 %", "4 %", S_366/S_589; Conclusion "over 366 to 589 K" and "Below 366 K"). **No body, table or caption number was changed by the co-author pass.**
- Labels, `\ref`, `\eqref` and `\cite` multisets are identical in A and B [Verified, computed]. No ref points at a missing label.
- Abstract length (wc -w, includes LaTeX tokens): A 234, B 210 [Verified, computed]. The template asks for 200 words or less.

## Difference table

| # | Section | B wording | A wording | Kind | Recommendation | Conf. |
|---|---|---|---|---|---|---|
| 1 | Sec. 2 (l. 216-218) | `\subsection{Diagnostics}` then the sampling text | `\subsection{Diagnostics}` (empty) immediately followed by a second `\subsection{Combustor}` | structural | Fix: delete l. 218. As is, the PDF shows an empty 2.3 Diagnostics and a duplicate "2.4 Combustor" holding the sampling text, and Test Matrix becomes 2.5 | [Verified] |
| 2 | Sec. 5.2 title (l. 368) | "The Sensible-Heat Estimate" | "The Sensible-Heat Bound" | claim changed | Restore B. The section's own text says the lean sensitivity "is not a bound", and the network gives a quarter vs the stoichiometric third to two fifths, so it is an estimate, not a bound | [High] |
| 3 | Conclusion, para 2 end | "Below 366 K, where the response is steepest, the share is zero by construction, so that part of the rise is unexplained." | absent | content lost | Restore B (one sentence). It is the honest limit that pairs with Table 5 row "Share is zero below 366 K"; without it the conclusion only flags the gap above 427 K | [High] |
| 4 | Before `\section{Conclusion}` (l. 487) | `\FloatBarrier` | absent (`placeins` still loaded) | structural | Restore B so Tables 4-5 and Fig. 7 cannot drift past the Conclusion. Re-check page count after (architect reports 13 pp) | [High] |
| 5 | Table 5, "Wall areas" row | "...a refit with the geometric areas at 2.0 reaches the same optimum within 10 % in S_366 and 4 % in kappa_d, with S_589 unidentified, but its multistart check is incomplete, so the configured-area numbers stand and the network numbers are provisional" | "...A refit with the geometric areas at 2.0 has not converged yet, so the network numbers remain provisional" | claim changed / content lost | Fix. A undersells (drops the reassuring same-optimum result) and is slightly wrong: Supplement Sec. S3.5 says the recalibration "has run but has not yet passed the convergence check". Proposed: "A refit with the geometric areas at 2.0 lands within 10 % in $S_{366}$ and 4 % in $\kappa_d$ of this optimum, but its convergence check is not finished, so the network numbers remain provisional." | [High] (10 %/4 % trace to B provenance, not to the supplement text) |
| 6 | Conclusion para 1 | "a third to two fifths of it from the fuel's sensible heat by a stoichiometric thermal-NO estimate" | "Between one third and two fifths of this increase comes from the fuel's sensible heat." | qualifier dropped | Fix: add back "by a stoichiometric thermal-NO estimate". Sec. 5.2 gives a quarter in the network, so the bare statement overclaims | [High] |
| 7 | Conclusion para 1 | "at the lean end by 35 to 45 % over 366 to 589 K" | "At the lean end it falls by 35 to 45 %." | qualifier dropped | Fix: append "from 366 to 589~K" (the preceding sentence is per 100 K, so the unit basis is ambiguous without it) | [High] |
| 8 | Sec. 4.2 (l. 311) | "of the main fuel, with T_fm the main-circuit fuel temperature, burns in one bin at phi = 1 ..." | "of the main fuel, with $T_{fm}$ the main-circuit fuel temperature, **fuel** burns in one bin ... recycle. **Here $T_{fm}$ is the main-circuit fuel temperature.**" | typo-grammar | Fix: delete the stray "fuel" before "burns" and the repeated definition sentence | [Verified] |
| 9 | Sec. 4.1 (l. 297-299) | no blank line after `\end{equation}` | blank line before "of the core flow present at the slot" | typo-grammar (structural) | Fix: delete the blank l. 298, otherwise the sentence continuation starts an indented new paragraph | [Verified] |
| 10 | Intro para 1 | "...but, to our knowledge, a fuel-temperature series ... and none at matched equivalence ratio has compared Jet A with a HEFA-SPK." | "As far as we know, however, a fuel-temperature series ... No study at matched equivalence ratio has compared Jet A with a HEFA-SPK." | qualifier dropped | Fix: the split leaves the second novelty claim unhedged. Proposed: "To our knowledge, no study at matched equivalence ratio has compared Jet~A with a HEFA-SPK either." | [High] |
| 11 | Intro para 1 | "Engine and rig measurements of **their** gaseous emissions exist [5 cites]" | "Gaseous emissions from engines and rigs have been measured [5 cites]" | claim changed (scope) | Fix: "Gaseous emissions of these fuels have been measured in engines and rigs". As written it reads as a generic statement, losing the link to paraffinic fuels | [Medium] |
| 12 | Abstract | 210 words | 234 words (split sentences, "The contribution of the share ... The contribution of the pilot does not.") | structural | Fix: cut back to <=200 (e.g. merge the two "contribution" sentences: "The share's part holds under either pilot treatment, the pilot's does not."; "approximately" -> "near") | [Verified] count, [Medium] on whether ASME enforces it |
| 13 | Abstract | "a third to two fifths of it from sensible heat" | "...is attributable to sensible heat" | claim changed (slightly stronger) | Keep A or soften to "comes from sensible heat by a stoichiometric estimate" if words allow | [Low] |
| 14 | Title (l. 83) | "High-Pressure Swirl-Stabilized Flames" | "High- Pressure Swirl Stabilized Flames" | typo-grammar | Fix: "High-Pressure Swirl-Stabilized" (stray space breaks the compound; may have been a manual line-break attempt, check with the user) | [High] |
| 15 | pdf metadata (l. 49-50) | all 8 authors; pdftitle = paper title | pdfauthor only Tim J. Kayser; pdftitle "Fuel type and temperature effects on combustion products in high-pressure..." | structural | Fix: restore B's pdfauthor and pdftitle (invisible in print, visible in PDF properties and indexing) | [High] |
| 16 | Keywords | 4 keywords | adds "emissions, FTIR, CRN, fuel effect" | new content | Keep, but write "chemical reactor network" instead of "CRN": the acronym never appears in the body | [High] |
| 17 | Acknowledgments | placeholder award number and managers; "ASCENT, the FAA Center of Excellence for Alternative Jet Fuels and the Environment, project 067"; FAA disclaimer "Any opinions, findings ... do not necessarily reflect the views of the FAA." | real award 13-C-AJFE-PU-038, managers Habibzadeh and Johnson, "ASCENT, Project 67"; adds DURIP FA9550-23-1-0403 (high-speed imaging); disclaimer dropped | new content / content lost | Keep A's numbers (co-author supplied, cannot be checked against the body or supplement). Restore the FAA disclaimer and the ASCENT expansion (ASCENT papers normally carry it [Medium]). Ask whether the DURIP imaging line belongs: no high-speed imaging is used in this paper [Medium]. Fix grammar "through ASCENT, Project 67 through FAA Award" | [Medium] |
| 18 | File header (l. 1-8) | absent | comment "This is a work in progress / I am still processing some data / I am also making plots" | new content (comment) | Harmless in PDF; delete before submission | [Verified] |
| 19 | Nomenclature | full sentences with articles; one parenthetical for the S pair | article-dropped wording; S-pair entry split into fragments "One pair shared by all pilot and main banks. A separate pilot value is tested in Sec.~5.7" | typo-grammar | Keep A's terser style but make the S entry one clause: "...levels, one pair shared by all banks (separate pilot value in Sec.~\ref{sec:results_model})". Use `\ref`, not the hard-coded 5.7 (5.7 is correct today [Verified: Results is Sec. 5, Mechanism Test is its 7th subsection]) | [High] |
| 20 | Nomenclature vs body | T_fuel "mass-fraction-weighted average" | T_fuel "mass-fraction-weighted mean" | pre-existing inconsistency (also in B) | Fix: body says "mass-flow-weighted mean" three times (l. 186, 214, 140). Change the entry to "mass-flow-weighted" | [Verified] |
| 21 | Table 5 row "Share ... below 366 K" | "Share zero below 366 K & By construction (Eq. fd); the measured slope is steepest there ..., so the element addresses the response above 366 K only" | "Share is zero below 366 K & Set to zero by construction (Eq. fd). Since the measured slope is steepest there ..., the element addresses only the response above 366 K" | harmless rewording | Keep A. **The row is present in A** (not lost) | [Verified] |
| 22 | Table 5 float | `table*[t]` | `table*[ht]` | layout | Ignore (`h` is ignored for two-column floats) | [High] |

Everything else in A (Sec. 2-5 body, all captions, Tables 1-4) is sentence-splitting of B with the same numbers and the same hedges ("not resolved", "provisional", "point estimate", "not demonstrated", "indicative only" all survive) [Verified by reading both and the number multiset check].

Counts by kind: number changed 0 (body); claim changed 4 (#2, #5, #11, #13); qualifier dropped 3 (#6, #7, #10); content lost 2 (#3, part of #5/#17); new content 4 (#16, #17, #18, part of #19); typo-grammar 5 (#8, #9, #14, #19, #20); structural 5 (#1, #4, #9, #12, #15).

## Ranked restore/fix list

1. Delete the stray `\subsection{Combustor}` (l. 218). 1 min.
2. Retitle Sec. 5.2 back to "The Sensible-Heat Estimate". 1 min.
3. Restore the Conclusion sentence "Below 366~K, where the response is steepest, the share is zero by construction, so that part of the rise is unexplained." 2 min.
4. Restore the qualifier in the Conclusion: "...comes from the fuel's sensible heat by a stoichiometric thermal-NO estimate", and "from 366 to 589~K" after the lean 35 to 45 %. 3 min.
5. Fix the Table 5 wall-area row with the wording in #5 (keeps the same-optimum result, matches Supplement S3.5). 3 min.
6. Fix Sec. 4.2 l. 311 (stray "fuel", duplicate T_fm definition) and remove the blank line after Eq. (1). 2 min.
7. Restore `\FloatBarrier` before the Conclusion, recompile, confirm page count and float order. 5 min.
8. Trim the abstract back to <=200 words. 10 min.
9. Re-hedge the Intro novelty claim (#10) and the "their emissions" scope (#11). 3 min.
10. Title hyphenation, pdf metadata, "CRN" keyword, FAA disclaimer, nomenclature T_fuel wording and `\ref` in the S entry. 8 min (disclaimer and DURIP line need a user/co-author answer).

## A is better than B here (keep)

- Sentence splitting throughout Sec. 2-5: long comma chains in B (e.g. Sec. 4.3, 5.1, 5.5, Mechanism Test) are now readable, with no lost hedge or number.
- Acknowledgments carry the real FAA award number and project managers instead of placeholders.
- Keywords add "emissions" and "FTIR", which are what the paper is about.
- Table 5 "Share is zero below 366 K" row and the knee/pressure/ei_phi captions read more clearly.
- Conclusion para 2 splits "provisional, wall-area recalibration pending" into a stated reason ("This result is provisional because ..."), which is clearer for a reader skimming the conclusion.
- Sec. 2.1 states explicitly that $P_4$ is the pressure used in the results.
