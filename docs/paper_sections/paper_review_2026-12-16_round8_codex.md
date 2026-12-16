# Independent technical review — GT2027-203162

**Paper:** *Effect of Fuel Type and Temperature on Emissions in High-Pressure Swirl-Stabilized Flames*

| Recommendation | Verdict |
|---|---|
| ASME Turbo Expo 2027 | **Major revision** |
| Journal of Engineering for Gas Turbines and Power | **Not ready for direct journal publication** |
| Scientific potential | High |
| Confidence in the principal experimental finding | High |
| Confidence in the proposed physical mechanism | Low |
| Confidence in quantitative differences between fuels | Low |

I read the complete 967-line manuscript, including all six appendices, A–F. I independently checked the principal arithmetic, reproduced the sensible-enthalpy calculation in Cantera, and checked selected literature claims against external sources. The figures, bibliography database, experimental records and network implementation were unavailable. Consequently, I cannot independently validate the plotted data, fitted parameters or experimental reductions themselves.

No files were modified.

# 1. Conference recommendation

## Major revision

I would recommend retaining this paper in the conference review process. I would not recommend accepting the present manuscript without another substantive technical revision.

There is a fundamentally publishable experimental result here. The combination of elevated pressure, realistic injector architecture, independently heated fuel circuits, multiple fuels and measured gaseous emissions makes this a worthwhile contribution to the Combustion, Fuels and Emissions track.

My principal concern is that **the manuscript has accumulated substantially more quantitative claims than its experimental design and model can independently support.** The authors are unusually candid about limitations, which I appreciate. However, acknowledging a limitation does not resolve its consequences for the conclusions.

The strongest paper contained within this manuscript concerns the measured response of emissions to fuel heating, its nonlinear character, and the inability of a conventional reactor network to reproduce that response. I would organize the paper around that finding.

## Strengths

1. **A valuable experimental database.** The 262 cases spanning 21 test days, three fuels, two operating modes and several pressure conditions constitute a substantial body of work. The continuous temperature sweeps are particularly valuable.

2. **A convincing first-order experimental result.** The Jet A NOₓ temperature dependence survives the removal of flagged cases, exclusion of particular campaigns, changes in weighting and inclusion of day-specific intercepts. That is much stronger evidence than a simple pooled regression.

3. **The circuit-isolation experiment.** The GS190 main-only series is arguably the most scientifically interesting experimental subset in the paper. It provides leverage on an otherwise strongly confounded physical question.

4. **The treatment of the nitrogen wall film.** Recognizing that the film affects both the emissions reduction and downstream chemistry is important. The distinction between carbon-balance and metered emission indices is valuable.

5. **An honest regression benchmark.** Showing that a simple regression competes with a substantially more complex reactor network is excellent scientific practice. The authors successfully establish why predictive accuracy alone cannot justify the network.

6. **Serious engagement with negative results.** The lean-branch failure, pressure-exponent failure, pilot-only CO failure and parameter non-identifiability are potentially valuable scientific findings.

7. **Appropriate restraint concerning differences between fuels.** The revised manuscript largely resists interpreting unresolved inter-campaign differences as intrinsic fuel effects.

## Weaknesses ranked by severity

### 1. The experimental uncertainty budget is insufficiently established

**Severity — Critical**

The present uncertainty assessment contains several assumed values presented with the appearance of experimentally established uncertainties.

The principal examples are:

- NO and CO gain uncertainties of 5%.
- NO₂ gain uncertainty of 10%.
- Sampling uncertainty of 2%.
- Within-campaign equivalence-ratio uncertainty of 3%.
- Temperature-response linearity uncertainty of 0.002 g/kg/K.
- Pressure-exponent linearity uncertainty of 0.03.

I cannot reconstruct these numbers from the manuscript.

More importantly, there are no recorded span checks of the three principal pollutant channels. The December 2026 CO₂ and O₂ checks do not establish the accuracy of NO, NO₂ or CO over six years of testing.

The observed approximately 4.6% carbon-closure shift is substantial. It remains unexplained. The paper identifies a fuel-to-air metering error as a plausible explanation, but the evidence does not uniquely isolate that cause.

There is also a logical inconsistency concerning analyzer gain. If

\[
EI_{\mathrm{meas}}=g\,EI_{\mathrm{true}},
\]

then

\[
\frac{dEI_{\mathrm{meas}}}{dT_f}
=g\frac{dEI_{\mathrm{true}}}{dT_f}.
\]

An absolute emission-index slope carries the gain uncertainty. A logarithmic slope or within-campaign ratio cancels a constant gain.

**Required revision**

- Separate measured uncertainty, manufacturer specifications and assumed sensitivity bounds.
- Provide an instrument-level uncertainty budget for fuel flow, air flow, fuel temperature and gas analysis.
- Perform the planned pollutant span checks if possible, including representative concentrations and preferably the sampling train.
- Establish what conclusions survive plausible concentration-dependent errors.
- Report absolute and relative slopes separately.
- Retain the closure shift as an unresolved systematic unless additional evidence identifies its cause.

I believe the principal Jet A trend will survive this revision. The precise magnitudes and comparisons between fuels require greater caution.

### 2. The reactor-network results are presented before the model is technically finished

