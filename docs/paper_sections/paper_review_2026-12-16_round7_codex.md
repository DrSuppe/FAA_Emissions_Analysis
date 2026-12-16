# Independent review — GT2027-203162

**Effect of Fuel Type and Temperature on Emissions in High-Pressure Swirl-Stabilized Flames**

| Recommendation | Assessment |
|---|---|
| ASME Turbo Expo 2027 | **Major revision — recommend acceptance after satisfactory revision** |
| Direct journal recommendation, JEGTP | **No, in its present form** |
| Scientific relevance | High |
| Experimental contribution | Strong |
| Originality | Good, with important qualifications |
| Experimental credibility | Good for the principal trend, weaker for absolute comparisons |
| Model validation | Insufficient for the stronger physical interpretations |
| Potential after further development | High |

I read the entire 918-line manuscript, including Appendices A–E. I independently checked the internal arithmetic, physical arguments, statistical interpretation and selected external references. The figures, bibliography database, experimental records and simulation code were unavailable in this directory. Consequently, I could review the reported results and figure captions, but could not independently reproduce the experiments, fits or simulations.

No files were modified.

---

# 1. Conference recommendation

## Major revision

I would recommend this paper for eventual conference publication. I would **not accept the submitted version unchanged**.

The experimental contribution alone is sufficiently interesting for Turbo Expo. The authors have a valuable dataset, an engineering problem of considerable practical importance, and a convincing observation that fuel heating substantially increases NOₓ under the conditions investigated.

The difficulty is that the manuscript attempts to establish considerably more than its evidence supports. It combines an experimental emissions study, an investigation of measurement representativeness, a chemical reactor network development, a mechanism-identification exercise and a pressure-scaling study. The experimental study is substantially more mature than the other components.

The central scientific result survives my scrutiny. Several of the explanations attached to it do not.

## Principal strengths

### 1. A genuinely valuable experimental dataset

The combination of 262 cases, three fuels, elevated pressures, independently heated fuel circuits and multiple operating modes is attractive. The value lies particularly in the ability to examine fuel temperature independently of the conventional combustor operating variables.

The large nitrogen film flow also makes the measurement problem substantially more interesting than a conventional exhaust emissions survey.

### 2. The Jet A temperature dependence is convincing

This is the strongest result in the paper.

- The reported slope survives removal of the 2 MPa observation.
- Removing flagged cases changes the estimate relatively little.
- Removing the disproportionately influential 2026 data preserves a substantial positive slope.
- Day-specific intercepts recover a similar result.
- The response appears to slow with increasing temperature within individual test days.

I believe the authors have established a substantial fuel-temperature effect for Jet A in this combustor.

I am less convinced that they have established its exact magnitude, its physical origin or its dependence on fuel chemistry.

### 3. The authors have taken the dependence between experimental observations seriously

The day bootstrap, sensitivity to campaign weighting and explicit distinction between point estimates and uncertainty intervals are all welcome.

In particular, reporting that 61 of 92 observations originate from two days is important. Many experimental papers would simply have reported \(n=92\).

### 4. The regression benchmark is excellent scientific practice

The comparison against a two-variable regression is one of the best decisions in the paper.

It establishes that a considerably more elaborate chemical reactor network does not automatically have greater predictive value. This makes the manuscript more credible, even though the comparison is unfavorable to the network.

I would retain this comparison under all circumstances.

### 5. The failure cases are scientifically informative

The lean branch, pilot-only CO, pressure exponent and GS190 discrepancies are potentially more informative than the successful calibration.

The authors deserve credit for reporting them explicitly.

### 6. The previous work is acknowledged more honestly than is usual

