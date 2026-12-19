# Cold read of the 12-page paper (tag paper-12pp-cut-2026-12-18), 2026-12-18

Reader: one pass over the compiled `docs/paper_ideal/main.pdf` (12 pp) as a reviewer who has not seen the long version. Scope: breaks caused by the cut, not the science. Line numbers refer to `docs/paper_ideal/main.tex`. Supplement pointers were checked against `supplement.aux` (S1-S7 sections, Tables S1-S10, Figs S1-S5, Eq. S3, Sec. S1.1.5, S3.7 all resolve correctly). All 12 floats are referenced, and each appears on or after its first reference.

## High

**H1. Lean-end CO: abstract, conclusion and Table 5 say 35 to 45 %, the body says the transferable fall is 20 to 45 % and the margin vanishes at 20 %.** [content]
- Abstract l.112: "at the lean end by 35 to 45 %, more than the fitted near-stoichiometric share alone could remove if its CO yield is typical."
- Conclusion l.648: "and at the lean end by 35 to 45 %, more than near-stoichiometric pockets of the fitted size can remove".
- Table 5 l.618: "Response to heating measured −35 to −45 % (Sec. 5.3)".
- Body Sec. 5.3 l.467: "so the fall that would transfer to another day is about 20 to 45 %" and "At the low end of the transferable range (20 %) the remainder is 9 % and the margin vanishes."
- A reviewer reads the abstract claim as unconditional and then finds the body withdrawing it at the low end. Minimal fix: either "by 20 to 45 %" in all three places, or keep 35 to 45 % as measured and add "on the measured days" in the abstract and conclusion. The user picks which number is the headline.

**H2. "Provisional" network numbers show up only in the conclusion and Table 5.** [content]
- Conclusion l.650: "reproduces 31 % of the measured linear slope (provisional, wall-area recalibration pending)". Table 5 l.624: "a recalibration with the corrected areas is in progress, so the network numbers are provisional".
- The abstract (l.112), the introduction contributions and Sec. 5.7 give 31 / 57 / 40 / 71 / 81 % with no qualifier. The conclusion also flags only the 31 %, not the 57 % in the next sentence. Minimal fix: one clause in Sec. 4.4 or at the start of Sec. 5.7 ("network numbers are provisional, see Table 5"), and the same parenthesis on the 40 to 57 % in the conclusion. Whether the abstract says it is the user's call.

## Medium

**M1. "It agrees with" points at the wrong subject.** [mechanical] l.495
- "...the exponent at 366 and 478 K and for HEFA-SPK is not measured. It agrees with 0.46–0.60 in a lean-direct-injection flame tube [20]..." Read literally, "It" is the exponent that was not measured.
- Fix: "It" -> "The Jet A exponent".

**M2. "concurrent trends (Table 5)": the compact Table 5 has no NO2, N2O or CO-vs-NOx row.** [mechanical] l.449
- "A network that reproduces the NOx rise also has to reproduce these concurrent trends (Table 5)." Only the lean-end CO row is left in Table 5.
- Fix: "(Table 5)" -> "(Supplement Table S7)", or delete the pointer.

**M3. "scored the same way" has no antecedent.** [mechanical] l.449
- "For CO against NOx, scored the same way on the measured cases, the two-mode network gives −1.8 and the baseline −3.0 against −0.79 measured." Nothing nearby says how it is scored. The nearest candidate is "CO fell by about 0.8 % for each 1 % rise in NOx".
- Fix: "scored the same way on the measured cases" -> "as d ln EI_CO / d ln EI_NOx".

**M4. "The other exhaust species move with it.": "it" now follows the CO/UHC paragraph.** [mechanical] l.448
- The previous paragraph (CO falls, UHC flat, Fig. S3) ends on CO, but the sentence means NOx and fuel temperature, and the next sentence lists CO among "the other species".
- Fix: "move with it" -> "move with the NOx rise".

**M5. "the other main-side alternatives of Table 5": compact Table 5 has only one main-side alternative left (spray).** [mechanical] l.576
- "...but not near-stoichiometric pockets from the other main-side alternatives of Table 5."
- Fix: "of Table 5" -> "of Supplement Table S9".

**M6. Hold-out design points to Table 4 for sets Table 4 no longer has.** [mechanical] l.384
- "The other sets are predicted without refitting (Table 4, Supplement Sec. S3): ... a campaign-era set that overlaps the calibration..." Table 4 has no era row and no CO columns, and the full table is S8 in Sec. S4, not S3.
- Fix: "(Table 4, Supplement Sec. S3)" -> "(Table 4, full in Supplement Table S8)".

**M7. Table 5 lean-end row mixes a percent and a ratio, and quotes a corrected-area number while the same table says the recalibration is still running.** [content] l.618 vs l.624
- "two-mode network +59 % (original-area network; 1.55 on the corrected-area network, Supplement Table S10)".
- Fix (mechanical part): "1.55" -> "+55 %". The user decides whether a corrected-area value belongs in a table that calls the network provisional.

