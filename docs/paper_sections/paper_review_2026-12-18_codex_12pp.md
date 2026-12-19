# Codex independent review of the 12-page paper (2026-12-18 23:30)
Model gpt-6.3-astra, reasoning effort high, read-only on docs/paper_ideal (main.tex before WP40, md5 82ef09ee... after). Raw report follows; the architect triage is in paper_review_2026-12-18_codex_12pp_triage.md.

# Independent ASME Turbo Expo reviewer assessment

**Recommendation — Major revision before submission.** The principal rejection risks are the known wall-area error, the quantitative interpretation of the lean CO response, the incomplete measurement uncertainty evidence, and the distinction between fitting and independently testing the proposed mechanism.

I reviewed all 12 pages of the compiled paper against the source, followed the supplement references, checked the bibliography and cross-reference records, and inspected the rendered figures. I also checked selected external references independently. I did not use previous review reports or modify any files.

Line numbers below refer to the current `main.tex`. Supplement line numbers are identified separately. This is a manuscript-level validation, without rerunning the experimental reduction or reactor network.

## A. Critical findings — potential rejection grounds

### A1. The central model results still use a known erroneous geometry

**Lines 374, 624, 650 — Table 5 and Conclusion**

> “Configured 2.54 times smaller than the geometric ones (unit slip found after calibration)”

> “a recalibration with the corrected areas is in progress”

**Problem.** All headline network recoveries remain provisional. Supplement S3.5 establishes that the effective heat-transfer coefficient is 79 rather than the intended 200 W/m²/K. Table S10 provides forward evaluations, not a recalibration.

**Minimal fix.** Complete the corrected-area recalibration before submission. If that is impossible, explicitly qualify **all** network recoveries in the abstract and conclusion as provisional. The present conclusion attaches that qualification only to the baseline's 31%.

**Reviewer judgment.** I would request revision on this issue alone.

### A2. The lean CO argument uses a sensible-heat correction from a different operating population

**Line 467 — Sec. 5.3**

> “after deducting the sensible-heat part (a factor of 0.883 on CO, about a third of the matched-band CO fall)”

**Problem.** Supplement Table S10 reports **0.88 for the 11-case comparison but 0.99 for the lean pair**. The manuscript applies the former to the lean measurements without establishing transferability.

The distinction materially changes the inferred residual reduction.

| Measured CO fall | With factor 0.883 | With factor 0.99 |
|---|---:|---:|
| 35% | 26% | 34% |
| 42% | 34% | 41% |
| 45% | 38% | 44% |

The residual is calculated as \(1-(1-D)/R_{\mathrm{sensible}}\).

**Minimal fix.** Identify 0.883 explicitly as an assumed transferred correction and point to Table S10. Preferably evaluate the correction on the actual lean cases.

### A3. The \(0.7f\) CO bound requires an additional assumption

**Line 467 — Sec. 5.3**

> “by at most \(f\), or about \(0.7f\) since the main fuel is about 70 % of the total, if the diverted fuel's original CO yield equals the main-stream average.”

**Problem.** Equal CO yield within the main stream establishes

\[
\frac{\Delta CO}{CO_{\mathrm{total}}}
=f\frac{CO_{\mathrm{main}}}{CO_{\mathrm{total}}}\leq f.
\]

It does not establish \(CO_{\mathrm{main}}/CO_{\mathrm{total}}\approx0.7\). That additionally requires comparable pilot and main CO yields per unit fuel.

**Minimal fix.** Delete “or about \(0.7f\) since the main fuel is about 70 % of the total.” The weaker \(f\) bound already supports the intended argument.

### A4. The instrument uncertainty budget is partly assumed, yet the paper makes resolution claims

**Lines 288, 296–306, 655 — Sec. 3.1, Table 3, Conclusion**

> “the analyzer gains, which have no span on record and enter as assumed bounds”

> “the Jet A slope, the flattening, the rise, the fall of CO and the Jet A pressure exponent of 0.5 to 0.6 exceed it.”

**Problem.** Supplement Table S2 additionally states that coverage of the actual exhaust concentrations by the calibrated range is unknown. The conclusion treats the resulting uncertainty budget as established. Gain cancellation does not establish linearity or exclude concentration-dependent bias.

**Minimal fix.** Add “under the assumed analyzer bounds” to the resolution claim. Supply the span and linearity evidence before submission if available.

### A5. The pilot sensitivity comparison changes two parameters simultaneously

