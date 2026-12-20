# Codex instance 2, line-level writing pass on the imported Overleaf version (2026-12-20, read-only, high effort)

# Line-level editorial review

I read all 524 lines of :codex-file-citation{path="/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/docs/paper_ideal/main.tex" purpose="source"} and checked the captions against the actual figures in the [13-page paper](</Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/docs/paper_ideal/main.pdf>). 

**The paper reads well overall.** The experimental findings are particularly clear. The writing becomes harder to follow when the paper moves from what was measured to what the reactor network reproduces. That is where I would spend most of the remaining editorial effort.

I would leave the page count alone. No files were modified.

---

## 1. Abstract — line 120

### Does it tell one story?

Almost. The current progression is:

1. Apparatus and fuels.
2. Measured NOₓ response and sensible-heat estimate.
3. CO response and a limitation of the model.
4. Fuel comparison.
5. Pressure dependence.
6. Reactor-network results.
7. Model limitations.

There are two interruptions. The opening leaves the research question implicit, and the CO argument introduces the fitted near-stoichiometric share before the reader knows what was fitted.

I would organize it as **question → measurements → experimental answers → explanation → limits**. Move the sentence about what the fitted share can remove to the model discussion. Keep the measured lean CO decrease with the other measurements.

### Sentences I would reread

These are approximately length-neutral replacements, with a little space saved in some sentences to accommodate others.

| Current text | Proposed text | Reason |
|---|---|---|
| “Emissions of Jet A, HEFA-SPK and GS190 were measured in a piloted, partially premixed swirl combustor at approximately 1 MPa.” | “To assess how fuel type and heating affect emissions, we tested Jet A, HEFA-SPK and GS190 in a piloted, partially premixed swirl combustor near 1 MPa.” | Establishes the question immediately. |
| “Above roughly 400 to 450 K the increase flattens.” | “The response flattens somewhere between roughly 400 and 450 K.” | Makes the uncertain location explicit. |
| “The pooled Jet A slope is 0.041 ± 0.007 g/kg/K and varies by 44 % between days.” | “The pooled Jet A slope is 0.041 ± 0.007 g kg⁻¹ K⁻¹. The day-to-day standard deviation is 44 % of the mixed-model slope.” | Separates uncertainty in the mean from day-to-day variability. |
| “This exceeds what the fitted near-stoichiometric share alone could remove if its CO yield is typical.” | “The lean CO decrease exceeds what the fitted share alone could remove at the main stream’s average CO yield.” | Identifies both the comparison and its condition. |
| “HEFA-SPK and GS190 were never tested in one campaign and differ from Jet A only within the measurement uncertainty.” | “Tested in separate campaigns, HEFA-SPK and GS190 each agree with Jet A within measurement uncertainty.” | Removes ambiguity about which fuels were tested together. |
| “In a provisionally calibrated reactor network (wall-area correction pending), a temperature-dependent near-stoichiometric main-fuel share raises the Jet A slope recovery from 31 to 57 % under shared pilot unmixedness and to about 40 % under constant pilot unmixedness.” | “Network results remain provisional pending wall-area recalibration. The baseline reproduces 31 % of the Jet A slope. A near-stoichiometric main-fuel share increasing with temperature raises this to 57 % with shared unmixedness or about 40 % with constant pilot unmixedness.” | Gives the reader the baseline before introducing the two alternatives. |
| “The network reproduces 71 to 81 % of a main-only heating rise.” | “With only the GS190 main circuit heated, the two fits reproduce 71 % and 81 % of the rise, respectively.” | Identifies the experiment and maps the two results. |
| “The contribution of the share holds under either pilot treatment. The contribution of the pilot does not.” | “The share’s contribution persists under both pilot treatments. The pilot’s contribution varies.” | Removes the repeated abstract construction. |

I would keep the closing sentence, **“The mechanism has not been demonstrated.”** It is short, honest and memorable.

One additional observation: the abstract is approximately 240–250 words, depending on how numbers and units are counted. Line 117 contains the template comment about 200 words. I have treated that as a separate submission consideration and have not imposed a shortening pass.

### Numerical and qualifier check against the conclusion

**There are no outright numerical contradictions between the abstract and conclusion.** There are several differences in precision, scope and attribution.

