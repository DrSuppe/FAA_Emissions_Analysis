# Cut review Q2: combustion modelling and NOx mechanism (2026-12-18)

Reviewer lens: Sec. 4 (network, share, chemistry, calibration), Sec. 5.6, Sec. 5.7, Table `tab:limits`.
Source checked: `docs/paper_ideal/main.tex`, md5 b2caa75be3ee95a3f91a5884e27def71 (verified), 709 lines.
Word counts below exclude `%` comment lines and trailing `% src` notes. Page rule: ~950 words per text page;
the `table*` floats are footnotesize/small, so ~1100-1200 words per page there.

## 0. What the extra 3 pages are (diff against main_12pp_2026-12-18.tex)

Non-comment text grew 8795 -> 10631 tokens (+1840). In my lens the growth is [High]:

| Block | 12 pp | now | added content |
|---|---|---|---|
| 5.7 Mechanism test | ~1060 | ~1470 | separate-pilot refit paragraph (l. 620), screen summary sentence (l. 625), rewritten pilot-budget numbers (l. 608) |
| Table `tab:limits` | ~535 | ~810 | five "screened" rows (l. 660-664), long screened-method caption, separate-pilot text in row l. 666, t-test in row l. 645 |
| Conclusion | ~260 | ~345 | separate-pilot bracket (40 / 57 %, 81 %) |
| 4.3 / 4.4 | ~520 | ~615 | stoichiometry offsets (l. 378), J values on two grids and day t-test (l. 398) |

Outside my lens the big addition is Sec. 5.3 "What the Data Alone Show" (~375 words, new).
Judgment: the separate-pilot result earns its place (it is what makes "consistent with, not demonstrated" honest
and produces the robust "about 2 g/kg" number), but it is now stated five times (abstract, intro l. 181,
l. 620, limits row l. 666, conclusion l. 688). The screened rows earn one sentence (l. 625 already is that sentence),
not five table rows. [High]

## 1. The spine (claims the 12-page paper must keep, modelling side)

1. **Structural limit of the baseline network.** Main-zone mean phi 0.36-0.46, stoichiometric 7.6-19.4 SD above it, richest main bin 0.54; NOx forms ~85 % pilot, 10-15 % recirculation, main and duct ~0. So the baseline can act on heating only through S and fuel enthalpy -> **31 %** of the Jet A slope (23-46 %). (l. 354, 539, 588)
2. **The tested element and its size.** One phi = 1 bin, share f = kappa_d * softplus(T_fm - 366 K); **f ~ 0.11 (0.06-0.13) at 589 K**, far below the 60 % pre-set implausibility limit; f ~ 0 below 366 K where the response is steepest. (l. 356-361, 591)
3. **Recovery bracket.** **57 %** (43-79 %) with the shared unmixedness law; **40 %** (29-60 %) with a separate constant pilot unmixedness; paired gain over baseline 27 pp (20-40) and 9 pp (6-15), no resample <= 0 in either. (l. 594, 620)
4. **The robust part.** The bin forms **about 2 g/kg** of the modelled rise in both fits (1.9 of 4.83; 2.2 of 3.05), the pilot part does not hold (3.0 -> 0.9 g/kg), and the 31 % base rests on the same pilot channel. (l. 608, 620)
5. **The one independent test.** Main-only GS190 series above 427 K: measured slope 0.0136 vs both-circuit 0.0139, no pilot part resolved; frozen two-mode **71 %** (81 % separate pilot) vs baseline **8 %**; held-out, not blind. (l. 604)
6. **Costs and non-uniqueness.** Element raises lean CO where it falls (+59 % vs -35 to -45 % measured), barely moves the lean branch, a regression on (phi, T_fuel) matches the network's predictive skill, all screened main-side elements add NO (1.32-1.40 vs 1.49) and none reproduces the full signature; PLIF would discriminate -> **"consistent with, not demonstrated"**. (l. 544, 600, 625, tab:limits)
7. **Provenance.** Network numbers provisional (wall-area recalibration did not pass its gate). (tab:limits row l. 656, conclusion l. 688)

## 2. Ranked cut list

Saving in words is for the text removed; page fraction uses ~950 words/page for body text, ~1150 for footnotesize tables, plus float overhead.