**M8. The separate-pilot fit frees r_m, but the paper holds r_m because freeing it costs pilot-only NOx.** [content] l.592 vs l.572
- l.572: "A fit with r_m also free reached 64 % ... which is why r_m is held." l.592: "With a separate, temperature-independent pilot unmixedness, refitted with r_m also free, ..." The 40 % lower bracket (abstract, conclusion) therefore comes from a fit type the text has just rejected, and its pilot-only cost is not stated. The cut seems to have dropped the bridge (S3.7 / Table S5). Minimal fix: a pointer "(pilot-only cost in Supplement Table S5)" if S5 has it. Otherwise the user decides.

## Low

**L1. 92 vs 89 Jet A slope cases.** [content] l.592: "on the same 89 Jet A cases as the other two networks". Everywhere else the slope set is 92 cases (Sec. 5.1, Fig. 3, l.557 "34 of the 92"). Fix: "(the 92 without the three cases outside the network set)" or a pointer to Supplement Sec. S3.8 (Case-Set Bookkeeping).

**L2. "Without them, down-weighted, ..." reads as a broken list.** [mechanical] l.406: "Without them, down-weighted, with day fixed effects or in a mixed model..." Fix: "Without them," -> "With them excluded,". "44 % of the mixed-model slope" gives a slope value the text never states (0.038). Optional pointer: "(0.038, Supplement Table S6)".

**L3. "shared pilot channel" is used before it is introduced.** [mechanical] l.567: "both values include the shared pilot channel". It is explained about 20 lines later. Fix: "the shared pilot channel (below)".

**L4. 478 K band shares now live only in the supplement.** [mechanical] l.568: "the share inside the 2σ_ln band from 16 to 68 %". Table 4 no longer has the share column (caption: "in Supplement Table S8"). Fix: append "(Supplement Table S8)".

**L5. Table 5 caption names types the compact table no longer has.** [mechanical] l.610: "Type: data coverage, ... (open, screened or partly addressed)". No row is "data coverage" or "screened". Fix: delete "data coverage," and "screened or".

**L6. A lone numbered subsection.** [mechanical] l.270: Sec. 3 has only "3.1. Reduction, Film Balance and Uncertainty". Fix: drop the \subsection line, or make it unnumbered.

**L7. Fig. 4 label vs caption.** [mechanical] The Fig. 4 panel reads "10-22: break 444 K", while the caption (l.441) and Sec. 5.1 say 443 K. Fix: make the caption and text say 444, or re-render the label (the figure is the user's/architect's choice).

**L8. Dangling "(in g/kg)".** [mechanical] l.478: "steepest at 478 K for every fuel (in g/kg)." The units were already given. Fix: delete "(in g/kg)".

**L9. Case counts in Sec. 5.4 vs Fig. 5.** [content] l.478: "pooled (146 cases)". The Fig. 5 legend gives n = 104 + 31 + 27 = 162 filled points, and Sec. 5 opens with 204 cases. A reviewer will ask which set is meant. Fix: name the filter in one parenthesis.

**L10. Placeholders.** [content] l.235 "a heated vessel (setpoint to be added)". l.660 "Acknowledgments to be added." Both are visible in the PDF.

**L11. Wrong CFR citation.** [content] Text "14 CFR §§ 34.21 and 34.23" vs ref. [2] "14 CFR § 34.31" (the source comment at l.168 already notes this). This predates the cut.

**L12. Table 5 placement.** [mechanical] Table 5 floats to p. 11 inside the references, far from its first reference (Sec. 4.3, p. 4) and its main use (Sec. 5.7, p. 9). Consider [t] placement earlier, or accept it.

No ". .", "( )", double spaces, empty-line paragraph splits or lowercase-pointer sentence starts were found in the compiled text. The nomenclature still lists EI_f, P3 and the pilot fuel ratio, which the body barely uses (no action needed).

## Verdict
1. The 12-page paper reads as a whole. The storyline holds from the measurement through the sensible-heat bound to the mechanism test, and every supplement pointer resolves to the right S-section, table or figure.
2. The cuts left about eight pointer and antecedent slips (M1-M6, L2-L5), all fixable with one-word or one-pointer edits.
3. The real reviewer risk is consistency, not the cut: lean-end CO is 35-45 % headline vs 20-45 % transferable (H1), and "provisional" appears only in the conclusion and Table 5 (H2).
4. The separate-pilot 40 % comes from an r_m-free fit the text otherwise rejects (M8). That needs one sentence or a pointer, decided by the user.
5. After the mechanical fixes and decisions on H1, H2 and M8, the short paper should stand without the supplement for a first-pass reviewer.