| Abstract, L120 | Conclusion | Assessment |
|---|---|---|
| Approximately 1 MPa | L491, 1 MPa | Same nominal condition. The abstract appropriately qualifies the overall experiment. |
| 366 to 589 K | L491, 366 to 589 K | Exact match. |
| 44 to 48 % | L491, 44 to 48 % | Exact match. |
| 68 % for a straight line | L491, 68 % for a straight line | Exact match. |
| One third to two fifths | L491, one third to two fifths | Exact match. Both could identify the stoichiometric estimate, as L371 does. |
| Roughly 400 to 450 K | L491, steep below roughly 400 K and half to 70 % complete by 450 K | Compatible, but the conclusion loses the uncertainty in the location of the flattening. |
| 0.041 ± 0.007 g/kg/K | L491 and L495 mention the slope without its value | Omission. The value and uncertainty agree with L344. |
| Varies by 44 % between days | L491, standard deviation of 44 % | Same number, but the abstract could be read as a range. L344 identifies the mixed-model slope as the denominator. |
| CO falls by 15 to 20 % per 100 K | L491, **about** 15–20 % per 100 K at 1 MPa | Add “about” and the pressure condition to the abstract. |
| Lean CO falls by 35 to 45 % | L491, 35 to 45 % | Exact match. Both retain the conditional argument about CO yield. |
| Pressure exponent 0.5 to 0.6 at 589 K | L495, 0.5 to 0.6 | Restore **“at 589 K”** in the conclusion. L395 explicitly says the other temperatures were not measured. |
| Baseline recovery 31 % | L493, 31 % | Exact match. Keep “linear slope” explicit. |
| 57 % shared, about 40 % constant | L493, 40 to 57 % | Same endpoints. The conclusion loses the treatment mapping and the qualifier “about.” |
| 71 to 81 % main-only | L493, 71 % and 81 % with the constant pilot | Same endpoints. The conclusion is clearer and adds the important 427 K lower limit. |
| Two-variable regression | Absent from conclusion | Omitted limitation. |
| Predicted pressure exponent 0.29 | Absent from conclusion | Omitted limitation, confirmed at L395. |

The conclusion also contains several useful details absent from the abstract — half to 70 % by 450 K, about 11 % at 589 K, about 2 g/kg, and the evaluation starting at 427 K. Those are reasonable additions in a conclusion.

**The most important qualifier to restore is 589 K on the measured pressure exponent.** The second is the distinction between the two pilot treatments.

A separate caution about the lean CO result: L376 distinguishes the observed 35–45 % estimates from the approximately 20–45 % range considered transferable to another day. I would use **“observed lean CO decrease”** in both summaries to retain that distinction without adding another numerical range.

---

## 2. Introduction — lines 161–171

### Topic sentences

The introduction has a sensible five-paragraph structure. Paragraphs three and four could do a better job of telling the reader why the literature is being discussed.

| Line | Current text | Proposed text | Reason |
|---|---|---|---|
| 163 | “Aviation must cut emissions while traffic grows.” | Keep. | Direct motivation in seven words. |
| 165 | “Fuel also acts as the heat sink in an advanced engine.” | “In advanced engines, fuel also serves as a heat sink.” | More natural phrasing. |
| 167 | “McDonald et al. observed NOₓ increasing with fuel temperature for GS190 at 1 and 2 MPa.” | “Earlier measurements on this rig showed that heating GS190 raises NOₓ at 1 and 2 MPa.” | Leads with the finding and connects it to the present experiment. Retain the citation. |
| 169 | “Independent heated Jet A emission data are available from a 1974 annular combustor…” | “Independent measurements of emissions from heated Jet A are available from a 1974 annular combustor…” | Removes the string of modifiers. |
| 171 | “This paper contributes in three ways.” | “We examine how fuel heating affects emissions, what could explain the response and whether it differs between fuels.” | Gives the reader a map of the paper. |

Paragraph 169 covers heated-fuel experiments, CFD, SAF comparisons and pressure scaling. I would consider a paragraph break before **“Measured NOₓ pressure exponents…”** The pressure comparison is a distinct question.

### Terms used before definition

I have distinguished actual definition gaps from standard combustion terminology that an ASME reader can reasonably be expected to know.

