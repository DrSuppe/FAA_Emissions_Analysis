# Independent review — GT2027-203162

**Effect of Fuel Type and Temperature on Emissions in High-Pressure Swirl-Stabilized Flames**

I read both `main_nocomments.tex` and `supplement_nocomments.tex` in full, including the supplementary derivations, case bookkeeping, uncertainty tables and alternative model fits. I also independently recalculated the equilibrium flame-temperature and thermal-NO sensitivities using Cantera and checked selected external references.

I have treated the latest instruction, approximately 14 pages with a supplement, as superseding the earlier 12-page constraint.

The directory contains neither the figures nor the bibliography database, experimental data or network implementation. Consequently, I can audit the reported calculations and scientific reasoning, but cannot independently verify the plotted observations, reproduce the statistical fits or assess the rendered page layout. I distinguish definite errors from requests for substantiation below.

**No files were modified.**

---

# 1. Recommendation for ASME Turbo Expo 2027

| Assessment | Verdict |
|---|---|
| Scientific relevance | Excellent |
| Originality | Good, subject to clarification of previous publications |
| Experimental contribution | Very good |
| Statistical treatment | Good, with several consequential inconsistencies |
| Physical interpretation | Interesting but insufficiently established |
| Reactor-network validation | Incomplete |
| Transparency about limitations | Excellent |
| Conference recommendation | **Major revision, leaning toward acceptance** |
| Paper alone | **Major revision** |
| Camera-ready today | **No** |
| Suitable for direct journal publication | **No** |

## Overall reviewer assessment

This is a worthwhile paper. I would want it presented at Turbo Expo.

The experimental observation that deserves attention is that heating Jet A produces a substantial, nonlinear increase in NOₓ accompanied by a decrease in CO, in a high-pressure, partially premixed liquid-fuel injector. The flattening of the response, its persistence within individual test days, the comparisons with paraffinic fuels and the difficulty of reproducing the simultaneous NOₓ and CO responses make this substantially more interesting than a conventional emissions correlation paper.

The manuscript is unusually candid about model failures, calibration choices and measurement uncertainties. That is a considerable strength.

However, three issues prevent me from recommending acceptance in its present form.

1. **The principal quantitative mechanism attribution is presented more strongly than the calculations support.** The approximately 40% recovery with separate pilot unmixedness is extrapolated from a different population of cases. Furthermore, the separate-pilot fit changes another influential parameter simultaneously.
2. **The principal reactor-network results still contain a known geometry error and an unfinished parameter uncertainty analysis.** These are explicitly described as work remaining before final calibration.
3. **Several important experimental conclusions are stronger than their associated uncertainty analysis.** This applies particularly to the magnitude of the nonlinear rise, the lean CO argument, the assignment of the response to the main flame and the pressure exponent.

These are substantial revisions, but they do not require an entirely new experimental campaign to make a credible conference paper.

## Principal strengths

### 1. The experimental dataset is genuinely valuable

The 262 cases across 21 test days, three fuels, two operating modes and multiple pressures constitute a substantial contribution. The continuously heated Jet A series is particularly valuable because it contains information that the three nominal temperature levels could never establish reliably on their own.

The new sweep-day figure and slope-robustness table are among the most important additions to the manuscript.

### 2. The nonlinear response is scientifically interesting

The distinction between:

- a pooled linear slope of approximately 0.041 g kg⁻¹ K⁻¹,
- an initial slope of approximately 0.072 g kg⁻¹ K⁻¹,
- a substantially smaller high-temperature slope,
- and an endpoint increase of approximately 45–50%,

is physically consequential.

The paper now recognizes that a single linear coefficient does not adequately characterize the phenomenon. This considerably improves the scientific contribution.

### 3. The treatment of fuel comparisons is appropriately skeptical

The recognition that HEFA-SPK and GS190 were tested in different campaigns, and that their apparent differences can be smaller than the campaign systematic, is excellent experimental practice.

The same-era Jet A comparisons are considerably more informative than directly comparing pooled HEFA-SPK and GS190 measurements.

### 4. The authors test their model against a simple regression

This is one of the strongest aspects of the paper. The regression exposes the limited predictive advantage of a relatively complicated reactor network.

The model nevertheless provides useful information about which proposed physical representations are inadequate. The lean CO failure is particularly informative.

### 5. The separate-pilot calculation is an important scientific result

Although the quantitative interpretation needs correction, the result itself is valuable. It demonstrates that a seemingly successful near-stoichiometric main-fuel mechanism can obtain a substantial part of its apparent success through the assumed pilot response.

That is a much better contribution than simply presenting the improved two-mode fit.

---

## Weaknesses ranked by severity

| Rank | Severity | Weakness | Required improvement |
|---|---|---|---|
| 1 | Major | Separate-pilot recovery and attribution are not evaluated on comparable terms | Evaluate all networks on identical cases, with controlled parameter freedoms |
| 2 | Major | Known wall-area error and unfinished model profile | Correct and rerun, or explicitly restrict the model to a demonstrated effective heat-transfer parameterization |
| 3 | Major | Uncertainty of the headline nonlinear increase is missing | Report a day-resampled interval on the actual endpoint contrast |
| 4 | Major | Lean CO magnitude argument contains an unjustified upper bound | Derive an appropriate CO-weighted bound and quantify its assumptions |
| 5 | Major | Measurement traceability and campaign configuration changes are insufficiently established | Document probe configurations, calibration evidence and exclusion sensitivity |
| 6 | Moderate–major | Sensible heat is described as an experimentally established fraction | Present it as a conditional thermochemical estimate |
| 7 | Moderate–major | Pressure exponent and proposed mechanism discriminator are overstated | Include configuration-controlled and temperature-adjusted sensitivity |
| 8 | Moderate | Several incompatible numerical summaries and incorrect supplementary references | Reconcile all results against a single final analysis |
| 9 | Moderate | Network construction is insufficiently specified for reproduction | Supply actual assumed inputs and discretization details |
| 10 | Minor | Unfinished manuscript elements, precision and terminology | Complete a final editorial and numerical pass |

## What would bring this to acceptance?

For the conference, I would accept a revised version that does the following:

- Establishes the nonlinear Jet A response with defensible endpoint uncertainty.
- Corrects the separate-pilot comparison.
- Resolves the wall-area error and incomplete profile analysis.
- Restricts the physical conclusions to what the data and network actually establish.
- Corrects the numerical and editorial problems listed below.

I would **not require PLIF, another three-fuel campaign, or a complete replacement of the reactor network** for conference acceptance.

The experimental contribution is sufficient to justify publication independently of whether the proposed mechanism ultimately survives.

---

# 2. Is the paper suitable for direct publication in JEGTP?

**No. I would recommend substantial further development before journal submission.**

The subject is entirely appropriate for the *Journal of Engineering for Gas Turbines and Power*. The experimental facility, pressure range, aviation-fuel relevance, thermal-management motivation and combined experimental and computational approach fit the journal well.

The present manuscript is closer to a strong experimental conference paper with an exploratory modeling investigation than to a completed journal-level validation.

## Journal-level strengths

- A technically important application involving heated conventional and alternative aviation fuels.
- A substantial experimental database.
- A nonlinear emissions response that deserves mechanistic investigation.
- An explicit assessment of campaign systematic errors.
- A meaningful comparison between a physics-based model and an empirical baseline.
- A potentially publishable negative result concerning the limitations of representing pilot–main interactions with homogeneous reactors.

## Journal-level weaknesses

### A. The experimental uncertainty analysis remains incomplete

The span of the FTIR instruments at the measured concentrations has not been established. Several uncertainty terms are assumed, and a single retrospective CO₂ check cannot establish the historical response of the instrument.

A journal paper should include:

- Calibration and linearity evidence over the relevant concentrations.
- Fuel-temperature measurement uncertainty at the injector.
- Sampling-system residence time and temperature characterization.
- A defensible assessment of NO₂ loss and conversion.
- Campaign-specific measurement configurations.
- Propagation of the equivalence-ratio systematic into the model calibration and validation.

### B. The reactor network is insufficiently constrained

The authors' own screening demonstrates that several assumed inputs influence NOₓ more than the originally selected calibration parameters.

Nevertheless, the paper gives relatively precise uncertainties on fitted parameters while leaving those influential assumed inputs largely unexplored.

For journal publication, I would expect an assessment of whether the principal conclusions survive plausible variations in:

- Pilot air split.
- Pilot recirculation.
- Return-flow partition.
- Flame-zone volumes.
- Heat transfer.
- Fuel vaporization enthalpy.
- Pilot and main unmixedness laws.
- Near-stoichiometric pocket equivalence ratio.

The most important output of that analysis would be the uncertainty in **the physical attribution**, rather than the uncertainty in individual fitted parameters.

### C. Independent validation remains limited

The calibration, mechanism selection and evaluation sets have influenced one another.

The paper acknowledges much of this. A journal version should complete either a leave-one-day-out recalibration study or a genuinely independent validation experiment.

A case-resampling bootstrap with the calibrated networks held fixed cannot establish how reproducibly the mechanism would be selected after recalibration.

### D. The mechanism needs a discriminating experiment

The most valuable additional experiment would independently heat the pilot and main fuel circuits while retaining the complete flame.

A minimal factorial experiment would be:

