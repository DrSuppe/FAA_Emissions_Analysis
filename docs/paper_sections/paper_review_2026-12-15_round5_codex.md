# Independent reviewer report — GT2027-203162

**Effect of Fuel Type and Temperature on Emissions in High-Pressure Swirl-Stabilized Flames**

I read the complete 924-line manuscript, including Appendices A–E. I independently checked the internal arithmetic, physical arguments, statistical interpretation and selected external literature. No files were modified.

The directory contains the LaTeX manuscript but lacks the referenced figures, bibliography, experimental data and model implementation. Consequently, I could evaluate the figure captions and reported results, but could not independently reproduce the regressions, inspect the plots or rerun the network. I distinguish those limitations from demonstrable inconsistencies below.

## 1. Conference recommendation

### **Major revision — recommend acceptance after satisfactory revision**

| Criterion | Assessment |
|---|---|
| Relevance to Turbo Expo | Excellent |
| Experimental contribution | Very good |
| Originality | Good, subject to clarification of prior work |
| Experimental credibility | Good for the principal trend, weaker for quantitative comparisons |
| Modelling methodology | Interesting, with substantial unresolved issues |
| Physical interpretation | Promising but overstated |
| Reproducibility | Insufficient |
| Presentation | Generally clear, incompletely reconciled |
| Overall | Major revision |

I would advocate giving the authors an opportunity to revise. I would not recommend acceptance of the manuscript in its present form.

The central experimental observation is sufficiently interesting and sufficiently large to warrant publication. The paper demonstrates that fuel heating has a considerable effect on gaseous emissions in a practically relevant combustor, and that the response is nonlinear. The reactor-network investigation adds value by exposing deficiencies in conventional representations of the flame.

My principal objection is that the manuscript repeatedly advances from **a mechanism that improves agreement to a mechanism that is sufficient to explain the observation**. Its own results do not support that progression.

### Principal strengths

1. **A valuable experimental dataset.** Three fuels, 262 cases, 21 test days, two operating modes, substantial fuel-temperature variation and elevated pressure constitute a meaningful experimental contribution.

2. **The Jet A temperature dependence is convincing in sign and appreciable in magnitude.** The positive slope survives removal of the two dominant 2026 test days. That is considerably more persuasive than the pooled regression alone.

3. **The apparent saturation deserves attention.** The change in slope around 450 K is potentially more interesting than the overall linear slope. Its occurrence within individual days materially strengthens the observation.

4. **The regression comparison is excellent scientific practice.** Reporting that a simple regression frequently outperforms a detailed reactor network substantially improves the paper's credibility.

5. **The nitrogen-film treatment is unusually thoughtful.** A nitrogen flow approaching half the combustion-air mass flow is a major feature of this facility. Explicitly considering its effects on both carbon balance and downstream chemistry is valuable.

6. **The authors report inconvenient results.** The lean-branch failure, pilot-only failure, parameter correlation, campaign offset, unsuccessful optimisation starts and lack of fuel-specific chemistry are all disclosed. Several of these disclosures should now lead to revisions of the conclusions.

---

## Weaknesses ranked by severity

### 1. The proposed mechanism does not explain enough of the measured effect to be called sufficient

**Severity — Critical**

Sections *A Near-Stoichiometric Share of the Main Fuel*, *Model-Consistent Combustor-Exit Composition* and *Conclusion*.

The manuscript gives the following results.

| Quantity | Baseline | Two-mode | Measurement |
|---|---:|---:|---:|
| Jet A slope [g/kg/K] | 0.013 | ≈0.023 | 0.041 |
| Fraction of measured slope | 31% | 57% | 100% |
| Lean Jet A increase [g/kg] | 0.2 | 1.8 | 7.9 |
| Nominal-band increase [g/kg] | 2.3 | 5.0 | 6.6 |

The two-mode network still misses approximately 43% of the main reported slope. Even its stated 95% interval of 43–79% excludes full recovery under the conditional bootstrap used.

More importantly, the manuscript itself reports that:

- Holding \(S_{589}\) at its baseline value reduces recovery to 35%.
- The fitted \(S_{589}\) is unidentifiable.
- The improvement in total misfit loses significance when grouped by test day.
- More than half of that improvement comes from one day.
- The model attributes more of its temperature-induced increase to the pilot than to the new main-fuel bin.
- Lean CO and GS190 CO deteriorate.

These findings support a **partial explanation with substantial parameter confounding**.

The effective improvement attributable to introducing the new hypothesis and refitting is approximately 26 percentage points of the measured slope. Even that improvement cannot be assigned exclusively to the new bin.

**Required revision:** Replace the sufficiency claim throughout. Separate the effects of changing \(f\), changing pilot unmixedness and changing main unmixedness through controlled model calculations.

