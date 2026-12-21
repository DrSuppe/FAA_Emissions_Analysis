# Changes to weave into Overleaf, 2026-12-21

Base: Overleaf main.tex at commit fc6dbda ("Frankfurt version. Ready to submit ?", md5 0ca55c0e). Everything else in fc6dbda is kept as you wrote it (layout, Table 5 position, the vessel sentence, the removed DURIP line, your rewording of the abstract, intro questions, fuel ranking and restart text). Diff: `diff_for_overleaf_2026-12-21.diff`. Compiles to 13 pages, zero undefined references. `references.bib`: identical to Overleaf apart from comments, nothing to copy.

## Re-applied (dropped or garbled in the merge)

Front matter
- PDF metadata: `pdfauthor` with the full author list, `pdftitle` matching the title.
- Title: "High- Pressure Swirl Stabilized" -> "High-Pressure Swirl-Stabilized".

Sec. 2 (fuels)
- Reduction inputs: HEFA-SPK LHV given per campaign, 44.02 (2025) or 44.108 MJ/kg (2026), instead of 44.064; effect "less than 0.001 percentage points" on efficiency and "less than 0.1 %" on phi "against the tabulated values"; typos (thorugh, the the, IN, HEFA-SKP, Jet-A) gone. Kept in the body where you moved it.
- Fuel-temperature footnote: four of the five n/a cases (one 2020 day) use the main-line temperature, 291-292 K; one of them is in the 92-case slope set.

Sec. 3 (fuel comparison)
- "The slope ordering does not survive. Without the flagged cases HEFA-SPK keeps two days and its slope rises to 0.048--0.051 g/kg/K, above Jet A." (restores "two days"; your ranking sentences kept).

Sec. 4 (network)
- Eq. 2 prose: duplicated "with T_fm the main-circuit fuel temperature, fuel" removed (T_fm is defined in the next sentence).
- Fig. 2 caption: "the three main bins are the burning nodes of the quadrature, which also carries an extinguished node" (the merged sentence had the wrong subject).
- Sec. 4.3: flow-field inputs stated grammatically: flame zone 40 % of the window volume, split 0.40/0.30/0.15/0.15, r_p = b = 0.5. Your wall-temperature sentence kept.
- Sec. 4.4: leave-one-day-out, UPDATED to the tenth fold (docs/analysis/loo_rmfix.md, 2026-12-21): ten of eleven days, one refit did not converge, held-out NOx RMS 0.108 against 0.100 in-sample on the same 49 cases, CO 0.39 against 0.35, kappa_d spread 13 %, S_589 62 %.
- Sec. 4.4: restart disclosure in its intended form (two starts from earlier optima reached the minimum, two random starts ended in worse local minima, band local and provisional; replaces the merged text with "decibily").

Sec. 5 (results)
- Sec. 5.1: HEFA-SPK slope "hinges on four cases of one day and does not survive removal of the flagged cases".
- Sec. 5.7 (Mechanism Test, measurement summary): "close to the both-circuits slope" (article restored).
- Sec. 5.4: HEFA-SPK CO excess "about 1.5 standard errors, not statistically resolved" (merge had "standard deviations", inconsistent with Sec. 3).
- Fig. 6 caption: "Marker and colour indicate the fuel. The horizontal line (solid Jet A, dotted GS190) gives the fuel mean and the band the formal uncertainty." The merge said "dashed" for GS190; the figure uses dotted (scripts/paper_figures/_style.py FUEL_LS).
- Table 4 caption: "Two-mode gives NOx bias and RMS of the two-mode network with r_m held, on the baseline's cases."
- Fig. 7b caption: grey open squares are both-circuits GS190 cases on two other days; the two above 427 K give the reference slope (merge had a doubled clause and typos).
- Table 5: row "Share negligible below 366 K | By construction (Eq. 2) ..." restored as two cells (the merged row had only two of three columns and would misalign).

Acknowledgments
- ASCENT disclaimer appended: "Any opinions, findings, conclusions or recommendations expressed in this material are those of the authors and do not necessarily reflect the views of the FAA." DURIP sentence NOT re-added, since you removed it in fc6dbda; confirm that was intended.

## Still to upload to Overleaf
- Figures (Overleaf has the old versions, verified by md5): `Figures/t115_knee_jetA.png`, `Figures/t164c_knee_compact.pdf`, `Figures/ei_phi_compact.pdf`, `Figures/pressure_exponent_right.pdf`, `Figures/zone_mainonly_compact.pdf`.
- `supplement.tex`.

## Abstract length (your decision)
Overleaf abstract: 213 words (ASME limit 200); ours was 188. It adds no new content. It splits our sentences and adds connective words: "Emissions from ... at approximately 1 MPa"; the sensible-heat clause as its own sentence ("A stoichiometric thermal-NO estimate attributes between one third and two fifths of this increase to sensible heat."); "Above 400 to 450 K the increase flattens."; "The pooled slope is ... and varies by 44 % from day to day."; the lean-CO clause as its own sentence; "only within the measurement uncertainty"; "With constant pilot unmixedness, the corresponding figure is about 40 %." and "The same network reproduces ..." split out of the network sentence; "whereas the pilot's contribution does not"; the last two sentences split. Restoring ours (or merging those two network sentences back into one) brings it under 200. Not changed here.