| Term | First use | Definition or explanation | Recommendation |
|---|---:|---:|---|
| HEFA-SPK | 120 | 134, expanded again at 163 | Fine in the introduction. Standardize the expansion at L134. |
| GS190 | 120, introduction 163 | 194 | Introduce as “the paraffinic solvent GS190” at L163. |
| NOₓ and CO | 120 | 163 | Fine. Both are standard in an emissions abstract. |
| Equivalence ratio | 120, introduction 163 | 141 and 156, equation at 257 | Fine for this readership. Clarify the two symbols in the nomenclature. |
| Pilot-and-main operation | 165 | 186–188 | “With both pilot and main circuits operating” on first use. |
| Thermal NO | 167 | Physical estimate at 371 | Fine as established terminology. |
| φ | 167 | 156, calculation at 257 | Already defined in the nomenclature. |
| CFD | 169 | Never expanded | “Computational fluid dynamics (CFD)” or simply “a computational fluid dynamics calculation.” |
| Pressure exponent | 169, abstract 120 | Mathematical definition at 395 | Give the scaling relation at first substantive use. |
| Near-stoichiometric hypothesis | 171 | Described at 167, formalized at 304–311 | “The hypothesis that heating creates near-stoichiometric pockets in the main flame.” |
| Near-stoichiometric main-fuel share | 120, introduction 171 | 147–148, model definition at 306–311 | Introduce as “the fraction of main fuel burning near stoichiometric.” |
| Unmixedness | 120, introduction 171 | 149, quantitative definition at 289 | Say what is shared between the pilot and main banks. |
| Main-only rise | 120, introduction 171 | 167, experimental detail at 452 | “Rise with only the main circuit heated.” |
| Baseline network | 120 | 285–304 | Identify it as the network without the additional main-fuel mode. |
| Lean end | 120 | 330 and 376 | Use “at the lean end (φ < 0.42)” when the numerical boundary matters. |

Two associated acronym issues occur in the keywords at L110. FTIR is expanded at L220. CRN is never expanded in the manuscript. I would use **“chemical reactor network”** in the keywords.

SAF and UHC are introduced correctly at L163.

### Contributions paragraph

The problem at L171 is proportionality. The first contribution gets a short result, the second becomes a miniature model discussion, and the third returns to the fuel comparison that motivated the introduction.

I would keep all three contributions, their numbers and their order, but give each a clear opening sentence.

**Proposed replacement for L171**

> We examine how fuel heating affects emissions, what could explain the response and whether it differs between fuels. First, at matched equivalence ratio, heating Jet A from 366 to 589 K raises NOₓ by about 44 to 48 %. The response is steep below about 400 K and flattens above it, although the onset of flattening is unresolved. CO falls over the same range.
>
> Second, a stoichiometric thermal-NO estimate attributes only about a third to two fifths of the rise to sensible heat. A reactor network calibrated on Jet A tests whether more main fuel burns near stoichiometric as the fuel heats up. This raises the fraction of the measured slope reproduced from 31 to 57 %, or to about 40 % with constant pilot unmixedness. The network reproduces 71 to 81 % of the rise with only the main circuit heated. The near-stoichiometric contribution persists under both pilot treatments. The pilot contribution varies. The mechanism remains consistent with the data but unproven.
>
> Third, we compare HEFA-SPK and GS190 with Jet A over the same range. Each ran alongside Jet A in a separate campaign, so we report a bound on the fuel differences.

The paragraph breaks are optional. The more important change is making the second contribution intelligible before the reader reaches the model section.

Two smaller edits elsewhere in the introduction:

| Line | Current | Proposed | Reason |
|---|---|---|---|
| 163 | “Gaseous emissions from engines and rigs have been measured.” | “Previous studies have measured gaseous emissions from engines and rigs.” | Gives the literature a clearer role. |
| 167 | “Both reports precede the present paper.” | “Both reports predate this study.” | Shortens an otherwise awkward statement of precedence. |

---

## 3. Captions — all seven figures and five tables

The captions are generally informative. Several describe how to read the plot without saying what the reader should see. Figures 3–5 would benefit most from a short takeaway.

I have retained the numerical detail and important conditions in the proposed replacements.

### Figures

**Figure 1 — L182**

Current: “Schematic of the COMRAD rig and its combustor.”

Proposed:

> COMRAD rig (a) and injector detail showing the pilot, main and film-cooling flows (b).

Reason — the two panels show different levels of detail, and the injector arrangement matters later.

**Figure 2 — L316**

Current: “Reactor network for the COMRAD combustor and its sampling plane. Nominal stations are given from the injector face as x and cross-section.”

Proposed:

> COMRAD reactor network and sampling plane. The dashed bin appears only in the two-mode network. Nominal axial positions from the injector face and local cross sections are 0 mm, 141.5 × 99.3 mm at the injector and film set 1, 106 mm, 141.5 × 99.3 mm at the window exit, 181 mm, 99.3 × 74.4 mm at the contraction exit, 219 mm, 99.3 × 74.4 mm at film set 2, and 506 mm, 99.3 × 74.4 mm at the probe. Both slot sets are 2.54 mm high on all four walls.

