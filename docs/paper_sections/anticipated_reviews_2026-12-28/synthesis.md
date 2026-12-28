# Synthesis of the anticipated reviews (workstream B, D52), 2026-12-28

Inputs: experimentalist.md, modeller.md, editor.md, codex.md (all on the submitted text a170a38), diff e
(docs/paper_ideal/CHANGES_for_overleaf_2026-12-22e.md) and open items (c) of docs/paper_tracking/consolidation_2026-12-28.md.
Line numbers below refer to main.tex at a170a38 (`git show a170a38:main.tex`, 544 lines).

Table numbering: the reviewers number the tables differently. In a170a38, Table 3 is the uncertainty budget
(tab:unc_budget), Table 4 the hold-out table (tab:holdout, l.411), Table 5 the limits table (tab:limits, l.440) and
Table 6 the mechanism table (tab:mechanism, l.469). The experimentalist's "Table 6 ... unit slip" and the modeller's
"Table 7 caption" mean Tables 5 and 6.

## 1. Consensus

All four reviewers recommend **major revision**: the data set should be published, but the network is self-declared
provisional and the mechanism numbers are conditional on it. Three themes appear in all four reports. First, the wall-area
unit slip and the incomplete multistart ("the network numbers remain provisional"), with the conclusion sentence
"This result is heavily depended on the wall area correction" contradicting the limits table's "within 10 % and within
4 %". Second, headline claims stated more firmly than the body supports them: the sensible-heat share (three values,
abstract quotes one), the lean-end CO argument in "What the Data Alone Show" (one day of pairs, network f
extrapolated), and the pressure exponent "0.5 to 0.6" with a one-sided T3 bias. Third, presentation: garbled sentences,
internal number inconsistencies, and the network and data "can be obtained from the authors", which all four read as a
reproducibility gap. A fourth theme, measurement credibility (nitrogen film and single sampling plane, "no span on
record", the 5 % carbon-closure step), is raised by three of the four (not the modeller) and is the one that needs
the longest lead time.

## 2. Ranked anticipated comments (merged)

Effort figures marked [Guess] are scaled from the reviewer's request, not from measured run times; check the machine-day
figures against the F84/F85 areafix run times before queueing.

| rank | comment | raised by | what answers it | prework owner | effort | existing row |
|---|---|---|---|---|---|---|
| 1 | "The wall-area error must be resolved before the quantitative modelling results can be accepted": complete the geometric-area calibration of both networks with a full multistart and regenerate Tables 4 to 6. | all four (Exp 13, Mod 4, Ed 1, Codex 1) | conclusion sentence already fixed in diff e; the rest is new compute | compute | 3-6 machine-days [Guess]; 2 h to regenerate tables | diff e (sentence) + new |
| 2 | The mechanism comparison "does not isolate the effect of the additional near-stoichiometric mode": the separate-pilot refit changes the pilot law, frees r_m and uses the 10-cell grid, and the paired bootstrap holds both networks fixed. | Mod 2, 3; Codex 2, 5; Exp 13 (t(10) = 1.24) | new compute: Codex's 2 x 2 matrix (shared/separate pilot x baseline/two-mode) at one r_m treatment on the 20-cell grid with pilot-only NOx for every variant; day-level refit (leave-one-day-out of both networks) | compute | 4-8 machine-days [Guess] | T125 (LOO) + new |
| 3 | "The carbon-closure step of 5 % is unexplained and touches every cross-campaign comparison"; show closure by day, fuel and mode, the slope per era and with phi corrected, and the flag counts per criterion. | Exp 2, 10; Codex 4, 3 (condensation flags); Ed 15 | analyst recompute (closure table, per-era and phi-corrected slope, flag table); author knowledge (venturi and Coriolis zero records); rig span test for the cause | analyst, user | 1 day analyst; rig hours | T95(c), T111, T162 + new (flag table) |
| 4 | "Sampling representativeness with a heavy nitrogen film (single probe location, no traverse)"; give hole positions and any evidence of uniformity, and limit CO statements to "at the sampling plane". | Exp 1; Codex 3; Ed 15 | author knowledge (hole positions, extraction rate, any hole-by-hole data); text; a traverse cannot be supplied without new tests | user | 2 h if records exist | T266 (extend) |
| 5 | "Analyzer calibration: 'Calgas verifies' versus 'no span on record'"; give calibration-gas records, per-species accuracy and detection limits, the O2 cell accuracy and the UHC instrument. | Exp 3, 15; Codex 3; Ed 15 | author knowledge (cylinder certificates, MKS MG2030 manual, UHC method); span check through the probe is a rig task | user | 3 h records; rig hours | T167, T162, T53 (extend with UHC) |
| 6 | The sensible-heat estimate "does not support a quantitative causal partition": three shares (a quarter, 30-40 %, half to two thirds), constant c_p, reference flame at phi = 1. | all four (Exp 6, Mod 10, Ed 5c and 10, Codex 7) | analyst recompute (enthalpy integral from a cited Jet A property source, the derivation of 12-16 K, the share at the network's pilot-zone and recirculation conditions, in ln terms); text: one share in the abstract, soften "must" | analyst | 4-8 h | new |
| 7 | "The lean-CO argument is conditional and is presented too strongly as an experimental conclusion"; move it out of "What the Data Alone Show", propagate fall x factor x f, and give the +59 % wrong-sign network prediction prominence. | all four (Exp 14, Mod 11, Ed 6, Codex 9) | text (diff e adds "Under these assumptions"); analyst propagation table | analyst, editor | 3 h | diff e (partial) + new |
| 8 | "The pressure exponent is an apparent exponent under coupled operating changes": give the T3-corrected n (about 0.46-0.51 by the reviewers' arithmetic), n per day and configuration, and the actual m_air/P4 per pair. | all four (Exp 9, Mod 9, Ed 10, Codex 11) | diff e ("apparent" in the abstract, "configuration code"); author knowledge (CONFIG meaning); analyst recompute (T3 differences, corrected n, m_air/P4); depends on T265, since 2021-05-13 carries 6 of the 16 high-pressure cases | user, analyst | 3 h | diff e, T261, T265, T267 (add corrected n) |
| 9 | "The principal experimental result needs a clearer statistical definition": 29 / 42 / 44-48 / 68-70 % for one interval; tabulate the estimands with intervals, pick one on stated grounds, drop each sweep day, reconcile the 2023 "up to 72 %", and fix the negative day-adjusted CO in Fig. 3. | Exp 5, 15; Codex 8; Ed 5b, 5d | analyst recompute (estimand table, leave-one-sweep-day-out, ln-scale day adjustment for CO in Fig. 3); text | analyst | 6 h | new |
| 10 | "The 58 % recovery depends on an unidentified parameter": give the joint (kappa_d, S_589) profile and recovery against fixed S_589. | Mod 1; Codex 2 (f = 0.03) | new compute on the corrected-area network (forward grid, no refit needed per point if kappa_d is profiled) | compute | 1-2 machine-days [Guess] | new (builds on F32/T120) |
| 11 | "The reactor network is insufficiently specified for reproduction": network table (volumes, residence times, walls, h, T_wall), quadrature, a_pilot source, parameters and profile bands in the paper, case table deposited. | all four (Mod 5, Codex 6, Ed 9, Exp 15) | text and one table; author decision on a data deposit (D49 dropped the supplement) | user, editor | 1 day | T269 + new |
| 12 | "Fuel comparisons require stronger qualification and traceable fuel properties": reduction values differ from Table 1, the two phi sensitivities disagree, H/C sources missing; state a minimum detectable difference; retitle. | all four (Exp 7, 11; Ed 5a, 13; Codex 10; Mod 7 for set labels) | diff e (HEFA heating value, footnote, sensitivity sentence); author knowledge (certificates, H/C method, batches); analyst recompute (minimum detectable difference per pair); depends on T265 | user, analyst | 4 h | diff e, T265 + new |
| 13 | "Contribution and novelty statement are weak and buried": what is new beyond the 2022 report, the 2023 presentation and McDonald et al. 2021 (in references.bib, uncited); numbered contributions; Sec. 5.7 unreadable for a non-modeller. | Ed 2, 3, 7; Codex 12; Exp 5 (72 %) | author knowledge and decision (citing McDonald 2021 is tied to T265); text | user, editor | 4 h | new |
| 14 | Hold-out labelling and case accounting: Table 4 presents as hold-outs sets that informed choices, prose CO numbers have no table, "era" set undefined, 92 / 89 / 52 and 224 vs 204 + 16 cases unexplained. | Mod 7, 12; Codex 5, 13 | analyst recompute (populations, CO columns); text (a "set informed a choice" column) | analyst | 4 h | T267, T269 (extend) |
| 15 | Language and front matter: grammar, abstract over 200 words, conference dates, nomenclature gaps, ASCENT disclaimer, raster Fig. 3, mixed units and spelling. | all four (Ed 4, 6, 11, 12, 14; Codex 14, 15; Exp 15; Mod 15) | diff e covers the typos, broken sentences and dates; still to write: abstract to about 190 words, disclaimer, nomenclature, Fig. 3 as PDF, siunitx | editor | 1 day | diff e + new |

## 3. Comments that are wrong or already answered in a170a38

- Exp 10, HEFA-SPK "internal inconsistency": l.260 says "The slope ordering is what does not survive. When the flagged
  cases are excluded, HEFA-SPK ... 0.048–0.051 ... above Jet A", and l.344 says the value "does not survive removal of
  flagged cases". Both say the ordering reverses. Answer: add the word "ordering" at l.344.
- Exp 14 and Mod 11, "5 days" versus "one test day": l.449 (limits table) describes the lean-end set (5 days); l.376
  says "Three same-day pairs on the one test day that contains both temperature levels". Both are true; one clause
  in the limits-table row answers it.
- Ed 5b, "four cases" versus Table 2's 25: l.344 restricts to "phi = 0.47--0.51" and l.346 gives "the four 589 K cases
  come from three days". Partly answered; add "in band" next to the level mean at l.348.
- Exp 1, "fully mixed film" (Sec. 3.1) versus "entrained only about half" (Sec. 4.1): l.252 is about the mean sample
  composition and already says "Agreement in the mean composition does not by itself show that each species is
  uniform"; l.298 is the network's entrainment, and the network assumes "The streams are assumed to merge at the
  probe" (l.298). The two describe different things. The CO concern behind the comment still stands (row 4).
- Exp 3, "Calgas verifies" versus "no span on record": l.256 says calgas checks verify nominal operation, l.258 that the
  gains have no span on record. Not contradictory, but the wording invites the comment (row 5).
- Exp 9, Mod 9, Ed 10, "0.5 to 0.6 is the upper estimate": the body already says "the apparent Jet A exponent,
  uncorrected for the T3 difference" (l.395). Only the abstract and Table 3 ("resolved as 0.5--0.6", l.275) drop the
  qualifier; diff e fixes the abstract, Table 3 still needs it.
- Exp 5 and Codex 12, the 2023 "up to 72 %" is not reconciled: l.346 gives the straight line with day offsets as a
  70 % increase (51–83 %), which is the like-for-like number to the 72 % quoted at l.166. One sentence linking the two
  answers it.
- Mod 7, sets that informed choices shown as hold-outs: l.493 states "Because the pilot-only set informed that choice,
  the unchanged median of 1.54 represents the absence of a cost rather than a hold-out success", and the limits table
  lists "r_m held" and "Lean cut" as calibration choices. Already disclosed; the table column is the remaining ask.
- Exp 12, the pilot-only comparison is a different operating mode: l.187 gives the pilot-only conditions (0.52 MPa,
  648 K, 0.41 kg/s) and l.383 says "T3 co-varies with the fuel temperature". Partly answered; Sec. 5.3 (l.376) should
  point to them.
- Mod 14, grid: l.332 reports J on both grids. Answered as disclosure; the 40-cell check is optional.

Valid and not rebuttable: phi_total is defined (l.141) and never used (Ed 12); McDonald 2021, Lyons, Rizk and AAFEX are
in the bib and uncited (Ed 7); the hold-out table has NOx columns only (Mod 12); the ASCENT disclaimer is absent from
the acknowledgments (l.520, Ed 14a).

## 4. Prework plan (order of work before the reviews arrive)

**(a) Author knowledge needed now (user).**
1. T265 first. If the four 2021 days were GS190, the Jet A slope set, the calibration, the fuel comparison and the Jet A
   pressure exponent (2021-05-13) all change, so rows 8, 9, 12 and every recompute in (c) wait on it. No reviewer raised
   it; it is the largest risk on the board.
2. T261: what CONFIG 2, 4 and 5 mean (rows 8 and 3).
3. T266 extended: probe holes per campaign, hole positions relative to walls and slots, extraction rate, any
   hole-by-hole or traverse data, sparge duration, heater-to-injector residence time, injector flow checks after heated
   campaigns (Exp 8).
4. T167 records part and T111: calibration-gas certificates, MKS accuracy, UHC instrument, Coriolis zero and venturi
   calibration records.
5. Decisions: cite McDonald 2021 and state the difference from it (tied to T265); data deposit or not (reverses D49);
   title (rows 12, 13).

**(b) Compute to queue (decisive first, per the compute-priority rule).**
1. Settle the SIGSTOPped LOO fold (T125, pid 71034) so the machine is free; the kill needs a `! pkill` line from the user.
2. Geometric-area calibration of both networks with a full multistart (row 1). Everything else in this list should run
   on that network, otherwise it has to be redone.
3. The 2 x 2 pilot-treatment matrix with pilot-only NOx (row 2).
4. The (kappa_d, S_589) profile and recovery against fixed S_589 (row 10).
5. T268 dry-air forward run; then the day-level refit of both networks (T125 rescoped to the corrected-area network).
   The 40-cell grid check (Mod 14) only if time is left.

**(c) Analyst recomputes (no fit; after the T265 answer).**
T267 items plus the T3-corrected pressure exponent and m_air/P4 per pair (row 8); the estimand table, drop-each-sweep-day
and the ln-scale CO day adjustment for Fig. 3 (row 9); closure ratio by day, fuel and mode, per-era and phi-corrected
slope, flag table (row 3); sensible-heat enthalpy with a cited property and at the network's zone conditions (row 6);
lean-CO margin propagation (row 7); minimum detectable fuel difference (row 12); case accounting 52 / 89 / 92 and
224 / 204 / 16 (row 14). Then regenerate Tables 4 to 6 once (b)2 lands.

**(d) Camera-ready text (editor, after diff e).**
Apply diff e (T278) first. Then: abstract to about 190 words with "apparent", "on one test day" and the provisional
network stated; ASCENT disclaimer; nomenclature and abbreviations; Fig. 3 as vector; "apparent" in Table 3; the 72 %
sentence; "ordering" at l.344; numbered contributions at the end of the introduction; a three-sentence opening of
Sec. 5.7; T269 model-description items; T251 spray wording.

**(e) Follow-up paper.**
A probe traverse or hole-by-hole sample, a chemiluminescence cross-check, a Jet A main-only series, the 366 K pressure
exponent, fuel PLIF, a detailed-mechanism (NNH) check of the main-zone NO, the physical basis of dS/dT_fuel and the bin
phi sensitivity (Mod 8), and zone budgets over more cases (Mod 13).

## 5. Strengths all four agree on (do not touch in revision)

1. **The regression benchmark.** Scoring the network against a two-variable regression on every set and stating that
   "the baseline network's value is therefore not predictive skill over a smooth fit" (Exp 3, Mod 2, Ed 2, Codex 2).
2. **The candid limits and uncertainty tables.** The per-comparison uncertainty budget (Table 3) and the limits table
   (Table 5) that separates choices made after seeing the data from structural limits (Exp 2, Mod 1, Ed 2, Codex 2,
   "reporting of unsuccessful extrapolations").
3. **The data set itself.** Heated-fuel emissions at about 1 MPa over 262 cases and 21 days, with the main-only heating
   series (Ed 1 and 3, Codex 1, Mod 3; the experimentalist calls the data set "valuable" in the recommendation).
   The day-aware statistics are praised explicitly by three of the four (Exp 1, Mod 3, Ed 2).