**Lines 592, 650 — Sec. 5.7 and Conclusion**

> “With a separate, temperature-independent pilot unmixedness, refitted with \(r_m\) also free”

> “The share's contribution, about 2 g/kg, holds under either pilot treatment, the pilot's part does not.”

**Problem.** The separate-pilot fit also changes \(r_m\) from 0.082 to 0.097. The 57% versus 40% comparison consequently cannot isolate the effect of the pilot treatment. Supplement S3.7 also says pilot-only NOx and lean CO were not evaluated for this fit.

**Minimal fix.** Replace “under either pilot treatment” with “in both fits” wherever making an attribution claim. Add the missing extrapolation caveat to Sec. 5.7.

### A6. The main-only comparison does not support a statistical equivalence claim

**Lines 467, 576, 580 — Secs. 5.3 and 5.7**

> “not distinguishable from the both-circuits slope (0.0139, two cases on two other days)”

**Problem.** Two points define a line exactly and provide no residual degrees of freedom for its uncertainty. The reported four-point formal error belongs to the other series. Cross-day variation is particularly relevant given the paper's own 44% slope variability.

**Minimal fix.** Replace “not distinguishable from” with “numerically close to.” Retain the statement that the pilot contribution is unresolved.

### A7. Essential reactor-network inputs are absent from both documents

**Lines 330–334, 374 — Secs. 4.1 and 4.3**

> “The flow-field inputs \(r_p\), \(b\) and the zone volumes are assumed from literature brackets.”

**Problem.** Neither the main text nor S3 provides their configured numerical values and brackets. S3.2 independently establishes that these inputs dominate several fitted parameters in the NOx sensitivity ranking.

**Minimal fix.** Add a compact fixed-input table to S3 with \(r_p\), \(b\), flame-zone volume allocation, residence times and their sources. Point to it here.

---

## B. Quantitative inconsistencies and unsupported claims

### B1. The nominal 1 MPa population excludes a case used in the headline slope

**Lines 399, 406 — Results opening and Sec. 5.1**

> “The pilot-and-main comparisons use the 204 cases with \(P_4\) = 0.91–1.03 MPa”

**Problem.** Supplement S3.8 explicitly says the 92-case Jet A slope includes one 2 MPa case. Removing it gives 0.039 instead of 0.041 g/kg/K.

**Minimal fix.** Add “except for one 2 MPa case in the slope fit (0.039 without it, Supplement Sec. S3.8).”

### B2. The 44% day variability has the wrong apparent denominator

**Lines 112, 406, 648**

> “The pooled Jet A slope is 0.041 ± 0.007 g/kg/K and varies 44 % between days.”

**Problem.** The 44% is relative to the mixed-model slope of 0.038, not the pooled 0.041. The latter gives approximately 41%.

**Minimal fix.** Use “day-to-day SD 0.017 g/kg/K” in the abstract and conclusion, or explicitly identify the mixed-model denominator.

### B3. The model recovery comparison changes case populations

**Lines 560, 566, 592, 650**

> “raises this to 40 to 57 % for Jet A”

**Problem.** Supplement Table S5 gives 31%, **58%**, and 40% on the common 89-case population. The 57% belongs to the shared network's 92-case population. The abstract and conclusion present these as directly comparable.

**Minimal fix.** Use 31%, 58%, and 40% consistently for the common-case comparison, or add “58% on the 89 common cases” in Sec. 5.7.

### B4. The HEFA CO difference exceeds the displayed uncertainty

**Lines 290, 306, 481, 655**

> “The same-era CO ratios of the fuels [...] lie inside the uncertainty budget”

**Problem.** The reported HEFA ratio is 1.16, giving \(\ln(1.16)=0.148\), outside the displayed ±0.10. Supplement Table S2 identifies 0.10 as **one standard error**. The difference may be statistically unresolved without lying inside that interval.

**Minimal fix.** Replace “lie inside the uncertainty budget” with “are not statistically resolved.” Mark ±0.10 as one standard error in Table 3.

### B5. The abstract and conclusion imply a common equivalence-ratio comparison across fuels

**Lines 112, 181, 290, 406, 655**

> “HEFA-SPK and GS190 [...] differ from Jet A only within the measurement uncertainty.”

**Problem.** The GS190 temperature slope uses \(\phi=0.51\)–0.56, whereas Jet A and HEFA use 0.47–0.51. Supplement Fig. S3 shows only three GS190 cases in the latter band. The same-era matching procedure for the level ratios is also unspecified in S2.