| # | Location (main.tex) | Action | Saving | Risk (what a reviewer loses) | Conf. |
|---|---|---|---|---|---|
| 1 | Table `tab:holdout`, l. 548-569 (full-width, 8 rows x 10 cols) | **Move to supplement** (Table `tab:holdout_full` already exists there; merge into it). Keep l. 544, which already quotes every number the argument uses (cal. RMS 0.13 vs replicate 0.017; 478 K -14 %; GS190 -26 %; lean -40 %; 2 MPa -36 %; CO bias within 0.15; regression RMS comparisons). Change `Table~\ref{tab:holdout}` refs (l. 392, 544) to the supplement table. | ~22 lines, **~0.45 p** | HEFA bias (+0.05/0.16) and era row only in the supplement; reviewer must open the supplement to see the full ledger. Two-mode column is only used at l. 596, where the number is in the text. | [High] |
| 2 | Table `tab:limits`, rows l. 660-664 (five "screened" alternatives) + the screened-method sentence of the caption (l. 638, from "Screened: forward screen..." to "(one day).") | **Move to supplement Table S10** (already holds them). L. 625 already carries the summary ("only those that burn part of the main fuel near stoichiometric add NO (1.32 to 1.40 against 1.49) ... no screened element reproduces the full signature (Table S10)"). Restore row l. 660 (flame anchoring) to its 12 pp form as an "open" row only if the architect wants anchoring visible in the main text. | ~200 words, **~0.2 p** | Per-element numbers (anchoring 1.24, film burnout CO overshoot) only in supplement. The claim is carried by l. 625. | [High] |
| 3 | Table `tab:limits`, rows l. 645 (total misfit), l. 647 (GS190 CO), l. 650 (concurrent species), l. 653 (multi-start), l. 657 (profile band) | **Move to supplement Table S7** (full list). L. 645 duplicates l. 398 (t(10)=1.24, p=0.24, 75 % on one day) verbatim. | ~160 words, **~0.15 p** | Multi-start override and day-clustered profile band are calibration-after-seeing-data items; a strict reviewer may want all of them in the main table. N2O/CO-vs-NOx signature row is a genuine counter-indicator but indicative only. | [Medium] |
| 4 | Table `tab:limits`, row l. 666, the sentence "With a separate, constant pilot unmixedness ... the pilot's part does not (Sec.~...)" | **Delete** (verbatim restatement of l. 620; keep the main-only and pilot-alone parts of the row). | ~45 words, **~0.05 p** | None; l. 620 holds it. | [High] |
| 5 | Sec. 5.7 l. 620, sentences "The paired rise from 366 to 589~K (three re-run cases ...) is +26~\% ..." and "The refit fits the Jet~A calibration set slightly worse ... Supplement Sec.~S3.7)." | **Move to S3.7** (Table `tab:spilot` already has both: paired rise row, J row). | ~70 words, **~0.07 p** | Reviewer loses the "fits slightly worse with more freedom" signal in main text; it is a secondary point. | [High] |
| 6 | Sec. 4.4 l. 398, from "With 1$\sigma$ errors that treat the cases as independent, the baseline gives $S_{366}$ ..." through "...(1.124 and 1.067 on the 10-cell fit grid;" -- i.e. the parameter values and J values; keep kappa_d with its band, the Delta chi^2 / t(10) / p / 75 % statement, and the last sentence (S589 unidentified). Needs one sentence split by the architect, so it is a move, not a reword. | **Move values to Supplement Table S4** (`tab:params`, already lists them). | ~80 words, **~0.08 p** | Fitted S values no longer in main text; S589 0.092 -> 0.036 still appears in l. 608, so the pilot-channel argument survives. | [Medium] |
| 7 | Sec. 4.3 l. 378, from "The network computes the stoichiometric fuel-air ratio of the surrogate ..." through "...is absorbed by the calibration." | **Move to Supplement S3** (new short paragraph). Keep "Relative to Jet~A, the paraffinic fuels run about 2.5~\% leaner in the model. Their hold-outs therefore test the injector and the stoichiometry, not the fuel chemistry, and the model cannot test the CO ordering." | ~65 words, **~0.07 p** | Exact per-fuel offsets only in supplement; the consequence stays. | [High] |
| 8 | Sec. 5.7 bullet l. 595 (HEFA-SPK/GS190 about 100 %, "weaker test than it looks") and in bullet l. 596 the sentences "A saturating share was tried. The data fix the share ... no better than the linear form." | **Move to Supplement S4** (Extended results). | ~90 words, **~0.1 p** | Paraffinic recovery number leaves the main text; it is self-declared weak (fuel-blind element), so the claim does not rest on it. Saturating-share try is a robustness note. | [Medium] |
| 9 | Fig. `fig:crn` caption l. 371, the station list from "Nominal stations from the injector face ..." to end | **Move to Supplement S3** (with Table S3). Optionally set Fig. `crn` as a single-column `figure` (not one of Figs 4-7): extra ~0.15-0.2 p if the schematic stays legible. | ~60 words, **~0.06 p** (+0.15-0.2 p if single-column) | Geometry for reproduction moves to the supplement; single-column risks legibility of zone labels. | [High] caption / [Low] resize |
| 10 | Fig. `fig:zone_mainonly` caption l. 578, sentences "The first point coincides with a 15~K rise ... single day." and "Both networks run GS190 with the Jet~A mechanism, and the pilot channel ... (Sec.~...)." | **Delete** (both stated in l. 604 and l. 608). | ~55 words, **~0.05 p** | Figure less self-contained. | [High] |
| 11 | Sec. 4.1 l. 347, sentence "With the fitted $L_e$ of about 0.71~m the film has taken up only about half ... whether this partial merge is right." | **Move to Supplement S3** (heat loss / film). | ~45 words, **~0.05 p** | Film-merge caveat leaves the main text; CO is not the paper's mechanism claim. | [Medium] |
| 12 | Sec. 5.6 l. 539, sentence "CO is set by the film: in an earlier version moving $L_e$ from 0.1 to 1~m changed ..." | **Delete or move to S3** (l. 349 already says the film is what lets CO survive, l. 382 that L_e sets CO; earlier-version number). | ~35 words, **~0.04 p** | Loses the quantitative CO/NOx decoupling (CO x40, NOx within 2 %); move rather than delete if the architect values it. | [Medium] |
| 13 | Sec. 5.6 l. 544, last sentence "Pilot-only CO is structurally biased ... Supplement Sec.~S4)." | **Move to Supplement S4** (NO2 sampling plane subsection exists). | ~40 words, **~0.04 p** | Pilot-only CO caveat moves; it matters only if Table holdout stays in main (cut 1 moves it anyway). | [High] |
| 14 | Sec. 4.4 l. 394 (Huber loss, sigma values, sigma_model) | **Move to Supplement S3.6** (Fit grid and objectives); keep "Model emission indices use the carbon-balance basis." | ~45 words, **~0.05 p** | Objective form only in supplement; standard practice for a conference paper. | [Medium] |
| 15 | Sec. 4 intro l. 329, sentence "Residence times come from the geometry, four parameters are calibrated on Jet~A, and a second fit adds ... (Sec.~...)." | **Delete** (restated in 4.2 and 4.3). | ~25 words, **~0.03 p** | None. | [High] |
| 16 | Sec. 5.7 l. 608, sentence "Over the profile band of $\kappa_d$ it would range from about 35 to 85~\%." | **Move to S3.7 / S4**. | ~15 words, ~0.02 p | Minor. | [Medium] |
| 17 | Sec. 5.7 l. 600, sentence "At the lean end at 1~MPa ($\phi$ = 0.35--0.40) the measured NO$_x$ rises from 8.2 to 12.6 ... barely moves the lean branch." | **Move to Supplement S4 (Lean branch)**. | ~60 words, **~0.06 p** | A real cost of the element leaves the main text; lean CO cost stays in tab:limits. Lower priority. | [Low] |
| 18 | Table `tab:limits` as a whole (after cuts 2-4 it is ~11 rows, ~0.45 p) | **Alternative to 2-4: move the whole table to Supplement S7** and keep l. 625 plus the two calibration items it names (r_m held after the pilot-only result; lean cut). | **~0.85 p** total (instead of ~0.4 from 2-4) | High: the table is the ledger that makes "not demonstrated" auditable (wall-area provisional status, r_m held, paired bootstrap scope). I do not recommend it. | [Medium] that it is a mistake |

