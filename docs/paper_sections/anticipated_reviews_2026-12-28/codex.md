# Reviewer report — ASME Turbo Expo 2027

**Track** — Combustion, Fuels and Emissions  
**Paper** — GT2027-203162  
**Title** — Effect of Fuel Type and Temperature on Emissions in High-Pressure Swirl-Stabilized Flames

## Summary

The authors present an experimental investigation of the effects of fuel temperature and composition on gaseous emissions from a high-pressure, piloted, partially premixed swirl combustor, drawing on 262 operating points collected over six years. They establish a substantial, nonlinear increase in NOₓ and a decrease in CO with fuel heating, examine the sensitivity to fuel composition and pressure, and assess the contribution of fuel sensible enthalpy. A calibrated chemical reactor network is subsequently used to investigate whether a growing fraction of main fuel burning near stoichiometric conditions can account for the observed emissions response.

## Recommendation

**Major revision.** The experimental database and observed fuel-temperature dependence merit publication, but the unresolved measurement systematic, provisional network calibration, and limitations of the mechanism comparison currently prevent sufficiently robust quantitative attribution of the observed effects.

## Strengths

- **An unusually valuable experimental database.** High-pressure measurements with independently heated fuel circuits, alternative fuels, and repeated operating conditions across multiple campaigns are difficult to obtain. The continuous temperature sweeps and the main-only heating experiment are particularly valuable.
- **A serious attempt to distinguish experimental observations from modelling interpretations.** The comparison against a simple empirical regression, the reporting of unsuccessful extrapolations, and the explicit discussion of parameter identifiability are commendable.
- **A scientifically interesting coupled emissions result.** The simultaneous increase in NOₓ and decrease in CO, particularly near the lean operating limit, provides a substantially more discriminating test of proposed mechanisms than NOₓ measurements alone.

---

## Detailed comments, ranked by importance

### 1. The wall-area error must be resolved before the quantitative modelling results can be accepted

**Location** — Section 4.3, Table 5 and Section 6. *“The configured wall areas are 2.54 times smaller than the geometric areas.”*

**Severity — Must fix**

The discovery of a dimensional conversion error after calibration is consequential for a network in which temperature history governs NO formation and wall-film cooling governs CO survival. The equivalence between the configured area with \(q=2\) and the geometric area with \(q=0.79\) is algebraically reasonable, but it does not establish that either represents the physical heat loss. The reported agreement of selected refitted parameters is insufficient to demonstrate that the principal conclusions survive the correction, particularly given the incomplete optimization and the conclusion's assertion of substantial sensitivity.

**Required — Analysis and data.** Complete the corrected-geometry calibration for both network structures using consistent multistart and convergence criteria. Report the resulting parameters, objective functions, slope recoveries, zone budgets, CO predictions, pressure exponents and hold-out errors alongside the original results. Provide the heat-transfer formulation, physical justification for \(q\), and preferably an independent constraint on total heat loss or exhaust temperature.

### 2. The mechanism comparison does not isolate the effect of the additional near-stoichiometric mode

**Location** — Sections 4.4 and 5.7, Table 6. *“The share's contribution holds in both fits.”*

**Severity — Must fix**

The separate-pilot comparison simultaneously changes the pilot unmixedness law, releases \(r_m\), and changes the evaluation grid from 20 to 10 cells. Consequently, the decrease from 58% to 40% recovery cannot be attributed uniquely to the treatment of the pilot, and the 9-percentage-point improvement relative to the original baseline is not a controlled comparison of the additional mode. The \(r_m\)-free result with constrained \(S_{589}\), which gives \(f=0.03\), further challenges the robustness of the reported 11–13% share.

**Required — Analysis.** Provide a matched comparison with the following minimum structure, evaluated on identical cases, geometry and discretization.

| Pilot treatment | Baseline | Near-stoichiometric mode |
|---|---|---|
| Shared temperature-dependent unmixedness | Refit | Refit |
| Separate constant pilot unmixedness | Refit | Refit |

Apply the same treatment of \(r_m\) within each comparison, report the pilot-only predictions for every variant, and distinguish restructuring effects from the incremental contribution of the additional mode. The 40–58% range should be described as a model sensitivity range unless stronger evidence supports its interpretation as a physical bracket.

### 3. Exhaust sampling representativeness and analyzer uncertainty are inadequately demonstrated

**Location** — Sections 2.3 and 3.1. *“The sample therefore is consistent with the mean composition of a fully mixed film.”* Also, *“The analyzer gains have no span on record and enter as assumed bounds.”*