**Minimal fix.** Add “GS190 slope at higher \(\phi\)” to the comparison and provide the level-matching tolerances or regression definition in S2.

### B6. The lean CO fall lacks its temperature interval in both summaries

**Lines 112, 648**

> “CO falls 15 to 20 % per 100 K, and at the lean end by 35 to 45 %”

**Problem.** The first number is per 100 K. The second is the total change over 223 K. The adjacent wording permits a per-100-K reading of both.

**Minimal fix.** Append “over 366–589 K” to the lean figure.

### B7. The sensible-heat attribution is stronger in the summaries than in the derivation

**Lines 112, 181, 458, 648**

> “a third to two fifths of it from sensible heat”

**Problem.** S5 derives a local stoichiometric thermal-NO sensitivity. The frozen network gives about one quarter, and the lean sensitivity gives roughly one half to two thirds. The experimental attribution is consequently model-dependent.

**Minimal fix.** Insert “by stoichiometric sensitivity” after the fraction in the abstract and conclusion.

### B8. The liquid heat-capacity range has no source

**Line 458 — Sec. 5.2**

> “With a liquid heat capacity of 2.0 to 2.6 kJ kg\(^{-1}\) K\(^{-1}\)”

**Problem.** S5 repeats this input without a property reference or an integration over fuel temperature. Its alternative 3.0 value changes the central sensible-heat estimate substantially.

**Minimal fix.** Cite a Jet A liquid enthalpy or heat-capacity dataset for the relevant temperature and pressure range. Otherwise call the range “assumed.”

### B9. The saturation estimate is undocumented and conflicts with a supplement assumption

**Lines 421, 627 — Sec. 5.1 and Table 5**

> “at 450 K is 100 to 190 K below its estimated saturation range”

**Problem.** S4.2 supplies only an atmospheric-distillation origin, without the pressure extrapolation. The implied 550–640 K range also straddles 589 K, whereas S5 asserts that the fuel remains subcooled at 1 MPa.

**Minimal fix.** Supply the pressure correction and identify the distillation fractions in S4.2. Qualify the S5 assertion as a bulk-liquid assumption and retain “at 450 K” in Table 5.

### B10. The within-day rejection of linearity is unsupported

**Line 421 — Sec. 5.1**

> “where a straight line is rejected”

**Problem.** Neither S4.2 nor Fig. 4 provides the individual-day rejection statistic, criterion or uncertainty analysis. The stated AICc comparison concerns different fitted shapes.

**Minimal fix.** Delete “where a straight line is rejected,” or provide the two model-comparison statistics.

### B11. The transferable lean CO range is unexplained

**Line 467 — Sec. 5.3**

> “the fall that would transfer to another day is about 20 to 45 %”

**Problem.** The immediately preceding estimates span 35–45%. Neither those estimates nor S4.5 explains the lower endpoint of 20%, which determines whether the proposed bound remains discriminating.

**Minimal fix.** Call it an “assumed sensitivity range” or provide its derivation in S4.5.

### B12. The isolated-pilot result loses both its fuel and its response metric

**Lines 467, 580, 628**

> “an isolated pilot flame heated alone responds 15 to 25 % as strongly”

**Problem.** The source notes identify one HEFA day and a **logarithmic slope ratio**. The published text implies a general comparison with the surrounding absolute Jet A or GS190 slopes. S4.4 does not document this particular calculation.

**Minimal fix.** Insert “HEFA-SPK, logarithmic slopes” and add the day-specific calculation to S4.4.

### B13. The cross-campaign uncertainty propagation was cut

**Line 282 — Sec. 3.1**

> “about 0.12 in ln NOx and a factor of 1.7 in CO”

**Problem.** S2 repeats the values without showing the sensitivities. S6 still refers to “the fixed-effects value of 4.9 used in Sec. 3.1 of the paper,” which has disappeared.

**Minimal fix.** Restore the two propagation coefficients in S2, including \(4.9(0.49)(0.05)=0.12\), and redirect the S6 reference there.

### B14. The pressure uncertainty is presented more firmly than its evidence permits

**Lines 112, 305, 495, 655**

> “The higher \(T_3\) is worth 0.05–0.10 in \(n\), one-sided”

**Problem.** S6 gives the underlying coefficient as \(0.35\pm0.29\) per 100 K and explicitly says it is indistinguishable from zero. It also reports a competing equivalence-ratio correction of approximately +0.02 and non-independent pairs.

