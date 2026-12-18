# Editor B report, 12-page cut (D46, T212), 2026-12-18

Base verified before editing: main.tex 671 lines, md5 a6fb21f71d776de6268e405e4e9f0c23 (match, commit 37b76c7).

## Page counts
| State | main.pdf | supplement.pdf | main.tex lines |
|---|---|---|---|
| Base (Editor A) | 13 (9 words on p. 13) | 15 | 671 |
| After B2 + B9 (one compile) | 12 | 15 | 671 |

Free space on page 12: the reference list ends balanced in both columns at y = 626 pt, against 722 pt on the full page 11, i.e. about 96 pt per column, roughly 8 lines of reference text per column (about 16 column-lines in total). That is above the five-line condition, so B4-B8 were not applied. Reserve untouched.
No undefined or multiply defined references and no LaTeX errors in main.log or supplement.log.
main.tex now: 671 lines (edits were inside paragraphs), md5 b5a5c07589a174f04285048da73a76d6. supplement.tex: 743 lines.

## B2 (separate-pilot bookkeeping)
- Separate-pilot paragraph (spec l.620): deleted parentheticals "(0.097 against the held 0.082)" and "($0.145 \pm 0.030$)" (S3.7 holds both values; 0.082 still in the paper elsewhere). Deleted the paired-rise sentence (+26/+40/+49 %): S3.7 Table tab:spilot holds it, deletion plus pointer. Moved the J-comparison sentence ("The refit fits ... $\Delta\chi^2$ about 2.2, Supplement Sec.~S3.7).") to S3.7 verbatim with its src line, since Delta chi2 2.2 and "slightly worse" were not in S3.7. Moved "Its pilot-only NOx and lean CO were not evaluated." to S3.7 verbatim (Editor A had already removed the limits-row copy, so it was not "in the limits row"). Added the pointer "(Supplement Sec.~S3.7)" at the end of the paragraph's first sentence (the old pointer left with the J sentence).
- Kept: 40 % (29-60 %), the jointly resampled sentence (9 pp (6-15), 18 (14-26), a third (27-39 %)), the 81 % main-only sentence, the zone sentence (2 g/kg, 3.0 -> 0.9 g/kg), the bracket sentence and the closing sentence. DEVIATION: the spec lists "the jointly resampled gains sentence" for the move but also keeps "paired gain 9 pp (6-15)", which only exists in that sentence. I kept it (no rewording allowed). S3.7 already says the same in its own words, so it could be deleted outright if the 9 pp need not be in the paper (it costs about two lines).
- The spec's keep phrase "the share's contribution (about 2 g/kg) holds, the pilot's part does not (3.0 -> 0.9 g/kg)" does not exist verbatim; its content is kept through the existing zone sentence and closing sentence, unchanged.
- Zone paragraph (spec l.608): "Over the profile band of $\kappa_d$ it would range from about 35 to 85~\%." moved verbatim to S3.7 with its src line (the src line also stays in the main text because it supports the 0.0097 there).
- Mechanism bullets (spec l.594): "Within single test days the shares are 51 and 27~\%." deleted.

## B9 (repeats)
- Intro: "(68 % for a straight line with day offsets)" and "(about a quarter in the network with everything else frozen)" deleted. 31 -> 57 (about 40) bracket kept. "About a quarter" still in Sec. 5.3.
- Conclusion: ", 0.072 g/kg/K at 300 to 350 K," deleted (0.072 stays in Sec. 5.1); "about 40 % when ... main unmixedness law" deleted (sentence now ends "40 to 57 % for Jet A."); ", and the 31 % base rests on the same pilot channel" deleted. "(provisional, wall-area recalibration pending)" kept. Not touched: "(68 % for a straight line)" in the abstract and conclusion opening (not in the spec).
- Sec. 2: "The circuits were heated together, except in one GS190 series ... (Sec.~\ref{sec:results_model})." deleted (citation ascent67presentation2023 still used three times).
- Results intro: "Of the other 20, 16 lie near 2 MPa ..." moved to S3.8 after the slope-set case-map sentence, with a src line. Its \ref{sec:results_pm} is written "Sec.~5.1" in the supplement (no cross-document references there; the other supplement pointers into the paper use literal numbers).

## Not applied
B4, B5, B6, B8, B7: stop condition met after B2 + B9. Reserve R1-R3 untouched.

## Rule 5 check
No number cited by abstract, introduction or conclusion lost its only occurrence: 0.072 (Sec. 5.1), 40 % and 57 % (Sec. 5.6), 31 % (Sec. 5.6), about a quarter (Sec. 5.3), 68 % (abstract, conclusion, Sec. 5.3). Numbers now only in the supplement: 35 to 85 %, Delta chi2 about 2.2, 51 / 27 % within-day shares (deleted, they remain only in the src comment).

## Open questions
1. Jointly resampled sentence in Sec. 5.6 kept because of the 9 pp keep item; delete it (S3.7 holds it) if more space is wanted.
2. Moved sentences in S3.7 read slightly out of context: "Its pilot-only NOx ..." (antecedent now the refit described in the paragraph), "Over the profile band of kappa_d it would range ..." ("it" = the 71 % main-only recovery of the two-mode network, not stated in S3.7), and the J sentence carries a self-pointer "Supplement Sec. S3.7". Rule forbade rewording; verifier/user to decide.
3. "Of the other 20" in S3.8 has no antecedent for the 204 cases (noted in its src line).