Reason — identifies the structural difference between the models and fixes the awkward description of the coordinates.

The original station-by-station format is also perfectly usable. I would prioritize replacing the first two sentences.

**Figure 3 — L353**

Current: “Jet A emission indices against fuel temperature … Left: NOₓ with a line and a two-segment fit, one of several descriptive fits.”

Proposed:

> Jet A emission indices against fuel temperature at φ = 0.47–0.51 after removing test-day offsets (92 cases, 12 days). NOₓ flattens with heating (left, linear and two-segment descriptive fits), while CO falls (center, linear fit). The day-bootstrap distribution shows the uncertainty in the NOₓ break (right). Figure 4 isolates the two sweep days.

Reason — states the experimental result alongside the panel descriptions.

**Figure 4 — L360**

Current: “Breaks fall near 400 and 443 K and shift between days. This therefore shows a flattening rather than a located transition.”

Proposed:

> Jet A NOₓ against fuel temperature at φ = 0.47–0.51 on the two continuous sweep days (left). Solid and dashed lines show two-segment and linear fits, respectively. Shading gives the 68 % interval for the break. The right panel shows bootstrap distributions for each day and for the pooled cases. Breaks near 400 and 443 K differ between days, so the data resolve the flattening but leave its location uncertain.

Reason — replaces “a located transition” with a statement of what the measurements resolve.

**Numerical check:** the plotted label on page 7 reads **444 K**, while the caption and L348 say **near 443 K**. The approximation makes these compatible, but I would verify the rounding before submission. I have preserved 443 K in the proposed caption.

**Figure 5 — L388**

Current: “Measured EIₙₒₓ and EI꜀ₒ plotted against equivalence ratio at three fuel-temperature levels.”

Proposed:

> NOₓ and CO emission indices versus equivalence ratio for Jet A, HEFA-SPK and GS190 at three fuel temperatures. NOₓ rises and CO falls. Fits use only filled points (P₄ = 0.9–1.1 MPa), with slopes in g/kg per 0.1 in φ. Open points lie outside this pressure band.

Reason — names the fuels and states the opposing trends.

**Figure 6 — L400**

Current: “Pressure exponent of NOₓ for each matched 2 MPa case at Tfuel = 589 K, plotted against the pair-mean φ. Colour indicates the fuel.”

Proposed:

> NOₓ pressure exponent versus pair-mean φ for matched 1 and 2 MPa cases at 589 K. Colors distinguish Jet A and GS190. Dashed lines show fuel means and shading their formal uncertainties.

Reason — identifies both pressures and both fuels without suggesting that the formal uncertainty is the full uncertainty.

**Figure 7 — L435**

Current: “(a) Share of exit NOₓ formed in each zone of the calibrated network … (b) Measured NOₓ emission index against main-circuit fuel temperature…”

Proposed:

> (a) Contributions to exit NOₓ by zone in the baseline and two-mode networks for Jet A at about 0.95 MPa and φ near 0.47 at three fuel temperatures. The two-mode network holds \(r_m\) at its baseline value. The pilot-only case at about 0.5 MPa is shown only for the baseline because the near-stoichiometric bin receives no fuel. One zone contributes negatively, so the other shares sum to more than one.
>
> (b) Measured NOₓ emission index and frozen-network predictions for GS190 with only the main circuit heated (φ = 0.52, pilot fuel at 310 to 345 K). The first heating step coincides with a 15 K rise in inlet air temperature. The comparison therefore uses four points from one day, starting at 427 K. Both networks use Jet A chemistry. Their shared pilot response appears too strong for this series (Sec. 5.7).

Reason — separates the conditions, modeling choices and interpretation without burying the four-point limitation.

I would also explicitly identify the dashed **“both circuits heated”** curve in panel (b). It appears in the drawing but is absent from the current caption.

### Tables

**Table 1 — L197**

Current: “Fuel properties used in this work. The full table and its sources appear in Supplement Table S1. A variation of ±0.04 in H/C shifts the equivalence ratio by roughly 0.4 %.”

**Fine.** The fuel names are directly below the caption, and the H/C sensitivity gives the table a useful purpose.

**Table 2 — L227**

Current: “Test matrix: number of cases per fuel, mode and fuel-temperature level.”

**Fine.** The accompanying footnote at L244 adequately defines the modes and temperature categories. I would only change “HEFA” to “HEFA-SPK” in the two body rows.

**Table 3 — L267**

