# Independent reviewer report — GT2027-203162

**Paper:** *Effect of Fuel Type and Temperature on Emissions in High-Pressure Swirl-Stabilized Flames*

I read the complete 965-line manuscript, including the six appendices A–F. I independently checked the principal numerical relationships and consulted the relevant ASME guidance and earlier publications from the research program.

The directory contains the LaTeX source but no figure files, bibliography database, experimental data or model implementation. Consequently, I can assess the scientific reasoning, internal consistency, reported results and supporting literature, but cannot independently reproduce the experiments, regressions or reactor-network solutions. I have not modified any files.

## 1. Conference recommendation

### **MAJOR REVISION**

I would recommend reconsideration for ASME Turbo Expo 2027 following substantial revision. I would **not recommend acceptance in its present form**.

There is a worthwhile conference paper here. The strongest contribution is the experimental observation that heating Jet A substantially increases NOₓ while decreasing CO, with a nonlinear temperature response that survives several reasonable sensitivity tests. The reactor-network investigation adds scientific interest, particularly where it fails.

However, the manuscript contains a known model implementation error, an incomplete uncertainty analysis, unresolved inconsistencies in headline quantities, and several interpretations that exceed what the experiments and model establish.

These are substantive issues under the [Turbo Expo paper quality standards](https://asme-turboexpo.secure-platform.com/a/page/Help/author_resources/paper_quality), particularly completeness, technical development and clarity.

### Reviewer assessment

| Criterion | Assessment |
|---|---|
| Relevance to Turbo Expo | Excellent |
| Experimental contribution | Very good |
| Originality | Good |
| Scientific significance | Very good |
| Experimental validation | Fair |
| Model formulation | Interesting, incompletely validated |
| Statistical treatment | Good intentions, several important deficiencies |
| Reproducibility | Fair to poor |
| Organization and readability | Fair |
| Overall | Major revision |

### Strengths

1. **A valuable experimental database.** The combination of elevated pressure, heated liquid fuel, a practically relevant staged injector, three fuels, independently heated circuits and multiple operating modes is compelling.

2. **A significant engineering result.** An approximately 50–70% increase in NOₓ associated with fuel heating is large enough to affect the assessment of fuel-cooled thermal management systems. The accompanying CO reduction makes the result particularly interesting.

3. **Unusually transparent reporting.** The authors disclose calibration limitations, campaign differences, unsuccessful predictions, parameter non-identifiability and model-design decisions influenced by earlier results. This substantially increases my confidence in their scientific intent.

4. **A meaningful regression benchmark.** Comparing the reactor network against a simple regression is excellent practice. The admission that the network offers little predictive advantage is scientifically useful.

5. **A genuine attempt to discriminate mechanisms.** The GS190 main-only series is substantially more informative than another pooled correlation of NOₓ against fuel temperature.

6. **The treatment of the nitrogen film.** Recognizing that a nitrogen flow approaching half the combustion-air mass flow can affect both exhaust reduction and post-flame chemistry is an important contribution.

### Weaknesses ranked by severity

#### 1. The reported model contains a known implementation error

**Section 4, Inputs and Parameters, lines 370–375.**

The configured wall areas are incorrect by a factor of 2.54. Consequently, the effective heat-transfer coefficient is approximately 79 W/m²/K instead of the intended 200 W/m²/K.

This is the most straightforward reason to withhold acceptance.

The authors argue that heat loss has little influence on NOₓ. However:

- The sensitivity analysis was performed on an earlier model.
- The CO mechanism explicitly depends on film heating.
- The fitted entrainment length may compensate for the incorrect thermal boundary condition.
- Neither the corrected calibration nor the corresponding sensitivity results are presented.

The statement that the calibration *will be repeated* is inappropriate in a submitted technical paper.

**Required revision:** Correct the areas, verify the geometry, recalibrate both networks, and report changes in fitted parameters, residuals, zone budgets, temperature response and hold-out performance. Include a quantitative heat-loss sensitivity.

#### 2. The experimental uncertainty does not support all the quantitative claims

**Section 3 and uncertainty-budget table.**

No span check of NO, NO₂ or CO exists for any measurement campaign. The proposed gain, linearity, sampling and equivalence-ratio uncertainty bounds are largely assumed.

I accept the authors' argument that a constant multiplicative gain error cancels in many relative comparisons. That argument requires conditions that have yet to be demonstrated:

- Stable gain throughout a sweep.
- Adequate linearity across the concentration range.
- Negligible temperature-dependent spectral interference.
- Stable sampling losses and probe weighting.
- Comparable response across the relevant operating conditions.

A zero check establishes only one part of this chain.

The approximately 4.6% carbon-closure discontinuity further complicates the analysis. The metering explanation is plausible, but the evidence does not uniquely establish it.

There is also an important historical issue. The [2022 ASCENT report, pp. 5–6](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/ASCENT-Project-067-2022-Annual-Report.pdf) describes replacement of the original sampling probe following concerns about choking and condensation. The present manuscript describes a single probe across a database extending back to 2020.

The authors must establish which cases used which sampling configuration, including whether any of the original-probe cases remain.

**Required revision:** Perform the planned exhaust-level span checks, preferably through the sampling line. Document probe, injector, flow-meter and analyzer configurations by campaign. Separate measured uncertainties from engineering assumptions and historical uncertainties that cannot now be resolved.

A contemporary calibration would improve confidence in the methodology, although it cannot retrospectively certify six years of measurements.

#### 3. The sensible-enthalpy calculation is being given more authority than it deserves

**Abstract, Introduction, Section 5 and Appendix F.**

The calculation is useful. Its interpretation is too strong.

The paper compares the temperature sensitivity of a local thermal-NO formation rate with the percentage change of an integrated exhaust NOₓ emission index.

Those are different physical quantities.

Schematically,

\[
EI_{\mathrm{NO_x}}
\propto
\frac{1}{\dot m_f}
\int_V \dot{\omega}_{\mathrm{NO_x}}\,dV.
\]

The integral depends on the temperature distribution, oxygen concentration, radical population, residence time, reaction pathways and the volume occupied by hot products.

The calculation in Appendix F holds most of these fixed. In particular, constant air flow does not establish constant hot-gas volume or residence time. The manuscript itself cites evidence that flame position changes with fuel heating.

Furthermore, applying the sensitivity of thermal NO to all exhaust NOₓ and assuming equilibrium oxygen provide a plausible limiting calculation under specified conditions. They do not establish a rigorous upper bound for the complete combustion system.

The conclusion that sensible heat **accounts for a fifth to two fifths** of the observed effect is therefore insufficiently supported.

**Required revision:** Present this as a conditional sensitivity estimate. Ideally, perform a reactor-network counterfactual in which only fuel enthalpy changes while mixing, recirculation, flow splits and residence-time assumptions are held fixed. Compare that result against the analytical estimate.

A defensible statement would be:

> At fixed flame structure, the estimated thermal-NO response to the additional fuel enthalpy is substantially smaller than the measured NOₓ increase, suggesting an additional contribution from changes in combustion processes.

#### 4. The mechanism is substantially less constrained than the headline recovery fraction suggests

**Sections 4–5 and Appendix C.**

The two-mode model improves the fitted Jet A response. I believe that result. I am considerably less convinced by its physical interpretation.

The prescribed relationship

\[
f=\kappa_d(T_{fm}-366)
\]

introduces precisely the qualitative behavior needed to increase NOₓ with fuel temperature. Its fitted coefficient demonstrates that this representation can improve agreement. It provides little direct evidence that this specific mixture distribution exists.

Three problems materially weaken the inference:

- The hot-fuel unmixedness is unidentified.
- The shared unmixedness law also changes pilot combustion.
- Important flow-field inputs have greater reported sensitivity than several fitted parameters.

The limits table contains particularly damaging evidence. Holding \(S_{589}\) at its baseline value in the alternative fit reduces the inferred near-stoichiometric fraction to 0.03 and the recovered slope to 35%. The inferred 11% fraction is therefore strongly conditional on model structure.

The main-only series supports a main-circuit contribution. It does not establish the location of NO formation or the existence of near-stoichiometric main-fuel pockets.

**Required revision:** Complete the parameter profiles, separate pilot and main unmixedness, test sensitivity to the assumed air and recirculation splits, and compare at least one competing structural explanation. Restrict the physical interpretation to what survives those tests.

#### 5. The statistical validation is incomplete

The day bootstrap is a good improvement. However, 61 of the 92 Jet A observations originate from two days.

More importantly, the bootstrap used to establish the improvement of the two-mode model holds both fitted models fixed. It therefore excludes the uncertainty associated with recalibrating the models on another experimental sample.

Additional concerns include:

- The headline slope includes a 2 MPa observation.
- The calibration contains only eight hot cases.
- The pilot-only results influenced the final model choice.
- The lean cutoff was selected after earlier failures.
- Several hold-out sets overlap or differ between model versions.
- The Huber objective is treated as though it provides conventional likelihood-based confidence intervals.

**Required revision:** Make the pressure-restricted dataset the primary analysis. Perform leave-one-day-out calibration and prediction, or an equivalent grouped recalibration exercise. Report paired improvements on identical cases.

The distinction between a fixed-model comparison and genuine predictive validation should be explicit throughout.

#### 6. The pressure-exponent interpretation is too definitive

The measured pressure response is interesting. Its mechanistic interpretation is considerably weaker.

The Jet A estimate rests on two days, the GS190 estimate on one, and pressure changes coincide with changes in inlet temperature. One matched pair crosses both injector configuration and campaign era.

The manuscript nevertheless argues that an exponent near 0.5–0.6 identifies post-flame NO formation.

That inference is not unique. Even the local equilibrium-oxygen approximation used in Appendix F gives, at fixed temperature and composition,

\[
[\mathrm O]\propto P^{1/2},
\qquad
[\mathrm{N_2}]\propto P,
\]

and therefore

\[
\frac{\dot{\omega}_{NO}}{\rho}\propto P^{1/2}.
\]

A pressure exponent near one-half does not, by itself, locate the reaction spatially.

**Required revision:** Report the exponent as an effective pressure dependence over the tested conditions. Show the result with cross-configuration pairs removed, and treat the proposed finite-length mixing zone as a hypothesis.

#### 7. The manuscript is overextended

The source contains approximately 20,000 whitespace-separated words including LaTeX commands and tables. There is considerable repetition between the Introduction, uncertainty discussion, model development, results and conclusions.

The paper attempts to deliver an experimental database, an instrumentation investigation, a statistical analysis, a new reactor network, a pressure-scaling analysis and a mechanism study.

I would reduce the main manuscript substantially. Check the applicable conference length requirements against the [2027 author resources](https://asme-turboexpo.secure-platform.com/a/page/Help/author_resources). I could not establish the formatted page count.

The most effective conference paper would concentrate on the measured temperature response, its robustness, the circuit-isolation evidence and a concise mechanism test.

---

## 2. Recommendation for the Journal of Engineering for Gas Turbines and Power

### **Do not recommend direct journal publication**

The subject is well within the [JEGTP scope](https://www.asme.org/publications-submissions/journals/find-journal/journal-engineering-gas-turbines-power). The study has journal potential, particularly because fuel thermal management, alternative fuels and emissions interact in an experimentally accessible configuration.

The present paper does not yet meet the standard of a sufficiently validated archival investigation. The [ASME Turbo Expo journal evaluation guidelines](https://asme-turboexpo.secure-platform.com/a/page/Help/author_resources/Best_paper_guidelines) specifically emphasize thorough analysis and independently reproducible findings.

### What is potentially journal-worthy?

- The nonlinear temperature dependence of gaseous emissions under practically relevant conditions.
- The interaction between heated fuel and the spatial distribution of NO production.
- The distinction between pilot and main fuel heating.
- The role of nitrogen-film entrainment in determining measured CO.
- The failure of conventional reactor-network assumptions to reproduce several independent operating regimes.

The last point could become a particularly good contribution if developed systematically.

### What is missing at journal level?

| Area | Required development |
|---|---|
| Experimental traceability | Documented calibrations, sampling validation and campaign-specific hardware records. |
| Fuel comparison | Same-configuration, preferably interleaved, measurements of all three fuels. |
| Causal attribution | Independent variation of pilot and main fuel temperatures, including the steep low-temperature region. |
| Model verification | Corrected geometry, grid convergence, completed sensitivity analysis and independently reproducible model definition. |
| Model validation | Day-blocked recalibration, common prediction sets and comparison against competing physical representations. |
| Fuel chemistry | Fuel-specific surrogate analysis if chemical differences between fuels are to be interpreted. |
| Physical evidence | Independent information on mixture distribution, flame position, residence time or NO formation. |
| Pressure scaling | Controlled pressure sweeps at multiple fuel temperatures with fixed configuration and inlet temperature. |

I see two credible journal directions.

**Experimental journal paper.** Establish a high-quality, controlled dataset and quantify the interaction between stage heating, operating conditions, fuel properties and emissions. The model can remain secondary.

**Mechanistic journal paper.** Use independent optical measurements and circuit-isolation experiments to constrain a physically interpretable reactor network. Establish which model structures can reproduce the observed behavior simultaneously.

The current manuscript sits between these two directions. It contains substantial material for both, but neither investigation is complete.

---

## 3. Scientific interpretation and further opportunities

### 3.1 The most interesting result may be the lean-branch failure

At lean conditions, the measured Jet A response is:

| Quantity | Cold | Hot | Change |
|---|---:|---:|---:|
| Measured NOₓ | 8.2 | 12.6 | +54% |
| Baseline NOₓ | 7.0 | 5.9 | −16% |
| Two-mode NOₓ | 7.1 | 7.4 | +4% |
| Measured CO | 27 | 15 | approximately −44% |

Emission indices are in g/kg. The NOₓ and CO comparisons use slightly different lean subsets.

Both networks fail to capture the joint response.

This suggests that heating may change the fraction of fuel undergoing successful, sufficiently early combustion, particularly near the lean operating limit. Earlier completion of combustion could increase the residence time available for NO formation while allowing more CO oxidation.

That hypothesis deserves comparison with the near-stoichiometric-pocket mechanism.

The present lean groups are too confounded to establish it, but they identify an exceptionally useful experiment.

### 3.2 The pilot stoichiometric crossing deserves much more attention

The model assumes a pilot air fraction of 0.1362 and a pilot fuel fraction of approximately 0.30. Therefore,

\[
\phi_{\mathrm{pilot}}
=
\phi_{\mathrm{global}}\frac{0.30}{0.1362}.
\]

The nominal stoichiometric crossing occurs at

\[
\phi_{\mathrm{global}}\approx0.454.
\]

However, applying the authors' own ±20% pilot-air sensitivity range moves this crossing to approximately **0.363–0.545**.

That covers essentially the entire region central to the paper's interpretation.

Consequently, knowledge of the actual pilot air split may be more valuable than further refinement of the fitted unmixedness parameters. I would prioritize determining whether the air split changes with injector configuration, pressure and operating condition.

### 3.3 The combined NOₓ increase and CO decrease could constrain residence-time models

The model currently treats the pressure-exponent deficit and pilot-only CO excess as consequences of instantaneous mixing.

A finite-rate mixing model is worth testing because it has implications for both species. The appropriate test would be whether one physically constrained mixing-time representation can improve simultaneously:

- The NOₓ pressure response.
- Pilot-only CO.
- Lean CO sensitivity to heating.
- Hot lean NOₓ.
- Nominal-condition NOₓ.

Simultaneous improvement would provide stronger evidence than separately fitting each response.

### 3.4 The apparent flattening may encode a characteristic timescale

Instead of fitting the transition solely against fuel temperature, consider whether the observations collapse against a dimensionless evaporation or mixing timescale, for example

\[
\Pi_{\mathrm{evap}}
=
\frac{\tau_{\mathrm{evap}}}{\tau_{\mathrm{flow}}}.
\]

A response that changes rapidly when evaporation and flow times become comparable, followed by diminishing sensitivity as evaporation becomes sufficiently fast, would provide a physically interpretable explanation for the curvature.

This could also explain differences between fuels without requiring a large chemical-kinetic difference.

### 3.5 The nitrogen film may warrant its own investigation

The film represents approximately 31% of the combined air-plus-film mass flow. Its effect on sampled CO could be substantial.

A controlled variation of film flow or temperature, with the combustion operating point held fixed, would provide a direct test of the entrainment model. The fitted \(L_e\) would then have an independent experimental constraint.

This matters for transferring the conclusions to engines with different liner cooling arrangements.

### 3.6 There is a direct experimental route toward resolving the mechanism

The [2025 ASCENT report, pp. 10–11](https://s3.wp.wsu.edu/uploads/sites/2479/2026/04/ASCENT-Project-067-2025-Annual-Report.pdf) describes development of high-speed NO PLIF for this research program.

Combining spatially resolved NO measurements with fuel distribution, flame-position measurements and independently controlled fuel heating could make this work substantially more consequential.

The central question is whether heating creates additional hot regions, moves existing hot regions upstream, increases their lifetime, or changes their intermittency. These possibilities can produce similar integrated emission indices.

---

# 4. Detailed factual and internal-consistency audit

Line numbers refer to `main_nocomments.tex`.

I distinguish demonstrable inconsistencies from insufficiently supported claims. Several issues could be resolved by providing calculations or case-level results that are currently absent.

## A. Factual errors and numerical inconsistencies

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Introduction, 112 | The citation key `CFR14-34-31` appears to cite §34.31 for gaseous emissions certification. That section concerns in-use engine smoke. | Cite the applicable gaseous-emissions provisions of [14 CFR §§34.21 and 34.23](https://www.govinfo.gov/content/pkg/CFR-2026-title14-vol1/xhtml/CFR-2026-title14-vol1-part34.html). |
| Nomenclature, 92–105 | The carbon-balance equations are identified as Eqs. (1)–(3), although two model equations precede them in manuscript order. | Replace hard-coded numbers with `\eqref`. |
| Nomenclature, 97–100 | \(S_{366}\) and \(S_{589}\) are defined as main-stream unmixedness, although the model applies them to every bank. | Define them as shared section unmixedness. |
| Nomenclature and Appendix F, 98, 945 | \(f\) denotes both near-stoichiometric fuel share and fuel-air ratio. | Use \(FAR\) in Appendix F. |
| Experiment, 140, 440 | Inlet pressure \(P_3\) and chamber pressure \(P_4\) appear interchangeably in operating-condition descriptions. \(P_4\) is absent from the nomenclature. | Define both measurement locations and consistently identify the pressure used. |
| Fuel properties, 148–174 | Jet A molar mass is described as an unsupported facility legacy value and as an NJFCP reference-fuel value. | Give one traceable provenance and explicitly identify it as an assumed surrogate property. |
| Reduction, 240 | The stated 0.26–0.38% film-related EI correction is inconsistent with the full reported equivalence-ratio range under the supplied nominal assumptions. | Recalculate by case and distinguish pilot-only from pilot-and-main operation. |
| Reduction, 262 | A reading of 22.4% against 22.1% corresponds to approximately +1.36%, rather than +1.2%, using the displayed numbers. | Show unrounded values or report approximately +1.4%. |
| Reduction and pilot results, 264, 509 | NO₂ is described as 8% of NOₓ by mass and also 8% on a ppm basis. These differ for actual species masses. | Specify NO₂-equivalent NOₓ mass throughout. An 8% mole contribution is approximately 11.8% of actual NO-plus-NO₂ mass. |
| Network, 305, 860–879 | The network is said to have eight elements. The precedent table lists nine, including wall heat loss. | Clarify whether eight refers to the baseline alone. |
| Network, 324–329 | The claimed 7–10 standard deviations to stoichiometric is inconsistent with the fitted hot unmixedness of 0.092. | Report the actual casewise standardized distances separately at each temperature. |
| Network, 334–341 | The displayed equation gives negative \(f\) below 366 K, while the text specifies a smoothed zero floor. | Publish the actual implemented function. |
| Network, 370–375 | The wall-area conversion error changes the effective heat-transfer coefficient by a factor of 2.54. | Correct and rerun the models. |
| Results, 440–454 | The section defines the comparisons as 1 MPa cases, but the headline slope includes one 2 MPa case. | Use the 91-case, 0.039 g/kg/K result as primary and report the additional case as sensitivity. |
| Results, 454, 605, 700 | The model slope comparison alternates between 89 and 92 cases. | Give the measured and predicted slopes on exactly the same 89 cases. |
| Results, 461 | The printed segmented-fit coefficients imply approximately 70% of the rise by 450 K, while the quoted fraction is 53%. | Identify the estimator underlying 53% and provide its equation and fitted coefficients. |
| Results, 461, 653–655 | Completing 53% by 450 K and 75% by 478 K is inconsistent with one everywhere-concave curve over the stated interval. | Report both fractions from one specified fit, or explicitly distinguish the estimators. |
| Results, 461 | The text refers to “film air,” despite establishing nitrogen as the film gas. | Replace with film nitrogen flow. |
| Results, 496, 619 | A logarithmic slope of −0.0021 K⁻¹ implies an 18.9% EI decrease per 100 K. The text describes a 20% decrease in logarithmic EI. | Report the log slope and transform it using \(100[\exp(100b)-1]\). |
| Results, 514, 526 | NOₓ is described as linear in \(\phi\) across the range and subsequently as exhibiting distinctly different lean and rich slopes. | Compare the linear and segmented representations and delimit the range of approximate linearity. |
| Results, 563–567 | A mean log bias of −0.30 corresponds to −26% geometrically. A bias of −0.44 corresponds to −36%. | Apply a consistent log-to-ratio conversion or label independently calculated median errors. |
| Results, 657, 686 | GS190 CO performance is compared using 19 baseline cases and 21 two-mode cases. | Recompute the comparison over the common cases. |
| Results, 694–697 | The displayed improvement is \(4.8-2.3=2.5\) g/kg, while the stated gain is 2.6 g/kg. | Provide a consistently rounded zone-budget table calculated from unrounded values. |
| Results, 724, 517 | The lean cases are identified with the cases below 99.8% efficiency, although the earlier text includes inefficient cases up to \(\phi=0.48\). | Give a cross-tabulation of efficiency threshold and lean classification. |
| Results, 726 | A decrease from 27 to 15 g/kg is 44.4%, using the displayed values, compared with the reported 42%. | Give the unrounded means or describe the change as approximately 40–45%. |
| Appendix C, 850–856 | A reactor below its defined extinction limit is said to have both burning and extinguished steady states. | Distinguish the bistable interval from the region below the extinction fold. |
| Appendix F, 954 | The kinetic coefficient is expressed per molecule, while concentrations calculated using \(R_u\) are molar. | Use number concentrations with \(k_B\), or convert the kinetic coefficient to molar units consistently. |
| Appendix F, 956 | The derivative omits \(d\ln x_{\mathrm{N_2}}/dT\). | Include the term or explicitly assume constant nitrogen mole fraction and quantify the approximation. |

### Two numerical checks deserving particular attention

**Flattening.** Using the reported break at 449 K and slopes 0.058 and 0.015,

\[
\Delta EI_{366\rightarrow589}
=83(0.058)+140(0.015)=6.914,
\]

and

\[
\frac{\Delta EI_{366\rightarrow450}}
{\Delta EI_{366\rightarrow589}}
=
\frac{83(0.058)+0.015}{6.914}
=0.698.
\]

The same fit gives approximately 76% by 478 K. That agrees with the later 75% statement. The 53% figure needs an explicit reconciliation.

**Film correction.** To first order, the relative additional ambient-carbon correction introduced by treating nitrogen as air is

\[
\epsilon \simeq
x_{\mathrm{CO_2,a}}
\frac{\dot m_{\mathrm{film}}}{\dot m_{\mathrm{air}}}
\frac{M_C+(H/C)M_H}{M_{\mathrm{N_2}}\phi FAR_{st}}.
\]

Using the manuscript's nominal Jet A values gives approximately 0.29% at \(\phi=0.49\), but 0.54% at \(\phi=0.26\). The central argument that dilution sensitivity is small survives. The reported universal bound requires correction.

## B. Unsupported quantitative claims and missing derivations

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Introduction, 112–119 | Several broad priority claims rely on an unspecified literature search. | Define the scope of the novelty claim and distinguish independent publications from prior program reports. |
| Combustor, 144, 348, 362 | Geometry is acknowledged as awaiting verification, yet a volume of 4.681 L is used to determine residence times. | Verify drawings and publish the volume calculation. |
| Fuels, 151–174 | The ±0.04 H/C uncertainty and agreement of D3343 with both paraffinic fuels are asserted without calculations. | Provide correlation inputs, calculated values and uncertainty propagation. |
| Fuels, 174 | GS190 agreement with D3343 is difficult to reproduce because the relevant intermediate distillation temperatures are absent. | Supply the inputs and address applicability to this solvent. [ASTM D3343](https://store.astm.org/d3343-16.html) describes an empirical correlation with limited nonaviation-fuel data. |
| Fuel heating, 177 | Short residence time is invoked to prevent decomposition, although the heater reaches 689 K. | Report residence time, liquid pressure, estimated thermal exposure and evidence of fuel stability. |
| Diagnostics, 181–188 | Compliance with SAE ARP1256 is asserted without documenting probe-flow distribution, choking, or applicable departures. | Identify the revision used and provide the relevant sampling checks against [SAE ARP1256E](https://saemobilus.sae.org/standards/arp1256e-procedure-continuous-sampling-measurement-gaseous-emissions-aircraft-turbine-engines). |
| Reduction, 240 | The manufacturer's reported reason for discontinuing the oxygen sensor is uncited. | Cite manufacturer correspondence or available documentation, or omit the reason. |
| Reduction, 254–284 | Several uncertainty bounds have no metrological basis or defined probability interpretation. | Separate assumed sensitivity ranges, measured standard deviations and confidence intervals. |
| Reduction, 264 | Fuel matching produces several precise ratios, but the matching algorithm and tolerances are missing. | Provide matching rules, numbers of matches, weights and day-level results. |
| Model, 308 | Pilot air share of 0.1362 is described as identical for every case, based on a facility summary. | Explain how it was obtained and whether it applies to all injector configurations. |
| Model, 310, 362 | The nominal \(r_p\), \(b\), flame-zone volumes and reactor volume allocations are missing. | Add a complete fixed-input and geometry table. |
| Model, 317 | The two-slot entrainment formulation is ambiguous. | Specify whether entrainment restarts at the second slot and demonstrate conservation of the remaining core flow. |
| Model, 319 | Removing the film supposedly gives 1430 K, 9 ms and tenfold underprediction in every tested variant. | Provide the corresponding ablation cases and define whether nitrogen is removed or instantaneously mixed. |
| Chemistry, 355 | Latent heat of 250–300 kJ/kg and its equivalent 15 K flame-temperature effect lack sources or calculation. | Cite properties and calculate the effect at representative equivalence ratios and pressures. |
| Model, 372–375 | The 166 W/m²/K estimate and coolant-fraction independence are unsupported. | Provide the heat-transfer correlation, inputs and coolant heat-balance data. |
| Results, 461 | Jet A is stated to be 100–190 K below its saturation range at 450 K, based on atmospheric distillation. | Supply a pressure-dependent vapor–liquid equilibrium estimate and distinguish bubble point from distillation temperatures. |
| Results, 461 | The initial slope, 53% fraction, exponential half-rise temperature and saturation level lack a reproducible statistical specification. | Provide the fitted equations, parameter estimates, fitting ranges and bootstrap procedure. |
| Results, 509–517 | Combustion efficiency is reported to hundredths of a percent without defining its computation. | Provide the efficiency equation, heating-value assumptions, species included and uncertainty. |
| Results, 598–605 | Approximately 25% prompt NO is reported without a pathway-attribution method. | Define the reaction-path partition, treatment of recycled NO and net versus gross formation. |
| Results, 635–637 | A 60% near-stoichiometric share is designated as the threshold of implausibility without justification. | Derive a physical constraint or remove the threshold. |
| Results, 697 | The 35–85% main-only recovery range appears to be extrapolated from the profile of \(\kappa_d\). | Evaluate the complete profiled network at the endpoints or identify this as an approximate scaling. |
| Appendix A, 798 | The estimated sampling-line transit time is asserted from window offsets. | Provide a flow-based residence-time calculation or measured step-response test. |
| Appendix A, 815–819 | The UHC construction, condensation correction, low-SNR flag and film-recovery calculation are insufficiently specified. | Include the equations, weights, thresholds and treatment of negative concentrations. |
| Appendix C, 884–904 | Sensitivity rankings come from an earlier model, and the definition of the reported elementary effects is incomplete. | Repeat the screening on the corrected final models and define normalization and outputs. |
| Appendix D, 917–919 | The detailed-mechanism comparison provides little information about the mechanism, selected cases or applicability to pilot-only operation. | Identify the exact mechanism and provide paired results for each relevant regime. |
| Appendix E, 935–936 | The isolated-reactor exponents of 0.14–0.17 and 0.26–0.30 lack reproducible reactor specifications. | Provide residence time, inlet state, initialization and calculated EI values. |
| Appendix F, 950–963 | The liquid heat-capacity range, its upper alternative and the claimed equilibrium-radical sensitivity bound lack supporting property or kinetic data. | Cite temperature-dependent properties and perform the relevant sensitivity calculations. |

## C. Scientific overclaims and self-contradictions

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Abstract, 76 | The three fuel slopes appear directly comparable despite the different GS190 equivalence-ratio interval. | State the differing intervals and limited independent replication in the abstract. |
| Introduction, 116 | A small adiabatic-temperature increase is used to dismiss thermal NO, while the proposed explanation itself relies on thermal NO. | Distinguish uniform sensible heating from changes in the spatial distribution of thermal NO production. |
| Introduction, 121 | The paper claims to report every EI on both bases, while the results primarily provide carbon-balance EIs and aggregate conversion ratios. | Provide the promised casewise data or narrow the claim. |
| Reduction, 236–238 | CO₂ agreement is said to carry the oxygen-free-film argument on its own. | Use the known nitrogen supply to establish composition. CO₂ principally constrains dilution. |
| Reduction, 242–248 | The manuscript alternates between metered-to-carbon EI ratios and dry CO₂ closure as if they are identical. | Define both quantities separately and show their relationship including CO, UHC and ambient carbon. |
| Reduction, 246 | Only a CO₂ span error is said to affect carbon-balance EIs. | Include species gain, sampling fractionation, carbon recovery and H/C errors. |
| Reduction, 248 | Within-campaign trends are declared unaffected despite an unresolved cause of the campaign shift. | State the conditions under which a constant systematic cancels. |
| Reduction, 264, 280–281 | HEFA CO ratio 1.16 gives a log difference of 0.148, exceeding the displayed ±0.10 same-era budget. | Reconcile the uncertainty definition and distinguish an individual standard deviation from a significance threshold. |
| Reduction, 259, 279 | Three-day fuel slopes are said to have no interval, while the table supplies ±0.02. | Label this explicitly as descriptive day-to-day scatter. |
| Model, 295 | The network is said to answer which part of the combustor determines emissions. | Describe zone attribution as conditional on network structure and assumed flow distribution. |
| Model, 306 | Fuel-independent unmixedness is justified by claiming the injector does not know which fuel it carries. | Identify fuel independence as an assumption. The study itself concerns fuel-property effects on atomization and mixing. |
| Model, 328–329, 659, 774 | The baseline is said to respond to heating only through mixedness, despite explicit fuel-temperature-dependent inlet enthalpy. | Separate the direct enthalpy and distribution contributions quantitatively. |
| Model, 411 | Equal numbers of adjustable parameters are presented as evidence of comparable complexity, although the two-mode network inherits a parameter estimated on the same data. | Account for the complete estimation procedure and compare predictive performance using grouped validation. |
| Model, 411, Appendix C | The Huber-loss difference is designated \(\Delta\chi^2\) and used for a one-standard-deviation profile. | Report it as a change in robust objective unless the statistical interpretation is derived and validated. |
| Results, 457 | Negligible change after including \(\phi\) in a pooled fit is taken to rule out operating-point confounding. | Include day, configuration, pressure and inlet-temperature sensitivity in that specific fit. |
| Results, 461, 653 | The text says saturation is unidentified and subsequently describes the response as saturating. | Use “flattening” consistently unless an asymptote is established. |
| Results, 514 | Linear behavior through \(\phi=0.61\) conflicts with the earlier program report describing a decrease beyond approximately 0.51 at high temperature. | Reconcile the datasets and show the individual rich measurements. See the [2023 ASCENT report, Fig. 5](https://s3.wp.wsu.edu/uploads/sites/2479/2024/04/ASCENT-Project-067-2023-Annual-Report.pdf). |
| Results, 526 | A metered pilot equivalence ratio is invoked even though pilot air flow is assumed. | Call it an inferred pilot equivalence ratio and propagate air-split uncertainty. |
| Results, 533 | Reference velocity and residence time are said to be held despite variations in \(T_3\) and \(\dot m/P\). | Calculate and report actual reference velocities and an appropriate residence-time estimate. |
| Results, 533 | CO is said not to follow a pressure power law based on two pressure levels. | Report the two-point effective exponents. Two pressure levels cannot establish power-law curvature or failure. |
| Results, 540, Conclusion, 759–761 | The direction of a temperature-dependent pressure-exponent change is presented as a decisive mechanism test. | Derive predictions for competing models and identify other pressure-dependent contributions. |
| Results, 659 | Four main-only points are treated as establishing the full response because their slope resembles a two-point, different-day comparison. | Describe the slopes as numerically similar. Equivalence has not been established. |
| Results, 659 | The main-only model response is attributed solely to the main bank, although the shared \(S(T_{\mathrm{fuel}})\) law may change pilot unmixedness. | Publish the temperature argument used for each bank and repeat with pilot mixedness frozen. |
| Results, 700 | Hold-outs are described as independent of calibration choices despite the acknowledged use of pilot-only results and earlier lean failures. | Separate untouched validation sets from development-informed evaluation sets. |
| Results, 721 | A finite-length quench mixer is called the identified remedy without a demonstrated corrected solution. | Present it as a candidate explanation. |
| Results, 726 | CO is said to fall “at least as fast” at the lean end, although the slope-ratio interval is 0.4–2.1. | State that the relative rate of decline is unresolved. |
| Results, 729 | Agreement in mean carbon is treated as agreement in mean combustor-exit composition. | Restrict the conclusion to aggregate carbon closure. Species-specific sampling bias remains possible. |
| Conclusion, 745–747 | The 31% and 57% numbers are described as fractions of the 48–69% rise, although they refer to regression slopes. | Explicitly label them slope-recovery fractions and retain separate endpoint metrics. |
| Conclusion, 756 | Every fuel comparison is said to carry the era step, despite the analysis using same-era Jet A comparisons to mitigate it. | Distinguish test days, campaigns, metering eras and injector configurations. |
| Appendix B, 830–834 | Similar density and heating value are used to exclude fuel-lot effects. Identical recorded columns are used to exclude recipe changes. | Present these as evidence against the explanations and verify certificates, configuration history and analyzer methods independently. |
| Appendix F, 963 | The fuel is assumed subcooled at 1 MPa throughout, although the paper's estimated saturation range begins near 550 K. | Establish the actual thermodynamic state using measured fuel pressure and composition-dependent phase behavior. |

### A particularly important model inconsistency

The GS190 main-only test requires closer examination.

According to the network description, the shared unmixedness varies with the mass-weighted fuel temperature. If the pilot remains fixed and the main supplies 70% of the fuel, heating the main from 427 to 603 K changes this weighted temperature by approximately

\[
0.70(603-427)=123\ \mathrm K.
\]

For the two-mode fitted parameters, this would change the shared unmixedness by approximately

\[
\Delta S
=
\frac{0.036-0.157}{589-366}(123)
\approx-0.067.
\]

That is a substantial change to the pilot distribution despite the pilot fuel temperature remaining constant.

If the implementation uses separate section temperatures instead, the manuscript needs to say so. If it uses the shared weighted temperature, the proposed circuit-isolation test also changes the modeled pilot through an artificial coupling.

This is one of the most consequential issues to resolve before interpreting the 71% recovery.

## D. Over-specified numbers and presentation issues

| Section | Problem | Recommended revision |
|---|---|---|
| Fuel table | HEFA and GS190 H/C given to three decimal places despite limited hydrogen-content precision. | Use 2.16 and approximately 2.15 for reported physical properties. Retain full values internally. |
| Fuel table | GS190 heating value of 44.00 MJ/kg is an unsupported legacy estimate. | Report approximately 44 MJ/kg and identify it as assumed. |
| Geometry | Four-significant-figure experimental volume awaits drawing verification. | Use approximately 4.68 L until verified. |
| Reduction | Numerical agreement of \(2\times10^{-14}\) is emphasized as validation. | State agreement to floating-point precision. This verifies implementation equivalence. |
| Model fit | \(S_{589}=0.036\pm0.037\) suggests meaningful symmetric precision for an unidentified positive parameter. | Give the constrained interval and identification status. |
| Profile results | \(\kappa_d\) and its asymmetric interval are reported from an explicitly unfinished profile. | Complete the profile before quoting an interval. |
| Pressure scaling | \(0.57\pm0.03\) and \(0.43\pm0.06\) receive prominence despite dependent pairs and larger systematic uncertainty. | Lead with the effective exponents and clearly separate formal scatter from realistic uncertainty. |
| Main-only series | Slope precision of 0.0136 ± 0.0008 is easily misread as experimental uncertainty. | Label it a conditional four-point regression error and emphasize the single-day limitation. |
| Numerical closure | Mass closure of \(5\times10^{-16}\) and comparison with FTIR resolution imply physical validation. | Report tolerances compactly and distinguish conservation checks from EI convergence. |
| Throughout | Multiple descriptions of what will be checked, added, repeated or left for the journal version. | Complete the outstanding work or remove the associated result. |
| Diagnostics, 184 | “Setpoint to be added.” | Supply the recorded or specified vessel temperature. |
| Acknowledgments, 779 | Placeholder remains. | Complete acknowledgments. |
| Appendix C, 870, 874 | Source comments explicitly flag missing references. | Resolve both bibliography entries and verify all citations. |
| Appendix structure | The supplied manuscript contains six appendices, including the sensible-enthalpy derivation. | Verify the final A–F numbering and cross-references. |

---

## 5. Assessment of originality against the earlier research program

An independent check of the publicly available program history confirms that considerable groundwork predates this manuscript.

- The [2022 annual report](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/ASCENT-Project-067-2022-Annual-Report.pdf) already describes the proposed density, penetration, mixture nonuniformity and near-stoichiometric-pocket explanation.
- The [2023 presentation](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/1330-04_27_A67_FAA-HFC_ASCENTMeeting_20230427_final.pdf) reports the substantial NOₓ increase, diminishing incremental response and main-only heating result.
- The [2023 annual report](https://s3.wp.wsu.edu/uploads/sites/2479/2024/04/ASCENT-Project-067-2023-Annual-Report.pdf) includes pressure-dependent emissions, equivalence-ratio sweeps and an examination of fuel enthalpy effects.
- The historical comparison to Marchionna's approximately 6% NOₓ increase per 100 K of Jet A heating is supported by [NASA TM X-2931](https://ntrs.nasa.gov/api/citations/19740007546/downloads/19740007546.pdf).

The manuscript appropriately acknowledges much of this history.

The defensible original contribution is the expanded three-fuel dataset, quantitative characterization of curvature, revised uncertainty treatment, film-aware reduction and quantitative evaluation of an existing physical hypothesis.

I would foreground those contributions. I would also explicitly identify which measurements are previously reported and which are newly presented.

---

# TOP 5 — Highest-priority revisions

1. **Correct the wall-area error and repeat the complete model calibration and evaluation.** No submitted result should depend on a known unresolved implementation error.

2. **Establish measurement traceability.** Complete the span checks, document historical probe and hardware changes, and reconstruct the uncertainty budget using identifiable measured and assumed contributions.

3. **Reconcile the experimental headline numbers.** Resolve the 53% versus 70% flattening discrepancy, use a pressure-consistent primary dataset, and report directly comparable slopes, endpoint changes and uncertainty intervals.

4. **Make the mechanism test genuinely discriminating.** Separate pilot and main mixedness, complete the profiles, propagate air-split and recirculation uncertainty, and perform grouped recalibration on common evaluation cases.

5. **Reduce the scope and moderate the causal conclusions.** Retain the strong experimental findings. Present sensible enthalpy, near-stoichiometric pockets, post-flame NO formation and finite-rate mixing as quantitatively evaluated hypotheses wherever the available evidence cannot uniquely establish them.

**Final recommendation: Major revision for Turbo Expo. No direct journal recommendation.** The experimental results justify pursuing publication. The paper's eventual scientific impact will depend on how carefully the authors distinguish what they measured, what they calculated and what they have actually demonstrated.