**Severity — Must fix**

A five-hole combined sample downstream of a combustor receiving nitrogen equal to approximately 47% of the combustion air presents a substantial representativeness question, especially for CO originating in cold boundary regions. Agreement of mean major-species concentrations with a bulk balance does not establish a mass-flux-weighted sample for species having strongly nonuniform spatial distributions. The absence of documented analyzer span uncertainties also makes it difficult to assess the absolute emission indices and the relatively small reported fuel differences.

**Required — Data and text.** Supply the probe-hole locations, sampling arrangement, extraction rate, pressure reduction, sample residence time, and available evidence of spatial uniformity or representative sampling. Document calibration-gas concentrations, zero/span checks, species-specific accuracy, detection limits, FTIR interference treatment and the basis of the assumed gain and linearity bounds. Explain how measurements affected by condensation were treated and quantify the consequences of excluding them separately from ordinary drift flags.

### 4. The carbon-closure discontinuity requires a more complete uncertainty treatment

**Location** — Section 3.1. *“Trends within a campaign and the carbon-balance emission indices are unaffected.”*

**Severity — Must fix**

The change in measured-to-predicted dry CO₂ ratio from 1.018 to 0.964 is comparable in magnitude to, or larger than, several effects being investigated. Its interpretation as a one-sided equivalence-ratio error assumes a particular class of causes, whereas changes in sampling composition, analyzer response, or fuel and air metering have different consequences for the emission indices. The categorical statement that the indices and within-campaign trends are unaffected is therefore insufficiently supported.

**Required — Data and analysis.** Show the closure ratio by test day, fuel, operating mode, equivalence ratio and fuel temperature, together with O₂ and H₂O residuals where available. Include the actual carbon-balance equations and demonstrate the consequences of alternative air-flow, fuel-flow, CO₂-gain and sampling-bias explanations for the principal results. Explain the apparent change from wet to dry closure metrics and reconcile the statement that the film carries no carbon with the ambient-CO₂ correction assigned to it.

### 5. The reported mechanism-test uncertainty is conditional on the fitted networks

**Location** — Sections 4.4 and 5.7, Tables 5 and 6. *“In the paired comparison ... no resample gives a gain at or below zero.”*

**Severity — Must fix**

The paired day bootstrap is an appropriate means of comparing two fixed sets of predictions, but it does not characterize the uncertainty of the calibrated model comparison. Thirty-four of the 92 slope cases overlap the calibration population, the reported recoveries use 89 common cases, and the parameter estimates depend on several decisions informed by the evaluation data. The consistently positive conditional slope gain must also be reconciled with the day-level objective comparison giving \(p=0.24\), since these address different questions.

**Required — Analysis and data.** Provide an explicit accounting of the 92, 89 and 52 cases, the reasons for missing predictions, and the measured slope on each population. Resample and refit both networks by test day, or provide a paired leave-one-day-out comparison of the two models including the slope recovery and failed optimizations. Report the bootstrap procedure, number of draws, treatment of repeated days, and the precise numerator and denominator of each recovery metric.

### 6. The reactor network is insufficiently specified for reproduction, and the physical parameters are weakly identifiable

**Location** — Sections 4.1–4.4. *“The eight baseline elements of the network ... each have a precedent in the literature.”* Also, *“The NOₓ result therefore depends on them.”*

**Severity — Must fix**

The schematic communicates the general topology, but the information supplied is insufficient to reconstruct the individual reactor states, residence times and recycle flows. This is especially important because several assumed quantities reportedly outrank the fitted parameters in their influence on NOₓ, while \(S_{589}\) becomes unidentified and multiple local minima are encountered. The inferred zone contributions and near-stoichiometric share remain conditional on these choices.

**Required — Data, equations and analysis.** Supply at minimum:

- Reactor volumes, air and fuel splits, representative residence times, and the distinction between volume fractions and recirculation fractions.
- Gaussian quadrature nodes and weights, extinction treatment, allocation of the remaining fuel and air after introducing \(f\), and conservation checks.
- The implementation of the two film injections, recycle convergence, heat transfer and reactor energy balances.
- Parameter bounds, optimizer settings, the fitted two-mode \(L_e\), objective normalization, profile calculation and a reproducible identification of the combined kinetic mechanism.
- Sensitivities of \(f\), slope recovery and zone contributions to \(a_{\mathrm{pilot}},r_p,b\), flame-zone volume and wall temperature in the **current** network.

