> NOTE (architect, 2026-12-15): this Codex (gpt-5.x, ChatGPT backend) review was run on a STALE snapshot of docs/paper_ideal/main.tex (the pre-response text that an editor agent had temporarily restored; it quotes the old S0/S1 model and the 8 % slope). Its conference/journal verdicts therefore do not apply to the revised text; a rerun on the restructured paper follows. Its section 3 mathematical checks (3.1 carbon-balance invariance with the ambient-CO2 term, 3.2 closure statistics, 3.3 unmixedness bounds, 3.4 pilot phi crossing, 3.5 pressure-pair tolerance) concern equations that are unchanged and are being verified (T134).

# Independent technical review — GT2027-203162

**Manuscript:** *Effect of Fuel Type and Temperature on Emissions in High-Pressure Swirl Stabilized Flames*

| Decision | Recommendation |
|---|---|
| ASME Turbo Expo 2027 | **Major revision** |
| Journal of Engineering for Gas Turbines and Power | **Reject in its present form, encourage resubmission after substantial additional work** |
| Scientific potential | High |
| Experimental contribution | Strong, subject to uncertainty and data-quality verification |
| Modeling contribution | Promising, currently insufficiently substantiated |
| Confidence in the principal experimental trend | Moderate to high |
| Confidence in the proposed physical interpretation | Low to moderate |

I read all 763 lines of `main_nocomments.tex` and independently checked the equations, numerical consistency, case counts, and selected literature. I did not modify any files.

The six referenced figures, bibliography, underlying measurements, and model implementation were unavailable. Consequently, I could verify the manuscript's internal consistency and some external claims, but could not independently reproduce the reported regressions or model outputs. All line numbers below refer to the supplied source.

# 1. Conference recommendation

## Major revision

I would support publication at Turbo Expo following substantial revision. I would **not recommend acceptance as submitted**, even if all remaining placeholders were filled tomorrow.

The paper addresses an important engineering problem with unusually valuable experimental data. The strongest result is the substantial increase in NOₓ with fuel heating under otherwise approximately matched operating conditions, accompanied by decreasing CO. The fuel dependence of that response and the reactor network's inability to reproduce it make this scientifically interesting.

My principal concern is that the manuscript repeatedly elevates observations, diagnostic indicators, and model-dependent interpretations into stronger physical conclusions than the evidence supports.

## Strengths

1. **Experimentally significant operating conditions.** Liquid-fueled, staged swirl combustion at approximately 1–2 MPa with fuel heating approaching 600 K is directly relevant to advanced engine thermal management.

2. **Substantial experimental database.** The 262 cases across 21 days provide opportunities for studying repeatability, campaign effects, operating-mode differences and fuel dependence that smaller experimental campaigns cannot offer.

3. **Quantitative engineering results.** Reporting emission-index sensitivities allows readers to estimate the consequences of fuel heating. This is considerably more useful than presenting qualitative trends alone.

4. **Explicit consideration of the nitrogen film.** Recognizing that the purge contributes nearly half the combustion-air mass flow is important. The attempt to reconcile metered and carbon-based emission indices is worthwhile.

5. **An interpretable reactor network.** The separate pilot and main banks, recirculation, distributed equivalence ratios and reacting wall film constitute a physically interesting framework.

6. **Willingness to report model failures.** The authors disclose the poor NOₓ temperature response, lean CO discrepancy and pilot-only failure. These negative results may ultimately be among the paper's most valuable contributions.

## Weaknesses ranked by severity

### 1. The experimental uncertainty treatment is inadequate

**Sections 2.3, 3.1, 3.5–3.7, 5.1–5.4**

This is my largest scientific objection.

The manuscript characterizes uncertainty primarily through within-window scatter and same-day repeatability. Neither establishes the accuracy of the reported emission indices or the uncertainty of comparisons across six years of campaigns.

The paper itself documents:

- 24 drifting cases.
- 14 low-signal cases.
- 87 cases with fewer than 30 valid spectra.
- 15 cases outside the stated carbon-closure tolerance.
- Four condensation corrections.
- Three inverted measurement windows.
- Campaign-dependent carbon closure.
- An unexplained oxygen discrepancy.
- Provisional fuel properties.

These categories may overlap, but their influence on the principal conclusions is never demonstrated.

The HEFA-SPK versus Jet A comparison is especially vulnerable because the reported fuel differences may be partially confounded with campaign, configuration, analyzer calibration and fuel-property differences.

**Required revision**

- Provide a quantitative uncertainty budget for EI, equivalence ratio and combustion efficiency.
- Separate measurement accuracy, repeatability, uncertainty of a case mean and regression uncertainty.
- Repeat the principal analyses after excluding flagged cases.
- Report campaign- and configuration-conditioned sensitivities.
- Use the available different-day replicate groups to quantify reproducibility.

The paper already contains much of the information needed to improve this substantially.

### 2. The reactor network fails to reproduce the principal phenomenon

**Sections 4 and 5.5**

The model predicts a Jet A NOₓ temperature sensitivity of 0.0033 g/kg/K against a measured 0.0419 g/kg/K.

That is approximately **92% underprediction of the temperature response**.

It also predicts a pressure exponent of 0.33 compared with measured estimates of 0.57 and 0.43. Pilot-only CO is overpredicted by a factor of 23 after calibration.

These are substantial failures in precisely the quantities that motivate the study.

The factor-of-two performance criterion obscures this. For example, a model predicting a constant 16 g/kg could remain within a factor of two throughout an experimental range of 8–32 g/kg while reproducing none of the underlying sensitivities.

**Required revision**

Evaluate the model using:

- Bias and logarithmic error.
- Temperature and equivalence-ratio sensitivities.
- Pressure response.
- Residuals against operating conditions.
- Performance relative to a simple empirical baseline.

I would retain the network for the conference paper, but present it explicitly as a diagnostic model whose failures identify missing physics.

### 3. The sampling and combustor-exit interpretation is overclaimed

**Sections 3.4–3.5, 4.5, 5.5 and Conclusion**

