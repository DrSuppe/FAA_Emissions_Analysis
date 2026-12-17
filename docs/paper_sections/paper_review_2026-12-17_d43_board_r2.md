# D43 board, Reviewer 2 (combustion modeller): what comes back into the 12-page paper
Read: decisions.md D43, round-10 Codex review §3, paper_ideal/main.tex, paper_ideal/supplement.tex (2026-12-17). Word costs are my estimates [Medium].
Score = impact on quality and coherence for a reader who wants to judge the network and the mechanism claim (0 none, 3 high).

## Per candidate
| # | Candidate | Score | Cost (words) | Form I would use |
|---|---|---|---|---|
| 1 | Sensible-heat equation and c_p,l range | 3 | ~50 + 1 display line | Eq. S(Δh_m) inline, c_p,l = 2.0-2.6 kJ/kg/K, ΔT_ad 12-16 K vs 16-26 K frozen (dissociation takes ~40 %), effective activation ~T_a + ΔH_d/2R_u ≈ 69,000 K |
| 2 | Lean-end measured and predicted levels | 3 (after reconciling) | ~35 | One sentence in Sec. 5.5: at 589 K, φ 0.35-0.40, measured vs baseline vs two-mode g/kg, and the 366 K cell |
| 3 | Slope robustness (four-row table) | 2 as a sentence, 1 as a table | ~25 sentence / ~80 table | "Leaving out the two 2026 days, which hold 61 of 92 cases, gives 0.036 ± 0.008; down-weighting them 0.037 ± 0.007." |
| 4 | Fitted-parameter table | 2 as a sentence, 1 as a table | ~40 sentence / ~90 table | Every point value is already in the text; what is missing is the 1σ values and the objectives (J 1.121 vs 1.053, Δχ² = 7.1 at 2N = 104, independent-case scale) |
| 5 | Pressure pairing tolerances, T_3 sensitivity | 1 | ~45 | Only if the pressure subsection is rewritten anyway; tolerances in one clause |
| 6 | Film-mixing geometry clause | 1 | ~25 | Sec. 4.1 already says the carbon balance cannot judge the partial merge; the 3.4 D_h clause adds little |
| 7 | Two sweep-day panels or their numbers | 1 | ~150 panels / ~20 numbers | The breaks (400, 443 K) and "straight line rejected" are in the text already |
| 8 | Steady-window summary beyond the one sentence | 0 | ~25 | The FTIR lag of 8-21 s does not affect any model comparison |
| 9 | Cross-era fuel ratios in one sentence | 0, already in | 0 | main.tex Sec. 3.1 ("The closure step matters...") already states 0.98/1.16 and 1.00/0.92. Nothing to restore |

Why these scores:
- 1: "at most two fifths, or half for the highest c_p" is in the abstract and the conclusion. A reader cannot check it without c_p,l and the dissociation and O-atom step. It is the cheapest way to make a headline claim self-contained.
- 2: This is the strongest modelling signal the paper leaves out. The NO_x that heating adds sits where the pilot is lean, and the two-mode element only partly moves the lean branch (−0.53 to −0.38). That limits the mechanism claim, and the paper should show it. **Blocker:** supplement.tex Sec. "Lean Branch" says 5.9 vs 12.6 g/kg (t149), but its own source comment (line 471) says "lean-end levels now from t140_lean_end_rmfix.csv (measured 16.12, baseline 7.21)". Reconcile before restoring.
- 3: The model is scored against 0.041 (31 %, 57 %), and the limits table says 60 of 89 model cases are from two 2026 days. The without-2026 row is the one number a modeller wants. The other rows add little.
- 4: The text already gives S_366, S_589, L_e, r_m and κ_d. A table repeats them. The objectives and Δχ² are the missing evidence, and they must carry the independent-case caveat.
- 5: The model–measurement gap (0.29 vs 0.57) is about three times the T_3 effect (0.05-0.10), so restoring it does not change the model conclusion. It also fights the subsection that has to donate the words.

## Donors (cuts that pay)
- P1, pressure subsection (~70): compress the regression to "a regression over the 36 cases gives 0.48-0.61" (−25). Merge the LDI flame-tube and 0.4-0.8 comparisons into one clause (−20). Drop "CO does not follow a power law in pressure" (−8). Drop "spread over four partner rules 0.045" (−6) and the restated "So the Jet A exponent is 0.5 to 0.6" (−10, Table 3 has it). Keep the 366 K test sentence: it is the only model-discriminating prediction in that subsection.
- P2, pilot-only paragraph (~40): drop it. Move "pilot-only NO_x is lower and responds less to heating" as a clause onto the Sec. 5.3 φ paragraph, and leave the T_3 covariance to the supplement. The flat-T_3 day is introduced again where it is used (Sec. 5.6).
- P3, O_2-sensor sentence in Sec. 3.1 ("The O_2 channel, a separate sensor cell (Electrovac SO series)...") (~45): keep "the O_2 channel has no calibration on record and is not used as a constraint". The vendor history goes to Supplement S1 (−30).
- P4, wall-area duplication (~30): the unit slip is stated in Sec. 4.3 and again in Table 5. Keep the Table 5 row and cut the Sec. 4.3 clause after "q = 2".
- P5, N_2O paragraph in Sec. 5.1 (~40): keep the 0.08 ppm/100 K, the co-variation with CO and "indicative". Cut the detection-limit and half-disappears detail to the supplement.
- P6 (if needed): "The chamber geometry in the caption of Fig. 3 is nominal and will be checked against the drawings" (−17). This is a draft note and should go regardless.
- P7 (if needed): Sec. 5.6, "which, because the pilot-only set informed that choice, is the absence of a cost..." repeats the factor 1.54/1.62/+0.48 three ways. Keep one (−15).
P1-P5 give about 210 words. Line-fill gains are uncertain, so check them by compiling.

## Ranked list and cut-off
1. Sensible-heat c_p range and dissociation step (~50)
2. Lean-end levels (~35), only once the 5.9/12.6 vs 7.21/16.12 conflict is resolved
3. Slope robustness as the without-2026 sentence (~25)
4. Parameter 1σ and objectives/Δχ² sentence (~40)
--- cut-off (about 150 words in, paid by P1-P3 plus P5; P4 and P6 are spare) ---
5. Pressure tolerances / T_3 (only folded into a rewritten P1)
6. Film geometry clause
7. Sweep-day numbers (no panels)
8. Window summary
(9. Cross-era ratios: already in the text, so no decision is needed.)

Candid view: Codex's list is about experimental evidence. From the modelling side, the gaps that matter are the ones that let a reader check the two quantitative claims the abstract makes about mechanism: the sensible-heat bound (item 1) and how much of the rise the network explains, and where it fails (items 2-4). No table or figure needs to come back. Sentences carry all four, and the D43 option-B parameter table is the weakest way to spend the ~60 words.