Figure 2 should also be reconciled with the text. It shows three bins per bank and does not display the nominal axial stations referenced in Section 2.1.

### 7. The sensible-heat calculation is a useful scale estimate but does not support a quantitative causal partition

**Location** — Section 5.2. *“The remainder must come from where and how the fuel burns.”*

**Severity — Must fix**

The manuscript moves from a local thermal-NO rate sensitivity at stoichiometric conditions to a fraction of the integrated exhaust NOₓ response without establishing the relevant temperature distribution, NO formation pathways, or effective residence times. This is important because the network itself assigns approximately one quarter of pilot NO to prompt chemistry and predicts a different sensible-heat contribution. The stated 30–40% should therefore be regarded as a conditional scaling estimate.

**Required — Equations and analysis.** Show the enthalpy and equilibrium calculations producing the 12–16 K increment, the origin of the liquid heat-capacity range, and the approximation used for the oxygen-atom concentration. In particular, derive and evaluate

\[
\Delta\ln \dot{\omega}_{\mathrm{NO}}
\simeq
\left(\frac{\partial\ln \dot{\omega}_{\mathrm{NO}}}{\partial T}\right)
\Delta T.
\]

Explain the conversion from rate sensitivity to emission-index sensitivity, including finite changes and nonthermal contributions. Present the frozen-network calculation alongside the analytical estimate, clarify the vapor reference state and neglected latent heat, and soften the attribution in the abstract and conclusion.

### 8. The principal experimental result needs a clearer statistical definition

**Location** — Section 5.1 and Figures 3–4. *“Separate fits with their unique offset for each test day give concave response.”*

**Severity — Must fix**

The manuscript reports a 29% raw increase, a 42% day-adjusted level increase, a 44–48% nonlinear-fit increase, and a 68–70% linear-fit increase for nominally the same temperature interval. These values can coexist, but the distinction between the estimands is central to the paper, particularly because only four matched-band observations occur at the upper temperature level and two sweep days supply 61 of 92 cases. The evidence for flattening is convincing qualitatively, whereas its precise magnitude and location are less certain.

**Required — Analysis and text.** Provide the regression equations, normalization at 366 K, fitting weights, actual temperature coverage by day, and the procedure used to remove day offsets. Present the competing estimates in a compact table with confidence intervals and an objective basis for selecting the primary response. Address temporal correlation during continuous sweeps, sensitivity to removing either sweep day, and whether increasing sweep direction can be separated from time-dependent drift. Explain the negative day-adjusted CO value visible in Figure 3.

### 9. The lean-CO argument is conditional and is presented too strongly as an experimental conclusion

**Location** — Section 5.3, *“What the Data Alone Show.”* Also, *“A second change is needed, namely more complete burnout.”*

**Severity — Must fix**

The proposed maximum reduction of \(f\) is useful under the stated uniform-diversion assumptions, but it depends on an extrapolated model parameter and a sensible-heat correction derived predominantly outside the lean population. The three directly paired measurements come from one day, while the two-mode network predicts approximately **+59%** CO against the observed **−35 to −45%**. This failure is particularly informative because it challenges the coupled emissions mechanism even when the NOₓ response improves.

**Required — Analysis and text.** Separate the measured lean-CO response from the model-dependent interpretation. Show the paired measurements and uncertainties, derive the residual reduction explicitly using

\[
R_{\mathrm{remaining}}
=1-\frac{EI_{\mathrm{CO,hot}}/EI_{\mathrm{CO,cold}}}
{R_{\mathrm{sensible}}},
\]

and propagate uncertainties in the observed ratio, sensible-heat factor, \(f\), and the main-stream contribution to total CO. Evaluate preferential diversion of CO-rich fuel and enhanced oxidation of surrounding gas as alternatives. Give the wrong-sign network prediction substantially greater prominence.

### 10. Fuel comparisons require stronger qualification and traceable fuel properties

**Location** — Sections 2.2, 3.1 and 5.4, Table 1. *“HEFA-SPK and GS190 differ from Jet A only within the measurement uncertainty.”*

**Severity — Must fix**

The HEFA-SPK and GS190 temperature slopes rest on three days each, and the GS190 slope is evaluated over a different equivalence-ratio interval from the primary Jet A result. The HEFA-SPK slope ordering reverses after flag removal, and the HEFA-SPK CO estimate is 16% above Jet A. The available evidence establishes limited resolution of fuel differences, but does not establish practical equivalence.

The fuel-property documentation also needs attention. Table 1 reports reference properties that differ from the implemented reduction inputs, and footnote \(a\), describing a weight percentage, is attached to the GS190 heating value in MJ/kg.

