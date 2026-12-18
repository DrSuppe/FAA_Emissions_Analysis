# Verifier report, 12-page cut (D46, T212, WP38), 2026-12-18

Scope: main.tex md5 b5a5c07589a174f04285048da73a76d6 (671 lines, commit 9d499114) against tag paper-15pp-final-2026-12-18 (md5 b2caa75b...). Spec: paper_cut_2026-12-18_synthesis.md; records editorA/editorB; protect lists q1-q4.

## Verdict: merge-ready, with three findings for the architect (F-1 to F-3 below; none blocks the page count or the claims)

main.tex not changed by the verifier (no mechanical faults found). supplement.tex: four antecedent fixes (check 10).
After: main.tex md5 b5a5c07589a174f04285048da73a76d6, 671 lines, main.pdf 12 pages; supplement.tex md5 34b8019cfd7d2a4d7976bf44465cff1f, 743 lines, supplement.pdf 15 pages.

## Checks

1. PASS. pdfinfo: main 12 pages, supplement 15. main.log: no "undefined", "multiply defined" or Overfull. supplement.log: no undefined/multiply defined; Overfull 134.5 pt (l.126-145, Table S1) and 49.5 pt (tab:spilot) are present identically in the base supplement (compiled from the tag); new: 2.75 pt at the merged S6 table (harmless).
2. PASS. A1-A5, B3, B2, B9 applied as written or with recorded deviations (A1 "61 of 92" kept; A2 lean-end CO row kept, architect answer 1; B3 "The differences between the fuels do not." deleted, architect answer 4; B2 jointly-resampled sentence kept; moves that were "already there" done as deletion + pointer). B1, B4-B8 untouched: no diff hunk in Sec. 4, Sec. 5.1 text, 5.2/5.3 (still separate: "The Sensible-Heat Bound", "What the Data Alone Show"), 5.4/5.5 text, the l.600 bullet, fig:crn or fig:zone_mainonly captions, intro pressure-literature sentence. Reserve untouched: tab:matrix (Table 2), fig:knee_days (Fig. 4), fig:pressure_exponent (Fig. 6) all in main.tex.
3. PASS with findings. "Not done" list intact (limits table body, zone_mainonly, budget body, comrad, l.604, l.354, l.361, l.378, l.625). Protect-list items lost because the spec itself cut them (not editor error): see F-2, F-4, F-5, F-6.
4. PASS. Word-level diff: every change is a deletion, a pointer ("(Supplement Sec.~S1.1.5)", "(Supplement Table~S6)", "(Supplement Sec.~S3.7)", "(Supplement Table~S2)") or a compact-figure caption. No surviving sentence reworded.
5. PASS. Found in the supplement: four assumptions + 3.4 D_h (S1.1.5, l.186); EI_met + 0.973/0.954/1.006 (S1.1.x, l.173); 1.013 (Closure History l.196) and 0.997 (l.206); HEFA CO 0.15 in ln (S2 l.253) and -0.14 to +0.19 (Table S2 row); slope rows 0.042 / 0.038 (0.008) / 0.017 (44 %) (Table S6 = tab:slope_robust, numbered S6 in the PDF); "slope set holds 92 cases" and "Of the other 20" (S3.8); 35 to 85 %, J 1.088 / Delta chi2 2.2, "not evaluated", 0.097, 0.145, +26 % (S3.7 + Table spilot); GS190 CO 16 to 13 (Table S7), screened rows (S10), dynamics/825 Hz and anchoring (S9 l.700-701); T10/T50/T90, viscosity, Dixie source list (Table S1); budget bound values (Table S2 caption). Pointers name the right sections (S1.1.5 Film-Mixing Assumptions, S3.7 Separate Pilot Unmixedness, Table S6, Table S2). Not in the supplement: factor 1.7 in CO, dln/dphi 4.9 / -22, the 51/27 % within-day shares, the "pointwise regression error 0.002" (deleted per spec, see F-2/F-4).
6. PASS. Body support: 44 to 48 % (2), 68 % (4), third to two fifths (Sec. 5.2), 400-450 K / half to 70 % (Sec. 5.1), 0.041 +/- 0.007 and 0.017 = 44 % (Sec. 5.1), CO 19 %/100 K Jet A, 18 % HEFA (Sec. 5.1), lean CO 42/45/35 % (Sec. 5.3), 26 to 38 % (Sec. 5.3), 0.5 to 0.6 and 0.57 +/- 0.03 (Sec. 5.5), 31 / 57 / 40 % (Sec. 5.7, bracket sentence), 71 / 81 % (Sec. 5.7 main-only paragraph and refit paragraph), about 2 g/kg (refit paragraph, 2.2 of 3.05 and 1.9 of 4.83; limits pilot row), about 11 % (Sec. 5.7), regression claim (Table 4 NOx and Regression columns kept). None rests only on the supplement.
7. PASS. No non-escaped % after text on any body line of either file (only preamble lines). No comment line contains paper prose constructs (~\%, \cite, \ref, \textsubscript) except two src notes in supplement.tex (l.172, l.434) that are bookkeeping, not sentences.
8. PASS with findings. Included: t164c_knee_compact.pdf, ei_phi_compact.pdf, pressure_exponent_right.pdf, zone_mainonly_compact.pdf. Fig 4 caption matches the overlay + histogram; Fig 6 caption matches the right panel only (Jet A N=9, GS190 N=3). Legibility at 150 dpi (pages 7-9): all text readable; smallest are Fig 5 slope labels and Fig 7 tick labels (~6 pt). Defects: F-3 (fig:pressure_pairs never referenced), Fig 4 panel label "10-22: break 444 K" vs caption/text "443 K" (rounding; low), Fig 4 legend touches the 0.125 tick label (cosmetic), the legend's day labels (10-15, 10-22) are not named in the caption (low).
9. PASS. Table S6 (tab:slope_robust): columns Subset / n-days / Pooled / Day offsets. "Day fixed effects, with phi terms, 89/9" sits in the Day-offsets column with the Pooled cell empty: correct, fixed effects are day offsets. Mixed model 0.038 (0.008) and "day sd 0.017 (44 %)" span both columns; the caption defines the jackknife SE and the 89-case/at-least-two-cases rule. Reads correctly. Cosmetic: the second src line under the table still says "rows 4-6" (old main-table numbering).
10. FIXED (supplement.tex only), verbatim below.
11. Both sentences are needed; keep.
   - "The two 2026 sweep days hold 61 of the 92 cases (60 of the 89)." is the only antecedent of "Without them" in the next (protected) sentence. Side effect: "(60 of the 89)" now refers to an 89 not defined in Sec. 5.1 (the 89-case sentence moved to S3.8); deleting just that parenthetical would be the minimum fix (architect's call, wording).
   - "Resampling the test days jointly, it is 9 percentage points (6--15) above the baseline, with no resample at or below zero, ..." is the only main-text statistic showing the separate-pilot 40 % beats the 31 % baseline, i.e. the day-level support for "the share's contribution holds under either pilot treatment" (abstract). Q3's protect rule (one day-level statement per claim) covers it.

## Findings, ranked

- F-1 (medium) Hold-out text vs Table 4. Sec. 5.6 still says "Table 4 lists the result for every set" and "The mean ln bias of CO is within 0.15 on the calibration, 478 K, HEFA-SPK and era sets ... factor of 1.6 for GS190", and quotes CO RMS "0.97 against 0.54", "0.32 against 0.21"; Table 4 no longer has the era row or any CO column. Suggest a pointer "(Supplement Table S8)" after the CO clauses (S8 holds all columns). Wording decision for the architect.
- F-2 (medium) Q3 protect item lost: "the closure-step systematic (5 % in phi, 0.12 in ln NOx, factor 1.7 in CO), stated once". The 1.7 in CO went with l.294 (spec B3 said "repeats 0.12", but the factor 1.7 and dln/dphi 4.9/-22 were not repeats) and is now nowhere in paper or supplement. The src line keeps only the NOx derivation. Restore one clause in S1 Closure History, or accept.
- F-3 (low-medium) Supplement fig:pressure_pairs is never \ref'd (main or S6). Proposed: append "(Fig.~\ref{fig:pressure_pairs})" to the S6 sentence describing the matched pairs. Not applied (outside my supplement remit).
- F-4 (low) Q1 protect: "bootstrap 0.005 dominating the regression error 0.002" sentence deleted per spec A1; 0.005 survives in Table 3, the 0.002 regression error is gone from both documents.
- F-5 (low) Q2 protect: limits-table "Combustion dynamics (open)" row deleted per A2's "remaining alternative rows"; S9 holds it and hodge2025 is still cited in main. Spec overrode Q2 without saying so.
- F-6 (low) The separate pilot's "pilot-only NOx and lean CO were not evaluated" is now in the supplement only (A2 removed the limits-row copy, B2 moved the text copy; spec B2 assumed the row kept it). Limits pilot row "holds under either treatment" lost its antecedent for the same reason.
- F-7 (low) Budget row 1 "era 0.003": "Era" no longer defined in the caption (Editor A noted); era/campaign is defined in Sec. 3.
- F-8 (cosmetic) $T_\mathrm{fuel}$ renders as an overprinted "Tfuel" in bold captions and body (Fig 6, Table 4, Sec. 5.5); pre-existing, not from the cut. Fig 4 "444 K" label vs "443 K" text.

## Fixes applied (supplement.tex, verbatim)

1. S3.7, J sentence (self-pointer):
   before: `... on the 10-cell fit grid, $\Delta\chi^2$ about 2.2, Supplement Sec.~S3.7).`
   after:  `... on the 10-cell fit grid, $\Delta\chi^2$ about 2.2).`
2. S3.7, pronoun:
   before: `Its pilot-only NO\textsubscript{x} and lean CO were not evaluated.`
   after:  `The refit's pilot-only NO\textsubscript{x} and lean CO were not evaluated.`
3. S3.7, pronoun (antecedent = "The 71 %" of main Sec. 5.7, confirmed by the src line 0.71 x 2.5/4.9):
   before: `Over the profile band of $\kappa_d$ it would range from about 35 to 85~\%.`
   after:  `Over the profile band of $\kappa_d$ the two-mode network's 71~\% main-only recovery would range from about 35 to 85~\%.`
4. S3.8, antecedent (main: "The pilot-and-main comparisons use the 204 cases with P_4 = 0.91-1.03 MPa"; 262 cases - 38 pilot-only = 224 = 204 + 20):
   before: `Of the other 20, 16 lie near 2~MPa ...`
   after:  `Of the other 20 pilot-and-main cases, outside the 204 with $P_4$ = 0.91--1.03~MPa of the paper's comparisons, 16 lie near 2~MPa ...`

main.tex: no mechanical faults found in the added lines (double spaces, stray punctuation, dangling conjunctions); no change.
