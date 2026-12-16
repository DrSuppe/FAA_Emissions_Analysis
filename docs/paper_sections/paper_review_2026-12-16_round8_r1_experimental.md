# Reviewer 1 (experimental combustion and emissions), round 8, GT2027-203162

Read: main.tex lines 71-186 and 293-368 (reduction, uncertainty budget, Table unc_budget), the abstract, Sec. 5 passages on the knee, CO, lean end, pilot attribution (lines 572-889), Conclusion, Appendix E (sensible enthalpy); the rest skimmed by grep. PDF: 24 pages, no "??" in the text. Memory items [unverified].

## 1. Conference verdict: ACCEPT (minor edits only)
The three round-7 placeholders are still in the source: "will be checked against the drawings" (l. 206), "setpoint to be added" (l. 249), "Acknowledgments to be added" (l. 950). Close them and I see nothing a Turbo Expo reviewer can fairly reject on. Everything else is now worded at the strength of the evidence, and the uncertainty section is better than most conference papers I have seen [Medium, from memory of the genre]. The abstract carries negative results and the "not demonstrated" label. Re-count the abstract against the 200-word limit after the H/C and budget edits (I made it about 203 last round, the new text did not shorten it).

## 2. Journal verdict: MAJOR REVISION, closer than before
Why still major: one rig, one injector, one analyzer, no span check at exhaust level, two papers in one. What changed: the data-in-hand list from round 7 is almost all done, so the remaining needs are new compute and new experiment.
- Writing (cheap): split into a measurement paper and a network paper; the budget table becomes the spine of the first.
- Data in hand (left): refit with the wall area fixed; day-clustered covariance; interval on the two-case both-circuit comparator.
- New compute: saturating share f(T) (the paper says the knee wants it); finite-length quench mixer (n 0.29 vs 0.5-0.6; pilot-only CO x7); separate pilot unmixedness; ensemble over the four unfitted flow inputs; vapour-pressure curve at 1 MPa.
- New experiment, my order: (1) multi-point span of NO, NO2, CO, CO2, O2 through the sampling line at exhaust levels; (2) a Jet A series in the same campaign as a paraffinic fuel (kills the metering step in the fuel comparison); (3) Jet A circuit-split series, 366-450 K; (4) n at 366 K; (5) second analyzer or NO2 check; (6) fuel PLIF through the knee.

## 3. What it makes me think of, and paths
- The practitioner message is still not in the Conclusion: above about 450 K pre-heat adds little NOx and keeps lowering CO (15-20 % per 100 K), one injector. One sentence.
- The paper's real asset is now the reduction plus budget: a documented way to report heated-fuel emissions with the closure step stated. That is a citable methods paper by itself, and a template for other SAF rigs.
- A zone budget constrained by the PIV that exists for this injector (pin r_p, b, zone share) turns the network into a measurement-constrained statement.
- Lean end: CO falls at least as fast (ratio 1.2, interval 0.4-2.1) and both networks miss it. That points to better burnout of the main flame when hot, which needs spray data (PLIF, PDPA), not more chemistry.
- Era step 4.6 %: if the rig owners can find the venturi and transducer records, one afternoon converts the biggest term in the budget from a bound to a correction.

## 4. Round-7 items
FIXED: Jet A H/C band +/-0.04 (Table 1 now matches footnote e); "no pilot contribution" now "none is resolved" with the comparator's weakness stated (two cases, two other days); modelled CO slope on the matched band (-0.0021 measured, -0.0021 and -0.0022 modelled; good, and honestly noted that the networks are alike); lean-end efficiency and CO (27 to 15 g/kg, 99.36 to 99.63 %, ratio of log slopes 1.2 with interval; both networks miss); knee from the two sweep days alone (break 400 K and 444 K, pooled 446 K, flattening not threshold, which is the right wording); the +/-5 % phi systematic now ties to the day-offset reasoning in the budget; sensible-enthalpy derivation in Appendix E, which I checked for internal consistency (cp range, dissociation share, ratios 0.21-0.40) and found sound.
NOT DONE: the three placeholders; wall-area refit (still 79 vs 166 W/m2K, "final calibration will be repeated"); the comparator interval for the pilot statement (wording softened, no number); Sec. 5.5 paragraph split (not re-checked in detail); CITE-NEEDED comments remain as source comments only (harmless in the PDF).