**Required — Data and analysis.** Provide measured or certificate-derived properties, source, batch applicability, uncertainty and actual reduction value for each fuel. Explain the paraffinic-fuel H/C values, Jet A surrogate molar mass, heating-value discrepancies, and the apparently different equivalence-ratio sensitivities reported in the text and table. Report same-era, common-operating-range fuel contrasts with confidence intervals and state the magnitude of fuel effects that the experiment could reasonably exclude. Clearly distinguish GS190 as a paraffinic solvent from the HEFA-SPK aviation fuel component.

### 11. The pressure exponent is an apparent exponent under coupled operating changes

**Location** — Section 5.5 and Figure 6. *“The higher \(T_3\) is worth 0.06–0.11 in \(n\) and acts one-sided.”*

**Severity — Should fix**

The measured Jet A exponent of 0.57 is based on nine comparisons over two days and two injector configurations, with systematically higher inlet temperature at the higher pressure. The estimated contribution of inlet temperature is comparable to the reported uncertainty and would materially affect the comparison with the network exponent of 0.29. The proposed opposite temperature dependence of the exponent for pocket and post-flame NO formation is an interesting hypothesis requiring further support.

**Required — Analysis and data.** Supply the matched conditions and actual pressure ratios, indicate whether low-pressure partners are reused, and report exponents separately by day and injector configuration. Show the derivation of the \(T_3\) correction and distinguish formal uncertainty, configuration variability and one-sided bias. Compare experiment and model using the same matched cases and operating changes, and substantiate or qualify the proposed mechanism-discrimination criterion.

### 12. The novelty should be established more sharply relative to the programme's earlier findings

**Location** — Section 1. *“A 2023 presentation reported NOₓ up to 72% higher between 366 and 589 K.”*

**Severity — Should fix**

The earlier programme report and presentation appear to have already identified the heating effect, its flattening, a dominant main-circuit contribution and the near-stoichiometric-pocket hypothesis. The present paper's valuable additions appear to be the expanded database, quantitative treatment of day effects, alternative-fuel comparisons and explicit testing of that hypothesis against a reactor network. The introduction should establish these contributions more directly and avoid implying that a single research combustor determines the emissions penalty of a fuel-cooled engine generally.

**Required — Text and data.** State which measurements are new, which appeared previously, how the earlier 72% result relates to the present estimates, and what the current modelling establishes beyond the original hypothesis. Explain the relevance of the nitrogen-film-cooled rig to practical combustors. The existing programme references provide a suitable starting point for this clarification.

### 13. The abstract, tables and conclusion require a consistent account of the results

**Location** — Abstract, Sections 5.6–5.7 and 6, Tables 4–6. *“The baseline does not manage to reproduce and of the rise.”*

**Severity — Should fix**

Several statements conflict with the numerical material or omit qualifications that materially change their meaning. In particular, the baseline reproduces 8% of the main-only rise, and two-mode NOₓ levels are explicitly reported despite the statement that they are not reported. The distinction between the full-range linear slope, nonlinear endpoint change, four-point main-only slope, and two-case zone budget is insufficiently maintained.

**Required — Text and table revisions.** Reconcile the following items throughout the manuscript.

| Item | Required clarification |
|---|---|
| Jet A heating response | Distinguish the 44–48% nonlinear endpoint rise from the 0.041 g kg⁻¹ K⁻¹ linear slope. |
| Main-only experiment | State GS190, four points, one day, above 427 K, with an 8% baseline recovery. |
| Near-stoichiometric share | Identify 11–13% as conditional on selected model variants and acknowledge the 3% alternative. |
| Zone contribution | Identify approximately 2 g/kg as a result from the selected budget cases. |
| Lean CO | Report the positive two-mode prediction alongside the observed decrease. |
| Pressure | Use “apparent” and “uncorrected for inlet-temperature change” consistently. |
| Fuel comparison | Use “no statistically resolved difference” consistently. |

Also reconcile the 224 pilot-and-main cases in Table 2 with the 204 near 1 MPa and 16 near 2 MPa, identifying the remaining four cases and their disposition.

### 14. The manuscript requires substantial language editing

**Location** — Throughout, particularly Sections 3.1, 4.2, 5.1, 5.7 and 6.

**Severity — Should fix**

Several grammatical errors and incomplete sentences survive in technically important passages, including the conclusion. These materially reduce readability and occasionally obscure whether the authors are describing a measured result, a model prediction or a proposed interpretation.

