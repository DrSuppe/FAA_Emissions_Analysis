# Reviewer 2 (clarity only), tight round, 2026-12-19

Read: main.pdf pp. 1-12, then main.tex (line numbers below are main.tex). Not duplicated: T215 (443/444 K), T219 (H1 lean-CO range, H2 "provisional", M8, 92/89 cases, lone 3.1, CFR), T220 (items 1-5).

## 1. Verdict

The first column gives the question and the answer, but not the data (262 cases, 21 days appear only in Sec. 2.4) and it leans on four terms the reader has not met (baseline/two-mode network, main-only series, near-stoichiometric share, pilot unmixedness). Sections 3 to 5 are readable except for about ten sentences that carry three ideas or an unresolved "it", and one symbol (n, the pressure exponent) that is never defined.

## 2. Ten muddiest passages

Delta is in words (negative = shorter). Conf = confidence that the rewrite keeps the meaning.

| # | Line(s) | Current | Problem | Proposed rewrite | Delta | Conf |
|---|---|---|---|---|---|---|
| 1 | 112 (abstract) | "In a reactor network a temperature-dependent near-stoichiometric main-fuel share raises the reproduced Jet A slope from 31 to 57 % with a shared pilot unmixedness, about 40 % with a constant one, and reproduces 71 to 81 % of a main-only heating series." | "from 31 to 57 %" of what is not said (of the measured slope); "constant one" has no antecedent (constant in temperature, a separate pilot value, Sec. 5.7); "a shared" and "a constant" read as one choice. | "In a reactor network a temperature-dependent near-stoichiometric main-fuel share raises the reproduced Jet A slope from 31 to 57 % of the measured one (about 40 % with a pilot unmixedness fixed in temperature) and reproduces 71 to 81 % of a main-only heating series." | +3 (abstract has about 13 words spare at 187) | High 0.85 |
| 2 | 112 (abstract) | "CO falls 15 to 20 % per 100 K, and at the lean end by 35 to 45 %, more than the fitted near-stoichiometric share alone could remove if its CO yield is typical." | "at the lean end by 35 to 45 %" has no range (366 to 589 K, Sec. 5.3); "the fitted ... share" is a term not yet met; two comparisons in one sentence. | "CO falls 15 to 20 % per 100 K, and by 35 to 45 % over the full range at the lean end, more than the fitted near-stoichiometric share alone could remove if its CO yield is typical." | +5 | High 0.9 (H1 may change the range itself) |
| 3 | 181 (intro, contribution 2) | "a reactor network calibrated on Jet A tests the near-stoichiometric hypothesis. ... reproduces 71 to 81 % of the main-only rise." | "the near-stoichiometric hypothesis" is named for the first time here (line 174 describes pockets, never calls it a hypothesis); "main-only rise" is not introduced (line 174 says "a series with only the main circuit heated"). | "tests the programme's near-stoichiometric-pocket hypothesis" and "of the main-circuit-only rise" | +1 | High 0.9 |
| 4 | 181, 650-651, 112 | "The share's contribution holds under either pilot treatment, the pilot's part does not, so the mechanism is consistent with the data, not demonstrated." (same clause in abstract and conclusion) | Elided verb: "does not" reads as "does not hold", which a first reader takes as "the pilot's part is zero". Body (5.7) says it changes between the two treatments (3.0 vs 0.9 g/kg). "share" and "part" name two different things with near-identical words. | "The share's contribution survives either pilot treatment, but the pilot's part changes with it, so the mechanism is ..." Apply the same swap in the abstract and line 650. | +1 | Medium-high 0.8 (confirm "changes with it" is what you mean by "does not hold") |
| 5 | 346-347 (4.2) | "Over the calibration cases the main-zone mean equivalence ratio is 0.36-0.46, stoichiometric lies 7.6 to 19.4 standard deviations above it, and the richest burning main bin reaches 0.54 at most. NOx therefore forms in the pilot (zone mean 0.97-1.31) and the recirculation zone, and heating the fuel can act only through S, which moves lean bins, and the added fuel enthalpy, neither of which creates hot main gas." | "it" could be the ratio or the zone; last sentence has four ideas and 40+ words; "stoichiometric" used as a noun. | "... the main-zone mean equivalence ratio is 0.36-0.46, a stoichiometric mixture lies 7.6 to 19.4 standard deviations above that mean, and the richest burning main bin reaches 0.54 at most. NOx therefore forms in the pilot (zone mean 0.97-1.31) and the recirculation zone. Heating the fuel can act only through S, which moves lean bins, and through the added fuel enthalpy, and neither creates hot main gas." | +2 | High 0.9 |
| 6 | 282 (3.1 closure) | "... deficits of 3.4 and 5.3 % relative to 2022, for both fuels and from the first 2025 test day (2025-09-30) on, while the measured O2 rose." | The trailing phrases hang off "deficits" and read as if the deficits were for both fuels only; the "while" clause is a second finding. | "... deficits of 3.4 and 5.3 % relative to 2022. The step appears for both fuels from the first 2025 test day (2025-09-30) on, and the measured O2 rose with it." | +2 | High 0.85 (check "rose with it" does not imply cause; "while" was already temporal) |
| 7 | 390 (4.4) | "... with objectives J of 1.121 and 1.053 on the final 20-cell grid (1.124 and 1.067 on the 10-cell fit grid; Δχ2 = 7.0 on the 20-cell grid for independent cases, not significant once days are the unit: t(10) = 1.24, p = 0.24, with one test day carrying 75 % of it)." | 80-word sentence with the parameters before it; J never defined (line 384 says only "mean Huber loss"); "10-cell"/"20-cell grid" never explained; "it" = the gain; three nested levels of parentheses. | Define J once at 384 ("minimises the objective J, the mean Huber loss ...", +3). Then split: "The objectives J are 1.121 (baseline) and 1.053 (two-mode) on the final 20-cell grid (1.124 and 1.067 on the 10-cell fit grid). The difference is Δχ2 = 7.0 if the cases are independent but not significant once days are the unit (t(10) = 1.24, p = 0.24), because one test day carries 75 % of it." | +4 incl. the 384 edit; saves a line break elsewhere if the grid parenthetical is cut | Medium-high 0.8 (I cannot tell what the "cells" are; one clause saying "axial cells of the plug-flow streams" would help if that is right) |
| 8 | 419 (5.1) | "Because the response is concave, smooth fits with a separate offset for each test day give a rise of 6.4 to 7.0 g/kg from 366 to 589 K, 44 to 48 % of the 14.45 g/kg level at 366 K (95 % intervals over resampled test days 22-60 % for the quadratic at 44 % and 35-60 % for the exponential at 48 %), against 9.8 g/kg, or 68 % of the same level, for a straight line with the same day offsets only (0.044 g kg-1 K-1; 70 %, 51-83 %, relative to the line's own value at 366 K)." | 90 words, 12 numbers, two parentheses, the headline 44 to 48 % buried mid-sentence. "70 %, 51-83 %" is unexplained. | "Because the response is concave, smooth fits with a separate offset for each test day give a rise of 6.4 to 7.0 g/kg from 366 to 589 K. That is 44 to 48 % of the 14.45 g/kg level at 366 K (95 % intervals over resampled test days: 22-60 % for the quadratic at 44 %, 35-60 % for the exponential at 48 %). A straight line with the same day offsets only gives 9.8 g/kg, or 68 % of the same level (0.044 g kg-1 K-1; 70 %, 51-83 %, relative to the line's own value at 366 K)." | +1 | High 0.95 (pure split) |
| 9 | 467 (5.3, lean CO) | "If it came from the CO-richest, poorest-burning regions, the reduction could exceed f. With the network's f of about 0.11 (0.06 to 0.13) that is well below the 26 to 38 % of the lean fall that remains across the three estimates after deducting the sensible-heat part (...)." | "it" has no antecedent (the diverted fuel, two sentences back); "that" is the reduction, "the three estimates" are never listed (42, 45, 35 % earlier). Overlaps T220 item 2 only in the numbers; this is antecedents only. | "If the diverted fuel came from the CO-richest, poorest-burning regions, the reduction could exceed f. With the network's f of about 0.11 (0.06 to 0.13) the reduction is well below the 26 to 38 % of the lean fall that remains across the three estimates (42, 45 and 35 %) after deducting the sensible-heat part (...)." | +6 (drop the "three estimates" figures to be neutral: -0 if only the antecedents are fixed, +0) | Medium 0.7 (the three numbers 42/45/35 are my inference from the same paragraph; verify they are the "three estimates") |
| 10 | 495 (5.5) | "From pairs matched within 0.015 in phi, 20 K in Tfuel and 40 K in T3 (Fig. 6), which 12 of the 16 cases near 2 MPa have, n = 0.57 +- 0.03 for Jet A (9 cases on 2 days, spread over four partner rules 0.045) and 0.43 +- 0.06 for GS190 (3 cases on 1 day)." | n is used here and in Figs. 6 and 8 and Table 3 but never defined (no "NOx proportional to P^n" anywhere); "which ... have" dangles; "four partner rules" is unexplained. | "Pairs matched within 0.015 in phi, 20 K in Tfuel and 40 K in T3 (Fig. 6) exist for 12 of the 16 cases near 2 MPa. They give n = 0.57 +- 0.03 for Jet A (9 cases on 2 days; spread over the four ways of choosing partners 0.045) and ..." plus one nomenclature line "n  NOx pressure exponent, EI proportional to P^n [-]". | +1 in text, +1 nomenclature line | Medium 0.7 (the definition EI proportional to P^n and the meaning of "partner rules" must come from you) |