## 5. The uncertainty budget: my judgement
Defensible, and the right structure: the decisive idea is the "terms that do not cancel" column. A gain error cancels in slopes, same-day ratios and pressure pairs; the metering step does not cancel in cross-era levels. Arithmetic checks: slope terms in quadrature give 0.0065, shown as 0.007; absolute EI_NOx gives 0.058, shown as 0.06; the phi step 4.9 x 0.024 = 0.12 for NOx and 22 x 0.024 = 0.53 for CO (factor 1.7). The classification (resolved / not resolved / dominates) matches the evidence, and "CO ordering is an observation, not a result" is the correct call.
Resolved, measured: replicate scatter (23 groups, 0.017 NOx, 0.059 CO), day-to-day slope (bootstrap), era ratios computed from data, CO2 span (one point, 0.997).
Still a bound only:
1. NO, CO gain 5 % and NO2 10 %: [Low] by the authors' own tag; justified by spectral-reference spread, which tests the fit library, not the analyzer. Absolute EI_NOx +/-0.06 is therefore a bound, and the table says so.
2. The era step. It is an inferred offset (CO2 down, O2 up by the same 4.6 %), not an instrument record. The budget treats it as one-sided, which is honest, but the +/-0.12 / 0.53 numbers are a model of a cause that is not confirmed.
3. Linearity terms (0.002, 0.03) are starred and rest on judgement.
4. One CO2 point at 2 %; exhaust is 3-5 %. NO2/NO and PTFE-line losses (NO2 uptake, NOx wall reduction, 7.6 m line) have no entry at all; they would bias NO2/NOx and possibly NOx, and cancel only if constant.
5. Slope per fuel: three days each, so "+/-0.02" is a rough sd from three numbers.
Missing from the table: sampling-line loss (the abs row has "sampling 0.02", unsourced), probe representativeness per campaign (the 0.973/1.018 ratio is reported but not turned into an EI term), and CO-specific effects of the film (the paper itself says CO is a film property).

## 6. New problems
1. Abstract: "differences, including the CO ordering, are within the cross-campaign uncertainty". The slope differences (0.024, 0.026 vs 0.041) are within the day-level scatter, not the cross-campaign term (which cancels in slopes). Say "within the day-to-day and cross-campaign uncertainty".
2. Table row "NOx between fuels, same era +/-0.03 to 0.07" vs text "agree within 2 %": consistent, but the table should say the observed ratios (0.98, 1.00) so the reader sees why "no difference" is the outcome and not "unresolved".
3. The budget says era contributes 0.003 g/kg/K to the slope while text says the gain and step cancel in slopes. Explain in one clause (the era mix in the day offsets), or a reader will see a contradiction.
4. "Matched against the other era" ratios (HEFA CO 1.64, GS190 0.61) are the most striking numbers in the section and, as the paper says, also contain configuration changes. Do not let them be read as pure step estimates; "consistent with" is right, keep it.
5. Sec. 5 text around the pilot: "the shared-unmixedness pilot channel is therefore too strong" is still stated as a conclusion while the comparator has no interval. "Looks too strong" is accurate.
6. Appendix E bound uses all exhaust NO as formed at flame T, while the paper says 85 % forms in the pilot zone. The appendix says so; fine, but the main text "a fifth to two fifths" should carry "equilibrium-O upper bound" once.
7. 24 pages with appendices after the bibliography; check the ASME length rules before submitting [unverified].

## 7. Three most valuable remaining improvements
1. Close the three placeholders, fix abstract item 1, recount words (30 minutes).
2. Get an exhaust-level multi-gas span through the sampling line (NO, CO, NO2 if possible, CO2 at 3-5 %), and the 2022/2025 metering records. This converts the two largest bound-only terms (gain, era step) into numbers, and is the one thing that moves the fuel-comparison rows from "not resolved" toward a result.
3. Refit with the wall area fixed and give the pilot comparator an interval (two-case bootstrap is not meaningful, so state the single-case scatter instead). Then every remaining open item in the model section is a stated limitation, not a defect.