**Severity — Critical**

The manuscript explicitly reports:

- A factor-of-2.54 error in configured heat-transfer areas.
- A final recalibration that has yet to be performed.
- An incomplete parameter profile.
- Failure of the predetermined multistart convergence criterion.
- Screening conducted on a previous network formulation.
- Missing results for the proposed heat-loss sensitivity study.
- Geometry awaiting verification.

These are legitimate steps in model development. They should be completed before submitting the final scientific argument.

The heat-transfer issue deserves particular attention. The implemented coefficient effectively represents approximately 79 W/m²/K, compared with the original estimate of 166 W/m²/K. Given the strong emphasis on CO freezing and post-flame thermal history, I cannot accept the claim that this difference is immaterial without calculations on the final network.

**Required revision**

Correct the geometry, recalibrate both networks, finish the profile calculations, and report how the correction changes the principal quantities of interest:

- NOₓ temperature slope.
- CO temperature slope.
- Fitted near-stoichiometric fraction.
- Zone budgets.
- Pressure exponent.
- Hold-out errors.

If these corrections leave the findings unchanged, this becomes a strength of the paper.

### 3. The model cannot uniquely identify the proposed mechanism

**Severity — Major**

The near-stoichiometric main-fuel component is physically plausible. The present evidence demonstrates that this modification improves one aspect of the network's response.

Several observations prevent a stronger interpretation:

- The fitted hot unmixedness is unidentified.
- Fixing that unmixedness at its baseline value reduces the fitted hot-fuel fraction from approximately 11% to 3%.
- Under that constraint, slope recovery falls to approximately 35%.
- The fitted change simultaneously modifies pilot combustion.
- The pilot-side temperature response is already excessive.
- The main-only experiment cannot distinguish changes in mixture distribution from changes in flame anchoring, recirculation or dynamics.
- The lean, hot branch remains poorly reproduced.

The most damaging result for the mechanistic interpretation is the sensitivity to the shared pilot/main unmixedness parameter. The model has been given the freedom to change two separate combustion processes through one fitted quantity.

**Required revision**

At minimum, compare the proposed formulation with a network having independently prescribed or fitted pilot and main unmixedness. Provide a sensitivity analysis in which the pilot distribution is held fixed while the main distribution changes.

State the conclusion in terms of the ability of a proposed representation to reproduce observations. The experiments do not determine that 11% of the main fuel actually burns near stoichiometric.

### 4. The claimed sensible-heat contribution is stronger than the derivation permits

**Severity — Major**

I independently reproduced Appendix F using Cantera 3.0.1, GRI-Mech 3.0 thermochemistry, a CH₁.₈₉ fuel composition, the reported net heating value, dry air approximated by O₂ + 3.76N₂, and constant-pressure equilibrium at 1 MPa.

My results for heating from 366 to 589 K are:

| Quantity | Manuscript | Independent calculation |
|---|---:|---:|
| Stoichiometric temperature increase | 12–16 K | 12.2–15.8 K |
| Stoichiometric thermal-NO rate increase | 15–19% | 14.7–19.3% |
| Lean temperature increase, \(\phi=0.5\) | 11–14 K | 10.7–13.9 K |
| Lean thermal-NO rate increase | 22–29% | 22.1–29.5% |
| \(d\ln w/dT\) at 2400 K | 0.0129 K⁻¹ | 0.01288 K⁻¹ |
| \(d\ln w/dT\) at 2500 K | 0.0118 K⁻¹ | 0.01177 K⁻¹ |

**The numerical calculation is sound.** This is a worthwhile addition to the paper.

The interpretation is less secure. Appendix F computes a local thermal-NO formation-rate response under equilibrium assumptions. The measurement is an integrated exhaust emission index containing contributions from multiple temperatures, residence times and chemical pathways.

In general,

\[
EI_{\mathrm{NO_x}}\propto
\frac{1}{\dot m_f}
\int_V \dot\omega_{\mathrm{NO_x}}\,dV.
\]

A change in one representative local reaction rate cannot directly establish the fractional contribution to that integral.

The assumption that hot-gas volume and residence time remain fixed is especially questionable when fuel heating is already known to change the flame structure.

I would accept the following conclusion:

> Under fixed mixing and residence-time assumptions, the estimated sensible-enthalpy effect produces a substantially smaller thermal-NO response than the measured NOₓ increase.

I would remove the unconditional statement that sensible heat **accounts for one fifth to two fifths** of the measured increase. Retain the numerical comparison as an illustrative conditional estimate.

### 5. Model validation and parameter uncertainty are overstated

**Severity — Major**

The proposed model improvement is not fully independent of the calibration process.

- Thirty-four Jet A slope cases are calibration cases.
- The pilot-only results informed the decision to hold \(r_m\) fixed.
- The lean cutoff was selected after observing earlier model failures.
- The paired day bootstrap holds both fitted models fixed.
- The two-mode network inherits a parameter estimated on the same calibration observations.
- The parameter profile assumes independent cases despite acknowledged day clustering.

The bootstrap result establishes that two fixed model predictions differ consistently over resampled observations. It does not establish that the improvement would survive recalibration on independently sampled experimental days.