Near misses (not in the ten): line 592 "the bin forms about 2 g/kg" ("the near-stoichiometric bin", +2); line 580 "budget cases" (point to Sec. 5.6, +3); line 592 "here" vs "with the shared law" in one parenthesis; Table 4 caption fragment "The shares within 2 sigma_ln and within a factor of two in Supplement Table S8." should read "The shares of cases within 2 sigma_ln and within a factor of two are in Supplement Table S8." (+4).

## 3. Undefined before use (22)

Format: term, first use, where defined (or "never").

1. GS190: abstract 112, intro 169; defined 206 (Sec. 2.2).
2. matched equivalence ratio: 112; phi defined 280 and nomenclature 160; "matched" (fit with day offsets, pairs) never stated in one place.
3. pilot-and-main / pilot-only / main-only: 112; modes implied 196-199; "main-only series" first glossed 174 ("series with only the main circuit heated"), named 576.
4. reactor network: 112; 321.
5. baseline network / two-mode network: 112, 181; "baseline" gets no definition (first 327 "eight baseline elements"); "two-mode" is never defined as a term (348 describes the mode, 374 uses the name).
6. near-stoichiometric main-fuel share, f: 112; 348 and nomenclature 151.
7. pilot unmixedness, S: 112, 181; 327-330 and nomenclature 152. The meaning (relative standard deviation of a Gaussian equivalence-ratio distribution) first appears at 327.
8. the programme: 174 ("The programme's 2022 report"); never named (ASCENT Project 67 appears only in refs 16-17).
9. pressure exponent n: 112, 178; symbol first at 495; formula never written; not in nomenclature.
10. closure step: 275 (forward pointer to 282).
11. bin / bank / zone / section / circuit (five words for the subdivisions): nomenclature 154 uses "bin" and "bank"; "bin" never defined (327 "bank of PSRs").
12. PSR defined 327; PFR (Fig. 2) and "plug-flow" 334 never expanded.
13. x, x_slot, e_C in Eq. (1), 336-340: x is not defined and collides with x_i (mole fraction); e_C is not named.
14. a_pilot: 330; not in nomenclature.
15. J, Huber loss (threshold 2), sigma_model, "20-cell"/"10-cell grid": 384, 390.
16. Delta chi2, t(10), p: 390 (test not named).
17. profile band of kappa_d: 390 and Table 5; never explained.
18. era / same-era: 282, 288-290, Table 3; defined only by context (campaigns 2020-2022, 2025-2026). Mixed with "campaign".
19. PLIF: Table 5 and 5.7; NNH: 5.6; CFD: 178 (not expanded, common).
20. LII FOV, OH* FOV: Fig. 1 (legend only, never in text).
21. bin D, S0, S1, r_back,main: Fig. 2 (text uses S366, S589, b, f).
22. Fig. 4 legend "10-15", "10-22": are test days (2026-10-15, 10-22); only the caption's "two continuous sweep days" hints it.