The agreement between carbon-based and metered emission indices is useful evidence of bulk carbon recovery. It does not establish that the sampled gas represents the area- or mass-flux-weighted distribution of every pollutant at the combustor exit.

For example, a probe could recover the correct average CO₂ concentration while preferentially sampling a region containing considerably more CO than the surrounding flow.

This is particularly consequential here because the model explicitly predicts strong spatial segregation of CO between the core and wall film.

The sampling-train argument is similarly incomplete. A homogeneous gas-phase calculation cannot independently establish losses due to wall chemistry, adsorption, condensation or heterogeneous conversion.

**Required revision**

Restrict the experimental claim to consistency with bulk carbon recovery. Treat spatial representativeness and sampling-train losses as separate uncertainties. Provide independent validation before claiming reconstructed combustor-exit composition.

### 4. The manuscript is scientifically unfinished

**Throughout Sections 2, 4, 5 and 6**

I count **22 unresolved placeholders**.

| Placeholder | Occurrences | Missing information |
|---|---:|---|
| `[T42]` | 2 | Probe and sampling-system specifications |
| `[U6]` | 15 | Calibration, parameter identification, uncertainty and results |
| `[U7]` | 5 | Sampling-train method and results |

Additional unfinished elements include provisional geometry, provisional fuel properties, an unconverged earlier fit, forthcoming NO budgets and proposed reparameterization.

Several missing quantities are required to evaluate the central conclusions.

**Required revision**

Complete the analysis before submission. Remove prospective research statements from the results unless clearly identified as future work. If the sampling-train investigation cannot be completed convincingly, remove it as a claimed contribution.

### 5. The originality relative to previous work is insufficiently established

**Introduction, lines 127–136**

I found previous public reports from this same research program that materially affect the novelty argument.