Current: “Uncertainty budget per comparison. Values in ln EI (0.01 = 1 %) unless stated. Terms marked * are assumed bounds (Supplement Table S2).”

**Fine.** The distinction between estimated uncertainties and assumed bounds is unusually clear.

**Table 4 — L412**

Current: “Baseline network against measurement for each set. Bias is the mean ln(EI_model/EI_meas) and RMS is the root-mean-square of the same quantity.”

Proposed:

> NOₓ prediction errors for the baseline network, the two-mode network with \(r_m\) held, and a regression of ln EI on φ and \(T_{\mathrm{fuel}}\) fitted to the calibration set. Bias and RMS are the mean and root mean square of ln(EI_model/EI_meas), respectively. The last two columns give bias/RMS. \(n\) counts cases with NOₓ measurements. Supplement Table S8 gives the fractions within \(2\sigma_{\ln}\) and a factor of two.

Reason — the opening should describe all three predictors, and the slash-separated entries need a key.

**Table 5 — L462**

Current: “Limits, alternatives and dependence on calibration. Type denotes data coverage, parametric, structural, calibration (a choice made after seeing data or a property of the fit), or an alternative with its status…”

Proposed:

> Limits of the near-stoichiometric hypothesis, calibration choices and alternative explanations. The final column identifies data-coverage, parametric and structural limits, calibration choices or fit properties, and the status of alternatives (open, screened or partly addressed). “\(r_m\) free” identifies results that depend on fitting \(r_m\) as well. Supplement Tables S7, S9 and S10 give the full limits, alternatives and screened elements, respectively.

Reason — gives the table a specific subject and makes its classification system easier to follow.

---

## 4. Conclusion — lines 491–495

### Order and qualification

The conclusion currently changes the order of the final two subjects.

| Subject | Abstract order | Conclusion order |
|---|---:|---:|
| Jet A heating response | 1 | 1 |
| Sensible heat and flattening | 2 | 2 |
| CO response | 3 | 3 |
| Fuel comparison | 4 | 5 |
| Pressure dependence | 5 | 6 |
| Network results and mechanism | 6 | 4 |
| Predictive limitations | 7 | Partly omitted |

I would move **L495 ahead of L493**. That puts all the experimental results together and lets the paper end on its most consequential interpretation.

The abstract closes particularly well. The present conclusion instead ends with “all exceed that budget,” which is less informative.

### Long sentences

No conclusion sentence clearly exceeds 35 words. Two are sufficiently dense to merit splitting.

**L493 — approximately 33 words**

Current:

> Allowing a share of the main fuel that grows with fuel temperature to burn near stoichiometric, about 11 % at 589 K, raises the reproduction to 40 to 57 % for Jet A.

Proposed:

> The fitted share of main fuel burning near stoichiometric grows with fuel temperature, reaching about 11 % at 589 K. The network then reproduces 57 % of the Jet A slope with shared unmixedness and about 40 % with constant pilot unmixedness.

Reason — separates the physical assumption from its effect and restores the treatment mapping.

**L493 — approximately 35 words**

Current:

> On the main-only series, whose evaluated part starts at 427 K where the Jet A response is flattening, the frozen two-mode network reproduces 71 % of the measured rise (81 % with the constant pilot).

Proposed:

> We evaluate the main-only heating series from 427 K, where the Jet A response is flattening. The frozen two-mode network reproduces 71 % of the measured rise, or 81 % with constant pilot unmixedness.

Reason — removes the nested relative clause and clarifies what is held constant.

### Other conclusion edits

| Line | Current | Proposed | Reason |
|---|---|---|---|
| 491 | “Between one third and two fifths of this increase comes from the fuel’s sensible heat.” | “The stoichiometric estimate attributes one third to two fifths of this increase to the fuel’s sensible heat.” | Identifies the basis of the estimate. |
| 491 | “Across the fitted response functions, half to 70 % of the rise is complete by 450 K.” | “Depending on the fit, half to 70 % of the rise occurs by 450 K.” | Removes unnecessary abstraction. |
| 491 | “The slope varies from one test day to another with a standard deviation of 44 %.” | “The day-to-day standard deviation is 44 % of the mixed-model slope.” | Supplies the denominator. |
| 493 | “This result is provisional because the wall-area recalibration is pending.” | “All network results remain provisional pending wall-area recalibration.” | Matches the scope of L476. |
| 493 | “The pilot’s contribution does not hold under both treatments.” | “The estimated pilot contribution depends on the treatment.” | Makes the conclusion explicit. |
| 493 | “The mechanism is not demonstrated, because the main-only series captures most of the flatter slope above 427 K without confirming the element’s size below that temperature.” | “The network captures most of the flatter response above 427 K. The main-only series leaves the size of the near-stoichiometric contribution below 427 K unconfirmed. The mechanism remains unproven.” | Gives the prediction and the experiment their correct grammatical roles. |
| 495 | “HEFA-SPK and GS190 each ran with Jet A but never in the same campaign.” | “HEFA-SPK and GS190 were each tested alongside Jet A in separate campaigns.” | Removes a momentary ambiguity about Jet A. |
| 495 | “The Jet A slope, the flattening, the rise, the fall of CO and the Jet A pressure exponent of 0.5 to 0.6 all exceed that budget.” | “The uncertainty budget resolves the Jet A NOₓ slope, rise and flattening, the CO decrease, and the Jet A pressure exponent of 0.5 to 0.6 at 589 K.” | Names the measured response and restores the temperature condition. |