## 4. Notation and caption inconsistencies

Notation
- phi vs phi_total: nomenclature lists both; phi_total, P_3, EI_f and m_f,pilot/m_f,total are never used in the body (P_3 and phi_total appear only in the nomenclature, verified by grep). The pilot ratio is given in [%] but the text gives it as "30 % of the fuel".
- Missing from nomenclature although used: n, a_pilot, S (generic), J, eps (Eq. 2), x/x_slot, e_C, sigma_ln, sigma_model.
- Fig. 2 symbols disagree with the text: figure has S0, S1, r_back,main and 1 - r_back,main; text has S366, S589 and b (b = share returned to main reactants).
- T_fuel typeset two ways: T_{fuel} (italic subscript) at 196, 229 and the nomenclature, T_\mathrm{fuel} (upright subscript) at 327, 495 and elsewhere in Sec. 4-5.
- Units: g/kg/K (abstract, Table 3, 288) vs g kg^-1 K^-1 (5.1, 5.7); "%/100 K", "g/kg per 0.1 phi". Pick one for the slope (the abstract form is shorter).
- "share" carries five meanings: f (main-fuel share), b (recirculation share), the 30 % pilot fuel share, a zone's share of exit NOx (Fig. 7a), and "the share inside the 2 sigma_ln band" (5.7). Not rewritable in a day; one clause at first use of each in 5.7 would help.
- Mixed spelling: hypothesised, programme, minimises, atomisation, oxidises, prevaporised (British) against normalized, atomization, vaporization, liquid-fueled (American). ASME is American; 8 to 10 mechanical swaps, length-neutral.
- "HEFA" (Table 2) vs "HEFA-SPK" elsewhere; Fig. 5 legend "p4" vs P_4.
- Table 1 footnote letters run a, b, e (c and d missing); HEFA aromatics cell "0.1" has no unit in the cell (unit is in footnote b).

