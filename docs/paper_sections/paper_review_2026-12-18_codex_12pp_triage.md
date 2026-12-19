# Triage of the Codex 12-page review (WP41, 2026-12-18)

Source: paper_review_2026-12-18_codex_12pp.md (line numbers there are pre-c413a78; re-anchored by quote). main.tex verified at md5 82ef09ee5ad29ee70a618d111da1c73a before editing. "final_codex row N" = paper_review_2026-12-18_final_codex.md; "final_check" = paper_review_2026-12-18_final_check.md. No surviving sentence was reworded and no number changed except where listed in Part 1.

## Part 1: mechanical items applied (before -> after, verbatim)

| Item | Check | Result |
|---|---|---|
| a (C row "concurrent trends") | main l.449 already points to Supplement Table S7 (WP40), but S7 (tab:limits_full) had no concurrent-species row: Editor A's A2 deleted it ("S7/S9/S10 hold them" was wrong for this row). Other rows A2 removed: total misfit, GS190 CO -> in S7; flame anchoring, dynamics -> S9; five screened rows -> S10; screened-caption sentence -> S10 caption; multi-start override -> not in S7/S9/S10 but described in full in Supplement S3.2 text ("The automatic rule that all starts must agree was therefore not met. It was overridden after inspection ..."), so content is not lost (not duplicated into S7, whose caption has no calibration type). | Restored into S7 after the lean-end CO row, verbatim from the tag: `Concurrent exhaust species & If the indicative N\textsubscript{2}O trend holds, every network predicts N\textsubscript{2}O rising where it falls; the two-mode family also raises lean CO where it falls. CO against NO\textsubscript{x} on the measured cases: two-mode $-1.8$, baseline $-3.0$, measured $-0.79$ & structural \\`, with its two `% src:` lines (F56, F65) and a WP41 provenance line. Pointer in main kept. |
| b (B13) | Base paragraph "The closure step matters at a labelled $\phi$ ..." absent from main and supplement; S6 said "used in Sec.~3.1 of the paper". | Paragraph moved verbatim to the end of Supplement S1.2 Closure History, with its WP33 `% src:` line. S6: "the fixed-effects value of 4.9 used in Sec.~3.1 of the paper)" -> "the fixed-effects value of 4.9 used in Sec.~\ref{app:closure})" (renders "Sec. S1.2"). |
| c (CFR) | bib entry CFR14-34-31: number/howpublished = 14 CFR § 34.31; text cites 34.21 and 34.23. | number -> `14~CFR~\S\S~34.21 and 34.23`, howpublished -> `14 CFR $\S\S$ 34.21 and 34.23`, url added (eCFR part 34 subpart C). Key kept, title "Standards for exhaust emissions" kept. main.tex src comment l.168 updated to say it is done. Compiled Ref. 2 now reads "14 CFR §§ 34.21 ...". |
| d (l.384) | residuals_cal_fit.csv of 2026-12-11_stageb merged with cases.csv: CAL 52 cases, 11 days; 589 K level = 8 cases on 3 days; 366 K = 44 cases on 9 days. "8" is cases. | main: "from 11 test days, only 8 of them at 589~K." -> "from 11 test days, only 8 cases at 589~K." Same wording in Supplement S3.8: "days; only 8 of them are at 589~K." -> "days; only 8 cases are at 589~K." |
| e (Fig. 1) | Rendered Figures/COMRAD_schematic.pdf: (a) chamber with windows, (b) injector with pilot/main air and fuel, film cooling, LII/OH* FOV. No venturi. | "windows on all four sides. Preheated, unvitiated air is metered by a critical-flow venturi (Fig.~\ref{fig:comrad})." -> "windows on all four sides (Fig.~\ref{fig:comrad}). Preheated, unvitiated air is metered by a critical-flow venturi." |
| f (table order) | tab:limits first cited at l.374 (float at l.611), tab:holdout first at l.384 (float l.524): Table 5 cited before Table 4. Supplement S3.5 = Heat Loss, which holds the 2.54 area factor. | "(the wall-area error is listed in Table~\ref{tab:limits})" -> "(the wall-area error is listed in Supplement Sec.~S3.5)". Table 4 now first cited before Table 5. |
| g (Fig. 7a legend) | Yes: a thin line crossed "main near-stoich. bin". Cause: legend proxies were zero-height bars drawn on the (axis-off) legend axes; their edges formed a line at y = 0. Not the dotted y = 1 line. | scripts/paper_figures/fig_compact.py zone(): proxies are now `matplotlib.patches.Patch` handles passed to `lg.legend(handles=...)`; figure regenerated; page 9 re-rendered at 150 dpi, line gone. Caption: neither the tag nor the current caption ever explained the grey dashed "both circuits heated" series -> content item for the user (C-7b below). |
| h (Table 5 lean row) | Table S10 two-mode "Lean pair" CO 1.55 = one lean case (phi 0.39) run at 366 and 589 K, forward evaluation. | "(original-area network; $+55$~\% on the corrected-area network, Supplement Table~S10)" -> "(original-area network; $+55$~\% in one corrected-area forward case, Supplement Table~S10)". |
| i (counts, no change) | cases.csv test_type Emissions, Jet A: 166 cases; 165 with t_fuel_avg_k (one without, not five); 166/166 in emissions_cases.csv (run 2026-12-08_0f94eda) with NOx and CO; 165 with t_fuel and CO. Pilot-and-main Jet A: 150. My own phi 0.47-0.51 filter on phi_total with t_fuel gives 91 cases / 13 days, all with CO, 2 cases above 1.5 MPa; the paper's 92 / 12 days comes from t139_slope_robustness.md row (a), and the 90-case CO count from the WP33 case map (main l.407 src), whose filter I did not reproduce. | Fig. S2 n = 165 matches "Jet A with logged t_fuel" (166 - 1). Table 2's "five without logged temperature" vs one in cases.csv needs the user (or a look at how Table 2 counts). Fig. 3 centre panel "92" vs 90 CO values: a figure/caption fix, user decision. |