The [2023 ASCENT Project 067 annual report](https://s3.wp.wsu.edu/uploads/sites/2479/2024/04/ASCENT-Project-067-2023-Annual-Report.pdf) already presents Jet A and GS190 measurements at nominal fuel temperatures of 366, 478 and 589 K and pressures near 1 and 2 MPa.

More importantly, the [April 2023 ASCENT presentation, slide 8](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/1330-04_27_A67_FAA-HFC_ASCENTMeeting_20230427_final.pdf#page=8) reports an experiment in which only the main fuel circuit was heated while the pilot remained unheated.

That is direct experimental evidence relevant to where the NOₓ increase originates. The draft's description of the previous attribution as resting on argument understates that evidence.

The present work can still make an original contribution through the expanded dataset, HEFA-SPK comparison, consistent reprocessing, quantitative sensitivities and network assessment.

**Required revision**

Provide a short table distinguishing previously reported experiments, newly acquired measurements, reprocessed data and genuinely new analyses. Explain precisely what this manuscript establishes beyond the existing research program.

### 6. Pressure scaling is more uncertain than its presentation suggests

**Section 5.4**

The analysis uses only 12 matched high-pressure cases, including three GS190 cases on one day. Partner reuse, configuration changes and inlet-temperature variation compromise independence.

The manuscript acknowledges these issues in the discussion, but the abstract presents much stronger conclusions.

The pressure results are worth publishing as conditional estimates. They do not establish a general pressure correlation or a statistically resolved fuel dependence.

---

# 2. Journal recommendation

## Not ready for direct journal publication

The topic is well aligned with the [Journal of Engineering for Gas Turbines and Power](https://www.asme.org/publications-submissions/journals/find-journal/journal-engineering-gas-turbines-power). The obstacle is the maturity and depth of the scientific argument.

A journal reviewer would reasonably ask three questions:

1. **What causes the large measured increase in NOₓ with fuel heating?**
2. **How confidently can the fuel-dependent responses be separated from experimental and campaign effects?**
3. **What predictive capability has the reactor network demonstrated beyond reproducing approximate emission levels?**

The current manuscript does not answer any of these conclusively.

## Journal-level strengths and deficiencies

| Aspect | Strength | Journal-level deficiency |
|---|---|---|
| Experimental database | Uncommon and valuable operating envelope | Insufficient traceability and systematic uncertainty |
| Fuel comparison | Includes conventional and two paraffinic fuels | Fuel properties provisional, campaign effects unresolved |
| NOₓ sensitivity | Large, engineering-relevant response | Physical mechanism remains unidentified |
| CO behavior | Interesting sensitivity to film mixing | No independent evidence establishing the proposed mechanism |
| Reactor network | Physically interpretable architecture | Dominant inputs assumed, insufficient parameter identification |
| Pressure scaling | Valuable high-pressure measurements | Small effective sample size and correlated operating variables |
| Sampling correction | Important practical measurement problem | No experimentally validated sampling transfer function |

## What I would require for a journal version

### A. Establish the experimental result rigorously

- Obtain or measure fuel-specific elemental composition, LHV and relevant thermophysical properties.
- Quantify analyzer calibration, interference, drift, detection limits and fuel-flow uncertainty.
- Establish how the fuel-temperature slopes change across campaigns and injector configurations.
- Demonstrate robustness to flagged cases and alternative matching criteria.
- Provide case-level data or sufficient supplementary material for reproduction.

### B. Establish a physical explanation for the NOₓ response

The most promising route is to exploit the independently heated fuel circuits and the rig's existing optical diagnostics.

I would want to see a connection among:

- Pilot and main fuel temperatures.
- Spray penetration and vaporization.
- Flame location and local mixture distribution.
- Recirculation and high-temperature residence time.
- Integrated NO formation.

This need not require a full CFD investigation. A carefully constrained reactor network combined with existing optical data could be sufficient.

### C. Validate the model against independent observables

The current calibration uses NOₓ and CO to constrain a network whose strongest NOₓ sensitivities arise from assumed flow-field parameters.

Independent measurements should constrain at least some of those assumptions through PIV, temperature measurements, flame-location diagnostics or spatial composition measurements.

Demonstrate parameter identifiability and propagate uncertainty in the assumed inputs into predictions.

### D. Resolve the distinction between fuel physics and fuel chemistry

Using a Jet A mechanism for all three fuels is a useful baseline experiment. It provides little ability to distinguish fuel-specific chemical effects.

A journal version should compare at least:

- A common-chemistry baseline.
- Fuel-specific chemistry or defensible surrogate representations.
- Fuel-specific physical-property effects on preparation and mixing.

### E. Decide whether the sampling-train study belongs in this paper

At present, it expands the scientific scope considerably without providing a correspondingly complete result.

I would favor concentrating the journal paper on fuel heating, emissions and the physical limitations of the network. A validated sampling-train investigation could become a separate contribution.

---

# 3. Independent mathematical and numerical checks

These checks are particularly important because several apparent inconsistencies have implications beyond editorial quality.

## 3.1 The carbon-balance equation is not exactly invariant to nitrogen dilution

**Sections 3.2–3.4, equations 1–3**

The manuscript repeatedly claims exact dilution invariance. The printed equations do not possess that property when the inlet CO₂ correction is retained.

Let:

- \(A\) be moles of dry combustion air per mole of fuel carbon.
- \(F\) be added nitrogen moles per mole of fuel carbon.
- \(c=x_{CO_2,a}\).
- \(H=H/C\).

Consider complete combustion with dry air, neglecting minor products.

The exhaust carbon mole fraction is

\[
x_C=\frac{1+cA}{A+F+H/4}.
\]

Equation (1) then gives

\[
Z=\frac{2(A+F)+H/2}{1+cA}.
\]

Substitution into the manuscript's equation (2) gives

\[
P_0=A+\frac{F}{1-cZ/2}.
\]

Consequently, the correction \(1+cP_0\) in equation (3) incorrectly attributes some ambient CO₂ to the added pure nitrogen.

For an illustrative case with \(A=14\), \(F=7\), \(H=1.9\) and \(c=412\times10^{-6}\), I obtain a change of approximately **0.29%** in the calculated emission index solely from adding nitrogen.

The effect is small relative to the observed fuel-heating trends. It nevertheless contradicts the stated exact invariance and exceeds the reported humidity sensitivity by approximately an order of magnitude.

**Fix:** Derive the film-aware carbon balance explicitly, applying the ambient carbon correction only to the combustion-air stream. Alternatively, quantify the approximation and qualify the invariance claim.

The [SAE ARP1533D description](https://saemobilus.sae.org/standards/arp1533d-procedure-analysis-evaluation-gaseous-emissions-aircraft-engines) specifically identifies additional diluents as a reason to revise the individual balance equations.

## 3.2 The reported carbon-closure statistics may be mathematically incompatible

**Sections 3.5 and 3.7, lines 277 and 285**

The manuscript reports:

- Mean carbon closure of 99.5%.
- Standard deviation of 2.9%.
- Fifteen cases outside 85–115%.

If these describe the same 262 cases and the same closure quantity, they cannot all be correct.

Every outlying case must be at least 14.5 percentage points from the mean. Therefore,

\[
s\geq
\sqrt{\frac{15(0.145)^2}{261}}
=0.0348.
\]

The minimum possible standard deviation is approximately **3.48%**, even before accounting for variation among the remaining 247 cases.

Furthermore, the reported metered-to-carbon EI ranges all lie within 0.85–1.15.

**Fix:** Identify the exact closure definition, population and filtering used for each statistic. Recalculate and reconcile the values.

## 3.3 The allowed unmixedness parameters produce impossible reactor states

**Sections 4.1 and 4.3, lines 307–314 and 410–412**

The model uses

\[
S=S_0+S_1(T_f-366)
\]

with quadrature nodes

\[
\phi_j=\phi_{\rm sec}(1,\ 1+\sqrt3S,\ 1-\sqrt3S).
\]

For physically meaningful nonnegative equivalence ratios and a nonnegative standard deviation,

\[
0\leq S\leq\frac{1}{\sqrt3}\approx0.577.
\]

The stated parameter bounds allow \(S_0=0.5\) and \(S_1=0.002\ \mathrm{K^{-1}}\).

At 596 K,

\[
S=0.96,
\]

giving

\[
\phi_{\min}=-0.663\phi_{\rm sec}.
\]

The parameter domain also permits negative standard deviations.

This potentially affects the Morris screening, optimization and profile bounds.

**Fix:** Implement and document a physically admissible parameterization over the entire operating range. Report how invalid parameter combinations were handled and repeat affected analyses.

## 3.4 The pilot equivalence ratio provides an overlooked physical insight

**Sections 4.1 and 5.5**

Using the stated pilot fuel fraction and air split,

\[
\phi_{\rm pilot}
=\phi_{\rm total}\frac{0.30}{0.1362}
\approx2.203\phi_{\rm total}.
\]

Similarly,

\[
\phi_{\rm main}
=\phi_{\rm total}\frac{0.70}{0.8638}
\approx0.810\phi_{\rm total}.
\]

| Global \(\phi\) | Pilot \(\phi\) | Main \(\phi\) |
|---:|---:|---:|
| 0.37 | 0.815 | 0.300 |
| 0.42 | 0.925 | 0.340 |
| 0.45 | 0.991 | 0.365 |
| 0.49 | 1.079 | 0.397 |
| 0.55 | 1.211 | 0.446 |
| 0.61 | 1.344 | 0.494 |

These are pre-recirculation estimates based on the manuscript's assumed split.

The nominal pilot crosses stoichiometry at

\[
\phi_{\rm total}\approx0.454.
\]

This is remarkably close to the region where the model's behavior changes and where the pressure interaction is evaluated.

The manuscript currently treats global equivalence ratio primarily as the controlling variable. It should examine whether the transition is connected to the local pilot state, main ignition or their interaction.

## 3.5 The pressure matching tolerance is large relative to the claimed precision

**Section 5.4**

Using the reported pooled NOₓ sensitivity,

\[
\frac{\partial EI_{\rm NOx}}{\partial\phi}
\approx55\ {\rm g/kg},
\]

an allowed mismatch of \(\Delta\phi=0.015\) corresponds to approximately

\[
\Delta EI_{\rm NOx}=0.825\ {\rm g/kg}.
\]

At a representative EI of 16.3 g/kg and a pressure ratio of two, this alone could produce an apparent exponent shift of approximately

\[
\Delta n
\simeq
\frac{\ln[(16.3+0.825)/16.3]}{\ln 2}
\approx0.071.
\]

This is larger than the quoted formal Jet A uncertainty of 0.03.

It is an illustrative upper-scale calculation, not an estimate of the actual average bias. The actual signed mismatch must be evaluated.

**Fix:** Correct each pair for residual equivalence-ratio and temperature differences, report their distributions and repeat the calculation under stricter matching.

## 3.6 Basic case accounting

The test-matrix table adds correctly.

| Population | Cases |
|---|---:|
| Jet A | 166 |
| HEFA-SPK | 66 |
| GS190 | 30 |
| **Total** | **262** |
| Pilot-and-main | 224 |
| Pilot-only | 38 |
| Fuel temperature available | 257 |

However, several subsequent subsets cannot be reconstructed completely.

- 224 pilot-and-main cases minus 16 high-pressure cases leaves 208, compared with the stated 203 near 1 MPa.
- The calibration, 478 K, HEFA-SPK and GS190 sets contain 133 cases.
- Adding the 43 lean cases accounts for 176 of the 224 pilot-and-main cases before considering the overlapping era comparison.
- The remaining 48 require explicit accounting.
- The 22 HEFA-SPK pilot-only cases are absent from the stated mode-transfer evaluation.
- The test matrix reports 44 cases at 589 K, while the pressure regression uses 36.

These differences may have legitimate explanations. The manuscript needs a case-selection diagram or supplementary case table.

---

# 4. Factual errors, unsupported claims and internal inconsistencies

## A. Experimental description and data reduction

| Section and lines | Problem | Concrete fix |
|---|---|---|
| Abstract 72–73 | The 203 cases near 1 MPa are expressed against all 262 cases while discussing pilot-and-main operation. | State 203 of 224 pilot-and-main cases and account for the remaining 21. |
| Abstract 73, Combustor 147, Results 481, 525 | Different pressure ranges appear without distinguishing inlet \(P_3\) from chamber \(P_4\). | Define both stations and consistently identify the reported pressure. |
| Nomenclature 95–118 | \(P_4\), the principal pressure variable in the analysis, is absent. | Add \(P_4\), its measurement location and units. |
| Introduction 123 | Drop-in fuel certification is described as though the individual fuel must satisfy engine-cycle certification limits. | Distinguish engine emissions certification from fuel qualification and rig-level EI measurements. |
| Introduction 128 | The 72% NOₓ increase lacks a citation. | Cite the [2023 ASCENT presentation, slide 25](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/1330-04_27_A67_FAA-HFC_ASCENTMeeting_20230427_final.pdf#page=25). |
| Introduction 128 | The previous main-circuit attribution is dismissed despite a reported circuit-selective experiment. | Discuss the main-only heating measurements and their limitations. |
| Introduction 133 | Griebel et al. are described as using ambient fuel temperature. Their paper reports approximately 303 and 323 K under different conditions. | Give the actual temperatures and distinguish incidental heating from controlled fuel-temperature sweeps. [Griebel et al.](https://elib.dlr.de/212814/1/2024_Griebel_GTP-24-1406_author_final.pdf) |
| Introduction 133 | The claimed research gap above 1 MPa for SAF comparison is not addressed by HEFA-SPK measurements in this paper. | Restrict the contribution to the conditions actually measured with HEFA-SPK. |
| Introduction 136 | Claims every EI is reported on both bases. Results 479 states all EIs are carbon-based. | Supply both datasets or state that the metered basis is used only as a diagnostic. |
| Combustor 149 | Fully mixed nitrogen is asserted before adequate evidence is presented. | Describe it as a hypothesis supported by bulk-species closure. |
| Combustor 151 | Geometry remains unconfirmed despite being used in the network. | Verify drawings and provide final dimensions. |
| Fuels 174–190 | Provisional fuel properties support precise fuel-dependent conclusions. | Obtain certificates or propagate plausible property uncertainty. |
| Fuels 185–190 | HEFA LHV is given as 44.0 while the footnote gives a range extending to 44.11. | Report the actual mean and range, and specify which values entered the calculations. |
| Fuels 193 | Avoidance of fuel decomposition is assumed despite a heater-exit temperature of 689 K. | Provide residence time, pressure and decomposition or stability assessment. |
| Diagnostics 197–199 | Missing probe diameter and heated-vessel setpoint. | Confirm hardware specifications by campaign. The [2023 annual report](https://s3.wp.wsu.edu/uploads/sites/2479/2024/04/ASCENT-Project-067-2023-Annual-Report.pdf) identifies five 0.38 mm holes for the earlier experiment. |
| Diagnostics 197–203 | Sampling-hole locations and extraction weighting are missing. | Provide a probe schematic, hole positions, flow distribution and justification of spatial representativeness. |
| Diagnostics 201 | The source, calibration and wet/dry basis of the O₂ measurement are unclear. | Identify the oxygen analyzer and document its calibration and conditioning. |
| Diagnostics 201–203 | Absolute cell pressure is reported, while rig pressure measurements are described as uncalibrated. | Distinguish the calibrated analyzer pressure from raw rig transducer signals. |
| Diagnostics 197–203 | No quantitative FTIR calibration, interference, span or detection-limit information. | Provide a species-specific analyzer performance table. |
| Steady Windows 244 | The delay between selected recording windows is treated as a measured transport time. | Determine lag from measured transients, cross-correlation or a validated flow/residence-time calculation. |
| Steady Windows 244 | All cases are termed steady, although 24 fail the drift criterion. | Identify nominally steady windows and report results with drifting cases excluded. |
| Carbon Balance 261 | Ambient CO₂ of 412 ppm is assumed across six years without justification. | Cite the source, use campaign-specific measurements or quantify sensitivity. |
| Carbon Balance 261 | The FTIR hydrocarbon sum is called flame-ionization-equivalent without demonstrating equivalence. | Specify carbon-number weighting, surrogate response and validation against FID or equivalent measurements. |
| Dry Air 265 | The humidity sensitivity below 0.03% is given without the humidity range used. | Supply evaluated humidity values and calculation. |
| Nitrogen Film 269 | Measured-to-predicted medians establish neither complete spatial mixing nor an exact nitrogen composition. | Report distributions and qualify the inference. |
| Nitrogen Film 269 | Only 96 Jet A cases enter the primary comparison, with no selection explanation or equivalent HEFA result. | State selection criteria and provide results for every applicable fuel. |
| Nitrogen Film 271 | The unexplained O₂ excess is dismissed despite a 9% equivalence-ratio discrepancy. | Investigate calibration, wet/dry basis, air ingress and metering consistency. |
| Metered Basis 275 | Both emission indices are described as linear in \(x_i\), although the carbon denominator contains some measured species. | Derive the common ratio algebraically and limit the linearity statement appropriately. |
| Metered Basis 277 | Drift is attributed to campaign rather than fuel while a residual fuel difference remains. | Quantify campaign and fuel effects jointly and report uncertainty. |
| Equivalence Ratio 281 | The factor of 0.94–1.025 relative to facility values is unexplained. | Derive \(FAR_{st}\), document air composition and reconcile historical calculations. |
| Flags 285 | Condensation correction is unspecified. | Provide the re-wetting equations and demonstrate species recovery sensitivity. |
| Flags 285 | Same-day replicate definition omits fuel and injector configuration. | Explicitly require identical fuel and configuration or explain why unnecessary. |
| Validation 289 | Agreement with the legacy implementation is presented as validation of the reduction physics. | Distinguish code verification from independent measurement validation. |
| Results 531–556 | Combustion efficiency is never mathematically defined. | Provide the efficiency equation, CO and UHC energy assumptions, LHV basis and propagated uncertainty. |

The FTIR qualification issue is substantive. [SAE AIR5917](https://saemobilus.sae.org/standards/air5917-procedure-measurement-gaseous-emissions-aircraft-gas-turbine-engines-using-fourier-transform-infrared-analysis) discusses possible equivalence to conventional instruments, including the potential for total hydrocarbon measurements. [ARP1256E](https://saemobilus.sae.org/standards/arp1256e-procedure-continuous-sampling-measurement-gaseous-emissions-aircraft-turbine-engines) places responsibility on the analyst to demonstrate comparable performance.

## B. Reactor-network formulation and calibration

| Section and lines | Problem | Concrete fix |
|---|---|---|
| Model introduction 294–298 | Residence times and recirculation are described as fixed from geometry and literature, while later sections describe major assumptions. | Distinguish measured, derived, assumed and fitted inputs. |
| Network 303–304, Table 4 | Seven network elements are claimed, but the precedent table contains eight categories. | Explicitly enumerate the seven elements and identify wall heat loss as a distributed treatment if appropriate. |
| Network 313–314 | Common unmixedness is justified by claiming the injector does not know the fuel. This neglects fuel-dependent physical properties. | Present common \(S\) as a simplifying hypothesis and test sensitivity. |
| Network 315–318 | Section equivalence ratios are said to follow from metering, while the pilot air split is assumed. | Show the complete equations and distinguish measured fuel flows from assumed air allocation. |
| Network 316 | The pilot air fraction of 0.1362 is insufficiently derived despite being the second most influential NOₓ input. | Document its origin and uncertainty. |
| Network 305–318 | The air division between the two pilot banks is unspecified. | Provide primary and secondary air-allocation equations. |
| Network 320–328 | Recirculation equations, bank redistribution and actual baseline values are missing. | Supply the mass-flow equations and complete nominal input table. |
| Network 334–345 | The one-way entrainment law is assumed, with ambiguity over how the second slot modifies the first stream. | State the piecewise mass, species and enthalpy balances and downstream initialization. |
| Network 340 | Twenty PSRs per segment are used without a discretization study. | Demonstrate convergence with increasing reactor count. |
| Network 341–343 | Complete merging is described as measured using an inferred nitrogen share. | Call full merging a model assumption consistent with the bulk balance. |
| Network 347–351 | The 1430 K, 9 ms and tenfold CO discrepancy have no specified operating condition or supporting result. | Provide the reference case, axial profiles and model-ablation results. |
| Table 4, 372 and 379 | Fletcher and Heywood, and Ballal and Lefebvre, have incomplete references. | Add complete bibliographic citations. |
| Chemistry 391–393 | The 250–300 kJ/kg vaporization enthalpy and resulting 15 K temperature effect lack a source or calculation. | Supply temperature-dependent fuel enthalpy and calculate the effect for representative local mixtures. |
| Chemistry 394–395 | Jet A chemistry is used for paraffinic fuels while the analysis is called fuel transfer. | Identify it as a common-chemistry transfer test and document composition mapping. |
| Inputs 399–405 | Geometry-derived volume is given without derivation, while geometry is provisional. | Tabulate segment volumes and clarify how flame-zone volumes are excluded from downstream volumes. |
| Inputs 403–408 | Literature-based recirculation and volume ranges lack specific supporting references. | Cite each range and explain applicability to this injector. |
| Inputs 413–416 | Reference heat-transfer coefficient and wall-temperature ranges lack justification. | Provide a heat-transfer estimate or facility measurement and sensitivity analysis. |
| Calibration 425–429 | Calibration and hold-out membership cannot be fully reconstructed. | Supply case identifiers and a mutually exclusive population summary. |
| Calibration 429 | The campaign hold-out overlaps calibration by construction. | Rename it a campaign consistency check or implement genuinely disjoint training and test sets. |
| Calibration 430–435 | The model allowance of 0.2 and measurement floors are conventions rather than demonstrated uncertainty distributions. | Distinguish optimization scales, engineering acceptance criteria and experimentally established uncertainty. |
| Calibration 437 | Morris sampling includes HEFA and pilot-only observations before the claimed independent transfer tests. | Clarify whether those observations informed model selection and keep final validation independent. |
| Calibration 439–442 | A one-unit change in mean Huber loss has no established statistical confidence interpretation. | Justify the threshold or use bootstrap-based parameter intervals. |
| Calibration 442 | Leave-one-fuel-out and leave-one-level-out fits are promised without results. | Present the folds, results and training populations or remove the claim. |
| Calibration 444–455 | Parameter identification is asserted before profile results are supplied. | Publish the fitted values and joint parameter profiles before claiming identification. |
| Calibration 450–451 | Morris effect of 10.1 on temperature is reported without units or output normalization. | State the sensitivity output, units and normalization. |
| Sampling Train 459–465 | Homogeneous line chemistry lacks geometry, pressure, flow, quench and residence-time details. | Provide a reproducible physical model and boundary conditions. |
| Numerical Closure 469–474 | Elemental closure is treated as numerical uncertainty in pollutant predictions. | Separate conservation residuals from solver tolerance, discretization and solution-branch sensitivity. |
| Numerical Closure 474 | FTIR resolution of order \(10^{-2}\) is unspecified and unsupported. | Report species-specific concentration resolution and relative uncertainty with units. |

## C. Results, abstract and conclusion contradictions

| Section and lines | Problem | Concrete fix |
|---|---|---|
| Abstract 75, Results 553–556, Conclusion 704–705 | Efficiency below 99.8% is attributed only to the lean limit, although some cases reach \(\phi=0.48\). | State that approximately three quarters of the low-efficiency cases occur at \(\phi\leq0.41\). |
| Abstract 80, Results 495 | A 7 K standard deviation is described in the abstract as total variation. | Explicitly write \(T_3=758\pm7\) K, one standard deviation. |
| Abstract 82, Results 583–585, Conclusion 729–730 | The abstract presents increasing pressure exponent with \(\phi\) as established, while the body calls it tentative. | Identify it as an unresolved regression interaction. |
| Abstract 86, Results 638–640 | The abstract highlights 89–95% CO success while omitting the substantially weaker 68% GS190 result. | Report the full relevant range and name the weakest fuel. |
| Abstract 89 | Claims direct reference to combustor composition despite unresolved sampling corrections. | Identify reported EIs as analyzer-derived measurements. |
| Results 488–500 | Within 0.02 of 0.49 and the supposedly narrower interval 0.47–0.51 describe the same band, yet yield 90 and 89 cases. | Define endpoint conventions and use one consistent selection and slope. |
| Results 490–494 | The stated 298–584 K span is 286 K using the printed endpoints, rather than 285 K. | Use approximately 286 K or provide unrounded endpoints. |
| Results 492 | GS190 slope and uncertainty are based on only three observations. | Report the individual observations and refrain from strong slope inference. |
| Results 495–498 | The claim that heating is independent of operating-point changes is stronger than the regression establishes. | State the measured association conditional on included covariates and investigate omitted campaign effects. |
| Results 496–498 | Standardized coefficients are interpreted as comparable physical leverage. | Specify standardization, uncertainties, predictor correlations and physical-unit sensitivities. |
| Results 498, Abstract 80 | Air-temperature influence is characterized both as weak and unresolved. | Distinguish an imprecisely estimated coefficient from evidence of a weak physical effect. |
| Results 501–503, Conclusion 712–714 | The GS190 ratio of 0.34 uses the Jet A slope of 0.077, while the conclusion implies comparison with 0.042. | Give the correct same-band denominators explicitly. |
| Results 507–511 | Percentage changes are attributed directly to logarithmic EI. | Report the logarithmic coefficient and convert using \(100[\exp(100b)-1]\). |
| Results 527–533 | Pilot-only slopes involve correlated inlet temperature and configuration. | Present them as conditional descriptive trends or fit the relevant covariates. |
| Results 540–545 | Linear NOₓ behavior is asserted across all nine groups without goodness-of-fit or curvature testing. | Supply group fits and residual diagnostics, especially above \(\phi=0.51\). |
| Results 547–552 | A universal CO ordering is inferred from wide matching bins and a median of ratios. | Report bin-level ratios, sample counts, confidence intervals and interaction with \(\phi\). |
| Results 551–552 | The stated positive HEFA carbon-closure residue may confuse \(\beta\) with the inversely correlated carbon balance. | Identify the exact metric and sign. |
| Pressure 569–571 | Constant \(\dot m/P\) is treated as proof of constant reference velocity despite changing temperature. | Calculate \(U_{\rm ref}=\dot mRT/(PA)\) and quantify the actual variation. |
| Pressure 570–571 | Bulk residence time is assumed constant without considering reacting-flow temperature. | Calculate residence times from the density distribution or qualify the assumption. |
| Pressure 572–577 | Every valid low-pressure partner is used, but the weighting and averaging procedure is unspecified. | Provide the estimator, averaging order and treatment of shared partners. |
| Pressure 574 | The exponent is described as a ratio of logarithms, which is ambiguous. | Write \(n=\ln(EI_H/EI_L)/\ln(P_H/P_L)\). |
| Pressure 576–580 | A cross-configuration, cross-year pair contributes \(n=0.84\) to a nine-case Jet A estimate. | Report sensitivity with that pair removed. |
| Pressure 586–592 | The realistic uncertainty of 0.05–0.10 is judgment-based. | Present it as a sensitivity range and quantify contributions separately. |
| Pressure 594–595 | Two pressure levels cannot establish that CO does not follow a power law. | State that a general CO pressure law cannot be established from these measurements. |
| Pressure 597–598, Conclusion 728 | The paper says the model exponent is reported nowhere else, then repeats it in the conclusion. | Remove the erroneous statement. |
| Pressure 600–602, Conclusion 727–728 | **GS190's 0.43 lies outside the cited 0.46–0.60 range.** | Say Jet A lies inside and GS190 lies slightly below, with overlapping uncertainty. [He et al.](https://ntrs.nasa.gov/api/citations/20160001353/downloads/20160001353.pdf#page=5) |
| Pressure 606–609 | The explanation for the low model exponent precedes the necessary zone-resolved analysis. | Present it as a hypothesis or supply supporting reaction budgets. |
| Model Results 626 | Exclusive NO formation in particular reactors is asserted without quantitative production rates. | Report integrated net production and destruction by zone. |
| Model Results 636–640 | Every in-regime case is claimed successful although the listed sets do not account for the entire population. | Restrict the claim to explicitly evaluated cases and provide denominators. |
| Model Results 642–644 | \(0.18/0.24=75\%\), compared with the reported 73%. | Use unrounded coefficients or report approximately three quarters. |
| Model Results 646–647 | **\(S_1\) is said to act only on the main bins, contradicting the common law for all sections in lines 312–314.** | Correct the implementation or description and report separate pilot/main sensitivities. |
| Model Results 646–647 | \(S_1\) is called the only fuel-temperature dependence although circuit temperatures also enter the inlet enthalpy. | Separate direct thermodynamic and assumed mixing effects. |
| Model Results 650–654 | A model overprediction by a factor of 23 is characterized as a bound without showing a mathematical bounding property. | Report a conditional prediction error and withdraw the bound claim. |
| Model Results 653 | A finite-length mixer is declared the identified remedy before being demonstrated. | Describe it as a proposed remedy requiring evaluation. |
| Model Results 656–658 | The 43 lean cases are equated with low-efficiency cases, contradicting the earlier efficiency distribution. | Provide a cross-tabulation of model regime and efficiency threshold. |
| Model Results 659–668 | Chemistry is ruled out using 17 cases evaluated with an earlier unconverged fit. | State that mechanism reduction had limited influence in the tested configuration and repeat at the final fit. |
| Model Results 661–663 | Three entrainment-length perturbations are used to rule out every possible common length. | Provide a continuous joint error profile across lean and nominal cases. |
| Model Results 670–676 | Homogeneous-model disagreement is treated as a possible upper bound on heterogeneous effects. | Include probe-tip model error, analyzer bias and competing conversion pathways before claiming any bound. |
| Conclusion 699–700 | Machine-precision agreement appears to apply to all 262 cases, while validation covers 166. | State the validated population explicitly. |
| Conclusion 701–702 | The range of fuel medians is described as a bound on probe representativeness. | Report the full distributions and describe this as a bulk balance diagnostic. |
| Conclusion 705–706 | Efficiency is described as measured with replicate scatter, although it is derived and its uncertainty is missing. | Report the calculation and propagated efficiency uncertainty. |
| Conclusion 733–734 | Pre-calibration factor-of-two success may be read as casewise despite observed ratios up to 9.2 for CO. | State that only the median ratios satisfy this criterion. |
| Conclusion 736–737 | The 68–100% CO performance range includes the overlapping era set and risks implying pilot-only success. | Tabulate each evaluation set separately. |
| Conclusion 737 | The adopted \(2\sigma_{\ln}\) floors are called the measurement's replicate band. | Call them prescribed comparison tolerances. |
| Conclusion 739–740 | CO temperature trends are claimed reproduced despite their reversal on the lean branch. | Restrict the statement to the evaluated nominal regime and fuel. |
| Conclusion 745–746 | The mechanism is categorically excluded as the lean discrepancy's cause. | Qualify the conclusion to the limited mechanism comparison performed. |
| Conclusion 750 | All bounds are characterized as parametric despite repeated discussion of structural model error. | Separate parameter uncertainty, structural discrepancy and conditional model scenarios. |

An additional concern with the claimed linearity of NOₓ versus equivalence ratio is that the [2023 same-rig annual report, Figure 5](https://s3.wp.wsu.edu/uploads/sites/2479/2024/04/ASCENT-Project-067-2023-Annual-Report.pdf) explicitly describes a decrease in NOₓ beyond approximately \(\phi=0.51\) at the highest fuel temperature. The current manuscript should explain whether those data were included and whether reprocessing or additional measurements changed that result.

---

# 5. Over-specified numbers and misleading precision

Precision is justified when it identifies an exact numerical implementation. Experimental interpretation should reflect actual uncertainty.

| Section | Current reporting | Recommended treatment |
|---|---|---|
| Fuel properties | H/C = 1.900, 2.162, 2.153 | Retain as computational inputs only until lot-specific accuracy is established. |
| Fuel properties | GS190 LHV = 44.00 MJ/kg | Use 44.0 unless additional precision is documented. |
| Diagnostics | Cell pressure = 1.004 atm | Provide calibrated accuracy or report approximately 1.00 atm. |
| Nitrogen balance | CO₂ ratio = 1.000 | Report 1.00 with uncertainty and distribution. |
| Network | Pilot air fraction = 0.1362 | Give the implementation value and describe it physically as approximately 13.6%, with its uncertainty. |
| Network | Second injection at 8.61 in | Use 219 mm consistently with the geometry table. |
| Network | Duct volume = 4.681 L | Use approximately 4.68 L after geometry verification. |
| Validation | Relative difference \(2\times10^{-14}\) | State agreement to floating-point precision, with the maximum discrepancy in supplementary material. |
| Numerical closure | Mass closure \(5\times10^{-16}\) | Describe as floating-point-level mass closure. |
| Results | Efficiency = 99.92%, 99.54%, 98.84% | Retain hundredths only with uncertainty in percentage points or report combustion inefficiency directly. |
| Pressure | \(0.57\pm0.03\), \(0.43\pm0.06\) | Identify formal uncertainty prominently and supply uncertainty including systematic effects. |
| Model response | 0.0419 versus 0.0033 | Prefer 0.042 versus 0.0033 with appropriate uncertainty. |
| Model performance | 37%, 11%, 38% | Include counts such as 7/19, 2/19 and 6/16 wherever verified by the underlying results. |

The keywords also need correction. Soot formation and LII appear in the keywords despite neither being presented as a measured result. Replace them with gaseous emissions, fuel preheating, chemical reactor networks and nitrogen oxides.

---

# 6. What this paper makes me think of

## 6.1 The central result may be a redistribution of combustion, rather than simply fuel heating

The measured Jet A response corresponds to approximately

\[
4.2\ {\rm g/kg}
\]

additional NOₓ per 100 K at matched equivalence ratio.

Relative to the stated 16.3 g/kg median, that is approximately 26% per 100 K using the median as a reference.

The historical annular-combustor experiment cited in the manuscript reported approximately 6% per 100 K, which I independently confirmed in [Marchionna's NASA report](https://ntrs.nasa.gov/api/citations/19740007546/downloads/19740007546.pdf#page=8).

The conditions differ, so this is not a direct quantitative comparison. Nevertheless, the magnitude of the present response suggests an important question:

**Does fuel heating change the amount of gas experiencing near-stoichiometric, high-temperature combustion conditions more strongly than it changes the mean flame temperature?**

The reactor network currently has limited freedom to represent such redistribution. That could explain why it predicts approximate absolute levels while missing the derivative.

## 6.2 The independent heating circuits may be the most underused experimental capability

A mass-flow-weighted average fuel temperature is convenient for plotting. It can obscure the controlling physical variable.

Consider three configurations at a 30% pilot fuel fraction.

| Case | Pilot temperature | Main temperature | Weighted fuel temperature |
|---|---:|---:|---:|
| A | 500 K | 500 K | 500 K |
| B | 400 K | 543 K | ≈500 K |
| C | 600 K | 457 K | ≈500 K |

All have approximately the same reported fuel temperature. Their spray preparation, ignition, recirculation and NOₓ formation could differ substantially.

I would examine a model of the form

\[
EI_{\rm NOx}
=
f(\phi,P,T_3)
+b_pT_{f,p}
+b_mT_{f,m}
+b_{pm}T_{f,p}T_{f,m}
\]

with appropriately centered temperatures, provided the experimental design permits independent estimation.

The previously reported main-only heating experiment gives an immediate starting point.

## 6.3 The nitrogen film may be changing the emissions being measured

The manuscript initially approaches the nitrogen film as a dilution problem. The model subsequently suggests that the film controls CO burnout.

These are fundamentally different physical roles.

Carbon normalization can correct dilution. It cannot reverse chemical changes that occur when a cold nitrogen stream modifies oxidation.

This raises a potentially important facility-specific question:

**How much of the measured CO is determined by the injector, and how much by the optical combustor's downstream cooling arrangement?**

I would investigate varying the nitrogen film temperature or flow independently at constant injector conditions. If the model is correct, CO should respond substantially while NOₓ remains comparatively insensitive.

That would provide a powerful independent test of the proposed entrainment mechanism.

## 6.4 The HEFA-SPK and GS190 difference may be more interesting than their common paraffinic character

Both fuels have similar reported H/C ratios, yet their median CO ratios relative to Jet A are 1.30 and 0.83.

Taken literally, the ratio of those two reported medians is approximately 1.57. It should not be interpreted as a directly matched HEFA-to-GS190 comparison because the underlying bins may differ.

Nevertheless, the opposing trends motivate investigation of:

- Distillation behavior.
- Viscosity and surface tension.
- Vaporization and spray penetration.
- Fuel-dependent ignition behavior.
- Differences in local mixture distribution.

The [Griebel et al. study](https://elib.dlr.de/212814/1/2024_Griebel_GTP-24-1406_author_final.pdf) provides relevant evidence of fuel-dependent spray penetration and atomization behavior among paraffinic fuels.

A successful explanation here could be a substantial journal contribution.

## 6.5 The model failure could become the most valuable scientific result

A reactor network that consistently reproduces nominal emission levels while missing fuel-temperature and pressure sensitivities identifies a limitation in the physical assumptions used to construct it.

I would explicitly compare the following nested models:

| Model | Added physical capability | Question addressed |
|---|---|---|
| M0 | Fuel sensible enthalpy only | How much of the response is thermodynamic? |
| M1 | Temperature-dependent unmixedness | Can mixture redistribution explain the response? |
| M2 | Independent pilot and main unmixedness | Which circuit controls the response? |
| M3 | Temperature-dependent recirculation or reaction-zone volume | Does flame displacement explain the missing NOₓ? |
| M4 | Fuel-specific chemistry and physical properties | Which differences persist between fuels? |

Evaluate each against the experimental derivatives, independent diagnostics and genuinely held-out cases.

This would turn the existing modeling discrepancy into a systematic investigation of competing physical explanations.

---

# 7. Recommended publication strategy

For Turbo Expo, I would narrow the paper around a defensible central scientific conclusion:

> Fuel heating substantially increases NOₓ and decreases CO in a high-pressure piloted swirl combustor, with measurable differences among fuels. A reactor network reproduces approximate emission levels but fails to capture the observed NOₓ sensitivity, indicating deficiencies in its representation of the temperature-dependent combustion process.

That is already a worthwhile conference contribution.

The current manuscript attempts to deliver an experimental database, fuel comparison, pressure correlation, data-reduction validation, nitrogen-film analysis, reactor-network development, calibration study and sampling-train correction simultaneously. Several of these investigations remain incomplete.

A more focused manuscript would be considerably stronger.

# TOP 5 highest-priority fixes

1. **Establish experimental credibility.** Complete the uncertainty budget, reconcile the carbon-closure statistics, verify fuel properties and demonstrate that the principal results survive removal of flagged cases and conditioning on campaign and configuration.

2. **Complete and physically constrain the reactor network.** Resolve all calibration placeholders, prevent nonphysical equivalence-ratio nodes, document assumed inputs and establish whether the fitted parameters are identifiable.

3. **Explain the NOₓ temperature response.** Exploit independent circuit temperatures, the existing main-only heating experiments and zone-resolved NO production budgets. Resolve the contradiction concerning where \(S_1\) acts.

4. **Correct the claims concerning dilution, sampling and exit composition.** Derive the film-aware carbon balance, distinguish carbon recovery from spatial representativeness, and remove unsupported sampling-loss and pilot-only CO bounds.

5. **Reconcile the manuscript's numerical claims and establish originality.** Account for every analysis subset, correct the conflicting slope and pressure statements, cite the previous same-rig results explicitly, and align the abstract and conclusion with the actual strength of the evidence.