Captions
- Fig. 7b: the grey dashed "both circuits heated" series is in the legend but not in the caption; the caption does not say where those points come from (text 576 gives 0.0139, two cases on two other days).
- Fig. 7 caption is about 120 words and ends with an argument (the shared pilot channel "appears too strong") that belongs in the text.
- Fig. 6: error bars and shaded band meaning: caption says band is "the formal uncertainty", error bars not explained; n is undefined (see #10).
- Fig. 4: legend dates abbreviated as 10-15 / 10-22 (Fig. 3 uses full dates).
- Fig. 2 caption is a 60-word dimension list; the four stations could go in a Supplement pointer, freeing about two lines (not needed unless you want the room).
- Table 4 caption: fragment (see Near misses). Table 3: first cited p. 3, printed p. 5; Table 5 first cited p. 9, printed p. 11 after the references have begun. Low priority, depends on float placement.

## 5. Abstract vs conclusion

| Claim | Abstract (112) | Conclusion (643-655) | Match |
|---|---|---|---|
| NOx rise 366 to 589 K | "44 to 48 % (68 % for a straight line)" | same numbers | yes |
| Sensible-heat share | "a third to two fifths of it" | "a third to two fifths of it from the fuel's sensible heat" | yes |
| Shape of the response | "flattens above about 400 to 450 K" | "steep below about 400 K and flattens above, with half to 70 % complete by 450 K" | partial: the abstract merges "steep below 400" and "break unresolved between 400 and 450" |
| Slope and day variation | "0.041 +- 0.007 g/kg/K and varies 44 % between days" | "varies ... with a standard deviation of 44 %" | partial: "varies 44 %" reads as a range; add "(standard deviation)" or "by 44 % (1 sigma)" |
| CO per 100 K | "15 to 20 %" | "At 1 MPa ... 15 to 20 %" | yes |
| Lean-end CO and share argument | "35 to 45 %, more than the fitted near-stoichiometric share alone could remove if its CO yield is typical" | "35 to 45 %, more than near-stoichiometric pockets of the fitted size can remove if the diverted fuel is typical" | yes in wording; body says 20 to 45 % (T219 H1) |
| Fuel differences | "differ from Jet A only within the measurement uncertainty"; "never in one campaign" (ambiguous: who never shared) | "each ran with Jet A but never in the same campaign. No difference ... is resolved" | partial: conclusion is clearer; abstract's "never in one campaign" needs the subject (HEFA-SPK and GS190 each ran only with Jet A) |
| Pressure exponent | "0.5 to 0.6" | "0.5 to 0.6", last sentence, grouped with results that exceed the uncertainty | yes; but it is not one of the three contributions in the intro |
| Network alone | "31" (to 57), no qualifier | "31 % ... (provisional, wall-area recalibration pending)" | numbers yes, qualifier no (T219 H2, T220 1) |
| Share with temperature | "raises ... from 31 to 57 % ... about 40 % with a constant one" | "raises this to 40 to 57 %" | yes (the conclusion gives the range, the abstract the two cases) |
| Share size (about 11 % at 589 K, about 2 g/kg) | absent | present | no (information only in the conclusion; fine for a 200-word cap) |
| Main-only series | "reproduces 71 to 81 % of a main-only heating series" | "On the main-only series, whose evaluated part begins at 427 K ... 71 % (81 % with the constant pilot) ... baseline almost none" | numbers yes, qualifier no: the abstract omits that the test rests on four points from one day, above 427 K |
| Pilot treatment | "The share's part holds under either pilot treatment, the pilot's does not" | same | yes (see #4 wording) |
| Baseline vs regression | "The baseline network is no better than a two-variable regression" | absent | no: the conclusion never says it; body 5.6 supports it ("not predictive skill over a smooth fit") |
| Mechanism | "not demonstrated" | "not demonstrated" | yes |

Order of importance: abstract runs NOx rise, slope, CO, fuels, pressure, network; conclusion runs rise, slope, CO, network, main-only, fuels, with pressure as a trailing clause. The intro's three contributions omit CO's headline numbers and the pressure exponent, both in the abstract.

## 6. One-day list (ranked, at most eight)

| Rank | Item | Minutes |
|---|---|---|
| 1 | Abstract: apply #1, #2 and the "varies 44 %" and "never in one campaign" fixes; add "of the measured one" and the lean-end range. Net about +10 words of 13 spare. | 20 |
| 2 | Define n once (nomenclature line + one clause in 5.5), apply #10, and add J, "20-cell grid" and the Delta chi2 test name (#7). Needs your definitions. | 30 |
| 3 | Intro: add "From 262 steady cases on 21 test days" to the contributions opener (about +1 line) and apply #3 (near-stoichiometric-pocket hypothesis, main-circuit-only rise); name the programme once at line 174 (ASCENT Project 67 [16]). | 15 |
| 4 | Pure splits with no word change: #5, #6, #8, and the 5.7 "the near-stoichiometric bin" fix at 592. | 25 |
| 5 | #4 wording ("survives ... changes with it") in abstract, intro and conclusion, after you confirm the intended meaning. | 10 |
| 6 | #9 antecedents in 5.3 (coordinate with T220 item 2 so the two edits do not collide). | 15 |
| 7 | Captions: Fig. 7 add one clause on the grey "both circuits heated" series and cut the last sentence into the text; Table 4 fragment; Fig. 4 legend dates; Fig. 6 error bars. | 25 |
| 8 | Mechanical sweep: American spelling (8 to 10 words), one unit form for the slope, one T_fuel typesetting, delete or use P_3 / phi_total / EI_f in the nomenclature, add n, a_pilot, J. Fig. 2 symbols (S0, S1, r_back,main) to match S366, S589, b. | 30 |

Total about 170 minutes; additions in items 1 to 3 and 7 add roughly 3 to 5 column lines of the 16 free, and item 4 and 8 are neutral or shorter.