Compile: main.pdf 12 pages, supplement.pdf 15 pages, no undefined references or citations.

## Part 2: triage of the remaining items

Class: S = settled or raised in an earlier round (file cited); M = mechanical (applied above); U = needs the user (claim wording, new computation or judgment).

| Id | Codex claim (short) | Check (where; holds?) | Class | Minimal fix | Recommendation |
|---|---|---|---|---|---|
| A1 | All network numbers rest on the known wall-area error | Table 5 wall-area row says "network numbers are provisional"; abstract/conclusion qualify only the 31 %. Yes. Memory/paper_state: areafix refit pending | U (known, paper_state 2026-12-18) | Finish the areafix refit; else one "provisional" qualifier in abstract and conclusion | Needs the user: highest rejection risk |
| A2 | Lean CO uses sensible factor 0.883 from a different population | Table S10: sensible-heat-only paired CO 0.88 (11 cases) vs lean pair 0.99. Yes. 0.883 division raised in final_r2_modeling (a) | U | Name 0.883 as transferred and point to S10, or recompute with 0.99 (residual 34-44 % instead of 26-38 %) | Needs the user; claim strengthens with 0.99, so low risk to state both |
| A3 | "about 0.7f" needs equal pilot/main CO yields | l.467. Logic holds: 0.7f needs CO_main/CO_total ~ 0.7. Clause came from final_r2_modeling (c) | U (introduced by an earlier round) | Delete "or about 0.7f since the main fuel is about 70 % of the total" | Recommend delete (the f bound suffices); user, it is a claim change |
| A4 | Resolution claims rest on assumed analyzer bounds | Table 3 / S2 mark gains as assumed (*). Partly: gains cancel in slopes, not linearity | U | "under the assumed analyzer bounds" in the Table 3 lead or conclusion | Needs the user; cheap qualifier |
| A5 | Separate-pilot fit also frees r_m (0.082 -> 0.097) | S3.7 / Table S5 confirm r_m free and pilot-only NOx not evaluated. Yes | U | "in both fits" for "under either pilot treatment"; caveat in 5.7 | Needs the user |
| A6 | Two-point slope cannot be "not distinguishable" | l.576: 0.0139 from two cases on two days. Yes. final_r4_insight raised the phrase | U | "numerically close to" | Recommend apply (wording of a claim, user) |
| A7 | r_p, b, zone volumes values absent | Supplement S3.1 promises ranges, none given (final_codex row 94, not applied). Yes | U (raised in final_codex row 94) | Fixed-input table in S3 | Needs the user/new table; supplement-only, no page cost |
| B1 | 92-case slope includes one 2 MPa case | main l.407 src: case 256 the 2 MPa case; t139 gives 0.039 without. Yes. final_codex row 102, not applied | U (final_codex row 102) | Clause "(one 2 MPa case; 0.039 without it, Supplement Sec. S3.8)" | Recommend apply; user |
| B2 | 44 % uses mixed-model slope 0.038, not 0.041 | findings F71: day sd 0.0167 / 0.0380 = 44 %; / 0.041 = 41 %. Yes. final_codex row 107, not applied | U (final_codex row 107) | "day-to-day SD 0.017 g/kg/K" or name the denominator | Recommend "SD 0.017 g/kg/K (44 % of the mixed-model slope)"; user |
| B3 | 57 % vs Table S5 58 % on 89 cases | Table S5 row "Slope recovery, 89 Jet A cases" = 58 %; main says 57 % "on the same 89". Yes. final_check item 1, not applied | U (final_check 1) | Set S5 to the right value or explain the population | Needs the user: which statistic is the headline |
| B4 | HEFA ln 1.16 = 0.148 > one SE 0.10 | Table S2 "±0.10 (1 s.e.)"; ln 1.16 = 0.148 = 1.5 SE. Yes. final_codex row 55 applied in WP34 (1.5 SE sentence), then cut in the 12-page cut; l.481 still says "lie inside the uncertainty budget" | S (row 55) then lost in the cut | l.481: "are not statistically resolved"; Table 3 "(1 s.e.)" | Recommend apply (restores a settled wording); user |
| B5 | GS190 slope at higher phi than Jet A/HEFA | Not checked against Fig. S3 (needs data). Partly plausible | U | "GS190 slope at phi 0.51-0.56" | Needs the user |
| B6 | Lean CO 35-45 % lacks its interval | l.112/648: "per 100 K" then "at the lean end by 35 to 45 %". Yes, ambiguous | U (adds words) | "over 366-589 K" | Recommend apply |
| B7 | Third to two fifths depends on method | S5 derivation; frozen network gives a quarter (final_codex row 133). Partly | U | "by stoichiometric sensitivity" | User |
| B8 | Liquid cp 2.0-2.6 unsourced | l.458; no citation; S5 repeats. Yes | U (citation) | Cite a Jet A cp source or "assumed" | Needs a source; user |
| B9 | Saturation range undocumented, conflicts with S5 subcooled | final_codex row 138, not applied. Partly | U | Document pressure correction in S4.2; qualify S5 | User/new computation |
| B10 | "straight line is rejected" has no statistic | l.421; final_codex row 114, not applied. Yes | U | Delete the clause or give the AICc numbers | Recommend delete; user |
| B11 | 20 to 45 % lower end unexplained | l.467; final_r2_modeling (b) raised it; still there. Yes | U | Call it an assumed range or derive | User |
| B12 | Isolated pilot 15-25 %: one HEFA day, log slopes | main src (F59): HEFA 2025-11-12, ln slope ratio. Yes | U | "(HEFA-SPK, one day, ratio of ln slopes)" | Recommend apply; user |
| B13 | Closure propagation cut; S6 dangling | Done | M | Paragraph in S1.2, S6 repointed | Applied |
| B14 | T3 "is worth 0.05-0.10 in n" too firm | S6: 0.35 ± 0.29 per 100 K, indistinguishable from zero. Yes | U | "could account for" | Recommend apply; user |
| B15 | Model exponent 0.29 vs src 0.176 | l.497 src comment records 0.176 simple pair average. Unresolved in repo | U (new computation) | Reconcile pair population/weights | Needs computation |
| B16 | Pressure discriminator too categorical | l.495 "predicts". Yes, sign not derived | U | "could produce", "proposed discriminator" | User |
| B17 | "ten times too low in every variant", "quarter prompt" unsupported | l.341, l.512; final_codex row 178 (prompt), not applied. Yes | U | Restore diagnostics in S3/S4 or delete numbers | User |
| B18 | "limit of the structure" overstated | l.346 vs S3.2 S_589 ~ 0.6 branch. Partly | U | "limit of the calibrated baseline" | User |
| B19 | "only those ... add NO": film-side 1.27/1.28 | Table S10: baseline 1.26, film rows 1.27/1.28, pocket rows 1.32-1.40. Partly (1.27/1.28 vs 1.26 is a hair) | U | "add NO beyond 1.28 (1.32 to 1.40)" | User; low risk |
| B20 | Abstract "no better than a regression" too general | l.517: CO worse for regression at 2 MPa and HEFA. Yes | U | Append "for NOx" | Recommend apply |
| B21 | UHC 0.03-0.08 vs Fig. S3 up to 0.5 | cases.csv x emissions_cases.csv, Jet A pilot-and-main (150): min -0.10, 10-90 % -0.008 to 0.32, median 0.047, max 0.53; slope population (my 91): median 0.032, IQR 0.009-0.059, 90 % 0.37. Range is roughly an IQR, not the range. final_codex row 119, not applied | U | "UHC stays low (median 0.03 g/kg, IQR ...)" with a defined statistic, or delete | Needs the user to pick the statistic |
| C concurrent | Pointer to S7 without row | Done | M | Row restored in S7 | Applied |
| C 448-449 | NO rose 59 ppm: population/elasticity undefined | Elasticity now defined at l.449 (WP40). Population still implicit. Partly | U | "(Jet A, matched band)" | User |
| C 71-81 % | GS190, 427-603 K, one day not in summaries | l.112/181/650. Yes | U | "GS190, 427-603 K" | Recommend apply; user |
| C programme | "as the programme concluded" overstates Ref. 17 | Not re-read (external slide); Codex quotes slide 8 | U | Delete "as the programme concluded" | Recommend delete (cheap, removes an attribution risk) |
| C CFR | 34.31 vs 34.21/34.23 | Done | M | bib fixed | Applied |
| C setpoint | "(setpoint to be added)" l.235 | final_check 6; user input pending | S (final_check 6) | User supplies value | User |
| C acknowledgments | Placeholder l.660 | final_check 6 | S | User text | User |
| C Fig. 2 | "3 bins", S0/S1, r_back,main | Not rendered here. Plausible | U (figure) | Relabel schematic | User (figure edit) |
| C Fig. 3 count | 92 vs 90 CO | Counts in Part 1 i | U | Caption "92 NOx, 90 CO" | User |
| C Fig. 4 | 443 vs 444 K | cut_verifier/coldread mention 444; S4.2 says 443 | U | Standardise rounding | Mechanical once user picks; low risk |
| C Fig. 6 | Error bars undefined | Not checked | U | Define in caption | User |
| C Fig. 7a | Legend line | Done | M | Patch proxies | Applied |
| C Fig. 7b | Grey "both circuits heated" unexplained | Caption never had it (tag checked) | U | "Grey: both circuits heated (reference)" | Recommend apply (content words) |
| C 363/588 K | "366 to 589 K" vs 363/588 | Fig. 7a labels 363/478/588 K. Yes | U | "nominally 366 to 589 K" | Recommend apply |
| C l.384 | "8 of them" | Done | M | "8 cases" | Applied |
| C interim | Profile band interim | l.394 vs S4 caption "interim". Yes | U | Insert "interim" | Recommend apply |
| C cold pilot value | Undefined | l.592. Yes | U | Give 0.145 ± 0.030 or the definition | User |
| C 16 to 68 % | 68 % not in S8 | S8 two-mode column has no band share. Yes | U | Add band column to S8 | User/new numbers from residuals |
| C Table 5 lean | +55 % single case | Done | M | "in one corrected-area forward case" | Applied |
| C Table 2/Fig S2 | 166 / 5 missing / n = 165 | One case without t_fuel in cases.csv, not five | U | Reconcile Table 2 note | User |
| C table order | Table 5 before Table 4 | Done | M | S3.5 pointer | Applied |
| C Fig. 1 | Venturi not in Fig. 1 | Done | M | Pointer moved | Applied |
| C "It agrees" | Antecedent | Not found in current main (removed in the cut or WP40) | S (gone) | none | Nothing to do |
| D1 | Probe hole positions | Not in main; ASCENT report cited by Codex | U | Hole positions + cite | User |
| D2 | Cross-era pair in pressure set | S6 not re-read for the pair; Codex cites n = 0.84 pair | U (computation) | Exponent without that pair | Needs computation |
| D3 | Linear phi trend at high phi | l.478 | U | "linear-fit summaries" | User |
| D4 | No separate-pilot baseline without the bin | Yes in principle | U | Restrict to zone-budget contribution | User |
| D5 | Combined column mixes uncertainty conventions | final_codex row 52 raised it; not applied | U | Footnote on conventions | Recommend a one-line Table 3 note |

