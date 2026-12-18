# Reviewer 4 (senior combustion scientist, board chair): D45, what fills pages 13-15, GT2027-203162, 2026-12-17

Read: main.tex (12 pp.; abstract, Secs. 5.1, 5.2, 5.5, 5.6, limits table, conclusion in full, rest by grep), supplement.tex section list, decisions D43/D45, my compaction and round-10 reviews, Codex round 10 Sec. 3, findings F62-F79, journal_mechanism_program.md Secs. 2-3 and the evening addendum. Page sizes are mine [Medium]: about 1,000 words of running text per page, a two-column figure about 0.45 pp.

## 1. What the 3 pages are for
Options: (a) strengthen the data-only result and its caveats; (b) make the mechanism test honest and complete; (c) restore detail.
**Choice: (a) first, (b) second, and a small part of (c). About 2 pp used, 1 pp left as slack.**
Why: since the compaction, the new results that are both *safe* and *move the paper* are data-only. F71 shows the +/-0.007 is the standard error of the mean slope, while the slope itself varies about 44 % from day to day. F77 hardens the lean CO fall. F64/F75 give a magnitude argument that needs no model fit. Layer 1 of the programme states what the data entail without the network. The network numbers (57 %, f = 0.11, S_589 = 0.036) will be refitted on the wall-area-corrected base on Saturday, so every word added on the network today may need rewriting tomorrow. For (b), the screens answer the referee question "why only one element?" cheaply, but only as status lines. Restorations come in only where the reader cannot otherwise judge a claim. Leave the slack empty: the areafix update and the quorum fix pass will need it. A 14-page paper that holds together beats a 15-page one with filler.

## 2. Ranked additions (score 0-3; cut-off: score >= 2 goes in, the conditional item only if its gate passes)
| # | What | Where | Size | Score |
|---|---|---|---|---|
| 0 | **Correction, not an addition.** The sensible-heat share becomes a ratio of rises: by the stoichiometric sensitivity that governs most of the NO it is +15-19 % against 44-48 %, i.e. a third to two fifths; the frozen forward run gives about a quarter. The lean-flame sensitivity would give about half to two thirds and is not a bound (F75 corr. 2). Strike "at most ... half" in the abstract and "up to about two fifths, or half" in 5.2. State the ratio once and repeat the same form everywhere. | Abstract, 5.2, Intro, Concl. | 0 net | 3 |
| 1 | **"What the data alone show"**, a new short subsection, 5.3 (Layer 1 in paper prose, numbers only from F59/F64/F65/F77): NO, not NO2, rises; the curve is concave; heating only the main circuit gives the slope above about 430 K (one day, 4 points); an isolated pilot gives at most about a quarter; CO falls 0.8 % per 1 % NOx (0.61-1.45); lean CO -42 % (-45 % with phi adjusted, -35 % in same-day pairs). Then the magnitude argument: removing all CO from a diverted share f cuts total CO by at most f, so a share of the size the network needs (about 0.11) cannot give the lean CO fall on its own. Say it is conditional, since f comes from the network and the bound assumes a CO-free pocket. End on "a second change, more complete burnout, is needed". | New 5.3, before the network | 0.5 pp | 3 |
| 2 | **Slope robustness table, 5 rows** (restored S5 + F71): pooled OLS 0.040; day fixed effects 0.042; day mixed model 0.038 (se 0.0078 day jackknife); without the two 2026 days 0.036 +/- 0.008; plus one sentence: day-to-day sd of the slope 0.017 g/kg/K (44 %), and +/-0.007 is the uncertainty of the mean, not the spread a new rig day would see. | 5.1, small table | 0.3 pp | 3 |
| 3 | **Sweep-day figure** (Supplement Fig. S3, see Sec. 5). The claim that the flattening is not a campaign artefact rests on it, and a reviewer cannot check it now. | 5.1 | 0.45 pp | 3 |
| 4 | Restore the sensible-heat calculation: the mixture-enthalpy equation, cp 2.0-2.6, dissociation 12-16 vs 20-26 K, and the stoichiometric-vs-lean sensitivity in one sentence. Once item 0 changes the wording, the reader has to be able to check the arithmetic. | 5.2 | 0.25 pp | 2 |
| 5 | CO/NOx coupling as a model test (F65): measured -0.79, two-mode -1.84 (twice too steep), baseline -3.0 (as-run, same cases). One bullet in 5.6 and a "structural" row in the limits table. Do NOT quote -0.81 alone. | 5.6 + Table | 60 words | 2 |
| 6 | Replace "A concave share is the natural refinement, not tested here" with F62: "a saturating share was tried; the data fix the share at 589 K (about 0.12) but not its plateau or scale, and the fit was no better than the linear form". Report it as *not identified*, never as fitted values (it failed the restart gate). | 5.6 bullet 3 | 40 words | 2 |
| 7 | **Screened, not fitted:** status updates in the limits table, not a paragraph. Flame anchoring: "forward screen, recirculated share varied with T_fuel: at most 27 % of slope; not fitted" (F72). New row: "pilot-interface source and T_fuel-dependent main-bank width: forward screens, at most about +4 points of NOx (oxygen and recycle limited) / no NOx response; not fitted" (F78, F79). Mark each "screened, not fitted" and name its base, which differs (E3 Stage B; E6 and S_main on the area-corrected base). | Table limits | 70 words | 2 |
| 8 | Fitted-parameter sentence turned into a 4-row table (S_366, S_589, L_e, r_m, kappa_d, 1 sigma). **Only if** the areafix refit passes the restart check by Saturday noon; otherwise keep the D43 sentence, marked provisional. | 4.4 | 0.2 pp | 2 (gated) |
| 9 | Layer 2 (0-D): a lean post-flame zone is about 10x too slow; the source needs >2300 K. "Indicate", one sentence, as a reading. | 5.3 end | 40 words | 1 |
| 10 | Day-level test of the misfit gain (t(10) = 1.2, one day 79 %): keep the existing qualitative row, and add no numbers until the 10-cell and 20-cell grids are reconciled (F75). | - | - | 1 |
| 11 | Window summary, pressure tolerances, lean-branch "missed NOx sits where the pilot is lean", model_meas / ei_tfuel / closure figures | - | - | 0-1 |
Cut-off falls after item 8. Total for items 0-8 is about 2.0 pp.