I would also bring back the following limitation from the abstract, immediately before the final mechanism assessment:

> For NOₓ, the baseline network performs no better than a two-variable regression. It predicts a pressure exponent of 0.29 and misses the lean CO decrease.

These are consequential limitations of the network. They deserve a place in the conclusion.

---

## 5. Consistency of the five most important terms

I would standardize the terminology where a change of name could be mistaken for a change of model or experimental condition. Ordinary shorthand is fine once the referent is clear.

| Preferred term | Other wording and locations | Editorial recommendation |
|---|---|---|
| **Two-mode network** | L120 “a provisionally calibrated reactor network”; L171 “a reactor network”; L285 “a second fit”; L306 “a second mode”; L446 “the network now”; L456 “shared-law network,” “shared network”; L493 “a reactor network” | Introduce “two-mode network” alongside the second mode at L306. Use “two-mode network with shared unmixedness” and “two-mode network with constant pilot unmixedness” when distinguishing fits. |
| **Baseline network** | L289 “eight baseline elements”; L324, 332, 366, 447, 450, 454, 456 “the baseline”; L454 “31 % base”; L458 “regression baseline”; L493 “a reactor network” and “the baseline” | Keep “the baseline” after identification. Change “31 % base” to “baseline recovery of 31 %.” Call the regression the “reference regression” at L458. |
| **Near-stoichiometric share of main fuel** | L120, 147, 171 “near-stoichiometric main-fuel share”; L148, 285 “near-stoichiometric share of main fuel”; L306–311 “a fraction”; L376 “diverted share”; L447, 450, 454, 458, 471, 493 “the element”; L435, 454, 456 “the bin” | Define \(f\) as the share. Use “bin” for the reactor representation and “pockets” for the physical hypothesis. Replace “element” whenever the intended meaning is specifically \(f\). |
| **Pilot-and-main operation** | L165, 188, 224, 330, 338, 340, 364, 383 standard usage; L235–239 “P+M”; L376, 452, 454 “both-circuits slope”; L454 “full-flame value”; L480 “full-flame slope” | Keep P+M in the table. Use “pilot-and-main slope” for operating mode and “slope with both circuits heated” for the heating comparison. |
| **Main-only heating series** | L120 “a main-only heating rise”; L167 “a series with only the main circuit heated”; L171 “main-only rise”; L224, 376, 435, 452 descriptive wording; L454, 456, 458, 480, 493 “main-only series” | Use “main-only heating series” in summaries and on first use in each major section. |

The final two distinctions are especially important. **Main-only heating still involves an operating pilot.** “Main-only series” can initially sound like an operating mode in which the pilot is off.

### One additional term worth fixing

The calibration qualifier should apply consistently to the network results.

- **L120:** “provisionally calibrated reactor network”
- **L442:** “calibrated provisionally”
- **L476:** “the network numbers remain provisional”
- **L493:** “This result is provisional”

The first three communicate the scope reasonably well. The last could refer only to the immediately preceding 31 % result.

I would use **“Network results remain provisional pending wall-area recalibration”** in both summaries.

---

## 6. Spelling and style consistency

### American versus British spelling

The paper already leans American, and the document language is explicitly `en-US` at L38. I would finish the conversion.

| Lines | Current | Proposed |
|---|---|---|
| 149, 289 | fuelled | fueled |
| 167, 311, 444, 452 | programme | program |
| 299 | oxidises | oxidizes |
| 322 | prevaporised | prevaporized |
| 330 | minimises | minimizes |
| 346 | standardised | standardized |
| 353 | Centre | Center |
| 400 | Colour | Color |
| 407, 454, 456 | modelled | modeled |
| 479 | atomisation | atomization |