## Top 10 for the user, ranked by rejection risk

1. A1 wall areas: finish the areafix recalibration; if not in time, put "provisional" on every network recovery in abstract and conclusion.
2. A2 + A3 lean CO argument: state 0.883 as transferred (or redo with the lean 0.99) and delete the 0.7f clause.
3. B3 57 vs 58 %: decide which number belongs to which population; currently paper and Table S5 disagree (flagged in final_check, still open).
4. B4 HEFA CO "inside the uncertainty budget": restore the settled "about 1.5 standard errors, not statistically resolved" wording lost in the cut.
5. A6 + A5 pilot attribution: "numerically close to" and "in both fits"; reviewers will catch a two-point equivalence claim.
6. B1 + B2 slope population and 44 % denominator: one clause each, both raised already in the final Codex round.
7. B17 + B21 unsupported numbers (prompt quarter, "every variant", UHC range): restore diagnostics in the supplement or cut the numbers.
8. A7 fixed flow-field inputs: add a supplement table (no page cost).
9. C programme concluded + 71-81 % GS190 label: delete the attribution, add "GS190, 427-603 K" in the summaries.
10. Placeholders (setpoint, acknowledgments) and figure count/caption fixes (Fig. 3 92/90, Fig. 7b grey series, Fig. 2 labels).