## 3. What is safe to write in one day
- **Fitted results of the paper's own networks:** yes (items 5, 6, and 8 if gated). Number rule: whatever the Saturday refit changes is changed everywhere in one pass. Do not hand-edit single numbers.
- **Data-only results with day resampling (F59, F65, F71, F77):** yes, with the population in the same sentence ("one day, four points"; "five days").
- **Forward screens of unfitted elements (F72, F78, F79):** only as limits-table status, labelled "forward screen, not fitted", with the base named. No paragraph and no "competitor killed". Never place a screen next to a fitted number as if they were comparable.
- **Three-layer statement:** Layer 1 yes (item 1), in paper prose. Write "show" only for data, "exclude" only for sensible heat as the sole cause, and "cannot on its own" for pockets, with its condition. Layer 2: at most one sentence, optional. **Layer 3: no.** It needs the Izadi 2024 counter-evidence answered and Rink and Lefebvre verified, and it has no element test yet. The existing "spray or atomisation property" row is all the conference paper should say.

## 4. Do NOT add, even with space (dilution and exposure risks)
1. Layer 3 and anything from the spray memo (F66/F76): delta f, SMD, R1 sensitivities, the "prevaporisation inverted" story. Its constants are recalled and unverified, the clock is unpinned, and a referee would attack it first.
2. M3 and K6 (F73, F74). This is an open fork. "The convergent hypothesis carries <1 % NOx" would read as a refutation, and it is not one.
3. The truth table, the M0-M6 labels, "three routes converge" (one line of evidence, r4), and N2O chemistry (F67). N2O stays an indicative row.
4. Any phi x T sign (F68: undetermined). The liner-dP proxy (F70) is a null with a minimum detectable effect about 9x the prediction, so it adds words and no information.
5. Numbers from the areafix refit or the LOO run before the restart check agrees (gating rule).
6. More fuel-type or pressure text. The extra pages go to the Jet A result and the mechanism, not to re-expanding secondary results.

## 5. The one figure
Supplement Fig. S3 (t164c_knee.png): NOx against T_fuel on each of the two 2026 sweep days, each with its own straight-line and two-segment fit and its break (near 400 and 443 K). It turns "flattening, not a campaign artefact" from a pointer into evidence, at half-column to full width. Second choice, only if S3 does not survive a size check: the lean CO fall by day (t203_lean_by_day.png), which supports item 1.

## 6. Order of work for the editor (Friday)
1. Morning (no compute dependence): item 0 (the sensible-heat wording in all four places), items 6 and 5, then the limits-table status updates (item 7). Build the PDF.
2. Late morning: items 2 and 3 (table and figure in 5.1), then item 1 (the new 5.3) and item 4. Rebuild and check pages, which should be about 14.
3. Afternoon: one consistency pass over main and supplement (slope variants, lean CO triple, ratio-of-rises wording, renumbered sections and figures).
4. When the areafix refit reports (Friday evening or Saturday): restart check, then update in one pass every network number (57 %, 31 %, f, S_589, profile band, zone shares, main-only 71 %), item 8 if it passes, and the wall-area row (otherwise "provisional" stays).
5. Abstract and conclusion last. Add one clause on the day spread and one on "pockets alone cannot give the lean CO fall". Keep "not demonstrated". Then the quorum.
Candid bottom line: the strongest page added this round is item 1. It turns "consistent with, not demonstrated" into a statement of what the data require, and that sentence will still be true after the refit. Everything about the network is provisional until Saturday, so write it last.