This agrees with the existing “liquid-fueled” at L186, “atomization” at L165, “analyzer” at L220 and “normalized” at L253.

### Percentage spacing

The manuscript is very consistent here. Almost every value uses a nonbreaking space before the percent sign.

| Line | Current | Proposed | Reason |
|---|---|---|---|
| 346 | `1\,\%` | `1~\%` | Matches the predominant spacing. |
| 207 | `16.7 vol\%` | `16.7~vol\%` | Keeps the value and composition unit together. |
| 275 | `19 ± 3 %/100 K` | `19 ± 3 % per 100 K` | Matches the prose and avoids a crowded unit. |

The standalone `[\%]` in the nomenclature is fine.

I would retain the existing space before `%` throughout.

### Ranges

Both conventions occur frequently. The main inconsistency is that the same quantity changes formatting between the abstract, body and conclusion.

| Lines | Current | Proposed |
|---|---|---|
| 120, 491 | “15 to 20 %” / “15–20 %” | “15–20 %” in both |
| 120, 171, 346, 371, 491 | “44 to 48 %” | “44–48 %” |
| 120, 395, 495 versus 276 | “0.5 to 0.6” / “0.5–0.6” | “0.5–0.6” |
| 188 versus 338 | “0.91 to 2.02 MPa” / “0.91–1.03 MPa” | Use en dashes for standalone intervals. |
| 344–348, 442, 446, 456 | Confidence intervals written with en dashes | Keep. |
| 120, 171, 346, 491 | “from 366 to 589 K” | Keep. |
| 259, 263 | “2020–2022” and “2025–2026” | Keep. |

My house rule would be:

- Use **from 366 to 589 K** for a change.
- Use **366–589 K** for an interval.
- Use **between 366 and 589 K** when the sentence starts with *between*.
- Use en dashes for confidence intervals, years and compact numerical ranges.

Line 69 configures `siunitx` to use “to.” If the compact convention is adopted for standalone intervals, that setting should eventually be brought into agreement.

### Units

There is a clear split between the front matter and the results section.

| Lines | Current | Proposed | Reason |
|---|---|---|---|
| 120, 261, 274, 277 | g/kg/K | g kg⁻¹ K⁻¹ | Matches the results and removes consecutive division signs. |
| 344, 346, 348, 442, 447, 452, 454 | g kg⁻¹ K⁻¹ | Keep. | Already clear and consistent. |
| 147 | 1/K | K⁻¹ | Matches L332. |
| 142, 253 and throughout | g/kg fuel | Keep. | Clear single-ratio unit for an emission index. |
| 371 | kJ kg⁻¹ K⁻¹ | Keep. | Consistent with the preferred slope notation. |

There is no need to change every occurrence of `g/kg` or `kg/s`. The consecutive `/kg/K` is the one I would remove.

### Section titles and capitalization

The title case of the section and subsection headings is generally consistent. The `asmeconf` class handles the uppercase rendering of major section headings.

I found one structural problem and two title-level edits.

| Line | Current | Proposed | Reason |
|---|---|---|---|
| 83 | “Effect of Fuel Type and Temperature on Emissions in High- Pressure Swirl Stabilized Flames” | “Effect of Fuel Type and Temperature on Emissions in High-Pressure Swirl-Stabilized Flames” | Removes the stray space and correctly joins the compound modifiers. |
| 110 | “Swirl stabilized flames” | “Swirl-stabilized flames” | Matches the title. |
| 216–218 | “Diagnostics” immediately followed by “Combustor” | Keep “Diagnostics” and remove the second “Combustor” heading. | Section 2.3 is empty and Section 2.4 repeats Section 2.1. |

The duplicate heading is visible in the compiled paper on page 3. It is the most conspicuous formatting issue I found.

“Experiment Description,” “Reactor-Network Model,” “Results and Discussion,” and “Conclusion” are all acceptable. I would leave them alone.

### Nomenclature

The recently revised nomenclature needs only a few corrections.