Furthermore, the objective is a Huber loss with an assumed model-discrepancy scale of 0.2. Treating changes in that objective as conventional \(\Delta\chi^2\) confidence limits requires statistical justification.

**Required revision**

Either conduct a grouped refitting exercise, preferably leave-one-day-out or a day-cluster bootstrap, or describe the reported bands explicitly as conditional objective-function sensitivities and remove formal significance language.

### 6. The pressure exponent is useful but overinterpreted

**Severity — Major**

The pressure result is interesting and deserves inclusion.

The experiment establishes an **effective pressure dependence under the tested operating conditions**. It does not isolate a fundamental pressure exponent of the combustion chemistry.

The 10–20 K increase in inlet temperature alone could explain 0.05–0.10 of the exponent according to the manuscript's own regression. Other confounds include partner reuse, injector differences and one comparison spanning different campaigns.

The conclusion that the measured exponent requires a finite hot post-flame region is excessively deterministic.

**Required revision**

- Report the uncorrected and corrected pair estimates together.
- Give the same-day, same-configuration result separately.
- Remove the cross-configuration pair as a sensitivity case.
- Supply the fitted exponent of a network with a finite mixing region before attributing the discrepancy to that element.
- Present the proposed 366 K pressure experiment as a discriminating hypothesis, with the assumptions required for the predicted direction.

### 7. The manuscript is too diffuse

**Severity — Moderate**

The source contains approximately 19,300 whitespace-delimited words, including LaTeX commands. There are effectively three papers here:

1. An experimental emissions study.
2. A sampling and carbon-closure investigation.
3. A reactor-network development and mechanism investigation.

Several limitations are repeated in the Introduction, Methods, Results, tables, Conclusion and appendices.

I would substantially shorten the manuscript, especially the model-development history and repeated discussion of what individual percentages represent.

The abstract alone contains too many competing numerical results for a reader to retain.

---

# 2. Suitability for direct journal publication

## Recommendation — No, in its present form

The subject is appropriate for the *Journal of Engineering for Gas Turbines and Power*. The experimental database and central research question are strong enough to support an eventual journal contribution.

The principal obstacle is the gap between the precision of the conclusions and the independence of the underlying evidence.

### Journal-level strengths

- Scientifically and practically important connection between aircraft thermal management and combustor emissions.
- Unusual combination of fuel temperature, pressure, injector staging and fuel composition.
- Potential to connect emissions measurements with prior optical investigations on the same injector.
- A potentially useful contribution concerning film-induced CO quenching.
- A model that exposes deficiencies in conventional reactor-network representations.

### Journal-level deficiencies

| Area | Present limitation | Journal-level expectation |
|---|---|---|
| Experimental traceability | Missing pollutant span history and unresolved closure shift | Quantified calibration and sampling uncertainties |
| Fuel comparison | Fuel and campaign effects confounded | Contemporaneous, matched fuel comparisons or substantially narrower claims |
| Mechanism | Several plausible explanations fit the observations | Independent evidence discriminating between mechanisms |
| Model validation | Partial calibration overlap and conditional uncertainty | Grouped out-of-sample validation |
| Heat transfer | Known configuration error | Corrected and verified thermal model |
| Reactor topology | Shared pilot/main unmixedness | Explicit comparison of alternative representations |
| Chemistry | Jet A surrogate used for every fuel | Fuel-specific representations or a demonstrated sensitivity bound |
| Reproducibility | Essential model settings absent | Complete equations, parameters, mechanism definition and case-selection procedure |

## What I would do for the journal version

### A. Perform a small, decisive experimental campaign

I would prioritize identifying the fuel-temperature mechanism over adding more operating points to the existing database.

A useful minimum design would include:

| Variable | Proposed levels |
|---|---|
| Fuel | Jet A and HEFA-SPK |
| Pressure | 1 and 2 MPa |
| Global equivalence ratio | Approximately 0.39 and 0.49 |
| Fuel temperature | 366, approximately 430–450, and 589 K |
| Heating configuration | Pilot only heated, main only heated, both heated |
| Replication | Independent test days with repeated reference conditions |

The most valuable subset is the independently heated circuit experiment at the lower temperature range, where the largest NOₓ response occurs.

The existing GS190 experiment identifies a main-side effect in the upper range. It leaves the larger low-temperature response unresolved.

### B. Add one independent spatial diagnostic

Fuel PLIF, spatial NO measurements, or simultaneous flame-position and velocity measurements would substantially strengthen the physical argument.

