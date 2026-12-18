# Editor A report, 12-page cut (D46, T212), 2026-12-18

Base verified before editing: main.tex 709 lines, md5 b2caa75be3ee95a3f91a5884e27def71 (match). Spec: paper_cut_2026-12-18_synthesis.md (A1-A5, figure swaps, B3).

## Page counts
| State | main.pdf | supplement.pdf | main.tex lines |
|---|---|---|---|
| Base | 15 | 15 | 709 |
| After A-block + figure swaps | 13 | 15 | - |
| After B3 | 13 (page 13 holds 9 words: the tail of the last reference) | 15 | 671 |

No undefined or multiply defined references and no LaTeX errors in main.log or supplement.log after either compile.
main.tex now: 671 lines, md5 a6fb21f71d776de6268e405e4e9f0c23. supplement.tex: 734 lines.

## Items
- A1 applied. `tab:slope_main` removed; its only \ref (Sec. 5.1) now reads "(Supplement Table~S6)". Rows 4-6 (day fixed effects 0.042, mixed model 0.038 (0.008), day sd 0.017 (44 %)) merged into Supplement Table S6 (`tab:slope_robust`), with the mixed-model caption sentences and the table's src line. Fixed effects placed in the "Day offsets" column, the mixed model spans both columns (layout choice, check). Case-map sentence ("92 cases ... 90 with a CO value") moved verbatim to S3.8 with src. "Its largest part, 0.005 ..." deleted. DEVIATION: "The two 2026 sweep days hold 61 of the 92 cases (60 of the 89)." kept in the paper; moving it leaves "Without them" in the next (protected) sentence with no antecedent. S4.1 already says 61 of 92.
- A2 applied. Kept: freedom in S_589, lean cut, r_m held, paired day bootstrap, wall areas, kappa_d band, open spray, pilot part (its separate-pilot sentence deleted). Deleted: misfit, GS190 CO, concurrent species, multi-start, the five screened rows, combustion dynamics (S7/S9/S10 hold them). Caption: the "Screened: ..." sentence deleted; the existing last sentence already points to S7, S9, S10, so no new pointer was added. DEVIATION / QUESTION: the "Lean-end CO" row is kept (not in the spec's keep or delete list; l.600 "The element has a cost (Table limits)" leans on it, and its +59 % / 1.55 values are not elsewhere in the paper text). Delete it if intended: S7 holds it (measured -42 % there vs -35 to -45 % here). The spec's "lean-CO-bound assumption" in the caption only existed inside the screened sentence ("lean CO against a measured fall of about 35 % (one day)"), which went with it; nothing else in the caption matches.
- A3 applied. Era row and all three CO columns (network bias/RMS, regression CO) dropped; kept cells checked by script against the old rows. "(not computed for the era set)" removed from the caption. In the text: the 478 K / GS190 / lean / 2 MPa read-out sentence and both RMS parentheticals deleted; CO-bias clause and the regression sentences kept (its CO parentheticals 0.97/0.54 and 0.32/0.21 kept, they are now the only place in the paper). The pilot-only CO / NO2-share sentence deleted, not moved: S4 "Pilot-Only CO" and "Probe NO2" already hold both statements.
- A4 applied. Caption = first two sentences + "Terms marked $^{*}$ are assumed bounds (Supplement Table~S2)." Bound values are already in the S2 caption (the 0.03 on n is in the S2 table row), so deletion only. Flattening row and the row-1 gain parenthetical deleted. Note: "Era" is no longer defined in the caption though row 1 says "era 0.003" (Sec. 3 defines the campaigns).
- A5 applied. T10/T50/T90 and viscosity rows deleted; caption = first sentence + the +/-0.04 sentence; "(n.r. = not on record)" removed (no n.r. cell left). Source list already in the S1 caption: deletion only.
- Figures: knee_days -> single column, t164c_knee_compact.pdf, report caption. ei_phi -> ei_phi_compact.pdf, report caption (p_4 written as $P_4$). pressure_exponent -> pressure_exponent_right.pdf existed: single column, caption from the T213 follow-up (left-panel sentences gone); the two-panel pressure_exponent.pdf added to Supplement S6 as `fig:pressure_pairs` with a one-sentence caption + src line. zone_mainonly -> zone_mainonly_compact.pdf, caption untouched (B7 sentences left for Editor B).
- B3 applied. l.279: four-assumptions passage and 3.4 D_h clause deleted (S1.1.5 holds both), pointer "(Supplement Sec.~S1.1.5)" on the fully-mixed-film sentence. l.284: EI_met definition and medians moved verbatim to S1 "Carbon-Balance Equations" with src; phi definition kept; nomenclature entries EI_{i,met}, N_exh and M_i dropped (now unused; x_i still used). l.286: "2022 had no 0.5 MPa points ... 1.013" deleted; in S1 Closure History that sentence already existed but sat behind a `% src:` comment on the same line and did not print: split onto its own line (sixth case of this bug). Bottle detail "(0.997 of nominal, 2026-12-15)" deleted (in S1). l.294 paragraph deleted; its 0.12 derivation src is kept as a src line under l.286, where 0.12 is still stated. l.297: "The Jet A slope ... exceed their combined uncertainty." deleted; DEVIATION: "The differences between the fuels do not." deleted with it (it cannot stand alone without rewording; Table 3 outcome "not resolved" carries it). HEFA-SPK 1.16 / day-median sentence deleted: S2 already holds 0.15 in ln and -0.14 to +0.19 ("about 1.5 standard errors" and "one reverses the ordering" are not stated in S2 in those words).

## Rule 5 check
No number cited by the abstract, introduction or conclusion lost its only occurrence (checked: 40 %, 26 %, 36 %, 0.039, 0.005, 0.002, 1.7, 4.9, 0.973, 1.013). The factor 1.7 in CO and dln/dphi 4.9 / -22 are now gone from the paper (not cited elsewhere).

## Open questions for the architect
1. Lean-end CO row in the limits table: keep (as now) or delete (S7 holds it)?
2. The spec's "lean-CO-bound assumption" in the limits caption: nothing left to keep; confirm.
3. "The differences between the fuels do not." deleted together with the sentence it completes: OK, or keep both?
4. "61 of the 92" sentence kept in Sec. 5.1 (antecedent of "Without them").
5. S6 table merge layout (fixed effects in the day-offset column, mixed model spanning both).
6. main.pdf is 12 pages plus 9 words of references on page 13: Editor B needs only a few lines.
