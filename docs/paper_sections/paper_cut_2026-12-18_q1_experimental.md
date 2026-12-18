# Cut proposal Q1: experimental emissions reviewer (2026-12-18)

Reviewer lens: ASME Turbo Expo combustion-session reviewer (experimental gas-turbine emissions).
Source: docs/paper_ideal/main.tex, md5 b2caa75be3ee95a3f91a5884e27def71 (verified), 709 lines.
Line numbers below are main.tex lines (ranges include the `% src:` comment lines next to the text).
Word counts are per-line `NF` counts of the LaTeX source (slight overcount from macros).

## 0. Where the extra 3 pages came from (diff against main_12pp_2026-12-18.tex)

[High] Body words grew from about 8,800 to 10,600. Almost all the growth is in Results:

| Subsection | 12pp words | now | growth |
|---|---|---|---|
| 5.1 Effect of fuel heating | 715 | 1090 | +375 |
| 5.3 What the data alone show | 0 | 380 | +380 (new) |
| 5.7 Mechanism test (incl. Table 7 limits) | 1881 | 2648 | +770 |
| 5.2 Sensible-heat bound | 152 | 204 | +50 |
| Sections 2-3 (experiment, reduction) | 2258 | 2306 | +50 (line 297) |

New floats: Table 5 (`tab:slope_main`, single column, about 0.3 page) and Fig. 4 (`fig:knee_days`, full width, about 0.45 page).
So about 1.6 pages of text plus 0.75 page of floats were added. The experimental Sections 2-3 barely grew; they were already long in the 12-page version and still carry supplement-level detail.

Verdict on the additions [Medium]: the day-robustness material (Table 5, the 44 % day sd) earns one or two sentences, not a table plus a paragraph. The second knee figure earns a sentence, not a full-width float. The new 5.3 is half recap and half a model-conditional argument and does not earn a subsection. The 5.7 growth (separate pilot unmixedness, line 620) is for the model reviewer to judge, but from the data side the result fits in two sentences plus the Table 7 row that already states it.

## 1. The spine (what the 12-page paper must keep)

1. **Jet A NOx rises with fuel temperature at matched phi.** 0.041 +/- 0.007 g/kg/K at phi = 0.47-0.51 (92 cases, 12 days); 44-48 % from 366 to 589 K (68 % for a straight line); 0.036-0.042 under every day treatment; day-to-day sd 44 % of the slope. [High]
2. **The response is concave.** 0.072 g/kg/K at 300-350 K; 0.53 (0.48-0.65) of the rise done by 450 K; flattening seen within each sweep day, location (400-450 K) not resolved. [High]
3. **CO falls while NOx rises.** 19 +/- 3 %/100 K in the matched band, 35-45 % at the lean end; UHC 0.03-0.08 g/kg; NOx added almost all as NO. [High]
4. **Sensible heat explains only a third to two fifths.** +15 to +19 % thermal NO against +44 to 48 % measured. [High]
5. **The main-only GS190 series is the one direct circuit test.** 0.0136 vs 0.0139 g/kg/K above 427 K, no pilot part resolved; frozen two-mode network 71 % (81 %), baseline 8 %. [High]
6. **Network mechanism, consistent not demonstrated.** Near-stoichiometric share f of about 0.11 lifts the slope from 31 % to 40-57 %; the share's contribution (about 2 g/kg) holds under either pilot treatment. [High]
7. **Fuels and pressure, bounded.** HEFA-SPK 0.024, GS190 0.026 g/kg/K; same-era NOx within 2 %; differences not resolved. Jet A pressure exponent 0.5-0.6. [High]

Credibility backbone that must stay visible: Table 4 (uncertainty budget per claim), the carbon-balance basis with the oxygen-free film result, and the one-sided 5 % cross-era phi systematic.

## 2. Ranked cut list

Ranked by (saving x low risk); the experimental items first, cross-lens items marked.