## Flagged, not changed
- Sec. 4.3: "Window and metal wall temperatures of 900 and 600 K are determined from measurements and heat transfer estimates" sits next to "assumed from literature brackets"; confirm there is a measurement behind it.

- Sec. 4.3: the 900 and 600 K wall temperatures are assumed values (the network config marks them as a guess and an estimate; no wall-temperature measurement exists). The Frankfurt wording "determined from measurements" was a factual slip.

## Added 2026-12-21 09:00
- Abstract restored to the 188-word version (T229, ASME 200-word rule); the Frankfurt abstract (213 words) had the same content split into more sentences.

## WP46 (2026-12-21, final correctness pass from Codex's final read)
1. Abstract:
   - The slope sentence now reads "The pooled Jet A slope is 0.041 +/- 0.007 g/kg/K (day-to-day standard deviation 0.017)". The 0.017 is in Sec. 5.1. This replaces "varies 44 % between days".
   - "holds in both fits but the pilot's does not".
   - "and the network reproduces 71 to 81 %".
   - "if its CO yield is typical" is restored after "could remove".
   - Length: 199 words by the sed/wc count.
2. Table 2 same-era row (main) and Table S2 (supplement): day uncertainties "0.016 and 0.021" -> "0.016 and 0.024" (Table S2b). The Combined cell is unchanged: +/-0.02 g/kg/K still covers both after rounding (0.016 and 0.024).
3. Sec. 5.1: "between 0.036 and 0.042" -> "0.036 and 0.044" (Table S6: day offsets 0.044). The phrase does not occur in the supplement.
4. Sec. 5.1 CO "(90 cases)" left as is. The supplement's case-set bookkeeping adds "The CO regression of Sec. 5.1 of the paper uses 90 of them." UNVERIFIED: no filter that gives 90 was found. population_recount.md and t230_checks.md (c) both say all 92 have a positive CO value, and the 90 looks like a carry-over from an earlier reduction.
5. Supplement lean-branch sentence: two-mode lean NOx bias -0.38 -> -0.39 "on the 43 common cases", matching Tables 4 and S8.
6. Screen sentence (Sec. 5.7 and Supplement S10 text): the near-stoichiometric elements raise the paired NOx ratio "clearly above the baseline's 1.26, to 1.32 to 1.40", and "the other screened elements reach 1.28 at most". Source: Table S10 (1.24, 1.26, 1.27, 1.28, 1.11).
7. Sec. 3 fuel paragraph: "flag removal where estimable", because removing every flag removes all GS190 cases (Table S2b, note a).
8. Sec. 5.3:
   - "the slope with only the main circuit heated".
   - "the remaining CO reduction of 26 to 38 % relative to the sensible-heat-only prediction". Check: 1 - 0.65/0.883 = 0.26 and 1 - 0.55/0.883 = 0.38.
   - Typos fixed: "form" -> "from", "mcuh" -> "much".
9. Optional items:
   - "two mode" -> "two-mode" (Sec. 4.4; the supplement had no such instance).
   - "ended in worse local minima" -> "ended at higher objectives".
   - "for all days" deleted from Supplement footnote e (main l.194 had no such phrase).
   - Leave-one-day-out sentence: "(eleven refits attempted, one warm start each, ten converged and scored on 49 cases) raises the held-out NOx RMS on those cases".
Build: main 13 pages and supplement 15 pages, both with 0 undefined references. diff_for_overleaf_2026-12-21.diff regenerated (181 lines).

- Sec. 5.1: the Jet A CO fall is on all 92 slope cases, not 90 (recomputed 2026-12-21 on the manifest slope set: 19.3 % per 100 K on 92; HEFA-SPK 17.9 % on 20). The supplement footnote about 90 cases is removed.

## Figure files to upload (final versions, 2026-12-20 regeneration; verify by md5 or size after upload)
| Paper figure | File | md5 (first 8) | bytes |
|---|---|---|---|
| Fig. 3 | Figures/t115_knee_jetA.png | 0a29b7d3 | 145011 |
| Fig. 4 | Figures/t164c_knee_compact.pdf | a67a7331 | 21976 |
| Fig. 5 | Figures/ei_phi_compact.pdf | f5e8f9a1 | 41225 |
| Fig. 6 | Figures/pressure_exponent_right.pdf | fe5dd179 | 19761 |
| Fig. 7 | Figures/zone_mainonly_compact.pdf | 2dbc4e1d | 81077 |
| Supplement pressure figure | Figures/pressure_exponent.pdf | 5db76435 | 37808 |
Figs. 1 (COMRAD_schematic.pdf, e37aa2b8) and 2 (crn.pdf, a462ea47) are unchanged. The Overleaf copies of Figs. 3-7 before upload: ac9bb312, 89dfaa9f, 862b9e86, 3e4e3cf1, 8e1ea32f.