| Condition | Pilot fuel | Main fuel |
|---|---|---|
| A | Cold | Cold |
| B | Hot | Cold |
| C | Cold | Hot |
| D | Hot | Hot |

Repeat this at nominal and lean equivalence ratios, preferably on multiple days, with controlled inlet temperature.

This would directly quantify the pilot contribution, main contribution and their interaction. Pilot-only operation cannot substitute for this experiment because shutting off the main fuel fundamentally changes the combustion state.

### E. The chemistry comparison needs strengthening

Using the Jet A mechanism for all fuels is acceptable for a restricted structural test. A journal article specifically addressing fuel-type effects should either introduce chemistry representative of the alternative fuels or more clearly separate the experimental fuel comparison from the Jet A mechanism investigation.

## My recommendation for a journal version

Build the journal article around the following question:

> Why does fuel heating increase NOₓ while simultaneously improving CO burnout, and why does the response depend on the operating regime?

That question integrates the strongest experimental findings with the most informative model failure.

---

# 3. Assessment of the main paper and supplement

## A. Has essential material been lost from the main paper?

**Yes, in four places.**

The approximately 14-page manuscript has enough room to restore the following without returning the full supplementary derivations to the paper.

| Essential material | Why it belongs in the paper |
|---|---|
| Actual basis of the separate-pilot recovery calculation | Necessary to judge a headline abstract claim |
| Uncertainty interval for the nonlinear 366–589 K increase | Necessary to evaluate the principal experimental result |
| Effective heat-transfer coefficient and completed area sensitivity | Necessary to assess the reactor-network results |
| Basis of the lean CO residual calculation | Necessary to evaluate the argument that near-stoichiometric pockets are insufficient |

I would also restore a compact table of the assumed network inputs, particularly the pilot air split, recirculation parameters, volume assignments and wall temperatures.

The full carbon-balance derivation, complete fuel-property table, screening details and extended model performance statistics can reasonably remain in the supplement.

## B. Are the paper and supplement numerically consistent?

**Mostly, but several important quantities are inconsistent or refer to different estimands.**

The following checks passed:

- The main test matrix sums correctly to 262.
- The pilot-and-main and pilot-only counts are 224 and 38.
- The primary model-set bookkeeping reconciles to 225 assigned cases and 37 unassigned cases when the era overlap is handled correctly.
- The shared entries of the main hold-out table and Supplement Table S7 agree.
- The shared fuel-property values agree after rounding.
- The calibration and final-grid objective values are consistent once the discretization is distinguished.
- The quoted near-stoichiometric share follows from the fitted coefficient.
- The main-only percentage recoveries follow from the reported changes.
- The principal thermochemical calculations are independently reproducible to good accuracy.

The consequential discrepancies are detailed in the audit below.

## C. Verdict on the paper alone

**Major revision.**

The paper alone provides sufficient evidence for a valuable experimental result. It does not provide sufficient information for a reader to discover that the reported approximately 40% separate-pilot recovery is derived by transferring a calibration-subset result to a different population.

That particular omission materially changes my assessment of the mechanism claim.

---

# 4. Independent numerical checks

## 4.1 Headline NOₓ increase

Using the reported 366 K reference of 14.45 g/kg:

\[
\frac{6.4}{14.45}=44.3\%,
\qquad
\frac{7.0}{14.45}=48.4\%.
\]

Thus **about 45–50% is reasonable descriptive rounding**.

The corresponding linear estimate is:

\[
0.044(589-366)=9.812\ \mathrm{g/kg},
\]

\[
\frac{9.812}{14.45}=67.9\%.
\]

The stated 69% is plausible if the linear fit uses a slightly different denominator or unrounded coefficients. The displayed quantities give approximately 68%.

Importantly, the reported level means instead give:

\[
\frac{18.8-14.6}{14.6}=28.8\%.
\]

The difference between the raw level means and the smooth fitted endpoint contrast is large enough that readers need an explicit explanation.

There are at least four distinct measures of the increase in the manuscript:

| Estimate | Increase |
|---|---:|
| Raw nominal-level means | 29% |
| Smooth day-adjusted endpoint fits | 44–48% |
| Selected paired cases | 49% |
| Day-adjusted linear fit | Approximately 68–69% |

These can legitimately differ. They should be presented together with their respective populations and uncertainties.

## 4.2 Independent calculation of the sensible-heat effect

I used Cantera 3.0.1, GRI-Mech 3.0 thermochemistry, \(H/C=1.89\), a net heating value of 43.243 MJ/kg, air at 758 K and 1 MPa, constant-pressure equilibrium and a conventional oxygen/nitrogen air mixture.

| Quantity | Manuscript | Independent calculation |
|---|---:|---:|
| Stoichiometric temperature increase, 300–480 K | 10–13 K | 9.9–12.9 K |
| Stoichiometric temperature increase, 366–589 K | 12–16 K | 12.2–15.8 K |
| Lean temperature increase, 366–589 K | 11–14 K | 10.7–13.9 K |
| Thermal-NO increase, stoichiometric, 300–480 K | 12–16% | 11.8–15.5% |
| Thermal-NO increase, stoichiometric, 366–589 K | 15–19% | 14.7–19.3% |
| Thermal-NO increase, lean, 366–589 K | 22–29% | 22.1–29.5% |
| \(d\ln w/dT\) at 2400 K | 0.0129 K⁻¹ | 0.01288 K⁻¹ |
| \(d\ln w/dT\) at 2500 K | 0.0118 K⁻¹ | 0.01177 K⁻¹ |
| \(d\ln w/dT\) at 1860 K | 0.0189 K⁻¹ | 0.01885 K⁻¹ |

**The thermochemical calculation is sound.**

The problem is the causal interpretation of its result.

The ratio of the quoted percentage increases is approximately:

\[
\frac{15}{50}=0.30,\qquad
\frac{19}{45}=0.422.
\]

Using the more precise fitted endpoint estimates gives approximately 31–43%.

“A third to two fifths” is a reasonable compact description. It should be explicitly identified as the ratio of a calculated local thermal-NO response to the measured exhaust response.

It is not an experimentally measured decomposition of the total NOₓ increase.

## 4.3 Separate-pilot recovery

This is the most important numerical issue in the manuscript.

Supplement Table S5 reports:

| Network | Recovery on 34 calibration slope cases |
|---|---:|
| Baseline | 40% |
| Shared pilot | 94% |
| Separate pilot | 59% |

The fraction of the shared network's improvement retained is:

\[
\frac{0.59-0.40}{0.94-0.40}=0.352.
\]

This is consistent with the reported 36% after rounding.

The manuscript's approximately 40% full-dataset recovery can then be reconstructed as:

\[
0.31+0.36(0.57-0.31)=0.404.
\]

The arithmetic works.

**The transfer of this fraction between datasets is unsupported.**

There is no reason to assume that the relative improvement on 34 calibration cases will be the same on the broader 89-case network comparison, particularly when the shared model already changes from 94% recovery to 57%.

Moreover, the separate-pilot fit changes \(r_m\) from 0.082 to 0.097.

Therefore, the manuscript has not isolated the influence of changing the pilot law.

The current evidence supports:

> On the calibration slope subset, introducing a separate constant pilot unmixedness retained approximately 36% of the improvement obtained with shared unmixedness.

It does not yet support a direct statement that the separate-pilot network reproduces 40% of the measured full-dataset slope.

---

# 5. Detailed factual, numerical and consistency audit

The following is my complete audit of the issues identifiable from the supplied sources.

**Key**

- **E** — demonstrable error or contradiction.
- **U** — unsupported quantitative assertion or missing derivation.
- **I** — interpretation stronger than the evidence.
- **P** — precision, terminology or presentation problem.

Line numbers refer to the supplied LaTeX sources. **M** denotes the main paper and **S** the supplement.

## 5.1 Abstract, introduction and conclusions