I checked the earlier program reports. The [2022 ASCENT report](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/ASCENT-Project-067-2022-Annual-Report.pdf) already reports the stronger initial NOₓ increase, the subsequent slowing, and the proposed explanation involving fuel penetration and near-stoichiometric regions. The [2023 ASCENT presentation, particularly slide 8](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/1330-04_27_A67_FAA-HFC_ASCENTMeeting_20230427_final.pdf#page=8) reports the main-only heating experiment.

The manuscript acknowledges this. That is good.

The novelty is therefore principally the expanded dataset, HEFA-SPK comparison, quantitative characterization, improved reduction and quantitative examination of the proposed mechanism.

---

## Weaknesses ranked by severity

### 1. The model contains a known implementation error and an unfinished calibration

**Severity — Critical for publication**

Section 4, *Inputs and Parameters*, explicitly states that the configured wall areas are incorrect by a factor of 2.54 and that the final calibration remains to be performed.

The manuscript also states that:

- The geometry still needs checking against drawings.
- The profile likelihood is incomplete.
- Two of four optimization starts fail to recover the preferred solution.
- An automated acceptance criterion was overridden.
- The corrected calibration will be performed later.

I would not recommend publication of a numerical investigation in this state.

The argument that only \(qA\) enters the model is mathematically reasonable. Nevertheless, the original physical justification for the selected heat-transfer coefficient no longer applies. The effective coefficient has fallen from the physically motivated value of approximately 166–200 to 79 W m⁻² K⁻¹.

The paper asserts that emissions are insensitive to this discrepancy without presenting the sensitivity results.

**Required revision**

Correct the areas, verify the geometry, repeat the calibration, complete the profiles and report the resulting changes in the principal conclusions. A compact before-and-after table would suffice.

If the effect really is negligible, demonstrating that should be straightforward.

---

### 2. The mechanism investigation suffers from structural non-identifiability

**Severity — Major**

The central modeling result is a change in reproduced Jet A slope from 31% to 57%.

However, introducing the near-stoichiometric component simultaneously changes the inferred unmixedness of the other fuel streams. In the three-case budget, the modeled increase of 4.8 g/kg comprises:

| Contribution | Increase |
|---|---:|
| Pilot | 2.6 g/kg |
| Near-stoichiometric main component | 2.0 g/kg |
| Remaining contributions | Approximately 0.2 g/kg |

More than half of the modeled increase comes through the pilot, whose temperature-dependent unmixedness is poorly identified.

The manuscript recognizes this, but repeatedly returns to language suggesting that the near-stoichiometric component explains the measured behavior.

The more fundamental problem is that several quantities to which NOₓ is highly sensitive are assigned values from assumptions. The paper's own screening establishes that the pilot air fraction, recirculation split, pilot recirculation fraction and flame-zone volume are more influential than the original fitted parameters.

Sensitivity ranking does not propagate their uncertainty into the inferred mechanism.

**Required revision**

At minimum, present the following model comparisons on identical cases:

1. Baseline network.
2. Near-stoichiometric component added with the original unmixedness retained.
3. Unmixedness allowed to change without the additional component.
4. Additional component with independently specified pilot and main unmixedness.

Report the absolute slopes, residuals and zone contributions. Include sensitivity to the assumed flow-field parameters.

Until then, the 11% near-stoichiometric share should be described as one conditional model realization.

---

### 3. Measurement uncertainty does not adequately support the cross-fuel conclusions

**Severity — Major**

There is a persistent discrepancy between metered and carbon-balance results, a campaign shift of approximately 4.6%, an unreliable oxygen instrument, incomplete historical calibration records and limited verification of the FTIR response.

The most consequential omission is that the paper discusses CO₂ and O₂ verification extensively but provides essentially no equivalent quantitative evidence for the principal measured pollutants:

- NO
- NO₂
- CO
- Hydrocarbons

A perfectly calibrated CO₂ channel does not establish that the NOₓ or CO emission indices are accurate.

The importance of equivalence-ratio uncertainty can be estimated directly from the manuscript. At \(\phi=0.49\), a 5% systematic corresponds to

\[
\Delta\phi=0.0245.
\]

Using the measured Jet A dependence of 5.7 g/kg per 0.1 change in equivalence ratio gives

\[
\Delta EI_{\mathrm{NO_x}}
\approx 57(0.0245)
=1.40\ \mathrm{g/kg}.
\]

That is a substantial fraction of the approximately 3.8 g/kg difference between the Jet A and HEFA-SPK temperature responses inferred over 223 K.

A constant campaign offset would not necessarily bias a within-day slope. It can materially affect pooled comparisons when temperature coverage and campaign membership are correlated.

**Required revision**

Provide a measurement uncertainty budget for NO, NO₂ and CO, explain the calibration history and quantify how the unresolved metering shift affects the principal fuel comparisons.

The Jet A within-day trend remains credible even if the cross-fuel ranking becomes less conclusive.

---

### 4. The sensible-enthalpy explanation is insufficiently derived

**Severity — Major**

The abstract, introduction and conclusion all state that sensible fuel heating explains approximately one fifth to two fifths of the observed NOₓ increase.

The relevant calculation occupies only a few sentences.

The arithmetic behind the claimed fraction is understandable:

\[
\frac{15}{69}=22\%,\qquad
\frac{19}{48}=40\%.
\]

The scientific interpretation is much less secure.

The numerator is an estimated change in thermal NO formation at an assumed stoichiometric condition. The denominator is a measured change in integrated exhaust NOₓ from a heterogeneous, recirculating combustor.

These are different quantities.

Furthermore, the network:

- Introduces fuel as a gas.
- Omits vaporization enthalpy.
- Predicts a substantial prompt NO contribution.
- Contains heterogeneous residence times and local equivalence ratios.

Even a constant latent-heat omission can affect the temperature at which the nonlinear chemical sensitivity is evaluated. The change in actual liquid-fuel enthalpy with temperature requires explicit treatment.

**Required revision**

Compute a controlled enthalpy-only counterfactual using the same reactor network, with mixing, recirculation, fuel distribution and all other relevant inputs frozen. Provide actual fuel enthalpies, adiabatic temperatures and integrated NOₓ results.

Otherwise, describe the existing calculation as an order-of-magnitude estimate of thermal sensitivity.

---

### 5. The main-only experiment is overinterpreted

**Severity — Major**

This is potentially the most revealing experiment in the entire paper. Its interpretation needs considerably more discipline.

The authors compare four main-only cases on one day against a two-point both-circuits comparison on different days. They conclude that main heating supplies the full effect above 427 K and that no pilot contribution is observed.

There are three problems.

**First**, the two-point comparison provides no independent estimate of the variability of the both-circuits slope.

**Second**, day and injector effects cannot be separated from the circuit effect.

**Third**, the temperature axes differ.

The main-only experiment uses \(T_{fm}\), whereas the general analysis uses the mass-weighted fuel temperature. For a 30% pilot split,

\[
T_{\mathrm{fuel}}=0.7T_{fm}+0.3T_{fp}.
\]

At \(T_{fm}=427\) K and pilot temperatures of 310–345 K, the corresponding weighted temperature is only 392–402 K.

Consequently, the assertion that the entire comparison lies above the approximately 450 K bend is unsupported. The bend was established using a different temperature variable and a different fuel.

Also, the first, confounded increment accounts for

\[
5.5-2.41=3.09\ \mathrm{g/kg},
\]

or approximately **56% of the total observed increase**. More than half the main-only response is therefore excluded from the clean comparison.

**Required revision**

Present the five cases individually, including all circuit temperatures, \(T_3\), pressure, equivalence ratio, pilot split, configuration, measured EI and both predictions.

Conclude that main heating independently produces a measurable NOₓ increase. The absence of a pilot contribution has not been established.

---

### 6. The pressure-scaling interpretation exceeds the evidence

**Severity — Moderate to major**

The measured exponents are interesting, especially the discrepancy between approximately 0.57 measured and 0.29 modeled for Jet A.

However, the manuscript moves too quickly from this observation to a specific missing physical mechanism.

Pressure changes can influence chemistry, local mixing, atomization, vaporization, flame structure, recirculation and residence-time distributions. The integrated exponent does not uniquely identify where NO forms.

Moreover, the data comprise only two pressure levels, three test days, correlated inlet-temperature changes and shared partners.

Holding \(\dot m/P\) approximately constant also does not strictly hold reference velocity constant, since

\[
U_{\mathrm{ref}}\propto \frac{\dot m T}{PA}.
\]

The inlet-temperature increase alone introduces roughly another 1.3–2.6% change.

**Required revision**

Retain the measured effective pressure exponents. Recast the finite-length hot mixing region as a proposed explanation and demonstrate it numerically before claiming it resolves the discrepancy.

---

### 7. The manuscript is excessively long and repetitive

**Severity — Moderate**

At approximately 17,100 whitespace-delimited words including LaTeX, this is a very substantial conference manuscript.

The problem is more than length. Several arguments recur repeatedly:

- The 31-to-57% improvement.
- The simultaneous pilot contribution.
- The campaign shift.
- The absence of independently validated fuel chemistry.
- The failure of the baseline network.
- The uncertain hot-fuel unmixedness.

The conclusion itself is closer to a second discussion section.

I would remove approximately 25–35% of the explanatory prose while retaining the uncertainty analysis and appendices. The current level of repetition makes the limitations more difficult to understand.

---

# 2. Suitability for direct publication in JEGTP

## Recommendation — No

I would recommend against direct journal consideration at this stage.

There is a worthwhile journal paper here. The present paper has not yet attained the degree of physical discrimination, reproducibility and measurement validation that I would expect from it.

### Journal-level strengths

- A practically important question concerning thermal management and emissions.
- A relatively unusual high-pressure experimental dataset.
- An opportunity to connect spray behavior, flame structure and chemical kinetics.
- An unusually informative combination of successful and unsuccessful model predictions.
- Potentially original treatment of the nitrogen wall film within a chemical reactor network.
- A meaningful demonstration of the limitations of conventional reactor networks for heated liquid fuels.

### Journal-level weaknesses

The current model is capable of producing an internally consistent explanation for portions of the observations. It has not demonstrated that the proposed explanation is physically correct.

This distinction becomes particularly important because the model's primary claimed value is mechanistic interpretation. Its predictive performance already fails to exceed the regression benchmark.

If its zone budgets cannot be independently constrained, their physical meaning remains uncertain.

## What I would require for the journal version

| Area | Necessary development |
|---|---|
| Measurement validation | Traceable pollutant calibration, sampling-line characterization, uncertainty propagation and campaign reconciliation. |
| Experimental design | Independent pilot/main heating experiments at matched operating conditions, preferably repeated across days. |
| Fuel comparison | Matched temperature and equivalence-ratio coverage, with independent replication for HEFA-SPK and GS190. |
| Chemical kinetics | Fuel-appropriate representations or demonstrated bounds on the consequences of using Jet A chemistry for all fuels. |
| Reactor network | Corrected geometry, complete calibration, independent pilot/main unmixedness and defensible flow-field uncertainty. |
| Physical validation | Comparison with measured fuel distributions, reaction-zone locations, velocity fields or spatial NO measurements. |
| Statistics | Day-blocked validation with refitting, uncertainty propagation and genuinely independent prediction tests. |
| Reproducibility | Case-level data, solver configuration, mechanism version, reduction equations and model parameters sufficient to reproduce the principal results. |

The entire list need not become a requirement for a more narrowly focused experimental journal paper. It is necessary to address these issues if the authors retain the current breadth of mechanistic claims.

### What would make this an excellent journal paper?

An experiment demonstrating whether the enhanced NOₓ originates from:

1. A change in the upper tail of the local equivalence-ratio distribution.
2. A change in flame position and hot-gas residence.
3. A change in pilot–main interaction.
4. A change in unsteady flame behavior.

The group appears unusually well positioned to accomplish this. The [2025 ASCENT annual report](https://s3.wp.wsu.edu/uploads/sites/2479/2026/04/ASCENT-Project-067-2025-Annual-Report.pdf#page=10) already describes development of high-speed NO PLIF for precisely this experimental program.

That connection would materially strengthen the physical interpretation.

---

# 3. What this work makes me think of

## 3.1 The most interesting result may be the redistribution of fuel

The paper repeatedly discusses whether heating increases or decreases unmixedness.

I suspect that this is an unnecessarily restrictive way to formulate the question.

A distribution can become narrower over most of its range while simultaneously developing a small, chemically important rich tail. The fitted two-mode model is effectively doing exactly this.

Consider the nominal hot main stream with

\[
\bar\phi_m=0.40,\qquad f=0.11.
\]

If 11% of the main fuel burns at stoichiometry, the corresponding fraction of main air is

\[
w=f\bar\phi_m=0.044.
\]

The remaining lean stream must then have a mean equivalence ratio of

\[
\bar\phi_{\mathrm{lean}}
=\frac{(1-f)\bar\phi_m}{1-w}
\approx0.372.
\]

Using the fitted \(S_{589}=0.036\), the combined air-weighted distribution has an approximate relative standard deviation of

\[
S_{\mathrm{combined}}\approx0.32.
\]

This is substantially larger than the cold fitted value of 0.155, even though the Gaussian component itself has become much narrower.

This is an important physical distinction that the manuscript currently misses.

**The proposed mechanism is a change in the shape of the mixture distribution, particularly its rich tail.**

I would like to see the authors plot the complete inferred distributions, their moments and the contribution to NO formation from each interval of local equivalence ratio.

That would make the hypothesis considerably clearer.

## 3.2 The lean-branch failure may contain the strongest mechanistic information

The measured lean Jet A response is striking:

| Quantity | Cold | Hot | Change |
|---|---:|---:|---:|
| Measured NOₓ | 8.2 | 12.6 | +4.4 |
| Baseline network | 7.0 | 5.9 | −1.1 |
| Two-mode network | 7.1 | 7.4 | +0.3 |

All values in g/kg.

The two-mode network captures only about 7% of this observed increase.

This suggests that the proposed mechanism is incomplete in an important operating regime. It might also indicate a transition in flame stabilization, extinction probability or pilot–main interaction.

I would prioritize a controlled repeat of these lean cases. They provide a particularly stringent opportunity to distinguish competing explanations.

## 3.3 The nitrogen film might deserve a separate investigation

A nitrogen flow equal to approximately 47% of the air mass flow is a major chemical and thermal boundary condition.

The model suggests that the measured CO is strongly controlled by the interaction between that film and the combustion products.

That is potentially a significant experimental finding in its own right. It raises a broader question concerning the extent to which emissions from optically accessible research combustors represent emissions from practical combustors with different cooling arrangements.

If experimentally permissible, a controlled variation of nitrogen film flow at otherwise identical conditions would be extremely valuable.

It would also provide a much stronger test of the fitted entrainment length than further optimization of the existing dataset.

## 3.4 The knee deserves a physical scaling analysis

Why approximately 450 K?

The manuscript establishes the feature empirically but does relatively little to identify whether fuel temperature itself is the most meaningful independent variable.

I would examine whether the three fuels collapse more convincingly against:

- Liquid viscosity.
- Fuel density.
- Liquid-to-air momentum-flux ratio.
- Weber and Ohnesorge numbers.
- An evaporation-to-residence-time ratio.
- A measure of fuel enthalpy relative to the local vaporization requirement.

A collapse across fuels would provide substantially stronger evidence for a physical mechanism than an improved temperature-dependent fit.

## 3.5 There is an important engine-design implication

The work raises a potentially important trade-off between thermal management and emissions.

A fuel used as a more effective heat sink may simultaneously reduce CO, influence soot formation and increase NOₓ. The earlier soot measurements make that connection especially interesting.

A journal extension combining gaseous emissions, soot, thermal management and flame structure at genuinely matched conditions could have considerable engineering value.

---

# 4. Detailed audit of errors, unsupported claims and inconsistencies

Line numbers refer to `main_nocomments.tex`. I distinguish identifiable errors from quantities that may be correct but cannot be established from the manuscript.

## A. Abstract, introduction and experimental description

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Abstract, 76 | The opening implies a consistently 1 MPa comparison, although the headline slope includes a 2 MPa case. | Use the 91-case 1 MPa estimate as the primary result and the pooled estimate as sensitivity. |
| Abstract, 76 | The three fuel slopes appear to be directly matched, although GS190 occupies a different \(\phi\) interval. | State both equivalence-ratio bands explicitly. |
| Abstract, 76 | The 48–69% interval resembles experimental uncertainty but represents two different fitted models. | Identify the two estimates individually. |
| Abstract, 76 | The 15–20% CO decrease combines different regressions and populations. | Provide one primary estimate with its population and uncertainty. |
| Introduction, 112 | Engine emissions certification is conflated with qualification of an individual drop-in fuel. | Distinguish engine emissions compliance from fuel approval and compatibility. |
| Introduction, 116 | Insufficient sensible enthalpy is taken to exclude thermal NO as the explanation. | Specify that sensible heating alone is insufficient. Thermal NO generated through changed mixing remains possible. |
| Introduction, 118–121 | The novelty of the slowing is somewhat overstated. Earlier work already quantified unequal increments. | Emphasize the fitted curvature, day robustness and three-fuel comparison. |
| Introduction, 121 | Claims that every emission index is reported on both bases. Results predominantly report carbon-balance EI and aggregate ratios. | Supply the metered results or revise the stated contribution. |
| Introduction, 121 | The EI ratio is said to directly establish probe representativeness. | Describe it as a bulk carbon-closure diagnostic subject to flow and analyzer errors. |
| Combustor, 140 | \(P_3\) is introduced, while much of the subsequent analysis uses undefined \(P_4\). | Define measurement locations and distinguish inlet and chamber pressures. |
| Combustor, 144 | Geometry is explicitly awaiting verification. | Complete verification before submission. |
| Fuel properties, 148–174 | Jet A molar mass is described as a legacy value and separately as an NJFCP reference value. | Establish a single provenance and provide a bibliographic citation. |
| Fuel properties, 151–174 | HEFA-SPK molar mass of 161.3 and GS190 molar mass of 164 lack clear derivations or individually identifiable sources. | Cite the underlying measurement or explain the estimation. |
| Fuel properties, 174 | D3343 agreement is claimed for GS190 despite missing aromatics-volume and distillation inputs. | Provide the inputs and qualify extrapolation beyond the method's established fuel classes. |
| Fuel properties, 174 | The claimed ±0.03 uncertainty in estimated H/C is unexplained. | Provide the estimation equation and method uncertainty. |
| Fuel heating, 177 | Main-heater exit temperature reaches 689 K while weighted temperatures reach only 596 K. The relationship is unclear. | Provide representative simultaneous heater, injector and circuit temperatures. |
| Fuel heating, 177 | Short residence time is offered as protection against decomposition without specifying residence time or evidence. | Quantify the exposure and qualify the absence of decomposition. |
| Diagnostics, 181–188 | The heated-vessel setpoint is still a placeholder. | Obtain the setpoint and provide its operating variation. |
| Diagnostics, 186 | No quantitative calibration, detection limits or interference characterization for the primary pollutants. | Add an analyzer performance table. |
| Test matrix, 190–217 | Multiple injector configurations appear later without a description in the experimental section. | Add a hardware/configuration and campaign matrix. |

The applicability limitation on D3343 matters because [ASTM D3343](https://store.astm.org/d3343-22.html) explicitly associates the reliability of the estimate with the fuel class used to establish the empirical relationship.

## B. Data reduction and uncertainty

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Nomenclature, 92–105 | \(Z,P_0,EI_f\) point to equations 1–3, although the two network equations precede the appendix equations. | Replace hard-coded equation numbers with `\eqref`. |
| Reduction, 232–240 | Exact dilution independence is asserted before acknowledging an ambient-CO₂ correction error. | State approximate invariance from the outset. |
| Reduction, 236–238 | Median CO₂ agreement cannot independently establish that the film contains no oxygen. | Use the known purge supply composition and distinguish this from the mixing check. |
| Reduction, 236 | The selection of 96 Jet A cases is unexplained. | Specify the selection criteria and excluded cases. |
| Reduction, 240 | The quoted 0.26–0.38% film correction appears inconsistent with the full equivalence-ratio range. | Recompute over all cases and identify the applicable operating subset. |
| Reduction, 242 | The metered-to-carbon EI ratio is said to equal unity under perfect mixing despite the acknowledged ambient-CO₂ approximation. | State the expected small residual or correct the carbon balance. |
| Reduction, 246 | “Only a CO₂ span error” could change the indices is false. | Include pollutant span, interference, sampling losses, H/C and carbon-species errors. |
| Reduction, 246–248 | A single calibration point cannot establish the historical absence of analyzer bias. | Restrict the inference to the tested concentration and date. |
| Reduction, 248–262 | Absolute emissions carry ±5% across campaigns, while EI is simultaneously described as unaffected. | Separate uncertainty in measured EI from uncertainty in EI compared at nominally matched operating points. |
| Reduction, 248 | The ±3% within-campaign systematic lacks derivation. | Show instrument tolerances or replicate-based justification. |
| Reduction, 254 | Replicate criteria do not explicitly require identical fuel, hardware and inlet temperature. | State all grouping criteria and provide group sizes. |
| Reduction, 254–257 | Standard deviation of 1 Hz spectra is conflated with uncertainty of the case mean. | Separate signal variability, effective sample count and uncertainty of the mean. |
| Reduction, 259–261 | Uncertainty intervals are withheld for datasets with three days or fewer, yet other short datasets receive ± values. | Define every interval as pointwise, day-bootstrap, regression or systematic. |
| Reduction, 263 | 22.4 versus 22.1 corresponds to +1.36% using the displayed numbers, rather than +1.2%. | Use unrounded measurements or report +1.4%. |
| Reduction, 268 | Agreement to \(2\times10^{-14}\) demonstrates implementation consistency with legacy code, not physical accuracy. | Present as software verification and reduce numerical precision. |
| Appendix A, 770 | Overlapping windows alone do not establish that no recropping is needed. | Demonstrate the transit delay and sensitivity to alternative windows. |
| Appendix A, 787 | Ambient CO₂ of exactly 412 ppm lacks provenance over six years. | Identify it as a fixed assumption and quantify sensitivity. |
| Appendix A, 787 | FTIR hydrocarbon summation and diesel-surrogate conversion are unspecified. | Give the species weights, carbon numbers and response assumptions. |
| Appendix A, 791 | Rewetting correction, low-SNR criterion and definition of \(\beta\) are missing. | Provide formulas and thresholds. |
| Appendix B, 802–806 | Two similar certificates do not exclude historical fuel-lot effects. Identical logged columns do not exclude changed analyzer processing. | Replace exclusion with evidence that these explanations appear less likely. |

The current [SAE ARP1533D](https://saemobilus.sae.org/standards/arp1533d-procedure-analysis-evaluation-gaseous-emissions-aircraft-engines) and the FTIR-specific [SAE AIR5917](https://saemobilus.sae.org/standards/air5917-procedure-measurement-gaseous-emissions-aircraft-gas-turbine-engines-using-fourier-transform-infrared-analysis) are appropriate references for clarifying the reduction and measurement procedures.

### Independent check of the film correction

To first order, the excess ambient-carbon correction associated with treating pure nitrogen as air is approximately

\[
\epsilon\approx
x_{\mathrm{CO_2},a}
\frac{1+(H/C)/4}{0.2095\phi}
\frac{\dot m_{\mathrm{film}}}{\dot m_{\mathrm{air}}}
\frac{M_{\mathrm{air}}}{M_{\mathrm{N_2}}}.
\]

Using the manuscript's Jet A inputs produces:

| \(\phi\) | Approximate error |
|---:|---:|
| 0.26 | 0.54% |
| 0.33 | 0.43% |
| 0.47 | 0.30% |
| 0.61 | 0.23% |

The effect remains small. The claim that it remains below 0.4% across the entire experimental range needs reconciliation.

## C. Reactor-network formulation

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Model introduction, 273 | The network is said to answer which regions actually set emissions. | State that it estimates conditional zone contributions. |
| Model introduction, 274 | Residence times are described as fixed by geometry despite assumed zone volumes, recycle and temperature-dependent density. | Provide the residence-time equations and representative values. |
| Network structure, 283 | Eight elements are claimed, while Appendix C lists nine entries. | Reconcile the count or define which entries constitute separate elements. |
| Network structure, 284–285 | “The injector does not know which fuel it carries” is physically misleading. | Identify shared unmixedness as a simplifying assumption and discuss fuel-property dependence. |
| Network structure, 286 | How pilot air is divided between primary and secondary pilot banks is unspecified. | Supply the complete air and fuel allocation. |
| Network structure, 288 | Closed-form recycle balances are claimed but omitted. | Include the governing mass-flow expressions. |
| Network structure, 290–295 | The cumulative interaction of the two entrainment laws is ambiguous. | Specify how the second film stream acts on the remaining core and how volume is allocated. |
| Network structure, 297 | 1430 K, 9 ms and a tenfold CO deficit are unsupported by a documented control simulation. | Report the case, model variant and resulting species history. |
| Near-stoichiometric share, 302–304 | The 7–10 standard-deviation estimate uses approximately the cold unmixedness and does not represent the hot fit. | Report the distance separately at each fitted width. |
| Near-stoichiometric share, 306–308 | Heating is said to act only through \(S\), despite explicit inlet-temperature-dependent enthalpy. | Include the direct thermal response and any ignition/recirculation effects. |
| Near-stoichiometric share, 312–318 | The printed equation gives negative \(f\) below 366 K, contrary to the stated implementation. | Write the actual smoothed positive-part function. |
| Near-stoichiometric share, 315–320 | Conservation after extracting stoichiometric fuel and air is not explicit. | Give the remaining lean-bank mean equivalence ratio. |
| Chemistry, 333 | Vaporization enthalpy of 250–300 kJ/kg and its 15 K effect lack a source or derivation. | Provide fuel-specific thermodynamics and calculation conditions. |
| Chemistry, 333 | A 2.5% shift in \(\phi\) is converted to a 4.5% NOₓ change without showing the sensitivity. | Give a matched-flow/matched-\(\phi\) numerical comparison. |
| Chemistry, 333–335 | The exact combined mechanism cannot be reconstructed from two general mechanism references. | Identify the mechanism file, source versions, merge procedure and modifications. |
| Inputs, 340 | Nominal \(r_p,b\), flame-zone allocation and wall temperatures are absent despite their sensitivity. | Provide a complete input table with nominal, lower and upper values. |
| Inputs, 340–347 | The screening range for \(r_m\) differs from the calibration range. | Explain the expansion and repeat sensitivity analysis on the final domain. |
| Inputs, 348–353 | The 2.54 area error invalidates the original heat-transfer justification. | Correct and recalibrate. |
| Inputs, 350 | The 166 W m⁻² K⁻¹ pipe-flow estimate is unsupported. | Give the correlation, hydraulic diameter, Reynolds number and physical properties. |
| Inputs, 352 | Absence of a coolant trend is asserted without supporting data. | Plot normalized coolant heat loss against fuel temperature with uncertainty. |
| Calibration, 388–390 | The two four-parameter model families are described as nested although different parameters are fitted. | Define the restricted comparison at fixed \(r_m\) and distinguish it from the unrestricted baseline family. |
| Calibration, 389 | A Huber objective difference is called \(\Delta\chi^2\) without demonstrating the relevant statistical assumptions. | Report the change in summed robust loss and calibrate uncertainty by grouped refitting. |
| Parameter table, 393–406 | Profile interval is explicitly unfinished. | Complete both sides before publication. |
| Appendix C, 825–829 | A reactor below its defined leanest burning condition is said to possess a burning steady state. | Distinguish the bistable interval from conditions beyond extinction. |
| Appendix C, 833 | The \(1/\sqrt3\) clipping threshold does not follow from the stated probability-space quadrature. | Derive the threshold for the implemented scheme or remove it. |
| Appendix C, 845–849 | Two source comments explicitly indicate unresolved literature entries. | Complete the bibliography and verify both precedents. |
| Appendix C, 859–866 | Screening applies to a different network, and the preferred solution is only recovered from favorable starts. | Repeat screening and demonstrate optimization robustness on the final network. |
| Appendix C, 883 | Elemental conservation errors are compared directly with a vaguely defined FTIR resolution of \(10^{-2}\). | Report numerical convergence of predicted EI and dimensional measurement uncertainty separately. |

The two unresolved literature entries have identifiable historical records. Fletcher and Heywood's work is listed as AIAA Paper 71-123 in a [NASA technical report](https://ntrs.nasa.gov/api/citations/19760014124/downloads/19760014124.pdf?attachment=true#page=10). Ballal and Lefebvre's 1973 film-cooling report is available through the [TU Delft repository](https://repository.tudelft.nl/record/uuid%3A560dc72a-8ab5-4667-b17b-821e157ef069).

## D. Experimental results and statistical interpretation

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Results introduction, 418–426 | Comparisons are introduced as 203 cases near 1 MPa, followed by a headline fit including a 2 MPa observation. | Define each analysis population explicitly. |
| Heating, 426–432 | The 1 MPa-only slope of 0.039 lacks an uncertainty interval. | Supply its day-bootstrap uncertainty and use it as the primary result. |
| Heating, 432 and 580 | The model comparison switches between 89 and 92 Jet A cases. | Use the same paired observations and denominator throughout. |
| Heating, 435 | The regression with standardized predictors lacks sample size, coefficient uncertainty and exact population. | Provide a compact regression table. |
| Heating, 439 | A saturation range 100–190 K above the knee is inferred from atmospheric distillation without a pressure correction method. | Provide the vapor-pressure model, surrogate and bubble/dew-point calculation. |
| Heating, 439 | A saturating fit is described as comparable without reporting fit statistics. | Compare grouped prediction error or an appropriate model-selection metric. |
| Heating, 440–459 | The precise location of the break receives more emphasis than the poorly constrained upper slope. | Report the uncertainty of both segment slopes and their difference. |
| Knee caption, 467 | Caption gives 92 cases for the three panels although CO has 90 valid observations. | Give species-specific counts. |
| CO trends, 473 | A percentage decline in \(\ln EI\) is mathematically ambiguous. | Report the fitted log coefficient and use \(100(e^{100b}-1)\) for percentage change. |
| Pilot-only, 486 | Slopes are discussed quantitatively despite inlet-temperature and configuration confounding. | Label them unadjusted associations and state the days underlying each interval. |
| Pilot-only and sweeps, 486–493 | Combustion efficiency is reported to hundredths of a percent without an equation or uncertainty. | Supply the efficiency definition and uncertainty propagation. |
| Sweeps, 491–502 | NOₓ is described as linearly increasing over the entire range and subsequently as flattening above pilot stoichiometry. | Distinguish marginal linear approximations from conditional nonlinear trends. |
| Sweeps, 493 | CO ordering uses 0.04-wide \(\phi\) bins despite steep CO sensitivity and systematic metering uncertainty. | Use tighter matched comparisons or adjusted regressions with overlap checks. |
| Sweeps, 493 | HEFA-SPK is described as intrinsically producing the highest CO despite unresolved campaign and configuration effects. | Restrict the conclusion to observed probe-plane comparisons. |
| Sweeps, 502 | The location of the pilot stoichiometric crossing is treated as well established. | Propagate the assumed pilot-air uncertainty into that crossing. |
| Pressure, 508 | Reference velocity and bulk residence time are claimed to be held exactly. | Calculate actual reference velocities and state their variation. |
| Pressure, 508 | A two-level pressure experiment is used to reject a CO power law. | State that the available effective exponents differ and a single common exponent is unsupported. |
| Pressure, 508 | Four partner-selection rules are mentioned but unspecified. | List thresholds, resulting case counts and exponents. |
| Appendix E, 901–905 | The averaging of 27 shared partner links into 12 observations is insufficiently defined. | Provide the precise estimator and partner-level table. |
| Appendix E, 903 | One pressure comparison spans three years and different injector configurations. | Report results with this comparison excluded. |

### The unresolved 48–69% result

This is worth correcting because it appears throughout the manuscript.

From the reported linear slope,

\[
\Delta EI_{\mathrm{linear}}
=0.041(589-366)=9.143\ \mathrm{g/kg}.
\]

From the reported broken-line fit,

\[
\begin{aligned}
\Delta EI_{\mathrm{segmented}}
&=0.058(449-366)+0.015(589-449)\\
&=6.914\ \mathrm{g/kg}.
\end{aligned}
\]

Obtaining 69% and 48%, respectively, requires fitted cold endpoint values of approximately 13.25 and 14.40 g/kg.

These values are plausible. The manuscript does not report them, so the central percentage result cannot be reconstructed from the published information.

**Fix:** Give the fitted values at 366, 478 and 589 K, their uncertainties, the same-day adjustment convention and the resulting percentage changes.

The fitted segmented response also gives approximately 76% of its total increase by 478 K, consistent with the manuscript's stated 75%. That calculation checks out.

## E. Model results, appendices and conclusion

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Model results, 535–542 | Logarithmic biases are sometimes equated directly with percentage differences. | Convert with \(100(e^b-1)\) and identify geometric means versus medians. |
| Model results, 538 | A log bias of −0.30 represents approximately 26% underprediction. | Replace 30% with 26%, unless a separate median statistic supports 30%. |
| Model results, 542 | The low modeled exponent is said to explain half the 2 MPa deficit without derivation. | Show the pressure-only multiplier \(2^{0.29-0.57}\approx0.824\). |
| Model results, 545–547 | The regression is said to match or beat the network on every NOₓ set. The two-mode model performs better on some sets. | Specify that the statement applies to the baseline network. |
| Hold-out table, 565 and 368 | The era set is described as counting only 33 unique cases, while the table reports 71. | Distinguish the scored overlapping population from the plotted exclusive population. |
| Zone budget, 573–581 | The 85% pilot contribution rests on three selected cases and highly sensitive assumptions. | Report the distribution over the calibrated population and sensitivity ranges. |
| Zone budget, 575 | A roughly 25% prompt NO contribution is given without a pathway attribution method. | Explain reaction-path classification and quantify the effect of omitted pathways. |
| Zone budget, 580 | The 57%, 68% and 76% quantities involve different samples and estimators. | Consolidate them in one table with explicit populations. |
| Thermal argument, 595–600 | Adiabatic temperature increases of 12–16 K and corresponding thermal-NO increases of 15–19% lack a reproducible calculation. | Supply thermodynamic and kinetic equations, inputs and intermediate results. |
| Mechanism test, 609–611 | The preselected 60% plausibility limit has no physical justification. | Derive a defensible criterion or remove the comparison. |
| Mechanism test, 616–619 | Frozen-model resampling quantifies sample sensitivity while being presented as robust evidence for the calibrated element. | Refit both models by resampled day or explicitly limit the interpretation. |
| Mechanism test, 625–629 | A linear \(f(T)\) is assumed to produce a linear NOₓ response. | Evaluate the actual nonlinear model response to \(f\). |
| Mechanism test, 631 | Pilot-only cases influenced model selection but remain described elsewhere as independent hold-outs. | Classify the dataset as a model-selection diagnostic. |
| Main-only, 633 | Four cases are called clean even though one carries a drift flag. | Use “four cases without the inlet-temperature step, including one drift-flagged case.” |
| Main-only, 633–667 | 71% recovery is attributed to the added element alone, although the baseline already recovers 8% and other parameters differ. | Attribute 71% to the full two-mode model and isolate the incremental effect by controlled ablation. |
| Main-only, 633 | The baseline is said to respond only through main mixedness despite direct enthalpy input. | Quantify thermal and redistribution contributions independently. |
| Limits table, 658 | GS190 CO changes from 16/19 to 15/21, using different populations. | Recompute on the common 19 observations. |
| Alternatives table, 680 | Wording implies existing 100 Hz records show an 825 Hz oscillation. | Clarify that separate high-rate measurements established it and it is unresolved here. |
| Alternatives table, 680 | A smooth NOₓ curve is said to exclude abrupt suppression of instability. | Qualify this inference unless simultaneous high-speed measurements exist. |
| Model results, 686 | Unidentified \(S_{589}\) does not establish equivalence between a broad unimodal distribution and a second mode. | Compare these model families directly. |
| Model results, 689 | A finite-length mixer is declared the identified remedy without a demonstrated calculation. | Call it a proposed remedy. |
| Model results, 689 | Pilot-only CO is called a bound without specifying the bound or proving monotonicity. | State the model overprediction and remove “bound” unless mathematically justified. |
| Lean branch, 691–692 | All lean cases are equated with low-efficiency cases, although earlier text identifies low-efficiency cases up to \(\phi=0.48\). | State the actual overlap between the two populations. |
| Model results, 698 | Agreement in NO₂ fraction is used to support exit composition without quantifying sampling-line conversion. | State the agreement as conditional consistency. |
| Conclusion, 714–716 | 31% and 57% refer to fitted slopes but are described as fractions of the endpoint increase. | Retain the term “fraction of the fitted slope.” |
| Conclusion, 721 | No pilot contribution above 430 K is asserted despite the insufficient circuit-isolation comparison. | State that the available data cannot resolve the additional pilot contribution. |
| Conclusion, 731–733 | The direction of change in pressure exponent is presented as a diagnostic of NO formation location without a demonstrated prediction. | Evaluate both candidate mechanisms at both temperatures before making a directional claim. |
| Conclusion, 735–746 | The network is said to be unable to respond to fuel heating despite reproducing 31% of the measured slope. | Specify its inability to reproduce the full observed response. |
| Appendix D, 892–896 | A CO comparison on an earlier network is generalized to exclude chemical-kinetic sensitivity. | Restrict the conclusion to the tested CO metric and model version. |
| Appendix E, 908–915 | Isolated-reactor exponents of 0.14–0.17 and 0.26–0.30 lack reactor conditions and derivation. | Provide the residence times, states, pressure range and calculation procedure. |
| Acknowledgments, 751 | Explicit placeholder remains. | Complete funding, contributions and required acknowledgments. |

---

## F. Particularly important numerical and physical checks

### Pilot stoichiometry is much less certain than the discussion suggests

The proposed crossing occurs at

\[
\phi_{\mathrm{global}}^*
=\frac{a_{\mathrm{pilot}}}{f_{\mathrm{pilot}}}
=\frac{0.1362}{0.30}
=0.454.
\]

That nominal calculation is correct.

However, the authors themselves assign a ±20% range to the pilot air fraction. Applying that range gives

\[
0.363\leq\phi_{\mathrm{global}}^*\leq0.545.
\]

This spans nearly the entire region discussed in the mechanistic interpretation.

The conclusion that the additional measured NOₓ appears specifically where the pilot is lean is therefore considerably weaker than stated.

### The pressure-exponent discrepancy is significant but insufficient to identify its cause

A pressure doubling gives

\[
2^{0.57}=1.485,\qquad
2^{0.29}=1.223.
\]

The model reproduces a 22% increase against approximately 49% measured. This is a meaningful discrepancy.

A measured exponent near one half is compatible with several combinations of chemical and mixing processes. The [Correa review](https://www.tandfonline.com/doi/abs/10.1080/00102209208947221) provides useful physical context, but the identification of a unique missing post-flame region requires a separate demonstration.

### The incremental main-only improvement is smaller than 71%

Using the manuscript's reported values,

\[
\frac{1.71-0.20}{2.41}=0.627.
\]

The difference between the two complete models represents approximately 63% of the measured rise. Even this does not isolate the new component because other parameters also change.

### The geometry volume appears internally consistent

Using the reported rectangular sections and treating the contraction as a frustum,

\[
V=A_1L_1+
\frac{L_c}{3}
\left(A_1+\sqrt{A_1A_2}+A_2\right)+A_2L_2
\]

gives approximately 4.681 L.

This agrees with the manuscript. The geometry issue appears primarily related to wall areas and zone allocation, rather than the stated total volume.

### Other arithmetic that checks out

- The test matrix sums to 262 cases.
- The temperature-recorded population totals 257.
- The stated number of nominal 1 MPa temperature-recorded pilot-and-main cases is consistent with the aggregate counts.
- The paraffinic H/C values agree with their hydrogen mass fractions to rounding accuracy.
- The fitted \(f(589)\) follows from \(4.9\times10^{-4}\times223=0.109\).
- The 5.9 and 7.1 summed objective differences follow from the reported objective values and 104 residuals.
- The modeled film entrainment fractions of approximately 0.51 and 0.33 follow from the reported exponential law.

These successful checks support the impression that the manuscript has a substantial quantitative foundation. The more serious issues concern inference and reproducibility.

---

# 5. Over-specified numerical precision

The manuscript frequently gives more digits than the physical knowledge justifies. Some of these numbers are appropriate for reproducibility in an appendix.

| Reported quantity | Suggested presentation |
|---|---|
| Pilot air share 0.1362, screened over ±20% | 0.136 nominal, with uncertainty prominently stated |
| Duct volume 4.681 L, nominal geometry | 4.68 L |
| Film length 0.714 ± 0.037 m | 0.71 ± 0.04 m |
| Break temperature 449 K | Approximately 450 K, with interval |
| Recoveries of 106% and 101% | Approximately 100%, followed by absolute slopes |
| Main-only slope 0.0136 ± 0.0008 | Retain only with explicit four-point regression qualification |
| Combustion efficiency 99.92% | Retain only with demonstrated uncertainty and definition |
| Agreement at \(2\times10^{-14}\) | Agreement to numerical precision |
| Elemental closure \(1.45\times10^{-8}\) | Order-of-magnitude reporting in appendix |
| Objective values 1.121 and 1.053 | Retain for reproduction, avoid interpreting their precision as statistical confidence |

I would also report the central temperature sensitivities in **g/kg per 100 K** throughout. Engineers can more easily interpret a 4.1 g/kg increase per 100 K than a slope of 0.041 g/kg/K.

---

# TOP 5 — Changes that would most improve this paper

**1. Correct and finalize the reactor network.**  
Fix the area error, verify geometry, complete calibration and profiles, provide all assumed model inputs and demonstrate sensitivity to the important uncertainties.

**2. Establish a defensible experimental uncertainty budget.**  
Prioritize NO, NO₂ and CO calibration, campaign effects, equivalence-ratio uncertainty and sampling representativeness. Make the 1 MPa Jet A result the primary experimental finding.

**3. Separate the physical mechanism from the flexibility of the fitted model.**  
Perform controlled comparisons with fixed unmixedness, independently varying pilot and main unmixedness, and alternative fuel distributions. Report the full mixture distribution.

**4. Exploit the independent fuel circuits.**  
The highest-value additional experiment is a replicated pilot/main heating study at matched conditions, particularly through 350–500 K. The current four-point comparison leaves the strongest part of the response unresolved.

**5. Refocus the paper around what has actually been demonstrated.**  
The experimental heating effect is convincing. The slowing is interesting. The fuel comparison is promising. The mechanism is unresolved. A concise paper built around those distinctions would be substantially stronger and, following the required corrections, highly suitable for Turbo Expo.