**Recommended set (1-16):** ~0.45 + 0.2 + 0.15 + 0.05 + 0.07 + 0.08 + 0.07 + 0.1 + 0.06 + 0.05 + 0.05 + 0.04 + 0.04 + 0.05 + 0.03 + 0.02 = **~1.5 page** [Medium], plus 0.15-0.2 if Fig. crn goes single-column.
**With the lower-ranked options (17, 18 replacing 2-4, crn single-column):** **~2.2-2.4 pages.**
I could not find a defensible further full page inside the modelling lens without moving a spine item; see "not recommended" below.

Not recommended (listed so the architect can see why they were rejected):
- Move Fig. `zone_mainonly` to the supplement (0.45 p): panel (b) is the only held-out test that separates main from pilot (spine 5). [High]
- Collapse l. 608 + l. 620 into Table `tab:spilot` moved into the main text: saves ~350 words but adds a ~0.3 p table; net ~0.05 p. [Medium]
- Delete the separate-pilot paragraph (l. 620): it is the source of the 40 % lower bracket and the "about 2 g/kg either way" claim in the abstract. [High]

## 3. Protect list (looks cuttable, must stay)

- **l. 354 structural-limit paragraph (7.6-19.4 SD, richest bin 0.54, "limit of the structure, not of the parameter values").** It is the reason the second mode exists at all; without it a kinetics reviewer reads the element as a curve-fitting knob. [High]
- **l. 361 softplus detail incl. "0.0017 at 366 K ... negligible over 300 to 366 K, where the measured response is steepest" and "phi = 1 is an assumption".** States what the element cannot explain; cutting it overstates the result. [High]
- **l. 378 mechanism identity (HyChem A2 + Glarborg, 71 species / 538 reactions), prevaporised without latent heat (~15 K), paraffinic fuels on the Jet A mechanism.** Minimum a kinetics reviewer needs to judge the NO chemistry. [High]
- **l. 539 "budget rests on three cases ... skeletal mechanism has no NNH route" and "thermal NO at 2400-2500 K, roughly a quarter prompt".** The NO-route caveat a kinetics reviewer looks for first; short. [High]
- **l. 382 screening sentence (a_pilot, b, r_p, flame-zone share outrank the free parameters, "so the NOx result depends on them") and the q = 2 heat-loss statement.** This is the conditionality of the whole zone budget. [High]
- **l. 392 calibration/hold-out design incl. "A leave-one-day-out test was not run."** Needed once Table holdout moves; the honesty sentence is short. [High]
- **l. 398 Delta chi^2 not significant by days (t(10) = 1.24, p = 0.24, one day 75 %) and "S589 unidentified".** Keep in text (cut the table duplicate instead). [High]
- **l. 544 regression-beats-network sentences.** Defines what the network is for (zone budget and mechanism test, not prediction); removing them would invite the "why a CRN at all" objection and remove an honest negative. [High]
- **l. 591 "slope not fitted directly ... 34 of the 92 slope cases from 9 of 11 days are calibration cases".** Independence caveat on the 57 %. [High]
- **l. 600 r_m-free fit (64 %, pilot-only NOx 1.5 -> 2.4) and "absence of a cost, not a hold-out success".** Explains a calibration choice made after seeing data. [High]
- **l. 604 main-only paragraph, including the confound at the first step, four points from one day, drift flag, and "frozen-model test on held-out cases, not a blind test".** Spine 5. [High]
- **l. 625 first half ("network does not show ... broader distribution and a second mode cannot be told apart", screen summary, PLIF) and its last sentence (which sets are independent of the calibration choices).** This paragraph is the "not demonstrated" argument. [High]
- **tab:limits rows: wall areas (provisional), r_m held, lean cut, paired-bootstrap scope, lean-end CO, S589 freedom (f only 0.03 and 35 % with S589 held), spray/atomisation (open), combustion dynamics (open), pilot part (main-only + pilot-alone).** The S589 row is easy to mistake for detail: it shows the 57 % needs the unidentified S589, which is the same pilot-channel weakness. [High]
- **Fig. crn itself.** No kinetics reviewer accepts a CRN result without the topology. [High]