I would accept the following conclusion.

> Introducing a temperature-dependent near-stoichiometric main-fuel population improves the predicted Jet A response from 31% to 57% of the measured slope. The result is consistent with a contribution from changes in main-flame mixing, although the magnitude and physical origin of that contribution remain unresolved.

That is a worthwhile result.

### 2. Earlier experimental evidence is missing from the manuscript's central argument

**Severity — Critical**

Introduction, lines 116–123, and the alternatives table, lines 668–682.

This is the most consequential finding from my external literature check.

The Purdue [ASCENT Project 67 presentation of April 2023, slide 8](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/1330-04_27_A67_FAA-HFC_ASCENTMeeting_20230427_final.pdf#page=8) reports an experiment at fixed global equivalence ratio of 0.52 in which the main fuel alone was heated from 366 to 603 K while the pilot remained unheated. The investigators concluded that most of the NOx increase was associated with main-circuit heating.

The same presentation reports the 72% increase cited without a reference in the manuscript and the stronger temperature response below 478 K.

Furthermore, the [2022 ASCENT annual report, pp. 8–9](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/ASCENT-Project-067-2022-Annual-Report.pdf#page=9) already proposes that altered penetration and increased main-stream nonuniformity could create near-stoichiometric regions.

This substantially changes how I would evaluate both the originality and validation of the paper.

The statement that the earlier attribution rested on reasoning needs qualification. There is experimental circuit-isolation evidence. The proposed near-stoichiometric explanation also has a direct precedent within the same research programme.

**Required revision:**

- Identify the earlier work explicitly and distinguish previously reported cases from new measurements.
- Establish whether the main-only heating cases exist in the present database or were excluded.
- If available, predict those cases with the frozen network.
- Compare the resulting main-only and simultaneous-heating responses against the measurements.

This could become the strongest validation in the paper. It directly tests the shared unmixedness assumption that presently complicates interpretation.

### 3. The experimental uncertainty analysis does not yet establish the accuracy of the reported comparisons

**Severity — Major**

Data Reduction and Appendices A–B.

The same-day repeatability estimates are helpful. However, repeatability and experimental accuracy address different questions.

The following remain inadequately quantified:

- FTIR calibration and span uncertainty for NO, NO₂, CO and CO₂.
- Temperature measurement uncertainty at the injector.
- Meter calibration uncertainty by campaign.
- Probe spatial representativeness.
- Condensation correction and sampling-line chemistry.
- Changes in measurement hardware between campaigns.

The claim that only a CO₂ span error could change the carbon-balance emission indices is physically incorrect. Errors in the measured pollutant concentration, selective sampling, hydrocarbon recovery and fuel carbon content can also change them.

The reported 4.6% possible campaign offset in equivalence ratio is particularly important. Using the paper's own Jet A sensitivity,

\[
\frac{\partial EI_{\mathrm{NOx}}}{\partial\phi}
\approx 57\ \mathrm{g/kg},
\]

at \(\phi=0.49\), a 4.6% offset corresponds approximately to

\[
\Delta EI_{\mathrm{NOx}}
\approx57(0.49)(0.046)
=1.28\ \mathrm{g/kg}.
\]

That is around 19% of the reported 6.6 g/kg endpoint increase and comparable to several differences interpreted in the modelling discussion. It cannot explain the entire heating effect, but it can materially affect its inferred magnitude.

There is also an important historical issue. The [2022 ASCENT report, pp. 3–5](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/ASCENT-Project-067-2022-Annual-Report.pdf#page=5) documents replacement of an earlier probe following concerns about choking and condensation. It describes the newer probe as having five 0.38 mm holes positioned along part of the channel height.

That history should be reconciled with the present six-year dataset. The reported geometry also raises a substantive question about sampling a channel containing a strongly stratified reacting wall film.

**Required revision:** Provide a campaign-by-campaign instrumentation table and propagate plausible systematic offsets through the primary results. Repeat the principal regressions with the affected campaigns separated.

### 4. The model calibration contains a known geometry error and inconsistent reported results

**Severity — Major**

Inputs and Parameters, fitted-parameter table and Appendix C.

The wall areas are acknowledged to be wrong by a factor of 2.54. The assumed heat-transfer coefficient of 200 W/m²/K therefore corresponds to approximately 79 W/m²/K on the physical area.

The effective coefficient is less than half the convection estimate used to justify its selection.

The mathematical equivalence of \(hA\) is valid. The physical justification of the selected heat loss consequently needs revisiting.

Additionally, the screening was performed on an earlier model, the detailed chemistry check was performed on an earlier model, and Appendix C reports different optimisation objectives from the main text.

**Required revision:** Correct the geometry, reproduce the calibration, and report sensitivity at physically justified wall heat-transfer conditions. Reconcile every model result against one final version.

I would consider leaving explicit radiation to a later paper reasonable if the authors demonstrate that realistic variation in heat loss does not materially change their emissions conclusions.

### 5. The quantitative sensible-heat attribution is insufficiently derived

**Severity — Major**

Lines 602–607 and the abstract.

The paper uses a 12–16 K increase in adiabatic flame temperature and an estimated 15–19% increase in thermal NO to conclude that sensible heating explains 20–40% of the measured NOx increase.

The arithmetic is reasonable:

\[
\frac{15}{69}=0.22,\qquad
\frac{19}{48}=0.40.
\]

The physical attribution is substantially less secure.

A local thermal-NO rate increase cannot directly be divided by a measured increase in total, spatially integrated NOx without assumptions about pathway contributions, local temperature distributions, radical concentrations and residence times.

The manuscript also estimates that roughly a quarter of pilot NO is prompt NO.

For illustration, under fixed composition and residence time, if only 75% of the original NO were thermal and that component increased by 15–19%, the total increase would be approximately 11–14%.

There is a more fundamental issue. The network omits 250–300 kJ/kg of vaporisation enthalpy, corresponding by the authors' estimate to a flame-temperature error of approximately 15 K. This is comparable to the entire temperature increment being used to establish the sensible-heat contribution. A constant offset can partially cancel in a difference, but that cancellation must be demonstrated.

**Required revision:** Provide a controlled enthalpy-only calculation with fixed mixing, recirculation and geometry. State the fuel thermodynamic model and report the change in integrated NOx. Otherwise describe the 20–40% result as an order-of-magnitude estimate.

### 6. The pressure-exponent interpretation is substantially stronger than the evidence

**Severity — Major**

Pressure Scaling and Appendix E.

Twelve matched high-pressure cases on three days are useful. They support reporting approximate effective pressure exponents for these conditions.

They do not establish that post-flame NO formation is necessary to produce the measured exponent.

The manuscript's own estimate indicates that the \(T_3\) change could contribute 0.05–0.10 to the fitted exponent. Its Jet A result could therefore move appreciably toward the pooled estimate after correction.

Additional issues include shared partners, one cross-configuration comparison, an uncertain change in reference velocity and different equivalence-ratio coverage by fuel.

The proposed prediction that the exponent must decrease with heating for near-stoichiometric pockets and increase for post-flame production also needs a derivation. Multiple pressure-dependent processes can coexist.

**Required revision:** Retain this as exploratory evidence, present the corrected and uncorrected exponents and demonstrate sensitivity to excluding cross-day and cross-configuration pairs. Recast the finite-length mixer explanation as a testable hypothesis.

### 7. The manuscript is attempting to establish too many independent results

**Severity — Moderate**

There are effectively three papers embedded here:

- Heated-fuel emissions and fuel comparison.
- Sampling, nitrogen-film chemistry and carbon closure.
- Reactor-network development and mechanistic discrimination.

The result is lengthy, with repeated qualifications, several model generations and substantial numerical detail competing with the main experimental finding.

For the conference, I would retain the experimental dataset, the saturation analysis, the carefully qualified model comparison and a concise discussion of the film. I would compress the pressure interpretation, optimisation history and poorly constrained mechanistic alternatives.

**I would not require a new experimental campaign for conference acceptance**, provided the principal claims are appropriately narrowed and the existing analyses corrected.

---

# 2. Journal recommendation — Journal of Engineering for Gas Turbines and Power

### **Do not recommend direct journal publication in the present form.**

The work is appropriate in subject matter and has genuine journal potential. It falls within the [journal's stated scope](https://www.asme.org/publications-submissions/journals/find-journal/journal-engineering-gas-turbines-power). My concern is whether the present conclusions establish sufficiently durable physical knowledge to meet the [ASME IGTI archival-paper criteria](https://www.asme.org/wwwasmeorg/media/resourcefiles/events/turboexpo/asme-turbo-expo-journal-best-paper-guidelines-v1.pdf).

At present, I would classify it as a substantial experimental conference paper accompanied by a promising exploratory model.

### Journal-level strengths

- A dataset relevant to thermal management in future aviation combustors.
- An experimentally observed nonlinear response that could inform combustor design.
- A potentially useful framework for distinguishing flame-zone production from downstream oxidation.
- A transparent evaluation against a simpler statistical model.
- Access to an unusually valuable combination of emissions measurements and optical diagnostics within the same research programme.

### Journal-level deficiencies

The principal limitation is physical identifiability. The model fits exhaust observations using several compensating assumptions about spatial combustion processes, yet those processes are not independently constrained.

Knowing the exit NOx level does not establish that 85% formed in the pilot. Knowing the exit CO level does not establish that the fitted nitrogen-film entrainment law describes the actual mixing process.

These are interesting model outputs requiring independent validation.

### What I would expect from a journal version

| Priority | Necessary advancement |
|---|---|
| 1 | Independent main-only and pilot-only heating experiments or recovery and analysis of previously acquired circuit-isolation data. |
| 2 | Independent constraints on mixing or reaction-zone location using existing or new optical measurements. |
| 3 | Corrected network geometry, updated sensitivity analysis and uncertainty propagation through the final model. |
| 4 | Day-blocked validation with parameter refitting, including comparison of alternative physical hypotheses. |
| 5 | Experimentally supported sampling uncertainty and a campaign-specific calibration history. |
| 6 | Fuel-specific thermodynamic treatment and chemistry, or a deliberately restricted claim concerning a common-surrogate network. |
| 7 | A controlled pressure series if pressure-dependent mechanism identification remains a journal contribution. |

I would also include a machine-readable case table and sufficient mechanism and network configuration information to reproduce the calculations.

A journal paper need not solve every one of these problems if its scope is reduced. A rigorous experimental investigation of the nonlinear temperature response, with independently controlled heating and supporting optical evidence, could warrant publication even if the network remains secondary.

---

# 3. Factual errors, unsupported claims and internal inconsistencies

The following are specific corrections. Line numbers refer to `main_nocomments.tex`.

## A. Direct contradictions and numerical errors

| Section / lines | Problem | Concrete correction |
|---|---|---|
| Abstract 76, Introduction 123, Conclusion 713–714 | The principal model recovery is 57% in the abstract and conclusion, 64% in the introduction. | Use 57% consistently. Reserve 64% for the alternative fit with free \(r_m\). |
| Model discussion 585–586 | “About two thirds” conflicts with the principal 57% result. | Specify the exact comparison and denominator. |
| Model discussion 509, hold-out table 574 | Two-mode lean NOx bias is reported as −0.48 in the text and −0.38 in the table. | Regenerate from the final case list. |
| Model discussion 640, 664 | Nominal increases are reported as measured/modelled 6.6/5.0 and 7.1/4.8 g/kg. | Identify the distinct case subsets and averaging methods, or correct the numbers. |
| Conclusion 712–714 | The 31% and 57% slope ratios are described as fractions of the endpoint rise. | Distinguish regression slopes from endpoint differences everywhere. |
| Model table 414, Appendix C 862–865 | Objectives are 1.121/1.053 versus 1.124/1.067. | Report one final model version and its objectives. |
| Calibration 394–395, Appendix C 869–876 | With \(2N=104\), the table's objective difference implies \(104(1.121-1.053)=7.07\), whereas Appendix C implies 5.93. | Recalculate the restricted profile loss and explain any difference from the baseline fit. |
| Uncertainty 262–263, results 438–439, robustness table 459 | The text excludes intervals for three or fewer days, yet the 2025 three-day slope has bootstrap uncertainties. | Apply one reporting rule consistently. |
| Results 424, figure caption 485 | The primary comparison is described as 1 MPa, but the 92-case regression includes a 2 MPa case. | Remove the pressure outlier from the primary regression and report a sensitivity result including it. |
| Pressure scaling 522 | GS190's exponent of 0.43 lies outside the quoted literature range 0.46–0.60. | State that Jet A lies inside and GS190 lies slightly below it, with overlapping uncertainty. [He et al.](https://ntrs.nasa.gov/api/citations/20150006709/downloads/20150006709.pdf#page=4) |
| Hold-out discussion 552, table 572 | Regression is said to match or beat the network on every set, although no regression score exists for the era set. | Say “every set on which both were evaluated.” |
| Limits table 656 | GS190 CO coverage of 71% cannot result from an integer number of successes among 19 cases. | Report numerator and denominator, including missing CO results. |
| Contribution statement 123, results 424 | Introduction promises both EI bases for each index. Results report carbon-balance values and aggregate ratios. | Supply the paired per-case results in supplementary material or narrow the claim. |
| Pressure discussion 515, Appendix E 907 | The analysis uses 36 cases at 589 K, while the matrix lists 44. | Explain all eight exclusions. |
| Model discussion 687 | Pilot-only CO is called a bound without establishing its direction or mathematical validity. | Call it an overprediction conditional on the current quench model. |
| Nomenclature 92–105 | Carbon-balance equations are identified as equations (1)–(3), although two numbered model equations precede them. | Use `\eqref` throughout. |
| Network structure 288, Appendix C 836–855 | Text identifies eight elements, while the table lists nine entries. | Clarify whether the alternative bin or wall heat loss is excluded from the count. |

## B. Experimental and data-reduction issues

| Section / lines | Problem | Concrete correction |
|---|---|---|
| Introduction 112 | The cited 14 CFR §34.31 concerns smoke emissions from in-use engines. | Cite the applicable gaseous-emissions provisions in [§34.21(d)](https://www.law.cornell.edu/cfr/text/14/34.21), and distinguish engine certification from fuel approval. |
| Introduction 116 | Published prior experimental evidence is replaced by “citation to be inserted.” | Cite the earlier reports and identify the status of the follow-on manuscript. |
| Introduction 120–121 | Broad novelty claims inadequately distinguish heated fuels from other elevated-pressure SAF comparisons. | Restrict novelty to the actual temperature-controlled comparison and discuss the [NASA HyTEC combustor programme](https://ntrs.nasa.gov/citations/20260001122). |
| Combustor 144, reduction 237–239 | The conclusion of fully mixed nitrogen exceeds what a five-hole mean composition establishes. | State that the sample is consistent with the expected bulk dilution. |
| Combustor 146, diagnostics 183–185 | Geometry verification, hole diameter and heated-vessel setpoint are unfinished. | Complete these before submission and identify probe generations. |
| Fuel properties 150–176 | HEFA molecular mass and some property values lack clear source attribution. | Map each property to a certificate, calculation or specific reference. |
| Fuel properties 153, Appendix B 800–802 | Density differences of approximately 4 kg/m³ and 0.07% are presented without distinguishing the certificate comparisons. | Identify the individual batches and years explicitly. |
| Fuel heating 179 | Heater exit reaches 689 K while weighted injector temperature reaches 596 K. The relationship is unexplained. | Show circuit temperature ranges, measurement stations and representative heat losses. |
| Fuel heating 179 | Short residence time is asserted to prevent decomposition without giving residence time or a stability calculation. | Supply the estimate and qualify the prevention claim. |
| Diagnostics 183 | Compliance with ARP1256 is asserted without enough sampling information to assess it. | Identify the revision, relevant provisions and deviations from [ARP1256E](https://saemobilus.sae.org/standards/arp1256e-procedure-continuous-sampling-measurement-gaseous-emissions-aircraft-turbine-engines). |
| Reduction 233, 241 | Absolute dilution independence conflicts with the acknowledged ambient-CO₂ correction. | Describe approximate cancellation and report the residual by mode. |
| Reduction 241 | The quoted 0.26–0.38% dilution correction appears too narrow for the full stated \(\phi\) range. | Recalculate casewise. A simple dry-air estimate gives approximately 0.23–0.55% over \(\phi=0.61\) to 0.26 at the nominal film ratio. |
| Reduction 243 | Exact unity of the two EI bases neglects the small ambient-CO₂ treatment difference. | Give the theoretical reference ratio for the implemented formulations. |
| Reduction 245–247 | “Only a CO₂ span error” can change the indices is false. | Include pollutant span, sampling, carbon recovery and fuel-composition errors. |
| Reduction 249–250 | The 3% one-standard-deviation metering uncertainty lacks a derivation. | Supply a metering uncertainty budget or identify this as an assumed sensitivity range. |
| Reduction 257 | Same-day replicate definition does not explicitly require identical fuel and injector configuration. | State all grouping restrictions and report useful group sizes. |
| Results 493, 500 | Combustion efficiency is given to hundredths of a percent without an equation. | Supply the efficiency calculation, species included, heating values and uncertainty. |
| Appendix A 768 | The difference between acquisition-window start times is treated as line transit time. | Establish transport delay through a step response, correlation or flow-volume calculation. |
| Appendix A 785 | FTIR-derived UHC is described as flame-ionization-equivalent without defining species weighting. | Give the complete carbon-number and response-factor calculation, including the diesel surrogate. |
| Appendix A 785 | Ambient CO₂ of 412 ppm lacks source and year treatment. | Identify the assumed reference concentration and sensitivity. |
| Appendix A 789 | Condensation correction, low-signal threshold and the calculation of \(\beta\) are absent. | Supply each equation and threshold. |
| Appendix B 801–804 | Fuel-lot and analyzer-method changes are declared excluded using evidence that cannot conclusively exclude either. | State that available records provide limited evidence against those explanations. |
| Appendix B 794–798, results 500 | Fuel-independent closure is asserted despite a stated HEFA-specific residual. | Show campaign-conditioned distributions and a fuel comparison within common campaigns. |

The carbon-balance equations themselves appear internally plausible under the stated hydrocarbon and dry-air assumptions. My principal objection concerns their implementation details and the conclusions drawn from agreement with the metered basis.

## C. Model formulation and physical interpretation

| Section / lines | Problem | Concrete correction |
|---|---|---|
| Model overview 278 | The network is presented as determining where the measured species form. | Describe conditional predictions of formation locations within the assumed network. |
| Network 289–290 | Identical unmixedness across fuels is justified by saying the injector does not know which fuel it carries. | Acknowledge that spray properties differentiate fuels and test sensitivity to fuel-dependent unmixedness. |
| Network 291 | A constant pilot-air fraction of 0.1362 is used with considerable precision despite ±20% screening variation. | Document its derivation, applicable configurations and uncertainty. |
| Network 300 | Entrainment from two slot sets is described without precise combined mass-transfer equations. | Give the segment-by-segment mass and enthalpy balances. |
| Network 302 | The factor-of-ten CO discrepancy and 9 ms oxidation time are unsupported by a displayed comparison. | Add a compact film-ablation table with case counts and temperature histories. |
| Near-stoichiometric share 307–309 | A representative \(S=0.16\) obscures substantially smaller high-temperature values. | Report the actual standardized stoichiometric distance at each endpoint. |
| Near-stoichiometric share 311–312 | Heating is said to affect NOx only through \(S\), despite direct inlet enthalpy changes. | Separate enthalpy, mixing and other input changes. |
| Equation for \(f\), 315–325 | The printed linear equation becomes negative below 366 K and omits the stated smoothing. | Print the actual implemented nonnegative function. |
| Equation for \(f\), 320, table 412 | \(f\) depends on main-circuit temperature, whereas most results use weighted fuel temperature. | Distinguish \(f(T_{fm}=589\,K)\) from the distribution of \(f\) in the nominal 589 K group. |
| Chemistry 338 | The 250–300 kJ/kg latent heat, 15 K effect and 4.5% NOx correction lack calculations or sources. | Supply property sources and sensitivity calculations. |
| Inputs 345 | The final assumed \(r_p\), \(b\), flame-zone share and wall temperatures are missing. | List actual model inputs alongside screening ranges. |
| Inputs 345–356 | Nominal chamber volume is given to four significant figures using unverified dimensions. | Round appropriately and document the integration of the contraction geometry. |
| Heat loss 355–358 | Convection estimate and coolant trend are invoked without supporting equations or results. | Show the correlation, properties and fitted coolant trend with uncertainty. |
| Calibration 394 | The two-mode model is described as containing the baseline, although \(r_m\) is fixed and the \(S_{589}\) bounds differ. | Define the restricted comparison precisely and use identical relevant bounds. |
| Parameter table 399–412 | The asymmetric \(\kappa_d\) profile of 2.5–5.9 is presented as \(4.9\pm1.7\). | Report \(4.9^{+1.0}_{-2.4}\times10^{-4}\ \mathrm{K^{-1}}\), with the conditional interpretation. |
| Results 446 | Atmospheric distillation points are used to exclude flashing at chamber pressure, with an unsupported 100–190 K margin. | Supply a pressure-dependent phase-equilibrium estimate and local injector conditions, or soften the exclusion. |
| Results 580–586 | Pilot NOx share, prompt contribution and 2400–2500 K temperatures are generalized from three cases. | Report representative-case results and provide the reaction-path accounting method. |
| Results 617–618 | An advance plausibility limit of 60% near-stoichiometric main fuel is unsupported. | Justify from independent measurements or remove it. |
| Results 632–636 | Residual 478 K bias is attributed specifically to the measured bend. | Identify this as one possible explanation and test the saturating alternative. |
| Results 642 | The data are said to favour otherwise well-mixed hot main fuel despite unidentifiable \(S_{589}\). | Remove the inferred mixing-state preference. |
| Results 687, Appendix D | Finite-length quenching is called the identified remedy without implementing it. | Demonstrate the improvement or label it a candidate remedy. |
| Appendix C 826–834 | A bin below the defined extinction limit is said to possess a burning steady state. | Distinguish the bistable region from conditions below the extinction turning point. |
| Appendix C 834 | The \(1/\sqrt3\) clipping threshold is unexplained for the described probability-space quadrature. | Derive it for the implemented nodes or remove it. |
| Appendix C 889 | Element conservation residuals are compared with unspecified FTIR resolution and presented as numerical uncertainty. | Separate conservation checks from discretisation, convergence and experimental uncertainty. |
| Appendix D 898–900 | A limited chemistry comparison of CO in an earlier model is used to diminish chemistry as an explanation generally. | Restrict the claim to the tested CO cases and model version. |
| Appendix E 916–918 | Isolated-reactor exponents of 0.14–0.30 lack reactor conditions and derivation, and a particular post-flame pathway is declared necessary. | Provide pressure, residence time, inlet state and calculated curves, then qualify the interpretation. |

## D. Statistical and reporting issues

| Section / lines | Problem | Concrete correction |
|---|---|---|
| Abstract, results 430–442 | GS190's slope is compared with the other fuels at a different equivalence ratio. | State the differing \(\phi\) range in the abstract or remove the direct comparison. |
| Results 442 | The equation for the standardized regression, included cases and uncertainties are missing. | Report coefficients with standard errors, predictor scales and case selection. |
| Results 446–447 | Two-segment fit and saturation model are said to fit similarly without goodness-of-fit measures. | Supply a quantitative comparison using day-blocked prediction error. |
| Robustness table 464 | The value \(0.045\pm0.039\) indicates instability in a stated robustness analysis. | Verify the number and discuss degenerate bootstrap samples and leverage. |
| Results 480 | A percentage decrease in \(\ln EI_{\mathrm{CO}}\) is mathematically ambiguous. | Report the log slope and convert using \(100[\exp(100b)-1]\). |
| Results 480, 493, 498 | Several uncertainties are reported without defining the statistical procedure. | Specify casewise, day-clustered or propagated uncertainty for each result. |
| Results 498, 509 | A linear dependence across the full equivalence-ratio range conflicts with a reported flattening above the pilot crossover. | Distinguish pooled linear summaries from within-day nonlinear behaviour. |
| Results 500 | CO ordering is inferred using bins of width 0.04 where CO varies steeply with \(\phi\). | Use continuous covariate adjustment or tighter matching with within-bin imbalance checks. |
| Pressure 515 | Constant \(\dot m/P\) does not strictly establish constant velocity when temperature changes. | Calculate reference velocity using actual density and area. |
| Pressure 515 | Two pressure levels cannot establish that CO does not follow a power law. | Report only the effective two-point exponents. |
| Model results 545–549 | Log biases are sometimes read directly as percentages. | Convert −0.30 to −26%, −0.44 to −36% and +0.50 to +65%. |
| Model results 623–626 | Bootstrap uncertainty holds fitted parameters fixed. | Call this conditional slope-comparison uncertainty and add refitted day-block validation. |
| Appendix C 869–876 | A Huber-loss profile with an assumed discrepancy scale is treated as conventional \(\chi^2\) inference. | Describe it as a conditional loss-profile interval unless its statistical coverage is established. |
| Appendix E 907–911 | Partner weighting, uncertainty calculation and four selection rules are unspecified. | Provide the full pair estimator, rules, weights and individual matched-case exponents. |

### Over-specified numbers

I would specifically reduce the following precision:

- **449 K** → approximately 450 K in scientific discussion, retaining the fitted value in the statistical table.
- **0.1362 pilot-air fraction** → approximately 0.136 in prose, with the implemented value and its provenance in the model table.
- **4.681 L** → approximately 4.7 L until geometry is verified.
- **\(2\times10^{-14}\) reduction agreement** → agreement to numerical precision.
- **\(5\times10^{-16}\) mass closure** → machine-precision mass closure.
- **0.045 spread in pressure exponents** → approximately 0.05.
- **99.92%, 99.54%, 99.36% efficiency** → retain only when supported by an uncertainty calculation.
- **\(1.004\) atm and \(191.7^\circ\mathrm C\)** → retain as instrument-record summaries if useful, without implying equivalent measurement accuracy.

Exact numerical values are appropriate for reproducibility when they are actual implementation inputs. The issue is allowing their precision to imply physical certainty.

---

# 4. What this work makes me think of

## A. The most interesting result might be a redistribution of mixture fraction

The two-mode model contains a physically interesting result that the paper does not exploit.

Suppose the mean main-stream equivalence ratio is 0.40 and 11% of the main fuel burns at \(\phi=1\), as proposed.

The stoichiometric population then receives only

\[
w_{\mathrm{air}}=f\overline{\phi}
=0.11(0.40)=0.044
\]

of the main air.

The remaining population has a mean equivalence ratio of

\[
\phi_{\mathrm{lean}}
=\frac{(1-f)\overline{\phi}}{1-f\overline{\phi}}
\approx0.372.
\]

Even if the remaining lean population were perfectly homogeneous, the resulting overall air-weighted relative standard deviation would be approximately

\[
S_{\mathrm{overall}}\approx0.32.
\]

That is considerably larger than the baseline values of 0.155 and 0.092.

**The two-mode hypothesis implies that the main stream becomes more heterogeneous overall as the lean population becomes more homogeneous internally.**

This is a far more informative physical hypothesis than saying that the fitted unmixedness decreases to 0.036.

It suggests examining the upper tail of the mixture-fraction distribution, its skewness and the mass of near-stoichiometric material. An average spray diameter or mean mixture fraction could easily fail to capture that change.

I would include this calculation in the paper.

## B. The saturation may represent a change in the controlling timescale

The reported slopes imply

\[
0.058(449-366)+0.015(589-449)
=6.91\ \mathrm{g/kg}.
\]

Approximately 76% of that increase occurs by 478 K. This agrees with the paper's stated 75%.

I find this result particularly compelling because it suggests a process approaching a limiting condition.

One candidate is a transition in the relative importance of evaporation time, mixing time and flame residence time. Once evaporation becomes sufficiently rapid, further heating may produce diminishing changes in the spatial fuel distribution.

The previous [ASCENT measurements](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/ASCENT-Project-067-2022-Annual-Report.pdf#page=9) report substantial changes in detectable droplets and combustion dynamics with fuel temperature. Those observations provide a natural starting point for testing this hypothesis.

I would examine whether the apparent bend collapses across fuels more effectively against a calculated evaporation or atomization parameter than against absolute temperature.

## C. Pilot stoichiometry could be an organising variable

Using the specified nominal air and fuel splits,

\[
\phi_{\mathrm{pilot}}
=\phi_{\mathrm{global}}\frac{0.30}{0.1362}.
\]

The nominal crossover occurs at

\[
\phi_{\mathrm{global}}=0.454.
\]

That agrees with the reported change in measured and modelled NOx sensitivity.

However, the assumed ±20% pilot-air-share screening range moves the crossover from approximately 0.36 to 0.54. This spans much of the experimental operating range.

The finding could be important, but it demands better knowledge of the air split. Varying pilot fuel fraction deliberately would be an excellent discriminating experiment.

If the change in NOx sensitivity follows pilot stoichiometry as fuel split changes, the authors would have compelling evidence for their pilot interpretation.

## D. The nitrogen film could become an independent research contribution

The film is treated largely as an experimental complication. It may instead provide an unusually useful controlled experiment in post-flame oxidation.

Changing film flow, temperature or injection location at fixed flame conditions could establish how much measured CO is determined by:

- Initial flame-zone CO production.
- Post-flame oxidation.
- Mixing with cold nitrogen.
- Probe location and sample weighting.

An independently varied film would also make \(L_e\) much more physically identifiable.

The current model's ability to produce reasonable CO only after introducing film stratification is intriguing. Demonstrating the effect experimentally would turn a fitted explanation into a strong physical result.

## E. The engineering operating condition deserves reconsideration

The existing comparison holds equivalence ratio approximately constant. An engine using heated fuel may instead operate at a prescribed turbine inlet temperature or power demand.

I would therefore ask the authors to calculate the emissions response at:

- Constant equivalence ratio.
- Constant total inlet enthalpy.
- Constant combustor exit temperature.

Those comparisons would distinguish the direct experimental heating penalty from the practical emissions consequence of thermal-management integration.

That distinction could substantially increase the paper's relevance to engine designers.

---

# 5. Overall reviewer judgment

The paper's strongest defensible finding is that **fuel heating substantially increases Jet A NOx in this staged combustor, with a diminishing incremental response above approximately 450 K, while generally reducing CO at the sampling plane.** The nitrogen-film treatment and failure of the conventional reactor network help establish why interpreting these observations is difficult.

That is already a worthwhile conference contribution.

The proposed main-flame mechanism is genuinely interesting. Its incompleteness is also scientifically informative. I would give considerably more weight to a rigorous demonstration of where the model fails than to a stronger causal interpretation of an insufficiently constrained fit.

The paper has journal potential because the existing research programme appears to contain several of the independent measurements required to resolve these questions.

**Conference — Major revision, likely acceptable after correction.**

**Journal — No direct recommendation. Substantial additional validation warranted.**

# TOP 5 — Changes with the greatest impact

1. **Recover and use the earlier main-only heating experiment.** Cite the prior work, establish dataset overlap and test the frozen network against circuit-isolated heating.

2. **Remove the claim of mechanistic sufficiency.** Separate the contributions of the new main-fuel population, shared unmixedness and sensible enthalpy. The principal network recovers 57% of the measured Jet A slope.

3. **Correct the wall-area error and regenerate every model result from one final configuration.** Resolve the conflicting objectives, biases, slope recoveries and endpoint increases.

4. **Establish the measurement uncertainty and sampling history.** Include the probe replacement, campaign offsets, analyzer calibration, fuel-temperature uncertainty and their propagated influence on the principal conclusions.

5. **Make the nonlinear Jet A response the centre of the paper.** Quantify the bend with day-blocked validation, explain its physical significance, and use the pressure, film and reactor-network results to test competing explanations.