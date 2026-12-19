# Codex independent read of the 12-page draft, 2026-12-19 (pull-tight quorum, T221)

Run: codex exec, read-only sandbox, model_reasoning_effort high, account default model ([0m), 125k tokens. Codex fetched the ASCENT 2023 presentation PDF from the web to check the cited slides. Prompt excluded the items already pending in T215/T218/T219/T220. Findings are Codex's and are NOT yet verified against the files; the synthesis marks which were checked.

# Independent referee review — GT2027-203162

**Recommendation: accept after revision.** The experimental contribution is strong enough to carry the paper. My main reservation is that several interpretations of the reactor network are stated more firmly than the evidence permits. A skeptical referee could also challenge the distinction between measured changes, fitted changes and model recoveries.

I read all 672 lines of `main.tex`, checked the relevant supplement sections, bibliography entries and plotted figures, and inspected the existing compiled PDFs. No files were modified and no scientific calculations were rerun. I have excluded the issues already on your list.

Line costs below are estimated **column lines**, accounting for double-column material. I would recover space from the introduction and calibration paragraph before touching the experimental results.

## 1. Findings most likely to affect acceptance

### 1. The mechanism screen makes a claim contradicted by its own table

**`main.tex:597` · `supplement.tex:718–745` · High priority**

> “Of the elements screened in this network on the same cases, only those that burn part of the main fuel near stoichiometric add NO (paired ratios 1.32 to 1.40 against 1.49 measured), and each raises lean CO where the measurement falls; no screened element reproduces the full signature.”

Table S10 gives 1.26 for the baseline and 1.27 and 1.28 for two film-side alternatives. Both add NOₓ. Moreover, 1.49 is an **unpaired** measured ratio, whereas the model ratios are paired. The lean prediction comes from one simulated case.

**Replace with**

> Only mechanisms that burn main fuel near stoichiometric raise the screened NOₓ ratio appreciably above 1.26, to 1.32–1.40 (measured bin means 1.49). Each also raises CO in the lean test case, contrary to measurement. No screened mechanism reproduces both trends.

Make the same correction at `supplement.tex:745` and replace “measured paired values” there with “measured bin means.”

**Cost: 0 lines.**

### 2. The strongest independent model test is weaker than the abstract suggests

**`main.tex:112, 467, 576, 650` · `supplement.tex:395–396, 710` · High priority**

The 71–81% recovery sounds like validation over a substantial independent temperature series. It actually concerns four GS190 points on one day, over the flatter part of the response, with the both-circuits reference slope determined by two points from different days.

> “There the measured rise is 2.41 g/kg, a slope of 0.0136 ± 0.0008 g kg⁻¹ K⁻¹ (formal four-point fit error), not distinguishable from the both-circuits slope (0.0139, two cases on two other days), so above 427 K no pilot contribution can be resolved, as the programme concluded.”

There is no independent estimate of the scatter of that two-point reference slope. The cited presentation also attributes approximately 2 g/kg of the **level difference** to pilot heating. Its conclusion concerns the main flame carrying most of the increase. The distinction between level and slope matters here. [ASCENT presentation, slide 8](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/1330-04_27_A67_FAA-HFC_ASCENTMeeting_20230427_final.pdf#page=8).

**Replace with**

> Above 427 K the measured rise is 2.41 g/kg. The four-point slope, 0.0136 ± 0.0008 g kg⁻¹ K⁻¹ (formal fit error), is close to the both-circuits estimate of 0.0139 from two other days. This comparison cannot resolve a pilot contribution to the slope.

In the abstract, replace “of a main-only heating series” with **“of the four-point GS190 main-only rise.”**

In the conclusion, identify the fuel and single day explicitly. Replace the final clause with “The test covers only the flatter response above 427 K.”

**Cost: −1 to 0 lines overall.** The shortened conclusion pays for the abstract qualifier.

### 3. The fitted 44–48% rise reads as a directly measured endpoint difference

**`main.tex:112, 181, 419, 648` · `supplement.tex:487, 653` · High priority**

A reader encounters five different increases for essentially the same heating interval.

| Estimate | Rise |
|---|---:|
| Raw level means | 29% |
| Day-adjusted level means | 42% |
| Quadratic and exponential fits | 44–48% |
| Straight line, common denominator | 68% |
| Straight line, own denominator | 70% |

These are reconcilable. The abstract and conclusion do not tell the reader which class of estimate they are quoting. The 44–48% range is also easily mistaken for an uncertainty interval.

**Replace the abstract opening result with**

> At matched equivalence ratio, day-adjusted fits give a 44–48% rise in Jet A NOₓ from 366 to 589 K (68% for a straight line).

Use the same qualification in the conclusion. Retain the separate bootstrap intervals in the body.

At `main.tex:419`, lead with the raw and adjusted level means, then give the response fits. This makes the reason for fitting immediately apparent.

**Cost: 0 to +1 line**, paid for by removing “Because the response is concave” and “only” from line 419.

### 4. Sensible heat is presented as a measured partition of the increase

**`main.tex:112, 181, 455–458, 648` · `supplement.tex:650–657` · High priority**

> “The rest has to come from where and how the fuel burns, as McDonald et al. concluded for GS190.”

The supplement explicitly describes an indicative comparison between a local thermal-NO rate sensitivity and an integrated exhaust emission index. The headline fraction additionally changes with the assumed flame condition, heat capacity and response fit.

The stoichiometric sensitivity gives 31–43%, the frozen network about 22–24%, and the lean sensitivity 46–66%. Calling the first estimate *the* sensible-heat contribution invites an avoidable objection.

**Change the section title** to “The Sensible-Heat Estimate.”

**Replace the headline clause with**

> A stoichiometric thermal-NO estimate explains about a third to two fifths of the rise.

**Replace the final sentence of §5.2 with**

> These estimates leave a substantial part of the rise unexplained, consistent with the earlier GS190 result of McDonald et al.

**Cost: +2 lines across the paper**, paid for by deleting the repeated parenthetical “+15 to +19% against +44 to 48%” at line 458 and shortening the introduction as proposed below.

### 5. The calibration's most important qualification is buried in the supplement

**`main.tex:390, 563, 566, 650` · `supplement.tex:303–310, 355–356` · High priority**

The two-mode optimum failed the stated restart criterion. Two starts from previous optima agreed, while the random starts converged to substantially worse solutions. The profile band is also based on three points plus the optimum.

A referee reading only the main paper sees fitted uncertainties and a profile band without knowing this. That is consequential for the inferred 11% share.

**Add at line 390**

> Two starts from earlier fits reached this minimum, while two random starts did not. The profile band is therefore local and remains provisional (Supplement Sec. S3.2).

**Cost: +3 lines.** Displace the 10-cell objective values and the redundant statement that all four baseline parameters have interior optima. Both are already in S3.

### 6. The pressure exponent is generalized beyond the actual experiment

**`main.tex:112, 495, 505, 655` · `supplement.tex:670–674` · High priority**

> “The Jet A NOₓ pressure exponent is 0.5 to 0.6.”

All pressure measurements are at the 589 K level. The Jet A estimate rests on two days and two configurations. The supplement also reports that partners are shared, one pairing crosses campaigns and configurations, and ten of twelve high-pressure cases are leaner.

The main paper gives the adverse temperature bias but omits the opposing equivalence-ratio bias.

**Replace the headline sentence with**

> At 589 K the Jet A NOₓ pressure exponent is about 0.5–0.6.

**Add in §5.5**

> The pairs share partners and days. The slightly leaner high-pressure cases bias \(n\) downward by about 0.02–0.03 (Supplement Sec. S6).

Also change “predicts” in the last sentence of §5.5 to “would suggest.” The proposed direction of the temperature dependence is a hypothesis.

**Cost: +2 lines.** Remove the repeated literature ranges at line 495. They already appear at line 178.

---

## 2. Quantitative inconsistencies and unsupported qualifiers

| Priority | Location | Problem and concrete fix | Cost |
|---|---|---|---:|
| High | `main.tex:446`, `supplement.tex:493–496`, Fig. S3 | “UHC stays at 0.03–0.08 g/kg” conflicts with several plotted Jet A pilot-and-main values near 0.4–0.5 g/kg. Delete the sentence unless the range can be identified as a specific statistic. | −1 |
| High | `main.tex:467, 580, 628` and source notes `469, 587` | The isolated-pilot response of 15–25% is a **logarithmic slope ratio**, measured on one HEFA-SPK day. The surrounding discussion uses absolute slopes and primarily Jet A or GS190. Write “On one HEFA-SPK day at constant \(T_3\), the pilot-only logarithmic slope was 15–25% of the full-flame value.” | +1, remove the duplicate at 467 |
| High | `main.tex:495, 504–505`, `supplement.tex:670–672, 690` | S6 reports a cross-configuration pair with \(n=0.84\). Figure 6 shows no point above about 0.66. The text moves between individual pairs and a result per high-pressure case. Specify how multiple low-pressure partners are combined and distinguish those two quantities. | +1, shorten Fig. 6 caption |
| High | `main.tex:535, 537, 543–544`, `supplement.tex:539, 607, 610, 616–617` | Table 4 uses one \(n\) column, but the source notes identify different network case lists. S7 explicitly gives 19 versus 21 GS190 cases for CO. The NOₓ comparison does not establish whether all columns use common cases. Label \(n\) as the baseline count and disclose any differences in the caption unless common membership is already documented. | +1, replace last caption sentence |
| Medium | `main.tex:580`, Fig. 7a, `supplement.tex:399` | The zone-budget pair is described as 366–589 K in the text and 363–588 K in the figure and supplement. Use “between the 363 and 588 K budget cases.” | 0 |
| Medium | `main.tex:563, 592, 650`, `supplement.tex:368, 389` | The conclusion attaches “about 11%” to both recoveries. The two fits give 10.9% and 12.8%. Write “about 11–13% at 589 K.” | 0 |
| Medium | `main.tex:406, 419`, `supplement.tex:458–478` | The 0.041 pooled slope, 0.044 day-offset slope and 0.038 mixed-model slope are all legitimate. The straight-line 68% comparator uses 0.044. Explicitly call it “the day-offset linear fit” at line 419. | 0 |
| Medium | `main.tex:399, 478, 487`, Fig. 5 | The introductory pressure band is 0.91–1.03 MPa, but Fig. 5 uses 0.9–1.1 MPa. Its legend totals 162 plotted cases, while the fit uses 146. Add “146 filled points fitted, 16 open points excluded” if these are the intended populations. | 0, replace existing marker explanation |
| Medium | `main.tex:288, 303`, `supplement.tex:235, 237` | S2 attributes a 5% gain bound to the laboratory check, while its source note records 8.8% for NO at 24.9 ppm. The 5% assumption needs a more careful description. Call it “an assumed 5% working bound” and remove the claim that the low-level check establishes it for both gases. | 0 |
| Medium | `main.tex:580, 650`, `supplement.tex:395–396` | The quoted main-only recovery of 71% has an approximate 35–85% sensitivity range under linear scaling of the fitted parameter. S3.7 currently reads as though the endpoints were simulated. Write “Linear scaling with \(\kappa_d\) suggests roughly 35–85% recovery.” | 0 |

One additional source issue is worth fixing. `references.bib:842` identifies slides 8 and 24. The 72% result appears on **slide 25**, and the unequal increments on slide 6. Change the note to “Slides 6, 8 and 25.” [Original presentation](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/1330-04_27_A67_FAA-HFC_ASCENTMeeting_20230427_final.pdf#page=25). **Cost: 0 lines.**

## 3. Passages a first-time reader will have to read twice

These are length-neutral replacements. I have preserved the numerical claims.

### `main.tex:282` — The closure change

> “The dry carbon ratio, measured over predicted CO₂ for complete combustion of the metered flows, went from 1.018 (2022, 1 MPa) to 0.983 at the 0.5 MPa pilot-only points and 0.964 at the 1 MPa points of 2025–2026, deficits of 3.4 and 5.3% relative to 2022, for both fuels and from the first 2025 test day (2025-09-30) on, while the measured O₂ rose.”

The date, fuel coverage, pressure and operating mode are all competing for the same sentence.

> We define dry carbon closure as measured CO₂ divided by that predicted from complete combustion of the metered flows. It was 1.018 at 1 MPa in 2022. From the first 2025 test day (2025-09-30), it fell for both fuels to 0.983 in pilot-only operation at 0.5 MPa and 0.964 at 1 MPa in 2025–2026, deficits of 3.4 and 5.3%. Measured O₂ rose.

**Cost: 0 lines.**

### `main.tex:374` — Which parameters were screened and which were fitted?

> “In a screening run on an earlier version of the network and used only to choose which inputs to free (a calibration choice, Supplement Sec. S3), four assumed inputs, \(a_\mathrm{pilot}\) (±20%), \(b\), \(r_p\) and the flame-zone share, outranked the original free parameters for NOₓ, so the NOₓ result depends on them.”

The next sentence says \(r_m\) ranked first, which initially sounds contradictory.

> Screening an earlier network guided the choice of fitted parameters (Supplement Sec. S3). For NOₓ, \(r_m\) ranked first. Four inputs that remain assumed also outranked the original fitted parameters, namely \(a_\mathrm{pilot}\) (±20%), \(b\), \(r_p\) and the flame-zone share. The NOₓ result remains sensitive to these choices.

Remove “ranked first for NOₓ” from the following sentence.

**Cost: 0 lines.**

### `main.tex:406` — Ambiguous subject of the robustness tests

> “Without them, down-weighted, with day fixed effects or in a mixed model with a random slope per day, the slope stays between 0.036 and 0.042 (Supplement Table S6).”

> The slope stays between 0.036 and 0.042 when we omit or down-weight the two sweep days, fit day offsets or allow a random slope per day (Supplement Table S6).

**Cost: 0 lines.**

### `main.tex:421` — The fraction of the rise completed by 450 K

> “Over 300 to 350 K the saturating exponential gives a mean slope of 0.072 g kg⁻¹ K⁻¹ (day-bootstrap 95% interval 0.065–0.092), and in fits with a separate offset for each test day 0.53 (0.48–0.65) of the rise from 366 to 589 K is complete by 450 K in the exponential, 0.62 in the quadratic and 0.70 in the two-segment fit, against 0.38 for a straight line.”

> From 300 to 350 K the exponential gives a mean slope of 0.072 g kg⁻¹ K⁻¹ (day-bootstrap 95% interval 0.065–0.092). With separate day offsets, the fraction of the 366–589 K rise completed by 450 K is 0.53 (0.48–0.65) for the exponential, 0.62 for the quadratic, 0.70 for the two-segment fit and 0.38 for a straight line.

**Cost: −1 line.**

### `main.tex:592` — The recovery comparison has too many referents

> “Resampling the test days jointly, it is 9 percentage points (6–15) above the baseline, with no resample at or below zero, and 18 (14–26) below the shared-law network, and it keeps about a third (27–39%) of the shared network's gain.”

> In the paired day bootstrap, the separate-pilot fit gains 9 percentage points (6–15) over the baseline and trails the shared-pilot fit by 18 (14–26). Every resample gives a positive gain over baseline. The separate fit retains about a third (27–39%) of the shared fit's gain.

**Cost: 0 lines.**

## 4. Definitions and figures

| Location | Problem and recommended fix | Cost |
|---|---|---:|
| `main.tex:146, 273`, `supplement.tex:170` | The main paper never explicitly defines the mass basis of NOₓ or UHC. Add “NOₓ is NO + NO₂ expressed as NO₂, and UHC is expressed as CH₄.” This is essential for reproducing the emission indices. | +2, remove the unused \(EI_f\) nomenclature entry and the repeated dry-air explanation |
| `main.tex:192`, Fig. 1 | The schematic contains \(D_j\), LII and FOV without explanation. The caption identifies neither panel. Identify the rig and injector panels, expand LII/FOV and define \(D_j\) from the drawing's intended reference dimension. | +2, paid for by shortening §1 |
| `main.tex:327, 363`, Fig. 2 and `supplement.tex:269–274` | The diagram uses \(S_0,S_1\) and \(r_{\mathrm{back,main}}\), while the manuscript uses \(S_{366},S_{589}\) and \(b\). It also says “3 bins” where S3 describes three burning nodes and an extinguished node. Add a caption key explaining the notation and omitted extinguished branch. | 0, compress repeated cross-sectional dimensions |
| `main.tex:433`, Fig. 3 | The middle panel contains a negative adjusted CO value near −2 g/kg. A reader could interpret this as a measurement or processing failure. Add “Day adjustment can give negative plotted CO values.” Also distinguish the 90 CO observations from the 92 NOₓ observations. | 0, replace “one of several descriptive fits” and the final parenthesis |
| `main.tex:495, 505` | \(n\) appears numerically before its mathematical definition, which is confined to S6. Introduce “For \(\mathrm{EI}_{NO_x}\propto P_4^n\)” before the pair estimates. | 0, replace “From pairs matched” with a shorter lead-in |
| `main.tex:597, 627` | PLIF is never expanded. Use “planar laser-induced fluorescence (PLIF)” at first occurrence. | +1, remove “for example” and shorten the Table 5 caption |
| `supplement.tex:121–147, 398–416` | Tables S1 and S5 exceed their column widths by approximately 135 and 50 pt, respectively. In the existing supplement PDF, S1's final footnote runs off page 10. Make both full-width `table*` floats and keep their notes inside the float. | 0 main-paper lines |

**One model definition needs particular attention.** `main.tex:327` interpolates \(S\) using the mass-weighted \(T_\mathrm{fuel}\). The source note at line 354 describes interpolation using the main-circuit temperature, and line 576 describes separate circuit temperatures. These choices are materially different for the GS190 main-only test. State explicitly which temperature drives each bank's unmixedness in that test. The current supplement does not settle it. **Cost: +1 line**, replacing the last clause of line 327.

## 5. Structure and use of the remaining space

### Cut the repeated results preview

**`main.tex:181` — recover approximately 10–11 lines**

The last introduction paragraph occupies about 16 column lines, almost all of which repeat the abstract. I would replace it with a statement of the questions that distinguish this paper from the previously reported work.

> We ask how much of the Jet A NOₓ rise survives control for test day and equivalence ratio, how much sensible heating can explain, and whether a growing near-stoichiometric main-fuel fraction reproduces the remaining response. We also compare HEFA-SPK and GS190 with Jet A within their respective campaigns.

This gives the reader a reason to continue after reading the abstract.

### Shorten the fit record

**`main.tex:390` — recover approximately 4–5 lines before adding the restart qualification**

Keep the fitted \(S\) values, \(L_e\), \(r_m\), \(\kappa_d\), profile band, final-grid objectives and day-level significance. Leave the grid comparison and detailed conditional parameter errors in Table S4.

The most consequential information is that one day carries 75% of the objective improvement. Give that its own sentence.

### Rename §5.3

**`main.tex:464–467` — recover approximately 4 lines**

“What the Data Alone Show” becomes misleading halfway through the paragraph, when the argument starts relying on the fitted \(f\).

Rename it **“What the Lean CO Response Requires”** and remove the opening recap of the NOₓ curve and circuit comparisons. Begin with the 22 lean cases. Those other findings have their own sections.

### Bring three methodological facts forward

These are the additions I would fund with the cuts above.

1. **Data completeness — `main.tex:239`, `supplement.tex:177, 470`.**  
   > Of the 262 cases, 24 drifted and 87 contained fewer than 30 valid spectra. Removing drift and short-window flags leaves 62 Jet A slope cases and a pooled slope of 0.038 g/kg/K.

   **+3 lines**, funded by the §5.3 recap.

2. **Sampling limitation — `main.tex:275`, `supplement.tex:186, 586`.**  
   > Agreement in mean composition does not establish spatial uniformity at the probe. The network ends at the probe tip and excludes subsequent sampling-line chemistry.

   **+3 lines**, funded by the introduction cut. This is especially important because the paper interprets film chemistry and NO-to-NO₂ conversion.

3. **A falsifying observation for the mechanism — `main.tex:572`, `supplement.tex:541, 563`.**  
   > At the lean end the baseline predicts almost no CO change (−1%), while the two-mode network predicts a 59% increase where CO falls experimentally.

   **+2 lines**, funded by the calibration cut. Replace the vague “CO gets worse” sentence. The sign error is substantially more informative than a ratio of median prediction errors.

### Which figure or table would I move?

**Table 5, `main.tex:609–631`, is the first candidate.** It takes roughly 45–50 column lines and largely duplicates S7, S9, S10 and the discussion. Its most important content is the disclosure of calibration choices.

If space becomes critical, retain a compact paragraph covering the pilot-only selection, lean cut, fixed-network bootstrap and parameter dependence. Move the rest to the supplement. **Net saving approximately 30–35 lines.**

I would make the smaller cuts first. They should fund all the proposed additions while preserving the existing 16-line reserve.

---

# TOP 5 for one day

| Rank | Change | Effort |
|---:|---|---:|
| **1** | Correct the mechanism-screen claim, distinguish paired simulations from measured bin means, and bring the lean CO sign failure into the discussion. | **25 min** |
| **2** | Qualify the four-point GS190 main-only result, the two-point reference slope and the scope of the independent test. | **30 min** |
| **3** | Label the 44–48% rise as a fitted estimate and the sensible-heat fraction as a stoichiometric sensitivity estimate throughout. | **30 min** |
| **4** | Disclose the restart limitation and clarify the temperature driving the unmixedness law and the case counts in Table 4. | **45 min** |
| **5** | Resolve the UHC contradiction, qualify the pressure exponent, add the emission-index basis and fix the misleading figure captions and supplement overflow. | **45 min** |

**Total estimated effort: 175 minutes.** I would reserve another hour for co-author review and a final PDF inspection.

My acceptance judgment hinges on how clearly the paper separates three things: the repeatable experimental response, the approximate thermochemical explanation and the conditional reactor-network interpretation. The experimental result deserves the strongest language. The mechanism remains interesting even after its limitations are stated plainly.