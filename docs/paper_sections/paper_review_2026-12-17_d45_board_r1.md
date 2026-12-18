# D45 board, Reviewer 1 (experimental emissions), 2026-12-17

Budget: ~3 pages (~1,500 words, or 2 figures + 1 table + 600 words). Score 0-3 = value to an experimental-emissions reader (0 none, 3 the paper is weaker without it).
Sources read: main.tex (643 lines), supplement.tex, D43/D45, Codex round 10 section (a) (section 3 of the file is the network critique; the "essential" table is under (a)), findings F62/F63/F71-F79 (rows truncated at ~900 characters, so numbers are quoted as logged). Page costs are my estimates, not compiled.

## Ranked additions

| # | Item | Where | Size | Why (experimental reader) | Score |
|---|------|-------|------|---------------------------|-------|
| 1 | (b) Day-level statistics of the headline slope: mixed model 0.038 +/- 0.006 (day jackknife 0.008), day sd of the slope 0.017 = 44 % of it, 2026 days carry 61 of 89 cases (F71) | Sec 5.1, replaces the bare "0.041 +/- 0.007" | ~120 words | The headline is the one number every reader checks. The day spread, not the slope se, is what a repeat on a new day would show. Without it the paper under-reports its main uncertainty. | 3 |
| 2 | (a) Slope-robustness table (S5), 4-5 rows: all / day offsets / down-weighted / without 2026 days (0.036 +/- 0.008) / mixed model row from #1 | Sec 5.1 | 1 small table, ~0.25 page | Codex "essential"; D43 gave only a sentence. Merges with #1 into a single robustness object, so the table is the carrier and #1 the text. | 3 |
| 3 | (b) Hardened lean CO fall (F77): phi-adjusted -45 % [-52, -35], raw -42 %, same-day pairs -35 % (one day, three pairs, CO ratios 0.62-0.68, NOx x1.35-1.43 in those same pairs), transferable about -35 % (-20 to -45 %) [Medium]. Say plainly: one day of pairs, 22 cases, 5 days | Sec 5.5 (where the network is said to give CO from the film), after the lean-end sentence | ~150 words | The lean CO fall is the paper's cleanest discriminator between "pockets/unmixedness" and a flame-position story. Experimentalists will ask whether it is a phi or day artefact: the phi adjustment and the same-day pairs answer exactly that. | 3 |
| 4 | (b) Magnitude argument against pockets (Codex via F75/F77): removing all CO from a diverted fraction f (~0.11) cuts CO by at most f, while the lean groups fell 26-42 % after the sensible-heat deduction, so pockets alone fail by magnitude (not a hard exclusion, f at 0.2 leaves 3 points on the pair estimate) | Sec 5.6, with #3 | ~100 words | Turns a measured fact into a mechanism constraint with a number a reader can redo by hand. Cheap and falsifiable. Keep the "Medium" wording. | 3 |
| 5 | (b) Closure of the screened alternatives, one paragraph: E3 flame position (<= 27 % of the slope recovered, F72), burnout-control M3 (+0.3-0.8 % NOx, F73), E6 interface (cap binds; +4 points at most, lean CO wrong sign, F78-79), S_main(T) (no NOx effect, F78). Open: the bin fed from a warm late pool (F74 post-flame sink, CO 0.9-1.4x measured at g_366 0.1) | Sec 5.6, feeds limits table rows; delete the corresponding open-alternative rows to pay for it | ~170 words | Shows the near-stoichiometric share was chosen after alternatives failed, not by default. Experimental readers weigh "what else did you try". Say these are forward runs without refit. | 2 |
| 6 | (a) Sweep-day panels (S fig, 2 small panels) or their numbers | Sec 5.1 | 1 half-width figure, ~0.3 page | Codex "essential". The pooled break figure already says "flattening, not a located transition", so the panels add proof of day-to-day movement. #1 and #2 already carry the day spread; if page-limited, replace by 2 sentences. | 2 |
| 7 | (a) Pressure pairing detail: tolerances (m_air/P4 within 5 %), T3 sensitivity 0.05-0.10 in n, per-pair table or the per-day exponents | Sec 5.4 | ~120 words (D43 item 4 returned this only as a sentence) | Pressure exponent is the second measured result and the confounds (T3, injector config, phi) are what a reviewer asks. Words, no float. | 2 |
| 8 | (b) Exhaust-trend validation caveats: gain range not on record at exhaust levels (77-268 NO, 26-431 ppm CO), span planned; NO2 loss risk 10 %; "gain cancels in relative slopes, not in g/kg/K" | Sec 3.3 / Table unc_budget footnote already holds most | ~60 words, mostly a regroup | Already in the budget caption. Add only one visible sentence in the text so the caveat is not found in a table footnote. | 2 |
| 9 | (a) Window summary (S1): window length, quality flags, three sentences | Sec 3.1 / 3.2 | ~70 words | Cheap, cited by Codex as essential. Reviewer comment is easy to head off. | 2 |
| 10 | (a) Model-vs-measured figure (S fig, parity of baseline net) | Sec 5.5 | 1 full figure, ~0.4 page | The hold-out table (main) already gives bias and factor-2 counts. Parity plot reveals structure (which cases miss) and the grey no-set points. Good for credibility, not for a new claim. | 2 |
| 11 | (b) Saturating share rejected (F62) and day-level significance of the two-mode gain (F63: delta chi2 6.0, t(10) = 1.20, one day carries 4.69 of 5.99; day-level MDE ~15) | Sec 5.5/5.6, 2 sentences | ~90 words | F63 is a candid result: it says the two-mode gain is not significant at day level. Adding it costs a claim, gains credibility. Note Codex F75: paper's 7.1 is on the 20-cell grid and F63's 5.99 on the 10-cell one; reconcile before printing. | 2 (1 if grids unreconciled) |
| 12 | (a) Closure history figure (S, per-era carbon closure) | Sec 3.2 | 1 half figure | Experimentalists like it, but the paper states the closure numbers and per-era uncertainty is in the budget table. | 1 |
| 13 | (a) Extended fuel table | none | -- | The compact table with S1 pointer is sufficient. | 0-1 |