| # | Location (main.tex) | Action | Saving | Risk / what a reviewer loses | Conf. |
|---|---|---|---|---|---|
| 1 | Table 5 `tab:slope_main`, l. 418-435; text l. 414 | Move table to Supplement S4 (Slope Robustness, next to Tables S5/S6). In l. 414 delete the bookkeeping sentence "The slope set holds 92 cases ... 90 with a CO value" (goes to S3 Case-Set Bookkeeping) and repoint "(Table~\ref{tab:slope_main})" to the supplement. Keep the 0.036-0.042 range sentence and the 44 % day sd. | ~0.3 pg float + ~35 words = **0.33 pg** | Reviewer sees the treatments as a range, not per row. The range is the claim. Low. | High |
| 2 | Fig. 4 `fig:knee_days`, l. 465-470; ref in l. 448 | Move to Supplement S4 (Shape of the Jet A Response). Keep the l. 448 sentence "visible within each sweep day (breaks near 400 and 443 K)... not from joining campaigns". **Coordinate with the figure-compaction agent**, whose 0.7 page partly counts this figure. | **0.45 pg** (less any compaction already credited) | The within-day evidence becomes a supplement figure. Fig. 3 still shows the flattening with day offsets. Medium: a skeptical reviewer may ask "is the knee an artefact of pooling?", which the sentence answers. | Medium |
| 3 | Sec. 5.3 "What the Data Alone Show", l. 491-500 (374 words) | Delete the subsection. (a) Delete the recap sentences (heating adds NO, concave curve, main-only, pilot-alone 15-25 %, CO falls): all stated in 5.1, 5.7 and the conclusion (~110 words). (b) Move the lean CO numbers (42 %, 45 %, 35 %; transferable 20-45 %) as one sentence to the CO paragraph l. 473. (c) Move the diverted-share bound (from "A uniformly diverted..." to the end, ~220 words) to Supplement S4 Lean Branch; Table 7 row "Lean-end CO" already carries the consequence. | ~300 words = **0.32 pg** | The f-bound argument leaves the main text; the conclusion's clause "more than near-stoichiometric pockets of the fitted size can remove" then points to the supplement. Medium. | Medium |
| 4 | Sec. 5.5 pressure, Fig. 6 `fig:pressure_exponent` l. 529-534, text l. 522 (266 words) | Move Fig. 6 to Supplement S6 (Pressure-Exponent Derivation). In l. 522 delete the regression alternative "A regression over the 36 cases ... $\phi \times \ln P_4$ term" and the duplicated literature values if item 11 keeps them in the intro (or vice versa). Keep pairs, n = 0.57 +/- 0.03, T3 caveat, 0.5-0.6, network 0.29, and the 366 K test sentence. | 0.45 pg fig + ~60 words = **0.5 pg** | Pressure scaling is engine-relevant but is not the paper's question, rests on 3 days at 589 K only, and keeps its numbers in text. Medium: some combustor reviewers like to see the pairs. | Medium |
| 5 | Sec. 3, closure step l. 286-290 (249 words) and l. 294 (48 words) | Keep: the step (1.018 to 0.964), cause not established, one-sided up to 5 % in phi across campaigns (0.12 in ln NOx), within-campaign trends and carbon-balance EI unaffected, the CO2 bottle check, O2 not used. Move to Supplement S1 Closure History: the 0.983 pilot-only value, the 3.4/5.3 % deficit split, the first-day date, the 2022 2 MPa value, the "pressure, air flow ... varied together" sentence. Delete l. 294 entirely: its 0.12 in ln NOx repeats l. 286, and the CO factor 1.7 goes to S1. | ~190 words = **0.2 pg** | Fewer forensic details in main text. The reviewer still sees that a step exists and how it is bounded. Low. | High |
| 6 | Sec. 3, film balance l. 279-283 (225 words) | Keep the first sentence (ratios 1.000 / 1.04 / 1.02), "A film of air would give 0.56 ... 0.68", "The film is therefore oxygen-free", and the last sentence (EI insensitive within 0.5 %). Move to S1.1.5 Film-Mixing Assumptions: the 3.4 hydraulic-diameter mixing caveat and the four-assumption sentence (S1.1.5 is already cited there). | ~120 words = **0.13 pg** | The assumptions list moves; the conclusion and its key test stay. Low. | High |
| 7 | Sec. 3, l. 297 (147 words) fuel era ratios | Keep the first two sentences (campaign split; 0.98 / 1.16 and 1.00 / 0.92) and "The differences between the fuels do not [exceed their uncertainty]". Delete "The Jet A slope, the flattening ... exceed their combined uncertainty" (said in Table 4 Outcome column and the conclusion l. 693) and move the HEFA-SPK day-median sentence to S2. Also delete the l. 508 sentence "The same-era CO ratios ... not fuel effects" (third statement of it). | ~95 words = **0.1 pg** | None of substance; Table 4 last row and S2 hold it. Low. | High |
| 8 | Table 4 caption l. 303 (155 words) and row 1 l. 310 | Shorten the caption to its first two sentences plus "Terms marked * are assumed bounds (Supplement Table S2)"; the gain/linearity/NO2 bound values and the calibrated-range note go to the S2 caption. In row 1 delete the parenthetical "(a gain error cancels ... g/kg/K slope)", which repeats l. 292. | ~110 words = **0.12 pg** | The asterisked bounds are one click away. Do not touch the table body. Low. | High |
| 9 | Sec. 5.1, other species l. 475-476 (170 words) | Keep NO +59 ppm and NO2 +2.5 ppm per 100 K and CO -0.8 % per 1 % NOx. Move the N2O sentence (indicative only, not used) to Supplement S4 Probe NO2 section. Delete the last sentence (CO against NOx network scores), which repeats the Table 7 "Concurrent exhaust species" row. | ~110 words = **0.12 pg** | N2O trend leaves main text; it was flagged indicative and unused. Low. | High |
| 10 | Sec. 5.1, l. 446 and l. 448 repeated numbers | l. 446: delete "(0.044 g/kg/K; 70 %, 51-83 %, relative to the line's own value at 366 K)". l. 448: delete "0.62 in the quadratic and 0.70 in the two-segment fit, against 0.38 for a straight line" (keep 0.53 (0.48-0.65), the conclusion's "half to 70 %" then reads "about half"; or keep "to 0.70" only), and delete the level-means sentence "(14.6 ... 18.8 g/kg from four cases)" which repeats l. 446. Move to S4 Shape. | ~85 words = **0.09 pg** | Fit-form spread visible only in supplement; Table 4 still gives 0.48-0.65. Low. | Medium |
| 11 | Intro l. 180 last sentence vs. Sec. 5.5 l. 522 | Pressure-exponent literature (0.46-0.60, P^1/2, 0.4-0.8) appears twice. Keep it once (in 5.5, where it is compared). | ~40 words = **0.04 pg** | None. | High |
| 12 | Sec. 2, l. 243 vs. l. 233 | "The three fuel sections were heated together ... through the pilot, the main injector, or both" repeats l. 233 "The circuits were heated together, except in one GS190 series". Keep the l. 243 version (it states the consequence) and delete the l. 233 sentence, or vice versa. | ~40 words = **0.04 pg** | None. | High |
| 13 | Sec. 3, l. 284 (66 words) metered EI ratio | Move the EI_met definition and the 0.973 / 0.954 / 1.006 medians to S1 (Agreement with the Facility Reduction); keep only the phi definition sentence. Also drop its nomenclature entries (EI_met, N_exh, M_i) if no longer used in the main text. | ~55 words + 2-3 nomenclature lines = **0.08 pg** | The sampling-representativeness check moves; the film balance carries the same point. Medium. | Medium |
| 14 | Table 1 `tab:fuels`, l. 210-229 (caption 72 + footnote 43 words) | Option A (preferred): shrink to three rows (density, H/C, aromatics), caption to its first sentence; distillation, viscosity, heat of combustion and the sourcing notes go to S1 Table S1 (already "full table"). Option B: move whole table to S1, keep l. 208 (which already states H/C 1.89 +/- 0.04 and +14 %). | A: **0.15 pg**; B: **0.3 pg** | B loses the aromatics contrast at a glance (l. 171 still says "almost no aromatics"). A keeps what the reduction uses. Low (A) / Medium (B). | Medium |
| 15 | Fig. 1 `fig:comrad`, l. 191-196 | Move to Supplement (new S-figure) and cite Refs. Slabaugh 2014 / Meyer 2017, which publish the rig. Fig. 2 (`fig:crn`) already gives chamber stations, film slots and the probe plane. | **0.3 pg** | Turbo Expo experimental reviewers usually expect a rig schematic. I rank this last among the experimental cuts. | Low |
| 16 | Sec. 5.2, l. 485 | Delete "From 300 to 480 K the pair is 12 to 16 % against 65 to 87 %." (S5 holds it). | ~20 words = **0.02 pg** | None. | Medium |
| 17 (cross-lens) | Table 7 `tab:limits`, l. 637-669 (about 0.8 pg) | Keep the 5 data/structural rows and the wall-area row; replace the 6 screened/open alternative rows with one row "Alternatives screened (5) / open (2): see Supplement Tables S9-S10; none reproduces the full signature", which l. 625 already states. Shorten the caption by the "Screened: forward screen ..." clause. | **~0.35 pg** | Reviewer loses the per-alternative numbers in main text; they are in S10. Model reviewer should confirm. | Medium |
| 18 (cross-lens) | Sec. 5.7, l. 620 (308 words) | From the data side: the separate-pilot result needs the 40 % (29-60 %), the 81 % main-only, and "the share's contribution holds, the pilot's part does not". The jointly-resampled gains, objective values and paired-rise numbers can go to S3.7. Defer to the model reviewer. | ~150 words = **0.16 pg** | Model reviewer's call. | Low |
| 19 (cross-lens) | Conclusion l. 688 (173 words) | Delete "about 40 % when the pilot keeps a constant unmixedness and 57 % when it shares the main unmixedness law" (restates "40 to 57 %") and "and the 31 % base rests on the same pilot channel". | ~40 words = **0.04 pg** | None. | Medium |

## 3. Protect list (look cuttable, must stay)

- **Table 4 uncertainty budget (body).** It is the paper's credibility device: each claim gets its non-cancelling terms and an outcome. A Turbo Expo reviewer will read it before the results. Shrink the caption only. [High]
- **Table 2 test matrix.** Small, and it is the evidence of the data set's breadth (262 cases, 21 days, 3 fuels, 3 levels), which is the selling point against the literature (no matched-phi Jet A vs HEFA-SPK fuel-temperature series at pressure exists, l. 171). [High]
- **Fig. 3 `fig:knee` (NOx and CO against fuel temperature).** The headline data plot, and the only main-text CO-vs-T_fuel figure. [High]
- **Fig. 5 `fig:ei_phi`.** The only main-text figure showing HEFA-SPK and GS190 data, i.e. contribution 3. [High]
- **Operating conditions l. 200-201 and film purge l. 204.** Needed to compare with any other rig; the film flow (0.47 of air, oxygen-free) is also why CO survives in the network. [High]
- **Diagnostics l. 237-239** (ARP1256 probe, line temperature, FTIR model, 1 Hz). Reviewers check these first; already compact. The "(setpoint to be added)" placeholder must be filled, not cut. [High]
- **The closure-step disclosure (core sentences of l. 286).** Removing it would look like hiding a 5 % metering shift that does affect cross-era comparisons. [High]
- **Day-level statistics in l. 414** (bootstrap 0.005 dominating the regression error 0.002; day sd 0.017 = 44 %). This is what separates the result from a pooled-regression claim. Keep even if Table 5 goes. [High]
- **Covariate check at the end of l. 446** (T3 sd 7.5 K, phi < 1 % on slope, standardised coefficients). Answers the first reviewer question "is it really fuel temperature?". [High]
- **Flash-boiling sentence in l. 448.** Answers the second reviewer question. One sentence. [Medium]
- **Main-only GS190 series paragraph l. 604.** The one direct experimental test of which circuit carries the effect; experimental heart of the mechanism claim. [High]
- **Sensible-heat bound 5.2.** Short and carries the "not just enthalpy" claim (spine 4). [High]
- **Combustion efficiency 99.92 % and lean-limit sentence l. 508.** Certification-relevant, one sentence. [Medium]

## 4. Total estimated saving

| Group | Items | Saving |
|---|---|---|
| Floats moved (experimental lens) | 1, 2, 4 (fig only) | ~1.2 pg |
| Text in Sections 2-3 | 5, 6, 7, 8, 12, 13, 14A | ~0.8 pg |
| Text in Results 5.1-5.5 | 3, 4 (text), 9, 10, 11, 16 | ~0.65 pg |
| **Experimental lens subtotal** | 1-14A, 16 | **~2.65 pg** |
| Optional experimental | 14B instead of 14A (+0.15), 15 (+0.3) | +0.45 pg |
| Cross-lens (model reviewer to confirm) | 17, 18, 19 | +0.55 pg |
| **All items** | | **~3.6 pg** |

Overlap warning: item 2 (Fig. 4) and item 4 (Fig. 6) are among the figures the compaction agent is shrinking. If both are moved, the compaction saving for them (part of the assumed 0.7 page) cannot be counted twice; net of that, assume about 0.3 page less from items 2+4.

Rules respected: every action is a delete, a move to an existing supplement section, or a merge of duplicated statements; no rewording for style and no new computation. Where a reference must be repointed (Table 5, Fig. 4, Fig. 6, Sec. 5.3 labels `sec:results_data`), the editor must update the `\ref`s and the l. 494 cross-reference from Table 7 ("Sec.~\ref{sec:results_data}") to the supplement.