This is particularly pertinent because the [ASCENT Project 067 2025 Annual Report](https://s3.wp.wsu.edu/uploads/sites/2479/2026/04/ASCENT-Project-067-2025-Annual-Report.pdf#page=10) already describes development of high-speed NO-PLIF capability and plans to apply it alongside PIV.

A spatial diagnostic directly connected to the proposed model zones would provide a much stronger journal contribution than further optimization of the existing network.

### C. Conduct model discrimination

Compare a limited set of competing hypotheses using identical calibration and evaluation cases:

1. Sensible enthalpy with fixed mixing.
2. Temperature-dependent main unmixedness.
3. Independent pilot and main unmixedness.
4. Temperature-dependent near-stoichiometric main fraction.
5. Finite-rate mixing between pilot and main products.

The relevant question is which representation can simultaneously reproduce the temperature response, circuit-isolation response, pressure sensitivity and lean behavior.

### D. Make the database reproducible

Provide a supplementary case-level table containing operating conditions, circuit temperatures, injector configuration, dates or campaign identifiers, quality flags, pollutant measurements, both EI bases and uncertainties.

This could become a valuable reference database for future combustor-model validation.

**A journal paper is also possible without proving the spray mechanism.** In that case, I would write an experimentally focused paper with substantially improved measurement validation and treat the network as a secondary interpretive exercise.

---

# 3. Factual errors, unsupported claims and internal inconsistencies

The following audit distinguishes demonstrated inconsistencies from claims that require substantiation. Line numbers refer to `main_nocomments.tex`.

## A. Factual, mathematical and numerical issues

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Introduction, 112 | The apparent citation to 14 CFR §34.31 supports in-use engine smoke standards, rather than the stated gaseous-emissions limits. | Cite the applicable gaseous-emissions provisions, such as [14 CFR §34.23](https://www.law.cornell.edu/cfr/text/14/34.23), and distinguish engine certification from fuel approval. |
| Introduction, 119 | The broad claim that comparable SAF experiments above 1 MPa have not been found overlooks JAXA work. | Cite the [2021 JAXA review, Tables 3–4 and Fig. 10](https://www.gtsj.or.jp/journal/contents/vol49no3_journal.pdf#page=12), which reports kerosene/HEFA RQL comparisons at 1.35 MPa. Narrow novelty to the heated-fuel and injector combination. |
| Introduction, 118–119 | The literature discussion omits a particularly relevant multi-fuel heated-combustor study. | Discuss [Corporan et al., Fuel, 2023](https://doi.org/10.1016/j.fuel.2022.126993), which examined four heated fuels at lower combustor pressure. |
| Nomenclature, 92–105 | The hard-coded equation numbers for \(Z,P_0,EI_f\) appear incorrect because two numbered model equations precede Appendix A. | Use `\eqref{}` throughout. |
| Reduction, 232, 240 | Complete dilution independence is claimed before acknowledging a finite film correction. | State approximate dilution independence and derive the film correction. |
| Reduction, 240 | The claimed 0.26–0.38% film correction does not appear to cover the full stated \(\phi\) range. | Recalculate by case and mode. At nominal film flow, the first-order correction is approximately 0.54% at \(\phi=0.26\) and 0.23% at 0.61. |
| Reduction, 246–248 | “Only a CO₂ span error” can change carbon-balance EI is false. | Include pollutant gain, species-selective sampling losses, carbon-species errors and fuel-composition uncertainty. |
| Reduction, 266 | A constant gain is incorrectly said to cancel in absolute slopes. | Limit cancellation to logarithmic slopes and ratios measured with a common gain. |
| Reduction, 263 | The displayed 22.4% versus 22.1% corresponds to +1.36%, while +1.2% is reported. | Quote the unrounded readings or report approximately +1.4%. |
| Reduction, 266 | A nominal 5% positive \(\phi\) error at 0.49 with sensitivity 4.9 gives approximately +12.8% NOₓ. | Report the logarithmic change of 0.120 and distinguish the positive and negative percentage changes. |
| Model, 326–328 | The stated 7–10 standard deviations to stoichiometry is inconsistent with the fitted hot width of 0.092. | Calculate the distance for each calibration condition. At \(\phi_m=0.40\), it is 16.3 standard deviations at the hot width. |
| Model, 335–342 | The equation for \(f\) produces negative fractions below 366 K, while the text specifies a smoothed zero floor. | Write the actual regularized equation implemented in the solver. |
| Model results, 565 | A mean logarithmic bias of −0.30 is described as 30% underprediction. | Use \(100(e^{-0.30}-1)=-25.9\%\), or retain logarithmic units. |
| Model results, 568–569 | A logarithmic bias of −0.44 implies 35.6% underprediction on a geometric-mean basis. | Report approximately 36%, or identify the separate estimator giving 37%. |
| Model results, 695–698 | The displayed budget difference is \(4.8-2.3=2.5\) g/kg, while 2.6 is repeatedly quoted. | Reconcile using unrounded values and display a complete additive budget. |
| Model results, 698 | The near-stoichiometric element alone is credited with 71% recovery. The whole two-mode network produces that recovery. | The incremental improvement is \((1.71-0.20)/2.41=62.7\%\) of the measurement, before separating parameter-refitting effects. |
| Lean results, 725 | A reduction from 27 to 15 g/kg is 44.4%, while the text gives 42%. | Supply the unrounded means or correct the percentage. |
| Lean results, 725 | A slope ratio of 1.2 with a 95% interval of 0.4–2.1 does not establish that lean CO falls “at least as fast.” | State that the two rates cannot be distinguished. |
| Appendix C, 852–856 | A reactor below the defined extinction limit is said to possess a burning steady state. This contradicts the definition immediately following. | Describe the bistable region and distinguish the ignition and extinction turning points. |
| Appendix F, 956 | The kinetic prefactor is in molecule-based cgs units, while concentrations are written using the universal molar gas constant. | Use a consistent molecular or molar concentration system. The conversion cancels in the reported ratios. |
| Appendix F, 958 | The derivative omits \(d\ln x_{\mathrm{N_2}}/dT\). | Add the term or explicitly assume approximately constant nitrogen mole fraction. |
| Appendix F, 963 | “Integrating the rate” suggests a chemical residence-time integration. | Describe the calculation as a ratio of equilibrium-state forward thermal-NO rates or integration of the logarithmic temperature sensitivity. |

## B. Internal contradictions between sections

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Abstract, 76; uncertainty table, 277 | Jet A slope uncertainty is ±0.005 in the abstract and ±0.007 in the combined budget. | Report the combined uncertainty in the abstract or explicitly identify ±0.005 as the day-bootstrap component. |
| Uncertainty table, 278; Results, 463 | The break is assigned ±5 K despite a day-bootstrap interval of 409–458 K and individual breaks at 400 and 444 K. | Remove ±5 K. Report the bootstrap interval and between-day variability. |
| Abstract, 76; Results, 450 | The headline approximately 1 MPa slope includes a 2 MPa observation. | Use the 91-case, 1 MPa slope of 0.039 as the primary result and retain the pooled estimate as sensitivity. |
| Introduction, 121; Results, 442 | The Introduction promises both EI bases for each measurement, while the Results provide carbon-balance EI and summary ratios. | Provide the metered indices in supplementary data or narrow the contribution statement. |
| Experiment, 142; Reduction, 238 | The exhaust is described as effectively fully mixed, although the diagnostic cannot establish spatial mixing. | Consistently state that the sampled mean composition is compatible with the assumed global balance. |
| Reduction, 248, 261–262 | Absolute emission levels are said both to carry and to escape the metering systematic. | Distinguish uncertainty in measured carbon-balance EI from uncertainty in EI evaluated at a specified true \(\phi\). |
| Reduction, 266; Appendix B, 825–827 | Fuels are said never to share a campaign, while Jet A shares measurement eras with both alternative fuels. | Define test day, campaign, configuration and metering era explicitly. |
| Uncertainty table, 283; Results, 518 | HEFA CO ratio of 1.16 has \(\ln(1.16)=0.148\), exceeding the quoted ±0.10 budget. | Specify confidence coverage and the full same-era comparison uncertainty. Avoid saying it lies inside ±0.10. |
| Results, 455; Abstract, 76 | The three fuel slopes appear directly comparable, although GS190 uses a different equivalence-ratio interval. | Attach the respective \(\phi\) ranges to the slope comparisons. |
| Model, 330–331; Chemistry, 357 | Heating is said to affect the baseline only through \(S\), despite case-specific fuel inlet enthalpy. | Separate the direct thermodynamic response from the unmixedness-mediated response. |
| Model, 307–309; Results, 661 | A common \(S(T_{\rm fuel})\) is defined, but the main-only case is said to change only main-bank mixedness. | Specify whether each bank uses circuit temperature or the weighted mean, particularly for the main-only experiment. |
| Model, 413; Appendix C, 891–893 | Parameters are described as identified despite failed random-start convergence and an unfinished profile. | Limit identification claims to the demonstrated local minimum and complete the profile. |
| Results, 456, 607, 641, 684 | Model slope recovery is variously described over 89 and 92 Jet A cases. | Report measurement-only, common-model and calibration-overlap sample sizes consistently. |
| Hold-out table, 591; limits table, 688 | GS190 is listed as 19 cases, while two-mode CO performance uses 21. | Compare both models on identical case IDs. Report additional predictions separately. |
| Results, 607; Conclusion, 744–746 | The 31% and 57% values describe fitted slopes but are called fractions of the measured endpoint rise in the Conclusion. | Reserve 31% and 57% for slope recovery, 68% for the three-case endpoints, and 76% for level means. |
| Results, 661; Conclusion, 746 | The interval 427–603 K is described as above the knee, although the pooled knee is 449 K. | Call this the upper-temperature interval. Establish the GS190 knee separately if needed. |
| Results, 661 | Four cases are described as clean, although one is drift-flagged. | Call them four cases without the inlet-temperature step, including one drift-flagged case. |
| Results, 661, 698 | Main-only heating is said to provide the full response, although the comparison rests on only two both-heated observations on different days. | State that no additional pilot-heating contribution is resolved over this range. |
| Results, 720; Appendix D | A finite-length mixer is presented as an identified remedy, without demonstrating that it corrects the prediction. | Present it as a proposed remedy pending a model calculation. |
| Results, 723; Results, 519 | The \(\phi<0.42\) set is equated to the low-efficiency cases, although some low-efficiency observations extend to 0.48. | Give both conditional counts and distinguish the sets. |
| Results, 574; Conclusion, 763 | The regression is said to perform as well for NOₓ on every set. The two-mode network is appreciably better at 2 MPa, RMS 0.29 versus 0.42. | Specify that the comparison concerns the baseline network. |
| Conclusion, 773; Results, 617 | The baseline is said to be unable to respond to fuel heating, despite reproducing approximately 31% of the slope. | State that it fails to reproduce the full magnitude of the response. |
| Appendix C, 877; Introduction, 116 | The origin of the near-stoichiometric hypothesis is attributed differently. | Distinguish the original McDonald observations from the explicit 2022 program hypothesis. |

## C. Unsupported quantitative values and physical claims

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Fuel properties, 148–174 | The Jet A molecular mass is described both as a legacy value and an NJFCP reference-fuel assumption. | Identify the actual source and explain why it represents this fuel lot, or omit the unused quantity. |
| Fuel properties, 174 | The ±0.04 H/C uncertainty is not derived. D3343 applicability to neat paraffinic fuels is also unclear. | Provide the uncertainty calculation and qualify extrapolation beyond the fuel classes represented in [ASTM D3343](https://store.astm.org/d3343-22.html). |
| Fuel heating, 177 | The assertion that short residence time prevents decomposition lacks actual residence times or decomposition estimates. | Report the maximum heater-to-injector residence time and estimated decomposition under the hottest conditions. |
| Diagnostics, 181–188 | Probe positions, sampling weights, extraction flow and vessel setpoint are missing. | Document the complete train and sampling distribution, including relevant operating pressures. |
| Diagnostics, 181 | Sampling is stated to follow SAE ARP1256 without defining the scope of compliance. | Identify the applicable revision, procedures followed and departures from the recommended practice. |
| Reduction, 236 | The 96 Jet A cases used for the principal film-composition check are unexplained. | State the selection criteria and explain why the other Jet A cases are excluded. |
| Reduction, 236–238 | The CO₂ ratio alone cannot demonstrate that the diluent is oxygen-free. | Establish nitrogen composition from the supply system and use the gas measurements as corroboration. |
| Reduction, 254 | Same-day replicate matching does not explicitly require identical injector configuration, fuel and inlet temperature. | State all matching criteria and provide group sizes. |
| Reduction, 266–285 | Several assumed uncertainty terms and combined values have no derivation. | Provide the individual sources, distributions, correlations and combination rule. |
| Model structure, 310 | The exact pilot air fraction 0.1362 lacks a documented determination method. | Explain its origin and provide a realistic operating-condition uncertainty. |
| Model structure, 319–321 | The 1430 K, 9 ms and order-of-magnitude CO discrepancy are unsupported by a tabulated calculation. | Show a representative film-on/film-off comparison with temperature and CO histories. |
| Chemistry, 357 | Latent heat of 250–300 kJ/kg and resulting 15 K temperature effect lack a fuel-specific source or calculation. | Cite temperature-dependent fuel properties and calculate the enthalpy difference consistently. |
| Inputs, 364–375 | Ranges are supplied for \(b,r_p\), flame volume and wall temperatures, but the actual nominal settings are missing. | Provide a complete model-input table including the chosen values. |
| Inputs, 374–375 | The pipe-flow coefficient of 166 W/m²/K has no correlation, property evaluation or Reynolds number. | Show the heat-transfer estimate and its uncertainty. |
| Inputs, 376–377 | Coolant heat showing no trend is used to exclude a heating-dependent heat-loss effect. | Supply the measurements, slope uncertainty and sensitivity to local redistribution of heat loss. |
| Results, 463 | The claimed 100–190 K margin below saturation is inferred from atmospheric distillation data. | Use pressure-dependent phase equilibrium for a representative fuel mixture and actual injector pressures. |
| Results, 511, 519 | Combustion efficiencies to 0.01 percentage point are reported without a reduction equation. | Provide the efficiency expression, heating values, included species and uncertainty. |
| Results, 516 | Linear NOₓ dependence across all nine groups is inconsistent with earlier evidence of a high-\(\phi\) downturn on this rig. | Reconcile the changed reduction and case selection with the [2023 ASCENT report, Fig. 5](https://s3.wp.wsu.edu/uploads/sites/2479/2024/04/ASCENT-Project-067-2023-Annual-Report.pdf#page=6). |
| Pressure, 535 | Constant \(\dot m/P\) does not strictly hold reference velocity constant when inlet temperature changes. | Evaluate \(\dot m RT/(PA)\) and report actual velocity variation. |
| Pressure, 535 | Two pressure levels do not establish whether CO follows a power law. | Report the observed effective exponents and their variability. |
| Model results, 600–602 | The approximately 25% prompt contribution and dominance of thermal NO lack a defined pathway-analysis method. | State reaction classification, integration procedure and sensitivity to mechanism selection. |
| Model results, 638 | The 60% plausibility threshold has no physical derivation. | Remove it or establish a bound using injector mixing or spray measurements. |
| Model results, 657 | The remaining 478 K bias is uniquely attributed to saturation of the temperature response. | Compare linear and saturating models before assigning causality. |
| Model results, 698 | The 35–85% recovery range appears to extrapolate the \(\kappa_d\) profile without documenting network reevaluation. | Evaluate the corresponding profile solutions directly or label it a linear estimate. |
| Appendix A, 797 | The assumed sample transit time and absence of a need for recropping are unverified. | Derive transit time from the pressure, flow and internal volumes or measure the step response. |
| Appendix A, 814 | The ambient CO₂ concentration of 412 ppm is fixed across six years without justification. | Identify the assumption and quantify sensitivity to plausible inlet concentrations. |
| Appendix A, 814–818 | FTIR-to-FID-equivalent hydrocarbon conversion and the condensed-water correction are unspecified. | Provide response coefficients, carbon-number weighting and correction equations. |
| Appendix B, 829–833 | Similar certificates and matching output columns do not exclude changes of fuel lot or FTIR calibration recipe. | Replace exclusion language with evidence against those explanations. |
| Appendix C, 910 | Elemental mass closure is treated as a direct numerical uncertainty on predicted emissions. | Demonstrate species-level convergence under tighter tolerances and grid refinement. |
| Appendix E, 937 | Isolated-reactor exponents of 0.14–0.17 and 0.26–0.30 lack sufficient conditions for reproduction. | Supply residence time, inlet state, pressure interval, mechanism and reactor configuration. |
| Appendix F, 952–965 | Fuel heat capacities, super-equilibrium oxygen sensitivity and subcooled-liquid assumptions lack supporting evidence. | Cite the property and kinetics sources and present these as conditional assumptions. |

## D. Over-specified numbers and editorial issues

| Section | Problem | Suggested revision |
|---|---|---|
| Abstract | Too many numerical results, several conditional on different case sets. | Retain the principal measured response, CO response, pressure scaling and one model finding. |
| Fuel table | HEFA and GS190 H/C values have more precision than the demonstrated fuel characterization supports. | Use approximately 2.16 and 2.15 in the discussion. Retain calculation precision in supplementary data if required. |
| Combustor | Nominal dimensions are given to 0.1 mm while awaiting drawing verification. | Verify the dimensions or remove unsupported precision. |
| Model inputs | A volume of 4.681 L suggests greater accuracy than the current geometry verification supports. | Use approximately 4.68 L after verification. |
| Reduction | Agreement to \(2\times10^{-14}\) establishes software equivalence, with little relevance to measurement accuracy. | Describe agreement to floating-point precision. |
| Model parameters | \(0.036\pm0.037\) for a bounded, unidentified parameter is potentially misleading. | Report the sensitivity range and lack of identification. |
| Results | The 449 K breakpoint is more precise than the reported uncertainty warrants. | Use approximately 450 K except in the fit table. |
| Circuit isolation | A slope of \(0.0136\pm0.0008\) based on four observations risks suggesting experimental accuracy. | Identify this explicitly as conditional fit precision and give a rounded estimate in the discussion. |
| Numerical closure | A mass error of \(5\times10^{-16}\) is unnecessary in the main scientific narrative. | Retain a concise convergence-verification statement. |
| Throughout | \(P_3\) is defined in the nomenclature, while \(P_4\) is used extensively without definition. | Define both pressure stations and explain the choice for the pressure exponent. |
| Throughout | \(f\) represents the near-stoichiometric share and later the fuel-air ratio. | Use separate symbols. |
| Throughout | The words “clean,” “fix,” “the data choose,” and “the injector does not know which fuel it carries” are imprecise or overly conversational. | Replace with explicit experimental or modeling descriptions. |
| Lines 144, 184, 375, 418, 778, 893 | The manuscript contains unfinished work and placeholders. | Resolve every outstanding item before submission. |
| Appendix C, 872, 876 | Source comments indicate unresolved bibliography entries. | Verify and complete the Fletcher–Heywood and Ballal–Lefebvre references. |

---

# 4. What this paper makes me think of

## 4.1 The most interesting result may be the nonlinear temperature response

The observation that the temperature sensitivity weakens substantially around 400–450 K deserves greater prominence.

A continuously increasing fuel enthalpy produces a comparatively smooth thermodynamic response. A marked reduction in measured sensitivity suggests that another process is approaching saturation.

Several candidates are plausible:

- Completion of most droplet evaporation before a particular mixing location.
- A change in spray penetration relative to the recirculation zone.
- A transition in pilot–main flame interaction.
- Progressive suppression of a combustion instability.
- A decreasing sensitivity of atomization to further fuel-property changes.

The variation of the apparent breakpoint between days, approximately 400 versus 444 K, is scientifically interesting. It may contain information about the controlling process.

I would investigate whether a dimensionless spray, evaporation or mixing parameter collapses those two curves better than fuel temperature alone.

## 4.2 The lean branch may contain the strongest evidence against the proposed mechanism

Consider the observed and calculated responses at \(\phi=0.35\)–0.40.

| | Cold EI NOₓ | Hot EI NOₓ | Change |
|---|---:|---:|---:|
| Measurement | 8.2 | 12.6 | +4.4 |
| Baseline network | 7.0 | 5.9 | −1.1 |
| Two-mode network | 7.1 | 7.4 | +0.3 |

All values are in g/kg.

The proposed additional component recovers only about 7% of the measured lean-group increase on these displayed means.

That is striking. The same model modification that substantially improves the nominal operating point almost completely fails at the lean end.

The available lean cases differ in operating conditions and days, so this remains a provisional observation. Nevertheless, I would make the lean regime a principal target of the next experiment.

It may reveal that fuel heating changes the fraction of the main spray participating in combustion, the location of combustion, or the interaction of pilot products with the main spray.

## 4.3 The pilot air split may be more important than the fitted spray parameter

The nominal pilot equivalence ratio is approximately

\[
\phi_p=\phi_{\mathrm{global}}\frac{0.30}{0.1362}.
\]

This gives:

| Global \(\phi\) | Estimated pilot \(\phi\) |
|---:|---:|
| 0.35 | 0.77 |
| 0.40 | 0.88 |
| 0.45 | 0.99 |
| 0.49 | 1.08 |
| 0.55 | 1.21 |

The apparent transition in measured and modeled behavior therefore occurs almost exactly where this assumed pilot air split places the pilot at stoichiometry.

At \(\phi_{\mathrm{global}}=0.49\), varying the assumed pilot air share by the manuscript's ±20% range moves the estimated pilot equivalence ratio from approximately 0.90 to 1.35.

That spans fundamentally different combustion conditions.

An independently established pilot air split could provide more mechanistic information than another round of parameter optimization.

## 4.4 The simultaneous increase in NOₓ and decrease in CO is potentially diagnostic

The manuscript mostly evaluates these observables separately.

I would investigate their joint response at matched operating conditions:

\[
\frac{d\ln EI_{\mathrm{NO_x}}}
     {d\ln EI_{\mathrm{CO}}}.
\]

Does this relationship remain similar across fuels, pressures and equivalence ratios? Does it change across the apparent temperature breakpoint?

If the NOₓ sensitivity saturates while CO continues falling, that may help distinguish a process controlling local hot-gas formation from one controlling downstream burnout.

The manuscript already reports the ingredients for this analysis.

## 4.5 The nitrogen film could support a separate scientific contribution

A nitrogen mass flow approaching half the combustion airflow is large enough to fundamentally affect the observed downstream composition.

The proposed reacting-film representation is interesting because CO becomes sensitive to the entrainment history even when the measured major-species composition agrees with a global balance.

A particularly informative experiment would vary film flow or temperature independently while holding the combustion operating point fixed.

This could establish whether:

- CO is primarily determined by flame production or downstream quenching.
- The fitted entrainment length is physically meaningful.
- The measured NO₂ fraction is sensitive to post-flame thermal history.
- The network can distinguish film effects from flame-zone effects.

This would also clarify the extent to which the emissions results transfer to engine combustors with different liner-cooling arrangements.

## 4.6 The prior program reports deserve more attention

The [2023 ASCENT presentation](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/1330-04_27_A67_FAA-HFC_ASCENTMeeting_20230427_final.pdf#page=8) already contains the main-only experiment and the large NOₓ increase. The manuscript appropriately acknowledges this.

However, that presentation also reports little observable CO response to heating for GS190. The revised paper should explicitly establish how its updated case selection, data reduction and regression treatment relate to that earlier interpretation.

Likewise, the earlier program report describes a five-hole probe distributed over 5–45% of the channel height at the channel centerline. If that remains the present configuration, the assumption of spatial representativeness deserves considerably more discussion, especially for wall-film-sensitive CO. See the [2023 ASCENT Annual Report, emissions measurements](https://s3.wp.wsu.edu/uploads/sites/2479/2024/04/ASCENT-Project-067-2023-Annual-Report.pdf#page=5).

The strongest novelty of the present manuscript lies in its expanded experimental evidence, quantitative treatment of the saturation behavior, HEFA comparison and explicit testing of the proposed mechanism.

---

# 5. Overall assessment

This is a more scientifically interesting paper than its current presentation makes apparent.

The authors have obtained a substantial and difficult experimental database. They have identified a strong fuel-heating effect that survives several meaningful robustness checks. They have also developed a model that fails in informative ways.

The manuscript becomes less convincing whenever it attempts to convert those observations into precise mechanistic allocations.

I would be favorably disposed toward a revised conference submission that establishes the following three conclusions:

1. Fuel heating substantially increases Jet A NOₓ and decreases CO under the investigated conditions, with a marked reduction in NOₓ temperature sensitivity at higher fuel temperatures.
2. A fixed-mixing sensible-enthalpy calculation substantially underestimates the measured NOₓ response.
3. Introducing a temperature-dependent hot main-fuel component improves reactor-network predictions, while independent identification of the underlying physical mechanism remains unresolved.

Those are meaningful conclusions. They are sufficient to justify publication if the measurement and modeling issues identified above are addressed.

# TOP 5 — Highest-priority revisions

| Rank | Revision | Why it matters |
|---:|---|---|
| **1** | **Establish a defensible experimental uncertainty budget and investigate the carbon-closure shift.** | Every experimental conclusion depends on measurement credibility. |
| **2** | **Correct the reactor geometry, recalibrate, complete the parameter profiles and repeat the sensitivity analysis.** | The current paper knowingly presents an unfinished model. |
| **3** | **Separate pilot and main unmixedness and test competing explanations for the NOₓ response.** | The fitted 11% near-stoichiometric fraction is presently inseparable from changes in pilot combustion. |
| **4** | **Correct the interpretation of the sensible-enthalpy calculation and distinguish slope recovery, endpoint recovery and incremental model improvement.** | The numerical calculations are largely credible. Several conclusions drawn from them exceed the available evidence. |
| **5** | **Refocus the paper around the experimental temperature response, the circuit-isolation experiment and the lean-branch discrepancy.** | These are the strongest and most scientifically productive contributions, and they provide a clear path toward a journal paper. |