**Minimal fix.** Replace “is worth” with “could account for.” Add “at 589 K” to the abstract and conclusion pressure exponent.

### B15. The model pressure exponent has an unresolved calculation discrepancy

**Line 495 — Sec. 5.5; source comments 497–498**

> “The baseline network gives 0.29 for Jet A”

**Problem.** The source records an independent simple pair average of 0.176 against the reported 0.29. S6 supplies no aggregation or weighting procedure that reconciles them.

**Minimal fix.** Verify the common pair population and weights, then report the aggregation rule in S6. Until reconciled, remove the precise Jet A model exponent.

### B16. The proposed pressure discriminator is too categorical

**Line 495 — final sentence of Sec. 5.5**

> “NO formed inside near-stoichiometric pockets predicts a lower \(n\) at 589 K than at 366 K, post-flame NO a higher one.”

**Problem.** S6 supports different local pressure sensitivities, but does not derive the sign of the change in the integrated exponent with fuel temperature. That also depends on relative pathway contributions and residence times.

**Minimal fix.** Replace “predicts” with “could produce” and identify this as a proposed discriminator.

### B17. The strongest film and pathway claims have lost their supporting diagnostics

**Lines 341, 512**

> “oxidises its CO within 9 ms, and the predicted CO is ten times too low in every variant tried”

> “with roughly a quarter prompt”

**Problem.** The supplement contains neither the no-film comparison supporting those numerical claims nor the reaction-pathway decomposition supporting the prompt fraction. Fig. 7a gives spatial zones, not chemical pathways.

**Minimal fix.** Restore the relevant diagnostic results in S3 or S4. Otherwise delete the numerical claims and “in every variant tried.”

### B18. The structural impossibility claim exceeds the evidence

**Line 346 — Sec. 4.2**

> “This is a limit of the structure, not of the parameter values.”

**Problem.** The quoted 7.6–19.4 standard deviations and richest-bin value follow from the fitted parameters. S3.2 explicitly describes another solution with \(S_{589}\) near 0.6, and line 597 acknowledges that broader distributions and second modes cannot be distinguished.

**Minimal fix.** Replace the sentence with “This is a limit of the calibrated baseline.”

### B19. The mechanism screen overstates exclusivity

**Line 597 — Sec. 5.7**

> “only those that burn part of the main fuel near stoichiometric add NO”

**Problem.** Table S10 gives 1.27 and 1.28 for two film-side alternatives against 1.26 for the bin-switched-off baseline. It also compares paired simulated ratios with **unpaired** measured bin means.

**Minimal fix.** Change to “only those [...] reach ratios of 1.32 or more” and identify 1.49 as an unpaired measurement.

### B20. The abstract overgeneralizes regression performance

**Lines 112, 517**

> “The baseline network is no better than a two-variable regression.”

**Problem.** Supplement Table S8 gives materially better baseline CO RMS at 2 MPa and for HEFA-SPK. The unqualified abstract statement contradicts the results discussion.

**Minimal fix.** Append “for NOx.”

### B21. The UHC range conflicts with the plotted measurements

**Line 446 — Sec. 5.1**

> “UHC stays at 0.03–0.08 g/kg.”

**Problem.** Supplement Fig. S3 contains pilot-and-main Jet A values approaching 0.5 g/kg and values below 0.03. The quoted interval cannot describe the observed range.

**Minimal fix.** Delete the sentence or identify the actual statistic and population represented by 0.03–0.08.

---

## C. Cut-related reading, figures, tables and references