| ID | Location | Problem | Concrete fix |
|---|---|---|---|
| 1 · E | Abstract, M76 | Approximately 40% is presented alongside the directly evaluated 57%, although it is transferred from another subset. | Compute the separate-pilot result on the same 89 cases or label it explicitly as an extrapolation. |
| 2 · I | Abstract, M76 | “About two thirds of the gain ran through the pilot law” attributes an effect to one parameterization while \(r_m\) changes simultaneously. | Replace with the observed sensitivity to the alternative fit until controlled refits are available. |
| 3 · I | Abstract, M76 | The sensible-heat fraction reads as a measured causal attribution. | Write “a stoichiometric thermal-NO calculation gives an increase equivalent to roughly one third to two fifths of the measured rise.” |
| 4 · U | Abstract, M76 | The headline 45–50% range has no associated sampling interval. | Give a day-bootstrap endpoint interval and distinguish it from the fit-form range. |
| 5 · P | Abstract, M76 | The grammar implies heating itself flattens above 400–450 K. | Write “The NOₓ response flattens above approximately 400–450 K.” |
| 6 · I | Abstract, M76 | The GS190 pressure exponent is stated without its one-day limitation. | Add “GS190, 0.43 on one test day.” |
| 7 · P | Abstract, M76 | “Only main fuel heated” omits that this is a four-point GS190 comparison. | Identify the fuel and number of points. |
| 8 · I | Introduction, M109 | Certification requirements are assigned directly to the replacement fuel. The cited regulation establishes requirements for aircraft engines. | State that changes in fuel composition must be evaluated for their effects on engine emissions compliance. See [14 CFR §34.23](https://www.law.cornell.edu/cfr/text/14/34.23). |
| 9 · U | Introduction, M110–116 | The literature-priority claims are broad, and the extent of experimental overlap with earlier work is unclear. | Identify explicitly which campaigns, cases and principal results were previously reported. |
| 10 · I | Introduction, M114 | The statement that thermal NO could not account for the rise conflates insufficient sensible heating with the thermal-NO pathway itself. | Write that the calculated adiabatic-temperature increase alone was insufficient. |
| 11 · U | Introduction, M114–118 | The earlier 72% increase and the revised 45–50% increase are not reconciled. | State the earlier case selection, matching and reduction differences. |
| 12 · I | Introduction, M118 | The second contribution is presented as attribution before its structural dependence has been established. | Describe it as a sensitivity calculation and hypothesis test. |
| 13 · I | Conclusion, M473 | “Forms NO only in the pilot and the recirculation zone” conflicts with the description of small contributions elsewhere. | Replace “only” with “predominantly.” |
| 14 · E | Conclusion, M473 | The evaluated main-only interval begins at 427 K, but the concluding statement refers to above 450 K. | Use 427–603 K consistently, or calculate a separate above-450 K result. |
| 15 · I | Conclusion, M475 | All differences are declared inside the uncertainty budget, although the HEFA CO log ratio exceeds the stated one-standard-error uncertainty. | Specify confidence level and conclude that no difference is reliably resolved. |
| 16 · P | Conclusion | The principal sensible-heat result is absent from the conclusion despite being a headline contribution. | Add a sentence reporting the conditional 15–19% calculation. |

The earlier 1974 result of approximately 6% per 100 K is correctly reported. I checked the [NASA technical memorandum](https://ntrs.nasa.gov/citations/19740007546).

The programme's [2022 annual report](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/ASCENT-Project-067-2022-Annual-Report.pdf) already describes both the Jet A temperature dependence and the proposed nonuniformity mechanism. The new contribution should therefore emphasize the continuous response, uncertainty analysis, HEFA comparison and quantitative mechanism testing.

## 5.2 Experimental description and measurement traceability

| ID | Location | Problem | Concrete fix |
|---|---|---|---|
| 17 · U | §2.1, M133 | The relationship between the two pilot circuits and their respective air supplies is unspecified. | State how the pilot air fraction is divided between the two modeled banks. |
| 18 · U | §2.1, M135–138 | Several ranges and medians lack an explicit population, particularly film flow and pilot fraction. | State whether they refer to all applicable cases, the 1 MPa population or calibration cases. |
| 19 · U | §2.2, M142 | The reduction is said to use only \(H/C\), but combustion efficiency is also reported. | Restrict the statement to the carbon-balance EI calculation and provide the efficiency equation and fuel properties used. |
| 20 · U | Fuel table, M145–162, S87–110 | The origin of the Jet A \(H/C\) uncertainty of ±0.04 is insufficiently described. | Supply the calculation and distinguish correlation uncertainty from certificate variability. |
| 21 · U | Table S1, S110 | D3343 agreement for GS190 is claimed although the required distillation values are not reported. | Provide the inputs used and the two estimated values, or remove the agreement claim. |
| 22 · I | Table S1, S110 | Agreement of an empirical aviation-fuel correlation with two paraffinic products is presented without discussing applicability. | Address the correlation's fuel-class limitations under [ASTM D3343](https://store.astm.org/d3343-22.html). |
| 23 · P | Table S1, S87, S110 | The HEFA flash point is attributed to an earlier supplier table and also described as calculated. | Identify the original calculation and clarify the chain of attribution. |
| 24 · U | Table S1, S97 | The HEFA molar mass of 161.3 g/mol has no identifiable source in the caption's property list. | Cite its source or remove the unused quantity. |
| 25 · U | §2.2, M165 | Preventing decomposition is implied without residence-time, pressure or degradation measurements. | Give the residence-time estimate and describe decomposition as a risk mitigated by the procedure. |
| 26 · P | §2.2, M165 | Maximum fuel temperature of 596 K appears incompatible with the 603 K main-only series. | Explicitly distinguish maximum mass-weighted fuel temperature from maximum individual circuit temperature. |
| 27 · E | §2.3, M170 | “Setpoint to be added” remains in the manuscript. | Insert the actual setpoint and, preferably, measured temperature range. |
| 28 · U | §2.3, M169–170 | One probe configuration appears to describe all 2020–2026 observations. Earlier programme documentation identifies a probe replacement and sampling-water problems. | Identify the probe used for each campaign and repeat principal comparisons excluding earlier configurations. |
| 29 · U | §2.3, M169 | Compliance with ARP1256 is asserted without specifying the edition or deviations. | State the applicable edition, compliance scope and FTIR-specific procedure. |
| 30 · U | §2.3, M170 | Analyzer calibration, sample flow, sample-cell temperature and pressure are omitted. | Add operating conditions and calibration history. |
| 31 · U | §2.3, M170 | The measurement principle for O₂ is unclear in the main paper. | State explicitly that it is measured by a separate sensor. |
| 32 · U | §§2.2–2.3 | No uncertainty is supplied for measured fuel temperatures or their relationship to injector-exit temperatures. | Report sensor accuracy, location, thermal lag and plausible line losses. |
| 33 · U | §2.4, M174 | A continuously swept temperature series is described as steady cases without quantifying drift during each window. | Give maximum and median fuel-temperature changes per acquisition window. |
| 34 · U | §2.4, M174, S115 | Rig logs of 54–143 s and a median of 31 spectra at 1 Hz describe different averaging windows. | Report both window durations and the procedure used to align them. |
| 35 · U | S1.1.1, S115 | Overlap of the rig and FTIR windows is used to conclude that recropping is unnecessary. | Demonstrate delay-corrected correspondence and sensitivity to shifting the windows. |
| 36 · U | S1.1.3, S136 | Low signal-to-noise and condensed-water flags lack numerical definitions and their handling is unclear. | State thresholds, corrections and case inclusion rules. |
| 37 · U | S1.1.3, S136 | Four re-wetted observations are included without a documented correction equation. | Give the correction and rerun principal results without those cases. |

The probe issue deserves particular attention. The [2022 ASCENT report](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/ASCENT-Project-067-2022-Annual-Report.pdf) describes concerns about choking and condensation with an earlier probe, followed by fabrication of a replacement. This does not establish that the current dataset contains affected cases, but it makes campaign-specific documentation necessary.

For FTIR, [SAE AIR5917](https://saemobilus.sae.org/standards/air5917-procedure-measurement-gaseous-emissions-aircraft-gas-turbine-engines-using-fourier-transform-infrared-analysis) is directly relevant alongside [ARP1256E](https://saemobilus.sae.org/standards/arp1256e-procedure-continuous-sampling-measurement-gaseous-emissions-aircraft-turbine-engines).

## 5.3 Data reduction and uncertainty

| ID | Location | Problem | Concrete fix |
|---|---|---|---|
| 38 · I | §3.1, M205 | Absolute independence from dilution is asserted before acknowledging a residual ambient-carbon correction. | Use “approximately independent of carbon-free dilution.” |
| 39 · E | §3.1, M207 | Three Jet A species ratios are followed by only two unspecified GS190 ratios. | Identify the two species explicitly and supply or omit the third. |
| 40 · I | §3.1, M207 | The claim that CO₂ carries the oxygen-free-film argument on its own is too strong. | Use the known nitrogen supply to establish composition. Use CO₂ to assess dilution. |
| 41 · I | §3.1, M207 | CO₂ agreement is interpreted as supporting representative sampling of reactive species. | State that bulk carbon closure provides no direct validation of spatial representativeness for NOₓ or CO. |
| 42 · P | §3.1, M209 | Equality of metered and carbon-balance EI is presented as exact under correct mixing and metering. | Qualify for the small ambient-carbon treatment discrepancy and measurement errors. |
| 43 · I | §3.1, M211 | A single 2026 CO₂ bottle check is used to make a historical analyzer error unlikely. | Limit the inference to that concentration and date, as already acknowledged in S1. |
| 44 · I | §3.1, M211 | Within-campaign trends are described as unaffected despite unresolved drift and sampling mechanisms. | State the condition that the systematic must be approximately constant within each comparison. |
| 45 · U | §3.1, M211 | The ±3% within-campaign equivalence-ratio uncertainty is assumed. | Provide a flow-meter uncertainty propagation or retain it explicitly as a sensitivity assumption. |
| 46 · U | §3.1, M211 | The closure discrepancy is translated into a one-sided 5% equivalence-ratio systematic without establishing a unique cause. | Describe this as a metering-error scenario and analyze alternative interpretations. |
| 47 · E | §3.1, M213 | Analyzer gain is said to scale every index alike, although individual species have different gains. | Distinguish common-mode gain, species-specific gain and NO/NO₂ composition-dependent effects. |
| 48 · U | Tables 3/S2 | Manufacturer 3% and laboratory 5% gain figures lack a specific reference and test details. | Cite the applicable instrument specification and report calibration concentrations and residuals. |
| 49 · U | Tables 3/S2 | The linearity contribution of 0.002 g kg⁻¹ K⁻¹ is given without derivation. | Show the assumed concentration distortion and resulting change in fitted slope. |
| 50 · U | Tables 3/S2 | The sampling uncertainty of 2% has no stated empirical or physical derivation. | Justify using traverse or repeat-probe data, or label as an illustrative assumption. |
| 51 · P | Tables 3/S2 | The listed slope terms give an RSS of 0.00648, while ±0.007 is quoted. | State that the value is conservatively rounded and give the combination rule. |
| 52 · I | Tables 3/S2 | Assumed bounds, bootstrap standard deviations and manufacturer 95% uncertainties are combined without conversion. | Separate statistical uncertainty from systematic sensitivity or convert them to a common uncertainty definition. |
| 53 · E | Tables 3/S2 | “Gain cancels” is applied to the dimensional initial slope of 0.072 g kg⁻¹ K⁻¹. | Apply gain cancellation only to normalized shape metrics. Include gain uncertainty for the dimensional slope. |
| 54 · U | Tables 3/S2 | The reported 95% interval for the initial slope appears conditional on the exponential fit despite listing fit form as a contributor. | Provide a model-form sensitivity or explicitly label the interval as exponential-model conditional. |
| 55 · E | §3.1, M215, S189 | The HEFA CO ratio of 1.16 gives \(\ln(1.16)=0.148\), outside the stated ±0.10 one-standard-error interval. | Say that it is approximately 1.5 standard errors from zero and unresolved at the stated confidence level. |
| 56 · I | Tables 3/S2 | “No difference” for fuel NOₓ implies equivalence. | Replace with “difference not resolved” unless an equivalence test is performed. |
| 57 · P | §3.1, M215 | Same-era CO ratios being inside the observed range of day medians is used as uncertainty evidence. | Report a confidence interval for the mean or median difference. |
| 58 · E | S1.2, S151 | “The 4.6% quoted earlier” has no clear corresponding earlier quotation in the current sources. | Remove the stale cross-reference. |
| 59 · P | S1.2, S151 | The pooled deficit from 1.018 to 0.973 is approximately 4.4% relative to the former, rather than 4.6%. | State the normalization used and calculate consistently with the other deficits. |
| 60 · I | S1.2, S155–159 | Fuel-lot changes are excluded from two certificates that do not span the full campaign comparison. | State that measured certificate variability appears too small to explain the step. |
| 61 · I | S1.2, S157–159 | Identical recorded columns and cell conditions are used to exclude changes in analyzer processing. | Verify recipe, spectral calibration and software identifiers, or weaken the conclusion. |
| 62 · U | S1.2, S159 | The assertion that a manufacturer discontinued a sensor for poor reliability lacks a source. | Cite manufacturer correspondence or remove the reason for discontinuation. |
| 63 · U | S2, S196 | The matching procedure for fuel ratios is absent. | Specify matching variables, tolerances, reuse of partners and case counts. |
| 64 · P | S2, S196 | The stated equivalent \(\phi\) shifts of 3–3.6% are not exactly reproduced by the displayed ratios and common sensitivities. | Give the fuel-specific reference \(\phi\) and derivative used. GS190 CO gives approximately 3.8% at \(\phi=0.49\). |
| 65 · U | S1.1.2 | The 412 ppm ambient carbon concentration is applied across six years without sensitivity or source. | Describe it as an assumed common concentration and quantify its small influence. |
| 66 · U | S1.1.2 | The FTIR UHC sum is described as flame-ionization-equivalent without a species list or response factors. | Provide the included species, carbon weighting and equivalence method. |
| 67 · P | §3.1/S1 | The SAE carbon-balance method is identified without its revision. | Cite the actual revision used and document modifications for the nitrogen film. See [SAE ARP1533A](https://saemobilus.sae.org/standards/arp1533a-procedure-analysis-evaluation-gaseous-emissions-aircraft-engines). |

One important clarification: the carbon-balance equations themselves are internally plausible. I found no compelling reason to replace them. The more important problem is the interpretation of what carbon closure demonstrates about the sampling system.

## 5.4 Reactor-network construction and calibration

| ID | Location | Problem | Concrete fix |
|---|---|---|---|
| 68 · I | §4.1, M245 | “The injector does not know which fuel it carries” is physically misleading in a study predicated on changes in fuel properties. | Say that common unmixedness parameters are a simplifying assumption used to test transferability. |
| 69 · U | §4.1, M245 | Interpolation of \(S\) is specified only between 366 and 589 K although cases lie outside both limits. | State whether \(S\) is extrapolated, clipped or held constant outside the calibration interval. |
| 70 · U | §4.1, M245–248 | It is unclear whether each bank uses its circuit temperature or the global weighted temperature for \(S\). | Give explicit bank-specific equations, especially for the GS190 main-only calculation. |
| 71 · U | §4.1, M246 | The pilot air fraction 0.1362 has no accessible derivation or uncertainty basis. | Cite the facility measurement or design calculation and give uncertainty. |
| 72 · U | §4.1, M248 | The actual values of \(r_p\), \(b\) and the flame-zone volume fractions are absent. | Supply a compact table of assumed values and ranges. |
| 73 · U | §4.1, M250–255 | The two slot systems are described through separate entrainment fractions without specifying how their contributions combine. | Give the coupled mass-flow equations and prevent double counting of core flow. |
| 74 · U | §4.1, M256 | The 1430 K, 9 ms and tenfold CO statements lack case definitions and supporting results. | Supply a representative calculation or a sensitivity table. |
| 75 · I | §4.2, M261 | The inability to reach stoichiometric main gas is attributed entirely to network structure, although broader distributions could produce richer tails. | Restrict the claim to the adopted parameter range, fitted values and quadrature. |
| 76 · U | §4.2, M261 | The 7.6–19.4 standard deviations and richest bin of 0.54 are not independently reproducible from the stated inputs. | Give a representative calculation and the corresponding operating cases. |
| 77 · E | §4.2, M268 | The sentence ending “nor in pilot-only operation” is grammatically incomplete. | Write “The bin receives no fuel during pilot-only operation.” |
| 78 · P | §4.2, M268 | Softplus is said to equal its linear asymptote a few smoothing scales above 366 K. | Replace “equals” with “approaches.” |
| 79 · U | §4.2, M265 | The 5 K smoothing parameter has no sensitivity justification. | State that it is numerical and demonstrate negligible sensitivity over a reasonable range. |
| 80 · U | §4.2 | Removal of stoichiometric fuel and air changes the mean equivalence ratio of the remaining main bank, but the equation is absent. | Include \(\phi_{\rm rem}=\phi_m(1-f)/(1-f\phi_m)\), if this is the actual allocation used. |
| 81 · E/U | §4.3, M279 | The asserted approximately 2.5% model equivalence-ratio deficit appears to use physical Jet A \(H/C\), whereas the published HyChem A2 mechanism uses \(C_{11}H_{22}\). | Recalculate from the actual mechanism and document any stoichiometry correction. |
| 82 · U | §4.3, M279 | The estimated 4.5% NOₓ penalty from the stoichiometry difference is unsupported. | Show the sensitivity used and recalculate after resolving the fuel-formula issue. |
| 83 · U | §4.3, M279 | The omitted latent-heat effect of approximately 15 K is unreferenced and comparable to the entire sensible-heat effect. | Derive it and test its influence on the model slope, especially across temperatures. |
| 84 · P | §4.3, M279 | The specialized A2 NOₓ mechanism reference is missing. | Cite Saggese et al., 2020, identified by the [HyChem mechanism authors](https://web.stanford.edu/group/haiwanglab/HyChem/pages/download_cantera.html). |
| 85 · E | §4.3, M281 | “Wall areas in Table” is misleading because the table reports the error but provides no wall areas. | State the effective area error explicitly and supply the geometry or intended area values. |
| 86 · U | §4.4, M287 | The Huber threshold is unspecified. | Give the threshold and exact objective equation. |
| 87 · I | §4.4, M289 | “All four parameters are determined” overstates conditional curvature-based identifiability. | Say that all four have interior local optima and finite conditional curvature estimates. |
| 88 · I | §4.4, M289 | “Not significant once days are the unit” is stated for the held-\(r_m\) comparison, while the limits table identifies a free-\(r_m\) calculation. | Report the day-level test for the actual selected pair of networks. |
| 89 · I | §4.4, M289, S303 | A scaled Huber-objective difference is identified directly as \(\Delta\chi^2\). | Call it a change in summed robust loss unless its likelihood interpretation is established. |
| 90 · U | §4.4, M289 | The curvature uncertainty of \(S_{589}=0.036\pm0.037\) extends below zero. | State the parameter boundary and report a constrained profile interval. |
| 91 · E | S3, S243, S283 | The principal profile band is unfinished, based on three points plus the optimum, with further calculations pending. | Complete the profile before quoting the interval as a quantitative result. |
| 92 · I | S3, S243 | A one-dimensional profile is used to justify overriding failed multistart convergence. | Retain the limitation and demonstrate robustness to the competing minimum and starting conditions. |
| 93 · I | S3, S246–247 | Changing the Huber normalization is claimed to widen the band by \(\sqrt2\), independent of likelihood convention. | Qualify that this follows only with unchanged numerical threshold and locally quadratic loss. |
| 94 · E | S3.1, S266–267 | The text says assumed flow-field inputs are reported with their ranges, but the values are missing. | Insert the promised input table. |
| 95 · P | S3, S260 | Solver elemental residuals are compared directly with a generic FTIR resolution of \(10^{-2}\). | State conservation errors independently and quantify numerical impact on EI if relevant. |
| 96 · E | S3.2, S274 | Wall areas are too small by a factor of 2.54. | Correct all areas and repeat the selected fits and model comparisons. |
| 97 · U | S3.2, S273 | The pipe-flow estimate of 166 W m⁻² K⁻¹ is unsupported. | Provide the correlation, flow properties, characteristic length and evaluation conditions. |
| 98 · I | S3.2, S275–276 | Absence of an observed coolant-fraction trend is used to establish that fixed heat loss cannot hide an effect. | Report its uncertainty and state that no trend was resolved. |
| 99 · U | S3.3, S303 | Grid convergence is assessed using objective values without reporting changes in predictions or fitted parameters. | Report changes in slope recovery, CO and major NOₓ outputs between grids. |
| 100 · E | S3.4, S309 | A lower-bound optimum of 0.0021 and a weak response at 0.008 are used to establish \(S_{589}<0.01\). | Report “optimum at lower bound, upper limit unresolved” unless a profile establishes the upper bound. |
| 101 · P | S3.4, S309 | \(5.8\times10^{-4}\times223=0.1293\), while \(f=0.128\) is reported. | Use unrounded fitted parameters consistently or round the share to 13%. |

### The HyChem stoichiometry issue

I checked the published [A2 NOₓ skeletal mechanism](https://web.stanford.edu/group/haiwanglab/HyChem/download/cantera/A2NOx_skeletal.cti) and the [A2 fuel specification](https://web.stanford.edu/group/haiwanglab/HyChem/fuels/A2_spec.html).

The mechanism contains 71 species and 538 reactions and does indeed omit NNH. Those statements are correct.

However, the modeled fuel is \(C_{11}H_{22}\), corresponding to \(H/C=2.0\).

For a hydrocarbon represented as \(CH_r\), the stoichiometric oxygen demand per unit fuel mass is proportional to

\[
D(r)=\frac{1+r/4}{M_C+rM_H}.
\]

At unchanged fuel and air mass flow,

\[
\frac{\phi_{\rm model}}{\phi_{\rm reported}}
=\frac{D(2)}{D(r_{\rm actual})}.
\]

This gives:

| Fuel | Calculated model \(\phi\) difference |
|---|---:|
| Jet A, \(H/C=1.89\) | +1.06% |
| HEFA-SPK, \(H/C=2.162\) | −1.50% |
| GS190, \(H/C=2.153\) | −1.41% |

The reported 2.5% deficit is approximately what one obtains by comparing the paraffinic fuels with physical Jet A at \(H/C=1.89\).

The relative difference **between modeled fuel errors** is approximately 2.5 percentage points. The absolute model deficit is different.

This should be checked against the actual implementation before submission.

## 5.5 Experimental results, slopes and response shape

| ID | Location | Problem | Concrete fix |
|---|---|---|---|
| 102 · E | §5 opening, M294, §5.1 M300 | All comparisons are introduced as using the 204 near-1 MPa cases, but the principal slope includes a 2 MPa case. | Explicitly identify the exception or use the pressure-restricted slope as primary. |
| 103 · I | §5.1, M300 | GS190 is discussed alongside matched Jet A and HEFA slopes despite a different equivalence-ratio range. | State the different band immediately in the abstract or remove the direct slope comparison there. |
| 104 · U | §5.1, M300 | GS190 has nine slope observations, but the supplement shows only three in the Jet A band. | Explain prominently that a different matching band is required and show a \(\phi\)-adjusted comparison. |
| 105 · E | §5.1, M300–315, S368 | Day-fixed-effects slope is 0.042 in the main table and 0.044 in the supplement. | Reconcile the analyses. Removing singleton days alone cannot change a conventional fixed-effects slope. |
| 106 · E | §5.1, M300–315 | Two distinct 89-case populations are easily confused. The network set contains 60 sweep cases while the nonsingleton analysis should retain all 61. | Name the populations separately and provide an intersection count. |
| 107 · P | §5.1, M300 | The day standard deviation of 0.017 is 44% of the mixed-model slope, approximately 41% of the headline pooled slope. | State the denominator explicitly. |
| 108 · U | Table 4, M303 | The mixed-model distribution, covariance structure, estimation method and convergence are unspecified. | Provide the random-intercept/random-slope equation and fitting details. |
| 109 · U | §5.1, M320 | The origin of the 14.45 g/kg reference value is unclear. | Define how the fitted day intercepts are combined and report the reference uncertainty. |
| 110 · P | §5.1, M320 | The displayed 9.8/14.45 gives about 68%, not 69%. | Use the precise linear-fit reference or report approximately 68%. |
| 111 · U | §5.1, M320 | The respective endpoint increases for exponential, quadratic and segmented fits are absent. | Give one compact table with endpoint values, increase and cluster interval per fit. |
| 112 · I | §5.1, M320 | “The rise is not a change of operating point” is categorical despite possible unmeasured confounding. | Say that the recorded covariates do not explain the observed increase. |
| 113 · U | §5.1, M320 | Standardized regression coefficients lack errors, population and regression specification. | Supply the sample size, scaling and conditional coefficient uncertainties. |
| 114 · U | §5.1, M322 | The claim that a straight line is rejected within each day has no test statistic or probability. | Give the test, null model and uncertainty treatment for an unknown breakpoint. |
| 115 · U | §5.1, M322, S383 | Resampling cases within a progressively heated sweep ignores possible serial correlation. | Assess residual autocorrelation and report a block-bootstrap or equivalent sensitivity. |
| 116 · I | §5.1, M322 | A poorly resolved estimated bend is converted into a transition located between 400 and 450 K. | Describe this as an observed region of curvature without interpreting it as a physical transition interval. |
| 117 · U | §5.1, M322 | The 100–190 K saturation margin is not derived from a defensible elevated-pressure property model. | Provide the pressure-dependent bubble/dew calculation and mixture assumptions. |
| 118 · U | §5.1, M338 | The pooled CO decline has no explicit fuel population or statistical model. | State included fuels, number of days, transformation and interval definition. |
| 119 · U | §5.1, M338 | The UHC range of 0.03–0.08 g/kg has no defined population or uncertainty. | State whether these are medians, fitted values, or extrema and provide the measurement basis. |
| 120 · E | §5.1 M340, §5.3 M351 | “Heating the fuel adds NO, not NO₂” contradicts the reported NO₂ increase of 2.5 ppm per 100 K. | Write “approximately 96% of the increase in NO + NO₂ concentration is NO.” |
| 121 · U | §5.1, M340 | NO and NO₂ changes in ppm are used alongside EI changes without showing dilution sensitivity. | Report carbon-normalized slopes for the individual species. |
| 122 · U | §5.1, M340 | NO₂ fraction decline of 0.012 is ambiguous between absolute fraction and relative percent. | State “1.2 percentage points per 100 K.” |
| 123 · I | §5.1, M340 | A 0.08 ppm trend is called well above 0.04 ppm scatter while the instrument detection limit is unknown. | Describe the trend as exploratory and give the regression uncertainty. |
| 124 · U | §5.1, M341 | HEFA, GS190 and lean cases are said to show the same signs without supporting values. | Supply a small species-slope table or restrict the claim to Jet A. |
| 125 · U | §5.1, M341 | CO-against-NOₓ slopes lack an explicit fitting equation and conditioning variables. | Define the log–log regression and whether common covariates were removed. |
| 126 · P | S4.1, S357 | “Every subset” implies exhaustive subset testing. | Write “every tested subset with at least eight days.” |
| 127 · U | S4.2, S383 | AICc statements lack values, parameter counts and the population used. | Provide an AICc comparison table for the four response functions. |
| 128 · U | S4.2, S383 | The exponential half-rise temperature of 417 K lacks a reference temperature and mathematical definition. | Define the exponential function and the reference from which half-rise is measured. |
| 129 · U | S4.3, S403 | The typical 40°C Jet A viscosity, interpolation law and coefficients are missing. | Give the value, source, fitted relation and extrapolation limits. |
| 130 · I | S4.3, S403 | Viscosity and volatility are both treated as exactly log-linear in reciprocal temperature. | Describe these as approximations over a specified range. |
| 131 · U | S4.3, S403 | Linear vapor-pressure dependence is declared rejected without fit results. | Give its fit criterion or remove the rejection language. |

## 5.6 Sensible-heat argument

| ID | Location | Problem | Concrete fix |
|---|---|---|---|
| 132 · I | §5.2, M346 | The calculated local thermal-NO increase is treated as a fraction of measured exhaust NOₓ attributable to sensible heat. | Explicitly distinguish sensitivity ratio from causal decomposition. |
| 133 · U | §5.2, M346 | The frozen-network quarter contribution has no supporting calculation in either source. | Provide the comparison cases, frozen quantities, predicted rise and denominator. |
| 134 · E | §5.2, M346 | The same paragraph alternates between 45–50% and 45–48% without defining a different estimate. | Use the same rounded value throughout or state 44–48% for the actual fits. |
| 135 · E | S5, S517–519 | The supplement retains 48–69% as the measured range and calls 48% the smallest rise, despite the revised smooth fits reaching approximately 44%. | Recalculate the ratios using the revised primary estimate and label older alternatives separately. |
| 136 · P | S5, S517 | The ratio-of-rises and logarithmic ranges are retained from earlier numerical comparisons. | For 15–19% versus 45–50%, use approximately 0.30–0.42 in fractional rises and 0.34–0.47 in log rises. |
| 137 · U | §5.2/S5 | The liquid heat-capacity bounds of 2.0–2.6 and alternative 3.0 kJ kg⁻¹ K⁻¹ have no property source. | Cite measured or modeled Jet A enthalpy over the actual pressure and temperature interval. |
| 138 · I | S5, S519 | Fuel is said to remain subcooled at 1 MPa over the entire interval even though the estimated saturation range begins near 550 K. | Establish the actual liquid-line pressure and phase state up to 589 K. |
| 139 · P | S5, S507 | \(T_{\rm ad}=2547\)–2552 K appears to describe the entire interval despite the subsequent 12–16 K increase. | Identify the baseline temperatures and give both endpoint states. |
| 140 · E | S5, S514–515 | The omitted nitrogen-mole-fraction derivative is claimed to be below 0.3% of the total. Independent calculation gives approximately 0.40% at 2500 K and 0.47% near 2550 K. | Retain the term or state that it is below about 0.5% over the relevant range. |
| 141 · U | S5, S515 | Agreement “within 0.3%” with direct numerical differentiation is not generally supported across the full temperature interval. | Report the temperatures and maximum discrepancy, or quote approximately 0.5%. |
| 142 · P | S5, S517 | “Integrating the rate between the two flame states” is mathematically imprecise. | State that the logarithmic rate sensitivity is integrated or that endpoint rates are compared. |
| 143 · I | S5, S519 | Invariant air flow is taken to guarantee invariant hot-gas volume and residence time. | State those separately as frozen-structure assumptions. |
| 144 · I | S5, S519 | Equilibrium oxygen sensitivity is treated as a rigorous upper bound for total thermal-NO response. | Call it a conditional benchmark, subject to pathway, radical and residence-time assumptions. |
| 145 · I | §5.2, M346 | “The rest has to come from where and how the fuel burns” excludes other changes without accounting for their uncertainty. | State that the calculation indicates an additional contribution beyond the modeled sensible-heating response. |

A further distinction matters here. In a thermodynamically consistent liquid-fuel calculation, the relevant input is the **difference in fuel enthalpy between the two supply states**. The latent heat should not be independently added a second time. The network's use of a prevaporized fuel at the measured liquid temperature deserves a separate assessment because it does not automatically preserve that enthalpy difference.

## 5.7 What the data alone show, fuel comparisons and lean operation

| ID | Location | Problem | Concrete fix |
|---|---|---|---|
| 146 · E | §5.3, M351 | The “data alone” subsection relies on the fitted network share \(f\), a calculated sensible-heat contribution and model-dependent assumptions. | Separate direct observations from the conditional mechanism argument. |
| 147 · I | §5.3, M351 | One GS190 main-only series is used to assign the response above 430 K generally to the main injector. | Restrict the conclusion to the tested GS190 condition. |
| 148 · I | §5.3, M351 | Pilot-only sensitivity is interpreted as an upper bound on pilot influence during combined operation. | Present it as a different operating mode without an upper-bound interpretation. |
| 149 · U | §5.3, M351 | The transferable lean CO decline of 20–45% has no documented statistical derivation. | Report its actual confidence interval or describe the three observed estimates. |
| 150 · U | §5.3, M351 | The residual lean CO decline of 26–42% after subtracting sensible heat is not derived anywhere. | Provide each measured decline, predicted thermal decline and residual calculation. |
| 151 · E | §5.3, M351 | Removing CO from a fraction \(f\) of main fuel does not generally bound total CO reduction by \(f\). | Include the CO contribution of the diverted fuel explicitly and state the required uniform-yield assumption. |
| 152 · I | §5.3, M351 | The network's nominal \(f\) is applied to lean operation despite demonstrated failure of the element there. | Label the argument as conditional on transfer of the fitted share into the lean regime. |
| 153 · I | §5.3, M351 | “A second change, more complete burnout, is needed” excludes selective redistribution and other nonlinear effects. | Conclude that a uniform-yield diversion alone appears insufficient. |
| 154 · U | §5.4, M356 | The 146-case linear \(\phi\) regression and its weighting are unspecified. | Define the treatment of fuel-temperature levels, days and configurations. |
| 155 · I | §5.4, M356 | Approximately linear NOₓ dependence through \(\phi=0.61\) sits uneasily beside the claimed flattening above the pilot stoichiometric crossing. | Distinguish pooled linear approximation from the within-day nonlinear dependence. |
| 156 · P | §5.4, M356 | “Whether this slope depends on \(\phi\)” has an ambiguous antecedent. | Specify explicitly that the subject changes to the fuel-temperature sensitivity. |
| 157 · U | §5.4, M358 | The combustion efficiency calculation is omitted from both manuscripts. | Give its equation, heating-value basis and treatment of CO and UHC. |
| 158 · P | §5.4, M358 | The 99.92% median and “every case” below \(\phi=0.41\) lack a precise population. | Specify pilot-and-main only, pressure selection and number of cases. |
| 159 · U | §5.4, M358, S407 | Main paper cites one flat-inlet-temperature pilot-only day but the supplement gives only pooled confounded slopes. | Provide that day's fuel, sample size, \(T_3\) variation, fitted slope and uncertainty. |
| 160 · P | §5.7, M428, S436 | The main text describes lean group means as changes from 366 to 589 K. Actual means are 369 and 577 K. | Identify the nominal groups and give the actual mean temperatures. |
| 161 · E | S4.5, S437 | The narrower 25 K cold selection yields 21 cases, while the broader stated nominal-level criterion apparently yields 20. | Document every additional filter and reconcile the case lists. |
| 162 · U | S4.5, S442 | Lean efficiency improvements are reported to hundredths of a percent without propagated uncertainty. | State measurement uncertainty or use fewer significant figures. |
| 163 · U | S4.6, S453–455 | The detailed-chemistry comparison covers 17 earlier-network cases but lacks the selected conditions and mechanism reference. | Specify those cases, mechanism and applicability to the final network. |

### Why the lean CO bound needs revision

This argument is worth retaining after correction.

Let \(m_d\) denote the main fuel diverted into the proposed near-stoichiometric pockets. Let \(y_d\) denote its original CO yield per mass of fuel, and let \(Y\) be the overall CO yield.

Even if the diverted fraction subsequently produces zero CO, the relative reduction is

\[
\frac{\Delta CO}{CO}
=
f\frac{\dot m_{f,m}}{\dot m_{f,total}}
\frac{y_d}{Y}.
\]

The ratio \(y_d/Y\) is unknown.

If the diverted fuel originally belonged to particularly CO-rich, poorly burning regions, the reduction could exceed \(f\).

If diversion is uniform in CO yield within the main stream, the manuscript's argument becomes defensible:

\[
\frac{\Delta CO}{CO}
\leq f\frac{CO_{\rm main}}{CO_{\rm total}}
\leq f.
\]

The missing assumption is crucial. A CO-free pocket alone does not establish it.

The improved claim would be that **uniform diversion of approximately 11% of the main fuel into CO-free pockets, without changing the burnout of the remainder, is insufficient to reproduce the observed lean CO decrease**.

That is a useful and defensible result.

## 5.8 Pressure scaling

| ID | Location | Problem | Concrete fix |
|---|---|---|---|
| 164 · P | §5.5, M371 | \( \dot m/P \) is described as holding reference velocity constant despite a systematic temperature difference. | State that velocity and residence time were approximately matched and include the temperature correction. |
| 165 · U | §5.5, M371 | Formal uncertainties are given without describing whether partners, cases or days determine the sample size. | Specify the estimator and uncertainty calculation. |
| 166 · U | §5.5, M371 | The four partner-selection rules producing a spread of 0.045 are unspecified. | List them with their individual exponents. |
| 167 · I | §5.5, M371 | The estimated \(T_3\) correction of 0.05–0.10 is converted into “realistic uncertainty” without propagation of the coefficient uncertainty. | Show uncorrected and sensitivity-adjusted estimates separately. |
| 168 · I | §5.5, M371 | The 0.5–0.6 range is presented as resolved although only two Jet A days contribute and one pairing crosses configurations and eras. | Call it an apparent exponent near 0.55 under the tested conditions. |
| 169 · U | §5.5, M371, S526 | The impact of the cross-era \(n=0.84\) pair is not quantified. | Recalculate excluding that pair and all cross-configuration matches. |
| 170 · E | S6, S524 | “Ratio of the logarithms” is ambiguous and mathematically incomplete. | Write \(n=\ln(EI_H/EI_L)/\ln(P_H/P_L)\). |
| 171 · U | S6, S524–526 | The aggregation over multiple acceptable low-pressure partners is unspecified. | State whether EI, log EI or individual exponents are averaged. |
| 172 · P | S6, S528 | “This is the size of the gap to the regression value” applies to 0.48 but not the interaction estimate of 0.61. | Identify the particular regression being compared. |
| 173 · U | S6, S533 | Isolated-reactor exponents of 0.14–0.17 and 0.26–0.30 lack reactor conditions. | Give residence time, reactant temperature, heat loss and pressure procedure. |
| 174 · I | S6, S534–538 | A measured exponent near 0.5–0.6 is attributed uniquely to a hot post-flame residence zone. | Describe it as one plausible explanation and acknowledge pressure-dependent mixing and chemistry. |
| 175 · I | §5.5, M371 | Opposite trends of \(n\) with heating are asserted as necessary predictions of pocket versus post-flame NO. | Demonstrate those predictions with controlled network calculations before calling the experiment discriminating. |

The cross-era pressure pair is particularly important. If 0.57 is an equally weighted mean of nine estimates, removing the 0.84 point alone produces approximately

\[
\frac{9(0.57)-0.84}{8}=0.536.
\]

That would still support a pressure exponent near one half. It also shows that the exact 0.57 is sensitive to one questionable comparison.

## 5.9 Zone budgets, hold-outs and the mechanism test

| ID | Location | Problem | Concrete fix |
|---|---|---|---|
| 176 · E | §5.6, M383, §5.7 M432 | Film contributions of +0.7 and +0.4 g/kg are attributed to NO-to-NO₂ conversion despite NOₓ being defined as NO + NO₂ on an NO₂-equivalent basis. | Recalculate zone budgets using conserved molar NOₓ flow and a common fuel denominator. |
| 177 · U | §5.6, M383 | The approximately 85% pilot and 10–15% recirculation contributions lack a zone production accounting equation. | Define gross versus net production, recycle cancellation and normalization. |
| 178 · U | §5.6, M383 | Approximately one quarter prompt NO is asserted without a pathway analysis. | Give the pathway classification and reaction-flux calculation or remove the number. |
| 179 · I | §5.6, M383 | Three selected cases are used to characterize the network's general zone distribution. | Label the budget representative and give a range across additional cases. |
| 180 · P | §5.6, M385 | “Bias is zero” is reported from rounded tabulated results. | Write “approximately zero mean log bias.” |
| 181 · P | §5.6, M385 | Mean log bias, median ratio and approximate percentage errors are interchanged. | Identify each statistic when converting between them. |
| 182 · E | §5.6, M385 | Regression is described as clearly worse only for CO at 2 MPa. HEFA CO RMS also increases from 0.21 to 0.32. | Acknowledge both cases and quantify the difference. |
| 183 · U | §5.6, M385 | Half of the 2 MPa prediction error is ascribed to pressure scaling without showing the calculation. | Supply the exponent-difference calculation and distinguish log and fractional contributions. |
| 184 · I | §5.6, M385 | Pilot-only CO is described as a bound although no proof of a one-sided bound is supplied. | Describe it as a structurally biased prediction under the assumed quench representation. |
| 185 · P | Hold-out table, M389, S470 | The two-mode NOₓ comparison is given beside a baseline GS190 set of 19, while another table reports 21 two-mode cases. | State explicitly which two-mode entries use the common case list. |
| 186 · U | §5.7, M420–424 | Bootstrap recovery intervals lack the number of resamples and treatment of fits with weak or reversed measured slopes. | Give resampling details and denominator-stability checks. |
| 187 · P | §5.7, M420 | \(0.013/0.041=31.7\%\), while 31% is quoted. | State that ratios use unrounded slopes or provide the unrounded calculation in the supplement. |
| 188 · U | §5.7, M422 | The 60% implausibility threshold is declared to have been set in advance without a documented physical basis. | Explain its origin or remove the threshold as supporting evidence. |
| 189 · P | §5.7, M424 | The displayed 31% and 57% differ by 26 percentage points, while 27 are reported. | Explain rounding and whether the reported gain is the central bootstrap estimate. |
| 190 · U | §5.7, M424 | The single-day recoveries of 51% and 27% lack aggregation details. | Specify inclusion rules and whether daily slopes are equally weighted. |
| 191 · U | §5.7, M425 | Approximately 100% recovery for both alternative fuels lacks the individual slopes and recovery values. | Report the actual numerator and denominator for each. |
| 192 · I | §5.7, M426 | The remaining 478 K bias is attributed uniquely to a linear near-stoichiometric fraction. | State that the bias is consistent with missing curvature. |
| 193 · U | §5.7, M426 | Saturating-share trial has no equation, objective or estimated parameters. | Include a compact comparison or remove the assertion of equivalent performance. |
| 194 · I | §5.7, M430 | The four-point slope and a two-point slope on other days are said to separate main-side and pilot-side contributions. | State that the main circuit is sufficient to produce a comparable high-temperature slope under the tested conditions. |
| 195 · U | §5.7, M430 | “Without which it holds” provides no value for removing the drift-flagged observation. | Report the three-point slope, endpoint rise and resulting recovery. |
| 196 · U | §5.7, M430 | The working range of 310–345 K for pilot fuel is not constant. | Quantify its covariance with main temperature and use it in a sensitivity calculation. |
| 197 · U | §5.7, M430 | The reported 0.85 fraction of the measured logarithmic rise cannot be reconstructed from the stated absolute rises. | Include measured and predicted endpoint levels. |
| 198 · P | §5.7, M432 | The modeled rise of 4.83 g/kg is given to two decimal places while its components are reported to one decimal and sum to 4.8. | Use 4.8 g/kg or provide consistent precision. |
| 199 · I | §5.7, M432–434 | “The increment between the networks is mainly the near-stoichiometric bin” conflicts with the following conclusion that most of the gain depends on the pilot treatment. | Separate the zone source of the rise from the sensitivity of the improvement to recalibration. |
| 200 · U | §5.7, M432 | The estimated 35–85% main-only recovery over the profile band is unsupported by a reported profile prediction calculation. | Evaluate predictions along the profile, reoptimizing nuisance parameters at each point. |
| 201 · E | §5.7, M434, S309 | The separate-pilot fit simultaneously frees \(r_m\), but the main paper describes the comparison essentially as a change in pilot law. | State the change to \(r_m=0.097\) explicitly and run a controlled fixed-\(r_m\) comparison. |
| 202 · E | §5.7, M434, S319–330 | Approximately 40% recovery is not a directly evaluated full-case result. | Evaluate on identical cases or report 59% versus 94% on the calibration subset. |
| 203 · I | §5.7, M434 | The two alternative fits are described as upper and lower brackets. No mathematical or physical argument establishes extremality. | Call them two alternative model assumptions or sensitivity cases. |
| 204 · U | §5.7, M434 | The separate-pilot fit's performance on pilot-only NOₓ is omitted despite the increase in \(r_m\). | Report pilot-only NOₓ and CO performance for this fit. |
| 205 · I | §5.7, M434 | The separate-pilot comparison is presented as improving attribution while lean CO was never evaluated. | State prominently that the joint NOₓ/CO consequence remains unknown. |
| 206 · E | §5.7, M436 | Hold-out sets are described as independent of calibration choices, although pilot-only failure selected \(r_m\) and lean failure selected the cut. | Limit independence to the cases and decisions genuinely untouched by model selection. |
| 207 · I | §5.7, M436 | “The data favour a hot main fuel that is partly near stoichiometric” goes beyond the tested alternatives. | Say that the data support a main-side response and are compatible with a near-stoichiometric contribution. |
| 208 · U | §5.7, M436 | A broader main distribution and a second mode are said to be indistinguishable without a reported alternative-distribution fit. | Demonstrate the comparison or describe the ambiguity as unresolved. |
| 209 · I | §5.7, M436 | Fuel PLIF at two temperatures is described as sufficient to distinguish the distributions. | Specify quantitative mixture-fraction or equivalence-ratio measurements with temperature-dependent calibration. |
| 210 · P | Main limits table, M455 | A corrected calibration is promised in a paper intended to be final. | Complete it and replace future-tense language with evaluated results. |

### Critical issue with NO-to-NO₂ bookkeeping

This is a definite conservation issue requiring investigation.

Supplement Eq. S3 defines the NOₓ emission index using the same NO₂ molar mass for both NO and NO₂.

Therefore,

\[
EI_{\mathrm{NO_x}}
=
\frac{M_{\mathrm{NO_2}}}{\dot m_f}
\left(\dot n_{\mathrm{NO}}+\dot n_{\mathrm{NO_2}}\right),
\]

with the appropriate unit conversion.

For the reaction

\[
\mathrm{NO}+\tfrac12\mathrm{O_2}\rightarrow\mathrm{NO_2},
\]

the sum of NO and NO₂ molar flows is unchanged.

Thus pure NO-to-NO₂ conversion must contribute **exactly zero** to this NOₓ emission index.

The reported film contributions suggest one or more of the following:

- Actual species masses are summed in the zone calculation.
- Zone-specific carbon or fuel denominators are being used.
- The zone budget includes mixing fluxes or recycling contributions.
- The film has genuine net nitrogen-chemistry production that has been incorrectly attributed to conversion.

Until this is resolved, I would not rely on the quantitative decomposition of the modeled increase into pilot, main and film contributions.

---

## 5.10 Supplement structure, numbering and editorial corrections

The addition of a new separate-pilot table has left numerous stale references.

The **actual** supplementary table sequence in the supplied file is:

| Table | Actual content |
|---|---|
| S1 | Fuel properties |
| S2 | Full uncertainty budget |
| S3 | Network elements |
| S4 | Fitted parameters |
| S5 | Separate pilot unmixedness |
| S6 | Slope robustness |
| S7 | Limits of the hypothesis |
| S8 | Hold-out performance |
| S9 | Alternatives |

The actual supplement contains **seven numbered sections, S1–S7**, rather than eight.

| ID | Location | Problem | Concrete fix |
|---|---|---|---|
| 211 · E | Main slope table, M303 | Refers to slope subsets in Table S5. | Change to Table S6. |
| 212 · E | Main hold-out table, M389 | Refers to band shares in Table S7. | Change to Table S8. |
| 213 · E | Main limits table, M438 | Refers to the full limits list in Table S6. | Change to Table S7. |
| 214 · E | Main limits table, M438 | Refers to alternatives in Table S8. | Change to Table S9. |
| 215 · E | Supplement structure | Description of S1–S8 is inconsistent with seven numbered sections. | Update the description or restore the intended eighth section. |
| 216 · P | S3, S200–258 | Three subsubsections occur before the first subsection within S3. | Promote them to subsections or introduce an encompassing subsection and update references. |
| 217 · P | S1.1.3, S136 | \(\beta\) is used before its definition and its calculation is absent. | Define and derive the inferred film fraction at first use. |
| 218 · P | Nomenclature, M98 | A common unmixedness pair is described without noting the separate-pilot variant. | Identify this as the baseline/shared-pilot definition. |
| 219 · P | Nomenclature | Several key model parameters are omitted, including \(r_m,r_p,b,q,T_{fm}\). | Replace less important supplementary-only entries with the main model variables. |
| 220 · P | Tables and text | Some flows, fitted quantities, model percentages and temperatures have inconsistent significant digits. | Use precision commensurate with the associated uncertainty. |
| 221 · P | Main figures 3–4 and S4 | The two sweep-day figure is duplicated in the supplement. | Retain it in the main paper and remove the duplicate unless the supplement provides additional information. |
| 222 · E | Acknowledgments, M478 | “Acknowledgments to be added” remains. | Supply funding, facility, contributor and applicable sponsor acknowledgments. |
| 223 · P | M19–23, S19–23 | PDF author metadata identifies only the first author. | Update if the final publication metadata should contain all authors. |
| 224 · U | Both files | The figures and bibliography database are absent from the review directory. | Verify the compiled final package for missing references, layout and figure legibility before submission. |

The conference date and location are correct according to the [official Turbo Expo 2027 website](https://event.asme.org/Turbo-Expo/).

---

# 6. What this paper makes me think about

## 6.1 The strongest result may be the joint NOₓ–CO response

The paper currently places considerable emphasis on whether the main fuel develops near-stoichiometric pockets.

I think the more interesting observation is that **fuel heating simultaneously increases NOₓ formation and improves burnout, including at the lean end where the network predicts the wrong CO trend**.

That substantially narrows the class of plausible mechanisms.

A simple increase in mixture nonuniformity can produce hotter regions and more NOₓ. It can also produce additional poorly burning regions. The observed improvement in CO makes a pure redistribution argument less satisfactory.

The data suggest investigating changes in the distribution of residence time, temperature history, evaporation and local extinction together.

## 6.2 The lean regime is potentially the most informative part of the dataset

The nominal operating point is where the model performs relatively well. The lean regime reveals where the physical representation fails.

Consider the approximate lean results:

| Quantity | Measured | Baseline | Two-mode |
|---|---:|---:|---:|
| Cold NOₓ, g/kg | 8.2 | 7.0 | 7.1 |
| Hot NOₓ, g/kg | 12.6 | 5.9 | 7.4 |
| NOₓ change | +54% | −16% | +4% |
| CO change | −42% | −1% | +59% |

The two-mode mechanism improves one response and produces a severe failure in another.

That is a powerful falsification of the current representation as a general mechanism.

I would give this comparison considerably more prominence in the paper.

## 6.3 A finite-rate pilot–main mixing region could connect several failures

The instantaneous, volumeless mixer is an interesting common feature behind:

- The weak pressure exponent.
- Excessive pilot-only CO.
- Missing lean NOₓ formation.
- Sensitivity to the assumed pilot unmixedness.
- The apparent need for near-stoichiometric main pockets.

A finite-rate exchange region between pilot products, evaporating main fuel and the main air stream could alter all five.

This is a hypothesis worth testing. It might reveal that the fitted hot main bin is compensating for an interaction region absent from the original network.

## 6.4 The shape of the temperature response may be more portable than its absolute slope

A useful quantity for comparison between combustors would be

\[
F(T)=
\frac{EI(T)-EI(366)}
     {EI(589)-EI(366)}.
\]

The paper already evaluates this at 450 K.

An extension would compare normalized curves as functions of:

- Fuel viscosity.
- Reduced temperature.
- Vaporization time relative to aerodynamic residence time.
- Fuel-to-air momentum ratio.
- A characteristic droplet heating time.
- Combustion instability amplitude.

A reduction in sensitivity as an evaporation or mixing timescale becomes small relative to combustor residence time would be a particularly interesting explanation for a smooth flattening response.

## 6.5 The pressure experiment could become much more informative

I agree with the authors that measuring the pressure exponent at the cold and hot conditions would be valuable.

I would define a differential pressure sensitivity:

\[
\Delta n=
\frac{
\ln\!\left(EI_{H,H}/EI_{L,H}\right)
-
\ln\!\left(EI_{H,C}/EI_{L,C}\right)
}{
\ln(P_H/P_L)
},
\]

where the first subscript denotes pressure and the second fuel-temperature condition.

This directly measures whether heating changes pressure sensitivity.

For the same hardware and closely controlled inlet conditions, it may be more useful than attempting to interpret a single pressure exponent as evidence for one particular NO formation pathway.

## 6.6 The thermal-management implication deserves a clearer statement

The paper contains a potentially valuable engineering result.

If the initial NOₓ sensitivity is substantially greater than the sensitivity at elevated fuel temperature, then the incremental emissions cost of rejecting another unit of engine heat into the fuel depends on the fuel's current thermal state.

One could express that directly as

\[
\frac{dEI_{\mathrm{NO_x}}}{dh_f}
=
\frac{1}{c_{p,f}}
\frac{dEI_{\mathrm{NO_x}}}{dT_f}.
\]

This would connect the combustor measurements to fuel-cooled engine thermal management in physically meaningful units.

It would be an attractive additional result for the journal version.

---

# 7. Suggested camera-ready scientific positioning

I would streamline the paper around three defensible findings.

1. **Experimental response.** Heating Jet A produces a substantial nonlinear increase in NOₓ and a simultaneous decrease in CO. The flattening persists within individual sweep days.

2. **Thermochemical comparison.** The calculated sensible-enthalpy contribution is too small to reproduce the full observed response under the specified fixed-structure assumptions.

3. **Mechanism constraints.** A temperature-dependent near-stoichiometric main-fuel fraction improves the modeled NOₓ response, but its inferred contribution depends strongly on the pilot representation and fails to explain lean CO behavior.

A concise, defensible concluding statement would be:

> At matched equivalence ratio, heating Jet A from 366 to 589 K increased fitted NOₓ emission indices by approximately 45–50%, with the largest sensitivity at lower fuel temperatures. A stoichiometric thermal-NO calculation predicted a 15–19% increase from the additional fuel enthalpy. Introducing a temperature-dependent near-stoichiometric main-fuel fraction improved the reactor network's reproduction of the measured response, although the improvement depended strongly on the pilot unmixedness model. The inability of either network to reproduce the simultaneous lean NOₓ increase and CO decrease indicates that additional changes in mixing or burnout must be considered.

This preserves the important contribution without requiring the reader to accept a quantitatively established mechanism.

---

# TOP 5 — Fix before submission

1. **Correct the 40% separate-pilot claim.** Run all networks on the same 89 cases with comparable parameter freedoms. Remove the quantitative two-thirds pilot attribution until it is demonstrated.

2. **Resolve the reactor-network accounting errors.** Correct the factor-of-2.54 wall-area discrepancy, verify the actual HyChem stoichiometry, and investigate how NO-to-NO₂ conversion generates a nonzero NOₓ-equivalent contribution.

3. **Put uncertainty on the actual headline result.** Report day-resampled intervals for the nonlinear 366–589 K increase, reconcile the 0.042 and 0.044 fixed-effects slopes, and explain the difference from the raw 29% level-mean increase.

4. **Repair the two strongest physical arguments.** Present sensible heating as a conditional thermochemical benchmark and derive the lean CO argument with an explicit assumption about the original CO yield of the diverted fuel.

5. **Finish the manuscript as a final submission.** Complete the unfinished profile calculation, document campaign-specific sampling and calibration conditions, correct the supplementary table references, and remove both remaining placeholders.

**Bottom line:** This is a publishable experimental investigation with a scientifically interesting model failure. I would recommend acceptance after the substantive corrections above. I would not submit the present version as camera-ready, and I would reserve a journal recommendation for a more thoroughly validated investigation of pilot–main interaction and lean combustion.