**Required — Text.** A thorough technical proofread is necessary. Examples visible to a reviewer include the following.

| Location | Submitted wording | Suggested correction |
|---|---|---|
| §2.1 | “ranged between 713 to 786 K” | “ranged from 713 to 786 K” |
| §2.2 | “The residence time ... is kept short ... and heated” | Separate the residence-time and heated-line descriptions. |
| §2.3 | “about ≈10 m” | “approximately 10 m” |
| §3.1 | “O₂ senors” | “O₂ sensors” |
| §4.1 | “and entrains, the fraction” | “and entrains the fraction” |
| §4.2 | “softplus funtion” | “softplus function” |
| §5.1 | “CThe day-adjusted” | “The day-adjusted” |
| §5.1 | “over the fuel temperatures range” | “over the fuel-temperature range” |
| §5.7 | “the shared pilot channel seem to be too strong” | “the shared pilot channel appears too strong” |
| §5.7 | “grows marginaly” | “grows marginally” |
| §5.7 | “falls detectably(Table” | “falls detectably (Table” |
| §5.7 | “That implies that, the two fits” | “This implies that the two fits” |
| §5.7 | “other specially resolved fuel methods” | “other spatially resolved fuel diagnostics” |
| §5.7 | “but only from the reported from the baseline network” | Rewrite the sentence and reconcile it with Table 4. |
| §6 | “heavily depended on” | “strongly dependent on” |
| §6 | “does not manage to reproduce and of the rise” | “reproduces only 8% of the measured rise” |
| §6 | “fuel heating composes part of the main fuel burn near stoichiometric” | “fuel heating causes a fraction of the main fuel to burn near stoichiometric conditions” |

The manuscript should also adopt consistent spelling for *modeling/modelling*, *vapor/vapour*, *Jet A/Jet-A*, and *fueled/fuelled*.

### 15. Conference formatting and submission fields require correction

**Location** — Abstract and conference header. *“June 20–25, 2027.”*

**Severity — Must fix**

The abstract exceeds the 200-word maximum specified in the manuscript template and the current [ASME Elements of a Paper guidelines](https://www.asme.org/publications-submissions/proceedings/author-guidelines/elements-of-a-paper). I count approximately 216 words when standalone mathematical symbols are excluded. The official [ASME Turbo Expo 2027 conference listing](https://event.asme.org/Turbo-Expo) gives June 21–25, 2027, in Calgary, Canada.

**Required — Text and formatting.** Reduce the abstract to approximately 180–195 words, prioritizing the experimental result, its uncertainty and the conditional mechanism finding. Correct the conference date against the official proceedings header and verify the assigned paper number, conference acronym, affiliation format and use of the `nofoot` class option against the final GT2027 author instructions. The assigned paper number and conference-specific proceedings header could not be independently verified from the public listing.

---

## Overall assessment

The experimental portion of this paper has considerable value for the Combustion, Fuels and Emissions community. The nonlinear response to fuel heating, the main-circuit experiment, and the simultaneous CO response are sufficiently interesting to justify publication independently of whether a particular reactor-network explanation succeeds.

The modelling component would be scientifically stronger if presented as a discrimination exercise between competing explanations. In particular, the inability of the proposed mechanism to recover the steepest part of the temperature response, reproduce the measured pressure dependence, and predict even the direction of the lean-CO change constitutes an important result in its own right.

I would support reconsideration following major revision. I do not consider a new experimental campaign essential for publication, provided the authors adequately characterize the existing measurements and restrict their physical conclusions to what those measurements and the completed calculations support.

---

# TOP 5

| Rank | Priority revision | Why it matters |
|---|---|---|
| **1** | Complete the corrected-wall-area calibration and repeat the principal predictions. | The quantitative modelling conclusions currently rest on a known implementation error. |
| **2** | Perform a controlled mechanism comparison with identical pilot treatment, recirculation freedom, grid and populations. | The incremental contribution of near-stoichiometric burning is currently confounded. |
| **3** | Establish sampling representativeness, analyzer uncertainty and the consequences of the carbon-closure step. | These determine the credibility of the measurements and fuel comparisons. |
| **4** | Quantify calibration uncertainty through paired day-level refitting and clarify the experimental response estimators. | The reported precision of the mechanism gain exceeds what the present analysis establishes. |
| **5** | Reframe the sensible-heat partition and lean-CO argument as conditional mechanism tests. | The strongest defensible contribution is the measured emissions response and the constraints it places on possible explanations. |