| Priority | Location and quotation | Problem | Minimal fix |
|---|---|---|---|
| High | **449** — “these concurrent trends (Table 5)” | Table 5 no longer contains the concurrent-species or CO–NOx elasticity row. S7 does not contain it either. | Remove the pointer or restore the row in S7. |
| High | **448–449** — “NO rose by 59 ppm” and “scored the same way” | The population, within-day estimator and logarithmic elasticity definition have disappeared. The immediately preceding paragraph mixes fuels and populations. | Add “Jet A, matched band, within-day fits, 89 cases on nine days” and define \(d\ln EI_{CO}/d\ln EI_{NO_x}\). |
| High | **112, 181, 650** — “71 to 81 % of a main-only heating series” | The summaries obscure that this is **GS190**, evaluated only from **427 to 603 K**, on four observations from one day. The surrounding discussion concerns Jet A. | Insert “GS190, 427–603 K.” |
| High | **576** — “as the programme concluded” | Ref. 17 actually attributes an approximately 2 g/kg difference between curves to pilot heating. It concludes that the main flame accounts for most of the rise, without making the manuscript's above-427-K slope inference. [ASCENT presentation, slide 8](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/1330-04_27_A67_FAA-HFC_ASCENTMeeting_20230427_final.pdf#page=8) | Delete “as the programme concluded.” Keep the historical citation in the introduction. |
| High | **167** — “14 CFR §§ 34.21 and 34.23” with `CFR14-34-31` | The compiled Ref. 2 cites [§34.31](https://www.law.cornell.edu/cfr/text/14/34.31), which concerns in-use smoke. | Correct the bibliography entry to [§34.21](https://www.law.cornell.edu/cfr/text/14/34.21) and [§34.23](https://www.law.cornell.edu/cfr/text/14/34.23). |
| High | **235** — “(setpoint to be added)” | Unfinished diagnostic specification in the submitted text. The vessel temperature matters for condensation and species preservation. | Supply the setpoint or state “setpoint unavailable.” |
| High | **660** — “Acknowledgments to be added.” | Visible submission placeholder. | Complete or remove the placeholder. |
| Medium | **327, 363 — Fig. 2** — “3 bins”, “\(S_0,S_1\)”, “\(r_{\mathrm{back,main}}\)” | S3.1 describes three burning nodes **plus one extinguished node**. The figure also retains previous parameter names instead of \(S_{366},S_{589},b\). | Label “3 burning bins + extinguished tail” and align the symbols. |
| Medium | **433 — Fig. 3** — “92 cases, 12 test days” | The centre panel also prints 92 cases, whereas line 446 and S3.8 report only 90 available CO values. | Correct the centre-panel count and distinguish the two sample sizes in the caption. |
| Medium | **421, 441 — Fig. 4** — “400 and 443 K” | The rendered left panel labels the second break **444 K**. S4.2 repeats 443 K. | Standardize the rounding. |
| Medium | **505 — Fig. 6** — “the band is the formal uncertainty” | The single-panel figure also includes individual vertical error bars whose meaning is undefined. The calculation producing one point from potentially several low-pressure partners is unspecified. | Define the error bars and point aggregation in the caption or S6. |
| Medium | **550 — Fig. 7a** — “main near-stoich. bin” | A horizontal line visibly crosses out this legend entry in the compiled figure, precisely the element central to the paper. | Remove the overlapping line or reposition the legend. |
| Medium | **550 — Fig. 7b** — “together with the baseline and two-mode networks” | The additional grey dashed “both circuits heated” series is unexplained in the caption. It shows three markers, although only two contribute to the quoted comparison. | Add “Grey: measured both-circuit reference; upper two points used for slope.” |
| Medium | **550, 580** — “from 366 to 589 K between the two budget cases” | Fig. 7a and Supplement Table S5 identify **363 and 588 K**. | Use “nominally 366 to 589 K” or the actual temperatures. |
| Medium | **384** — “from 11 test days, only 8 of them at 589 K” | Grammatically, “them” refers to test days. Line 390 and S3.6 establish that eight **cases** were at 589 K. | Replace “8 of them” with “8 cases.” |
| Medium | **390** — “profile band 2.5 to \(5.9\times10^{-4}\)” | S3.2 and Table S4 disclose that this profile is interim, based on three points plus the optimum, with additional evaluations pending. | Insert “interim” before “profile band.” |
| Medium | **592** — “the fit settles at the cold pilot value” | No separate cold pilot value was previously defined. S3.7 gives a fitted pilot value of \(0.145\pm0.030\). | Replace with the numerical value. |
| Medium | **568** — “from 16 to 68 %” | S8 reports baseline band coverage, but the two-mode column contains only bias and RMS. The 68% cannot be checked in the purported full table. | Add “13 of 19” or the two-mode band column to S8. |
| Medium | **618 — Table 5** — “+59 % (original-area network; 1.55 on the corrected-area network, Supplement Table S10)” | The corrected-area result is a single forward-evaluated lean case, whereas +59% describes the lean-group comparison. The units also switch from percentage to ratio. | Use “+55% in one corrected-area forward case.” |
| Medium | **243, 254–260 — Table 2 and Supplement Fig. S2** | Table 2 gives 166 Jet A cases, five without logged temperature. Fig. S2 labels Jet A \(n=165\), neither 166 nor the expected 161 with available temperature. | Reconcile the plotted population and state exclusions in the caption. |
| Low | **374, 384** — first references to “Table 5” and “Table 4” | Table 5 is cited before Table 4. | Replace the first Table 5 reference with “Supplement Sec. S3.5.” |
| Low | **187 — Fig. 1** — “metered by a critical-flow venturi (Fig. 1)” | The figure depicts the combustor and injector, without the metering venturi. | Move the figure pointer to the preceding COMRAD description. |
| Low | **495** — “It agrees with 0.46–0.60” | The immediate antecedent is the unmeasured exponent at other temperatures and for HEFA-SPK. | Replace “It” with “The Jet A estimate.” |

## D. Additional combustion-reviewer objections

### D1. The sampling representativeness argument needs its physical geometry

**Lines 233, 275, 282**

> “with five 0.38 mm (0.015 in) holes”

> “the sample is consistent with the mean composition of a fully mixed film”

**Problem.** The [2023 ASCENT annual report](https://s3.wp.wsu.edu/uploads/sites/2479/2024/04/ASCENT-Project-067-2023-Annual-Report.pdf) describes the five holes at 5%, 15%, 25%, 35% and 45% of channel height, centred across its width. If this is the same probe, representativeness depends on spatial symmetry and sampling weights. Carbon closure alone cannot establish representative sampling of CO and NOx.

**Minimal fix.** Give the hole positions, cite the probe description and point explicitly to the sampling limitation in S1.1.5.

### D2. The pressure comparison mixes configurations and campaigns

**Line 495 — Sec. 5.5**

> “9 cases on 2 days, spread over four partner rules 0.045”

**Problem.** S6 identifies one pair spanning 2022 and 2025, two different injector configurations, with \(n=0.84\). This crosses the very closure discontinuity identified in Sec. 3.1. The effect of excluding it is unspecified.

**Minimal fix.** Report the Jet A estimate excluding that cross-era pair. Define the four partner rules in S6.

### D3. The global equivalence-ratio trend needs a high-\(\phi\) qualification

**Line 478 — Sec. 5.4**

> “rises roughly linearly with equivalence ratio over \(\phi\) = 0.36–0.61 at each fuel-temperature level”

**Problem.** Fig. 5 shows the highest-\(\phi\) coverage primarily for GS190 at 589 K. The earlier [ASCENT report, Fig. 5](https://s3.wp.wsu.edu/uploads/sites/2479/2024/04/ASCENT-Project-067-2023-Annual-Report.pdf) explicitly describes a downturn beyond approximately 0.51 for the high-\(\phi\) points.

**Minimal fix.** Restrict the general linearity claim to the common measured range or describe the reported slopes as linear-fit summaries.

### D4. The baseline mechanism claim omits the unobserved counterfactual

**Lines 563, 566, 592**

> “The near-stoichiometric share's contribution holds under either pilot treatment”

**Problem.** The separate-pilot model is compared with the original shared-pilot baseline. A separate-pilot baseline without the near-stoichiometric element is absent. The additional explanatory contribution of the element under that architecture has therefore not been isolated.

**Minimal fix.** Restrict this claim to the approximately 2 g/kg **zone-budget contribution on the selected case pair**. A stronger claim requires the matched baseline.

### D5. The pressure-exponent and measurement uncertainty language conflates several uncertainty definitions

**Lines 296–306 — Table 3**

> “Combined”

**Problem.** This column combines a root-sum-square budget containing assumed bounds, a CO slope uncertainty of unspecified confidence, a judgment-based pressure uncertainty range and one-standard-error fuel comparisons. They cannot be interpreted as equivalent confidence intervals.

**Minimal fix.** Add a footnote identifying the uncertainty convention for each row.

---

## TOP 5

| Rank | Location | Highest-priority fix |
|---|---|---|
| **1** | Lines 374, 624, 650 | Complete the corrected-wall-area recalibration before presenting final model recoveries. |
| **2** | Line 467 | Correct the lean CO sensible-heat transfer assumption and delete the unjustified \(0.7f\) estimate. |
| **3** | Lines 288–306, 481, 655 | Qualify the analyzer uncertainty assumptions and correct the HEFA CO uncertainty comparison. |
| **4** | Lines 576, 592, 650 | Remove the implied statistical equivalence of the circuit slopes and distinguish pilot sensitivity from simultaneous \(r_m\) refitting. |
| **5** | Lines 399–406, 560–592 | Restore the case-population distinctions, including the 2 MPa exception and the common-case 31/58/40% comparison. |