## 4. Repetition map (where the network story is told more than once)

- "Share's contribution ~2 g/kg holds under either pilot treatment, pilot's part does not, 31 % base rests on the pilot channel": abstract, intro l. 181, l. 620, tab:limits l. 666, conclusion l. 688. Cut 4 removes the table copy; intro l. 181 is outside my lens but its sentence "A temperature-dependent ... reproduces 71 to 81 % of the main-only rise" could drop its last clause to the conclusion's copy (for Q-intro reviewer). [High]
- Film and CO: l. 349, l. 382 ("L_e the CO level"), l. 539. Cut 12. [High]
- Day-level misfit test: l. 398 and tab:limits l. 645. Cut 3. [High]
- Hold-out numbers: l. 544 text and tab:holdout. Cut 1. [High]
- Main-only confound/one-day caveat: l. 604 and fig caption l. 578. Cut 10. [High]
- Pilot-alone 15-25 %: l. 608 and tab:limits l. 666. Keep both short (row is the ledger entry). [Medium]

## 5. Total estimated saving

- Recommended (cuts 1-16): **~1.5 page** (~0.75 p from floats/table rows, ~0.75 p from text, ~700 words of body text). [Medium]
- Recommended + optional (17, Fig. crn single-column, 18 instead of 2-4): **~2.2-2.4 pages.** [Medium]
- Main lever in this lens: the two full-width tables (holdout move, limits trim) give ~0.8 p together with low claim risk.

Caveats: page fractions are heuristic (float placement in the two-column ASME layout can make a 0.45 p float worth 0 or a full column);
a recompile is the only real test. No new computations are proposed; every "move" target already exists in supplement.tex
(S3 network details, S3.7 `tab:spilot`, S4 extended results, Tables S4 `tab:params`, S7 `tab:limits_full`, S10 `tab:screened`, `tab:holdout_full`).