| Line | Current | Proposed | Reason |
|---|---|---|---|
| 134 | “hydroprocessed esters and fatty acids-synthetic paraffinic kerosene” | “hydroprocessed esters and fatty acids synthetic paraffinic kerosene” | Matches the expansion at L163. |
| 140 | “mass-fraction-weighted mean fuel temperature” | “mass-flow-weighted mean fuel temperature” | Matches the experimental definition at L186 and L214. |
| 141, 156 | φtotal “global equivalence ratio”; φ “equivalence ratio from metered flows” | Clarify whether φtotal is needed, since the body uses φ for the reported metered ratio. | Avoids suggesting two different reported global quantities. |
| 147 | “slope of near-stoichiometric main-fuel share with fuel temperature” | “slope of the near-stoichiometric share of main fuel versus main-circuit fuel temperature” | Identifies the temperature used in Eq. (2). |
| 149 | “relative unmixedness of fuelled sections at the two fuel-temperature levels. One pair shared by all pilot and main banks.” | “Relative unmixedness at 366 and 589 K, shared by all pilot and main banks. Section 5.7 tests a separate pilot value.” | Replaces the fragment and gives the actual levels. |
| 151 | “fraction of each main and pilot bin outflow sent to recirculation reactor” | “fractions of main and pilot bin outflow sent to the recirculation reactor, respectively” | Makes the correspondence between the two symbols explicit. |

### A few body edits worth making despite the earlier reviews

I would resist another general rewriting pass through the body. These specific items do merit attention.

**L311 — broken sentence following Eq. (2)**

Current, reading across the displayed equation:

> A fraction \(f=\ldots\) of the main fuel, with \(T_{fm}\) the main-circuit fuel temperature, fuel burns in one bin at φ = 1 … Here \(T_{fm}\) is the main-circuit fuel temperature.

Proposed:

> A fraction \(f=\ldots\) of the main fuel burns in one bin at φ = 1, with its own stoichiometric share of the main air and the same residence time and recycle as the main bank. Here \(T_{fm}\) is the main-circuit fuel temperature.

Reason — removes the duplicated subject and duplicated definition.

**L304**

Current: “The baseline network cannot place main fuel near stoichiometric.”

Proposed: “The baseline network cannot place main fuel near stoichiometric conditions.”

Reason — completes the adjective without changing the claim.

**L364**

Current: “Fuel temperature lowers CO.”

Proposed: “Heating the fuel lowers CO.”

Reason — states the direction of the temperature change.

**L480**

Current: “The share’s contribution, about 2 g/kg, holds under either treatment, the pilot’s part does not.”

Proposed: “The share contributes about 2 g/kg under either treatment. The pilot contribution varies.”

Reason — fixes a comma splice.

Two items need author verification rather than a silent editorial change:

- **L220:** “setpoint to be added” remains in the published prose.
- **L311 versus L471:** the text describes a smoothly vanishing share that is negligible below 366 K, while Table 5 says “zero below 366 K” and “set to zero by construction.” Those are different qualifiers. I would verify the intended statement before changing either one.

---

## 7. The ten rewrites I would actually make, ranked

If this were my final pass before circulation to the co-authors, these would be my priorities.

| Rank | Line | Rewrite or action | Why |
|---:|---|---|---|
| **1** | 311 | “A fraction \(f\) of the main fuel burns in one bin at φ = 1…” | Repairs the only clearly broken mathematical sentence. |
| **2** | 120 | “Network results remain provisional pending wall-area recalibration. The baseline reproduces 31 % of the Jet A slope…” | Makes the hardest abstract result understandable on first reading. |
| **3** | 493 | “The fitted share of main fuel burning near stoichiometric grows with fuel temperature, reaching about 11 % at 589 K.” Follow with the two recovery values and their treatments. | Separates the assumption from the prediction. |
| **4** | 120, 491 | “The day-to-day standard deviation is 44 % of the mixed-model slope.” | Prevents confusion between variability and uncertainty. |
| **5** | 495 | “…the Jet A pressure exponent of 0.5 to 0.6 at 589 K.” | Restores an essential experimental condition. |
| **6** | 493 | “We evaluate the main-only heating series from 427 K, where the Jet A response is flattening.” | Makes the scope of the independent test immediately clear. |
| **7** | 120, 171 | “With only the GS190 main circuit heated…” | Prevents confusion between heating one circuit and operating one circuit. |
| **8** | 216–218 | Retain the single heading “Diagnostics.” | Removes an empty subsection and a duplicate heading. |
| **9** | 360 | “The data resolve the flattening but leave its location uncertain.” | Expresses the statistical finding in ordinary language. |
| **10** | 491–495 | Move the fuel and pressure paragraph before the model paragraph and close with “The mechanism remains unproven.” | Ends the paper on its central scientific qualification. |

**Readability verdict:** Clear, credible and close to submission-ready, with the remaining difficulty concentrated in the explanation of the two network fits and their limitations.