## Cut-off at 3 pages

Take in order: #1+#2 (table ~0.25 pp + 120 words), #3+#4 (250 words), #5 (170), #7 (120), #11 (90), #8+#9 (130) = ~880 words + 1 table, about 1.7 pages. Add #6 (half figure, ~0.3) and #10 (figure, ~0.4) = ~2.4 pages. About 0.6 page remains: spend it on trimming-free slack (float placement under-fill is real, plan for 0.3) and on #12 only if the build still sits under 15. Everything at or above score 2 fits. Order of sacrifice when over: #12, #10, #6 (replace by two sentences), then #5.

## What I would still leave out

- Extended fuel table, full uncertainty table, carbon-balance equations, quadrature detail, full hold-out metrics: supplement (pointers suffice).
- Spray-lever sizes (F76, f(589) 0.68-0.99, clock 0.024-0.38 ms): not identified by data, would invite a model discussion the paper cannot support.
- E6/E3 internals beyond one sentence each; the post-flame-sink result stays as "open, CO-consistent at g_366 0.1" and is a forward run, so do not present it as supported.
- Fit-grid and gating minutiae (F14 restarts): keep out unless a reviewer asks.

## Candid caveats

- #1 shifts the headline from 0.041 to 0.038 (mixed model) while the mixed model downweights the 2026 days: state both, pick the pooled number as the quoted central value only if the abstract says "0.04 +/- 0.01 including day spread". Decision for the owner, not the editor.
- #3 rests on a single day for the same-day pairs; the cautious range -20 to -45 % must stay in the sentence, and "hardened" must not appear in paper text.
- #4 is [Medium] by magnitude only; the sign transfer needs A2 in its strong form (F75 correction 1).
- I did not read the compiled PDF; the 12-page fill and float positions may change my page estimates by +/- 0.3 page.
