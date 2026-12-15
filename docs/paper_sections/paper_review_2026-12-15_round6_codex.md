# Independent reviewer assessment — GT2027-203162

**Paper:** *Effect of Fuel Type and Temperature on Emissions in High-Pressure Swirl-Stabilized Flames*

| Recommendation | Verdict |
|---|---|
| ASME Turbo Expo 2027 | **Major revision** |
| Direct recommendation for JEGTP | **No** |
| Potential for eventual journal publication | **High, with substantial additional validation** |
| Strongest contribution | Experimental characterization of the fuel-temperature dependence of NOₓ |
| Weakest contribution | Quantitative attribution of that dependence to near-stoichiometric main-flame combustion |

I read all 923 lines of `main_nocomments.tex`, including Appendices A–E. I independently checked the internal arithmetic and selected external references. The figures themselves, bibliography database, experimental records and model implementation were unavailable. Consequently, this is an independent scientific and numerical consistency review of the manuscript, with no independent reproduction of the underlying fits. No files were modified.

# 1. Conference recommendation

## Major revision

I would recommend that the authors be given an opportunity to revise and resubmit. I would expect to recommend acceptance if the principal issues below are resolved.

The experimental contribution is sufficiently interesting and relevant to Turbo Expo. The manuscript contains useful negative results, unusually candid discussion of model deficiencies and a potentially important observation about the nonlinear response of NOₓ to fuel heating.

My principal reservation is that several of the most prominently advertised physical conclusions exceed what the measurements and modelling establish. There are also unresolved numerical and experimental inconsistencies that affect the interpretation of the results.

I would be reluctant to reject a paper containing this experimental database. Equally, I would be reluctant to accept the current quantitative mechanism claims.

## Strengths

1. **A valuable experimental database.** The combination of three fuels, independent fuel heating, elevated pressure, staged operation and a wide temperature range is compelling. The Jet A–HEFA comparison is particularly valuable.

2. **A physically important observation.** The magnitude and apparent saturation of the Jet A NOₓ response are more interesting than a simple confirmation that hotter fuel increases NOₓ.

3. **Recognition of experimental dependence.** Treating test days as clusters, examining campaign sensitivity and reporting the influence of the two dominant 2026 days are substantial strengths.

4. **Honest model assessment.** The comparison against a simple regression is excellent scientific practice. Reporting model failures on GS190, pilot-only operation and elevated pressure substantially increases my confidence in the authors' intentions.

5. **The main-circuit-only experiment.** Despite its limited size, this is probably the most informative experiment in the entire manuscript.

6. **Attention to the nitrogen film.** A nitrogen flow approaching half the combustor air mass flow cannot reasonably be ignored. Its implications for interpreting extractive CO measurements deserve publication.

7. **Appropriate recognition of prior work.** The introduction correctly acknowledges that the spray hypothesis and main-only heating evidence originated in earlier work. I verified that the [2023 ASCENT presentation, slide 8](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/1330-04_27_A67_FAA-HFC_ASCENTMeeting_20230427_final.pdf#page=8) already contains the circuit-isolation experiment and its principal interpretation.

## Weaknesses ranked by severity

### 1. Critical — The headline mechanism attribution is mathematically misleading

The abstract, introduction, results and conclusion state that the near-stoichiometric share carries more than half the measured Jet A slope.

The manuscript's own results establish something different.

| Quantity | Fraction of measured response |
|---|---:|
| Baseline network slope | 31% |
| Two-mode network slope | 57% |
| Improvement attributable to changing the model formulation | Approximately 26–27 percentage points |
| Direct near-stoichiometric-bin contribution in the three-case budget | 2.0/7.1 = **28%** |
| Pilot contribution in that budget | 2.6/7.1 = **37%** |

Even within the two-mode network, the near-stoichiometric bin supplies only 42% of the modelled endpoint increase.

Furthermore, the additional response partly arises because the refitted, shared unmixedness parameter changes the pilot distribution. The relevant hot-fuel parameter is explicitly unidentifiable.

The manuscript therefore demonstrates that a particular model extension improves agreement. It does not establish that the proposed physical mechanism carries 57% of the measured response.

**Required revision:** Replace the headline attribution throughout. A defensible formulation would be:

> Introducing a temperature-dependent near-stoichiometric main-fuel component increased the fraction of the measured Jet A NOₓ slope reproduced by the network from 31% to 57%. The improvement involved changes in both pilot and main combustion, preventing unique attribution to the added component.

This is still an interesting result.

### 2. Critical — A known geometry error remains in the calibrated model

Section 4.4, lines 351–356, discloses a factor-of-2.54 error in wall area.

I appreciate the disclosure. Leaving the error uncorrected in the published calculation is unacceptable when the calibrated model is used to interpret thermal NO formation, CO oxidation and quenching.

The effective heat-transfer coefficient is approximately 79 W m⁻² K⁻¹ against the authors' own estimate of 166 W m⁻² K⁻¹. The sensitivity results offered in justification come from an earlier network, and the relevant calculations are explicitly omitted.

The statement that coolant heat fraction shows no temperature trend does not establish that local flame temperatures or CO oxidation are insensitive to the error.

**Required revision:** Correct the geometry, repeat the calibration and report the changes in fitted parameters, slopes, zone budgets, CO and pressure exponent. Alternatively, demonstrate explicitly that an equivalent corrected-area formulation gives the same results and quantify sensitivity over a physically justified range.

### 3. Critical — The lean-branch comparison apparently confounds fuel temperature and pressure

This is an important internal consistency problem.

The manuscript reports:

- 25 Jet A pilot-and-main cases at the 589 K level.
- 16 cases at 2 MPa, all at 589 K.
- Three of those 16 are GS190, leaving 13 Jet A cases.
- Eight Jet A calibration cases at 589 K and approximately 1 MPa.

That leaves, at most,

\[
25-13-8=4
\]

hot Jet A cases at approximately 1 MPa outside the calibration set.

Yet line 645 reports **eight hot lean Jet A cases** in the comparison yielding the increase from 8.2 to 16.1 g/kg.

Unless the case definitions differ from those reported, at least four of those eight cases must be at 2 MPa.

Using the paper's own exponent,

\[
2^{0.57}=1.48.
\]

Pressure alone could therefore produce a roughly 48% increase for an otherwise comparable case.

This could materially change the interpretation of the missing hot-lean NOₓ source.

**Required revision:** Publish the pressure, temperature, equivalence ratio, day and configuration of the 13 lean endpoint cases. Repeat the comparison at fixed pressure and matched operating conditions. Remove the physical interpretation if insufficient comparable points remain.

### 4. Major — The experimental uncertainty assessment is incomplete

The authors have characterized repeatability considerably better than measurement accuracy.

The following remain unresolved:

- CO₂ span calibration.
- NO, NO₂ and CO calibration accuracy and drift.
- Fuel and air flow meter calibration history.
- Fuel thermocouple uncertainty and injector temperature representativeness.
- Probe sampling distribution.
- Sampling-line transport and potential conversion.
- A campaign-dependent carbon closure change of approximately 4.5%.
- Fuel-property uncertainty, particularly Jet A H/C.

The statement that carbon-balance emission indices are protected from metering uncertainty is useful. It does not protect a comparison conducted at matched **metered equivalence ratio**.

For example, at \(\phi=0.49\), a 4.6% offset corresponds to approximately 0.023 in equivalence ratio. Using the reported Jet A sensitivity of 5.7 g/kg per 0.1 in \(\phi\), this represents approximately **1.3 g/kg of apparent NOₓ difference**.

That is material relative to the reported heating response and particularly important for cross-fuel comparisons.

**Required revision:** Provide a systematic uncertainty budget and propagate plausible campaign offsets through the main conclusions. Establish whether the CO ordering and differences between fuel-temperature slopes survive.

### 5. Major — The sensible-heat calculation is presented as a quantitative causal decomposition

Lines 598–603 compare a calculated increase in a thermal-NO formation rate against a measured increase in integrated NOₓ emissions.

These are different quantities.

The calculation assumes a stoichiometric mixture, equilibrium oxygen atoms, a particular temperature history and effectively unchanged residence and mixing conditions. The network itself reports appreciable prompt NO and multiple formation zones.

Moreover, a change in reaction rate at a representative temperature need not translate proportionally into a change in exhaust emission index.

The conclusion that sensible heat explains a fifth to two fifths of the measured effect is consequently too strong.

**Required revision:** Run a controlled network calculation in which fuel enthalpy alone changes, with all mixing, recirculation and spray-related parameters frozen. Report the resulting EI response. Retain the Zeldovich estimate as an independent order-of-magnitude calculation.

### 6. Major — Model identification and validation are insufficient for the stated physical conclusions

Several individually disclosed limitations combine into a substantial identification problem.

- Thirty-four of the 92 slope cases participate in calibration.
- The pressure, lean and pilot-only extrapolations fail materially.
- The preferred model formulation was selected partly using pilot-only results.
- The two-mode fit inherits a calibrated \(r_m\).
- The hot unmixedness is unidentifiable.
- The profile calculation is unfinished.
- Two random optimization starts fail to reproduce the preferred minimum.
- Four assumed flow-field inputs outrank the original free parameters in the NOₓ sensitivity analysis.
- The bootstrap holds the fitted networks fixed.

The reported bootstrap establishes that the difference between two **fixed fitted models** persists when observed days are resampled. It does not establish the uncertainty of the model-selection and calibration procedure.

Table 7 is especially revealing. Holding \(S_{589}\) at the baseline value reduces the inferred main-fuel share to 3% and slope recovery to 35% in the alternative fit. That result deserves much greater prominence.

**Required revision:** Complete the parameter profiles, perform a day-blocked validation or refitting bootstrap and test whether the main-fuel contribution survives independent pilot and main unmixedness assumptions.

### 7. Major — The pressure exponent is overinterpreted

The paired exponents are useful empirical observations. The assertion that a value near 0.5–0.6 requires a finite hot post-flame region is considerably less secure.

The measurements span two nominal pressures, three days, two Jet A injector configurations and a correlated inlet-temperature change. The authors' own estimate assigns as much as 0.10 of the exponent to inlet-temperature differences.

Pressure dependence can reflect changes in reaction pathways, local mixture distribution, residence time and the relative contributions of flame and post-flame formation. [Biagioli and Güthe](https://www.sciencedirect.com/science/article/pii/S0010218007001137) provide a particularly relevant discussion of the interaction between pressure, unmixedness and NO formation.

The proposed finite-length mixer is a reasonable hypothesis. Its necessity has not been demonstrated.

**Required revision:** Retain the measured effective exponents. Recast the post-flame explanation and the predicted direction of the temperature dependence as hypotheses requiring verification.

### 8. Moderate — The manuscript is trying to establish too many things

There are effectively three papers here:

- Heated-fuel gaseous emissions and fuel comparison.
- Nitrogen-film effects on extractive emissions.
- Reactor-network identification and NO formation mechanisms.

The experimental contribution is obscured by repeated descriptions of model calibration, failed hypotheses, alternative objectives and limitations.

The detailed disclosure is welcome, but the manuscript needs stronger editorial selection.

**Required revision:** Centre the conference paper on the measurements, the nonlinear NOₓ response and the circuit-isolation evidence. Condense the network discussion into a quantitative interpretation with clearly bounded conclusions.

---

# 2. Suitability for direct journal publication

## Recommendation — No

The subject is entirely appropriate for the *Journal of Engineering for Gas Turbines and Power*. The current manuscript falls short of an archival recommendation.

The distinction is important. The research question has journal-level significance. The evidence supporting some of the proposed answers does not yet have journal-level maturity.

The historical [ASME IGTI journal evaluation guidelines](https://www.asme.org/wwwasmeorg/media/resourcefiles/events/turboexpo/asme-turbo-expo-journal-best-paper-guidelines-v1.pdf) emphasize lasting significance, originality, independently verifiable conclusions and sufficiently accurate experimental and computational methods. Those are the criteria I would apply here.

## Journal-level strengths

- Potentially reusable high-pressure experimental data.
- A practical connection between aircraft thermal management and emissions.
- A demonstration that nominal fuel properties and global equivalence ratio alone may be insufficient to characterize heated-fuel emissions.
- A physically interesting comparison between pilot and main heating.
- A reactor-network approach that makes testable predictions and exposes structural deficiencies.

## Journal-level weaknesses

The principal obstacle is **physical non-uniqueness**.

The manuscript observes a substantial NOₓ increase and constructs a plausible mechanism capable of reproducing part of it. Several competing mechanisms remain equally plausible, and the model lacks independent constraints strong enough to discriminate between them.

A journal reader would reasonably ask why the near-stoichiometric component deserves preference over temperature-dependent anchoring, pilot mixing, recirculation, evaporation or post-flame residence time.

The current paper cannot answer that question convincingly.

## What I would require for a journal version

| Priority | Additional work | Purpose |
|---|---|---|
| Essential | Correct geometry and complete model uncertainty analysis | Establish computational credibility |
| Essential | Validate analyzer response, sampling and campaign offsets | Establish measurement accuracy |
| Essential | Refit with independent pilot and main temperature dependencies | Separate competing mechanisms |
| Essential | Independently validate the fuel-temperature response | Establish transfer beyond calibration |
| High | Repeat Jet A main-only and pilot-only heating experiments | Determine circuit contributions directly |
| High | Obtain controlled pressure sweeps at two or more fuel temperatures | Test the proposed pressure mechanism |
| High | Measure local fuel distribution or flame structure at several heating levels | Discriminate between mixing and anchoring explanations |
| High | Publish case-level data and sufficient model configuration | Enable independent reproduction |
| Desirable | Introduce fuel-specific chemistry and thermophysical properties | Support stronger cross-fuel mechanistic conclusions |

I would consider either of two journal papers viable.

**An experimental journal paper** could establish the nonlinear response, circuit dependence and fuel differences with carefully controlled experiments and a rigorous uncertainty analysis. It would not require a fully predictive reactor network.

**A modelling journal paper** could investigate why different mechanisms reproduce the same integrated emissions and determine which additional measurements make the mechanism identifiable. That could become the more original scientific contribution.

---

# 3. Detailed factual, numerical and consistency audit

Line numbers refer to the supplied LaTeX source. I distinguish demonstrated inconsistencies from claims that require supporting evidence.

## A. Factual and mathematical problems

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Introduction, 112 | The cited 14 CFR §34.31 concerns smoke emissions from in-use engines. | Cite the applicable gaseous-emission provisions, including [§34.23](https://www.law.cornell.edu/cfr/text/14/34.23). Compare [§34.31](https://www.law.cornell.edu/cfr/text/14/34.31). |
| Introduction, 116 | A small global adiabatic-temperature increase does not exclude thermal NO arising from changed local mixing. | Specify that fuel sensible heating alone was insufficient under the assumed mixture conditions. |
| Data reduction, 231–239 | Absolute dilution independence conflicts with the subsequently admitted ambient-CO₂ correction. | State that pure dilution cancels to leading order and quantify the residual separately. |
| Data reduction, 239 | The claimed 0.26–0.38% film correction appears too narrow for the full reported \(\phi\) range. | Recalculate per case. Using the stated film ratio and approximately 21% oxygen in dry air gives roughly 0.54% at \(\phi=0.26\) and 0.23% at 0.61. |
| Data reduction, 241 | The carbon-balance EI is not strictly linear in every \(x_i\), because CO, CO₂ and UHC also enter its denominator. | Explain that the common species factor cancels when the two EI definitions are divided. |
| Data reduction, 245 | “Only a CO₂ span error” could change EIs is false. Species-specific calibration, sampling losses and carbon accounting also matter. | Restrict the statement to cancellation of common dilution and flow-scale errors. |
| Network, 309–310 | Fuel temperature cannot affect baseline NOₓ exclusively through \(S\) when circuit enthalpies also change. | Separate direct enthalpy effects from changes in unmixedness. |
| Near-stoichiometric share, 315–321 | The displayed equation gives negative \(f\) below 366 K despite the stated zero floor. | Write the implemented positive-part or smoothing function explicitly. |
| Chemistry, 336 | The 2.5% equivalence-ratio shift appears to use experimental Jet A H/C instead of the standard HyChem model formula. | Verify the actual mechanism species composition and recompute all offsets. |
| Calibration, 392 | The two fitted model families are described as nested although one frees \(r_m\) and the other fixes it. | Describe them as intersecting model families or perform a formally nested comparison. |
| Calibration, 392 | A scaled Huber-objective difference is called \(\Delta\chi^2\) without establishing its statistical distribution. | Report \(\Delta\sum\rho\), with empirical uncertainty from clustered refitting. |
| Results, 476 | A percentage decrease in an EI differs from a numerical decrease in its logarithm. | Convert using \(100[\exp(100b)-1]\%\) for a fitted log slope \(b\) per kelvin. |
| Results, 511 | Holding \(\dot m/P\) constant does not exactly hold reference velocity when \(T_3\) changes. | Report variation in \(\dot m T_3/P\) and the resulting velocity uncertainty. |
| Results, 511 | Two nominal pressure levels cannot establish that CO does not follow a power law. | State that CO lacks a consistent apparent exponent across the measured conditions. |
| Model results, 636 | \(0.20/2.41=8.3\%\), whereas the text gives 7%. | Report approximately 8%, or clarify the calculation using unrounded values. |
| Model results, 667 | The added component is credited with more than half the measured slope, although the complete network achieves 57%. | Report the approximately 27-percentage-point improvement and separate zone attribution. |
| Appendix B, 800 | A change from 1.018 to 0.973 is a 4.42% decrease relative to 1.018. | Use approximately 4.4% decrease or specify the alternative normalization behind 4.6%. |
| Appendix C, 830–836 | A bin below the burning-branch extinction limit is described as possessing a burning steady state. | Distinguish the bistable interval from conditions below the extinction turning point. |
| Appendix C, 875 | Changing the loss convention from \(r^2\) to \(r^2/2\) does not inherently change a statistically consistent confidence interval. | Explain that the factor \(\sqrt2\) occurs only if the numerical cutoff is left unchanged under a quadratic approximation. |

### Important independent check of the fuel stoichiometry

The [Stanford HyChem A2 reference](https://web.stanford.edu/group/haiwanglab/HyChem/fuels/A2_spec.html) explicitly distinguishes the physical average formula \(C_{11.4}H_{21.7}\) from the mechanism formula \(C_{11}H_{22}\).

For a hydrocarbon with hydrogen-to-carbon ratio \(r\),

\[
FAR_{st}\propto\frac{M_C+rM_H}{1+r/4}.
\]

Using the manuscript's atomic masses and assuming the standard HyChem formula gives:

| Fuel | Reported H/C | Calculated model \(\phi\) offset |
|---|---:|---:|
| Jet A | 1.900 | +0.96% |
| HEFA-SPK | 2.162 | −1.50% |
| GS190 | 2.153 | −1.41% |

The manuscript's approximately −2.5% corresponds closely to the paraffinic fuels relative to the **physical Jet A reference composition**.

This distinction matters for the claimed correction to HEFA NOₓ bias. The actual mechanism file is needed to establish which calculation was implemented.

## B. Inconsistencies between sections, tables and appendices

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Abstract, 76; results, 429 | The headline 1 MPa slope includes a 2 MPa observation. | Use the 91-case, 1 MPa slope of 0.039 as primary and recompute its uncertainty. |
| Abstract, 76; results, 434–435 | GS190 appears directly comparable despite its different equivalence-ratio band. | Give the respective \(\phi\) ranges in the abstract or omit the numerical cross-fuel comparison there. |
| Abstract, 76; conclusion, 716 | The 48–69% range combines different regression formulations. | Identify the estimates separately and supply confidence intervals for each. |
| Introduction, 121; results, 421 | The introduction promises each EI on both bases, while results explicitly use the carbon basis. | Supply a supplementary case table or state that only the basis ratios are reported. |
| Nomenclature, 92–105 | Equations (1)–(3) are hard-coded references that do not reflect their placement in Appendix A. | Use `\eqref` consistently. |
| Nomenclature, 99; model, 286 | \(S\) is defined as main unmixedness but is shared by all three sections. | Define it as the common section unmixedness parameter. |
| Combustor, 142; network, 298 | The film is described as fully mixed, although only consistency of sampled mean composition is established. | Use the same qualification throughout. |
| Fuels, 148–174 | Jet A values are simultaneously described as legacy values and NJFCP reference values. | Distinguish the facility assumption from its external reference and identify the original source. |
| Test matrix, 191–193 | The temperature is described as the three-circuit mean throughout, including discussions using main-only temperature. | Introduce distinct, consistently applied \(T_{fuel}\) and \(T_{fm}\) definitions. |
| Data reduction, 235 | The origin of the 96 Jet A cases used for film validation is unclear relative to 166 Jet A cases overall. | Give selection criteria and excluded-case counts. |
| Data reduction, 246; Appendix B | Wet and dry carbon closure, measured/predicted CO₂ and metered/carbon EI ratios are treated interchangeably. | Define each metric algebraically and tabulate them separately. |
| Model, 277; inputs, 343 | Residence times are said to follow from geometry, while important reactor-volume fractions are assumed. | Report the actual volume allocation and calculated residence times. |
| Model, 286; Appendix C table | Eight network elements are claimed, but the precedent table lists nine rows. | Clarify whether wall heat loss is an additional process. |
| Calibration, 370–371 | The era set contains 71 cases, but only 33 are counted in the figure. | Distinguish overlapping evaluation sets from mutually exclusive plotting assignments. |
| Results, 435, 583, 616, 657 | The Jet A modelled slope comparison alternates between 89 and 92 cases. | Report measured and modelled slopes on precisely the same 89 cases and consistently label the denominator. |
| Results, 443 | Nine subsets are mentioned in the breakpoint robustness claim without a corresponding breakpoint table. | Supply the nine fitted breakpoints and slope estimates. |
| Results, 494, 505 | NOₓ is described as linear across the entire \(\phi\) range and subsequently as flattening above the pilot crossing. | Compare linear and segmented \(\phi\) fits and state their valid ranges. |
| Results, 511; test matrix | The 589 K regression uses 36 cases, while the matrix contains 44. | Explain the eight exclusions. |
| Results, 548; hold-out table | Regression is described as matching or beating the network for every set, although the two-mode network performs better on some sets. | Explicitly restrict the statement to the baseline network. |
| Results, 636; conclusion, 723 | The conclusion quotes 71% recovery for the main-only series, which applies to the restricted four-point range. | Report 71% above 427 K and 63% over the full range. |
| Results, 645; test matrix | Eight hot lean Jet A cases appear incompatible with an exclusively 1 MPa comparison. | Audit the case list and separate pressure effects. |
| Limits table, 661 | GS190 CO performance compares 16/19 cases against 15/21. | Compare both networks on the identical case intersection. |
| Results, 694; 496 | All 43 lean cases are associated with efficiency below 99.8%, while the earlier statement uses \(\phi\leq0.41\) and acknowledges richer failures. | Supply a contingency table with the exact threshold and denominator. |
| Appendix B, 805; fuel table | Differences between fuel certificates are quoted with substantially different magnitudes. | Name the dates and pairs of certificates behind each comparison. |
| Appendix D, 897–899 | Chemistry sensitivity from an earlier network is used to characterize the current model. | Repeat the comparison on the final network or restrict the conclusion. |

One particularly relevant external discrepancy concerns the equivalence-ratio dependence. The [2022 ASCENT annual report](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/ASCENT-Project-067-2022-Annual-Report.pdf#page=6) reports evidence of decreasing NOₓ above approximately \(\phi=0.51\) at 589 K. The present manuscript should explicitly explain how those observations relate to its claim of linearity out to 0.61.

## C. Unsupported quantitative claims and missing derivations

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Fuels, 151–169 | HEFA and GS190 molar masses lack a clearly traceable determination. | Cite the underlying measurement, calculation or supplier document. |
| Fuels, 177 | Short residence is said to prevent thermal decomposition despite a 689 K heater exit. | Give actual residence times and a decomposition estimate or qualify the claim. |
| Diagnostics, 181–183 | Probe diameter, vessel setpoint and exact geometry are unfinished. | Complete these from the configuration records. |
| Diagnostics, 181 | Compliance with ARP1256 is asserted without identifying revision or deviations. | Specify the revision and relevant departures from the recommended practice. |
| Data reduction, 239 | Ambient CO₂ is fixed at 412 ppm over six years without justification. | Identify the recorded value or specify the assumed concentration and sensitivity. |
| Data reduction, 247–263 | The 3% systematic uncertainty in \(\phi\) is assigned one-standard-deviation status without derivation. | Provide meter uncertainty propagation or describe it as a sensitivity assumption. |
| Data reduction, 255 | Replicate grouping does not explicitly require the same fuel, configuration or \(T_3\). | Specify all grouping conditions and report group membership. |
| Network, 289 | A constant pilot air share of 0.1362 is applied across configurations and operating conditions. | Establish its origin, precision and applicability to each injector configuration. |
| Network, 300 | The 1430 K, 9 ms and tenfold CO deficit lack an identified calculation or case. | Supply an ablation table with representative conditions and outputs. |
| Chemistry, 336 | The 250–300 kJ/kg vaporization enthalpy and 15 K temperature effect lack specified thermodynamic states. | Give a temperature-dependent enthalpy calculation with reference states. |
| Chemistry, 336 | The 4.5% NOₓ response and corrected HEFA bias lack an explicit sensitivity calculation. | Show matched-stoichiometry reruns. |
| Inputs, 343–354 | Actual values of several assumed inputs are absent, although ranges are given. | Publish the nominal \(r_p\), \(b\), reactor volumes, wall temperatures and surface areas. |
| Inputs, 353 | The pipe-flow estimate of 166 W m⁻² K⁻¹ is unsupported. | State the correlation, hydraulic diameter, properties, Reynolds number and evaluation temperature. |
| Calibration, 387 | The temperature sensitivity \(\mu^*=10.1\) lacks units and normalization. | Define the output scaling for every Morris index. |
| Results, 438 | The standardized regression lacks its exact population, coefficients' uncertainties and diagnostics. | Provide a compact regression table. |
| Results, 442 | The claim of 100–190 K subcooling is inferred from atmospheric distillation data without a pressure-dependent calculation. | Supply a documented phase-equilibrium estimate using local fuel temperature and pressure. |
| Results, 442 | Smooth saturation is said to fit equally well without a model or comparison metric. | Give the saturation function, parameters and a day-blocked comparison. |
| Results, 476, 489, 494 | Multiple uncertainties appear without consistent identification of their calculation. | Label each as regression SE, bootstrap SD, confidence interval or replicate scatter. |
| Results, 489, 496 | Combustion efficiency is reported extensively without its defining equation. | Add the efficiency equation, heating values, assumed UHC composition and treatment of unmeasured species. |
| Results, 511 | Four partner-selection rules and an exponent spread of 0.045 are mentioned but not specified. | List the rules and resulting exponents. |
| Model results, 576–578 | The 85% pilot contribution and approximately 25% prompt NO contribution lack a pathway-accounting method. | Explain net production, recycle accounting, reaction classification and normalization. |
| Model results, 598–602 | The 12–16 K increase and 15–19% thermal-NO estimate cannot be reconstructed. | Give the equilibrium calculation, initial temperatures, oxygen-atom concentrations and rate ratio. |
| Model results, 613 | The 60% plausibility threshold is arbitrary. | Supply a physical constraint or remove the threshold. |
| Model results, 636 | The all-circuits slope of 0.0139 has no supporting case count, temperature definition or uncertainty. | Show the corresponding fit and direct statistical comparison. |
| Appendix A, 772 | An 8–21 s lag is accepted as line transit without a transport calculation. | Estimate line residence time or demonstrate synchronization using step responses. |
| Appendix A, 789 | FTIR hydrocarbons are represented as FID-equivalent UHC without response factors. | Provide the summation, carbon numbers, surrogate treatment and detection limits. |
| Appendix A, 793 | Re-wetting, low-SNR classification and inverted-window corrections are inadequately documented. | Give the correction equations, thresholds and sensitivity to exclusion. |
| Appendix B, 802 | \(\beta\) is central to the interpretation but has no defining equation. | Derive the inferred nitrogen fraction explicitly. |
| Appendix C, 888 | FTIR resolution of order \(10^{-2}\) lacks a defined quantity or source. | Supply species-specific resolution or remove the comparison. |
| Appendix E, 915 | Isolated-PSR exponents of 0.14–0.17 and 0.26–0.30 lack reactor conditions. | Give inlet state, residence time, heat loss, pressure range and calculation method. |

The earlier [2023 ASCENT annual report](https://s3.wp.wsu.edu/uploads/sites/2479/2024/04/ASCENT-Project-067-2023-Annual-Report.pdf#page=5) actually describes five 0.38 mm sampling holes positioned between 5% and 45% of channel height along the width centreline. Verify whether this is the same probe throughout the present database. If so, the sampling geometry deserves explicit discussion because it relies on spatial symmetry and appropriate flow weighting.

## D. Overstatements and unsupported causal conclusions

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Introduction, 121 | EI-basis agreement is said to directly establish probe representativeness. | Describe it as a bulk carbon-closure check. |
| Data reduction, 235–237 | CO₂ agreement is used to establish oxygen-free film composition independently of the doubtful oxygen sensor. | Establish film identity from the supply system and use CO₂ to test dilution consistency. |
| Network, 276 | The network is claimed to determine which physical regions set measured emissions. | State that it provides a conditional allocation within the assumed network. |
| Network, 287–288 | “The injector does not know which fuel it carries” dismisses fuel-dependent atomization. | State explicitly that fuel-independent unmixedness is a parsimonious modelling assumption. |
| Network, 300 | The film is presented as the necessary mechanism allowing CO survival. | Limit the statement to the tested network formulations. |
| Results, 442 | Flash boiling is excluded without sufficiently established local conditions. | State that the available temperature estimates make bulk flashing unlikely near the bend. |
| Results, 496 | The fuel ordering of CO is stronger than the campaign and matching evidence permits. | Report it as an observed ordering conditional on the chosen matching procedure. |
| Results, 496 | All efficiency shortfall is attributed to the lean limit. | Describe the observed association and quantify alternative operating-condition effects. |
| Results, 518 | The low predicted exponent is assigned a unique physical cause. | Demonstrate the cause through an actual finite-mixing-time calculation. |
| Results, 631–632 | The residual at 478 K is identified uniquely as the signature of saturation. | Present saturation as one possible contributor. |
| Results, 636 | Two similar point slopes are interpreted as proving that main heating accounts for the full response. | State that the slopes are consistent over the restricted range. |
| Results, 647 | The data are claimed to favour a particular near-stoichiometric distribution. | Restrict preference to the specific network comparison performed. |
| Results, 688 | Non-identification of \(S_{589}\) is used to establish equivalence between a broad Gaussian and a second mode. | Fit and compare those distributions directly. |
| Results, 691 | A finite-length mixer is called the identified remedy for pilot-only CO. | Describe it as a proposed remedy until demonstrated. |
| Results, 691 | Pilot-only CO is called a bound without establishing either its direction or mathematical validity. | Call it an unsuccessful conditional prediction. |
| Appendix B, 805–808 | Similar density/LHV values and unchanged analyzer columns are said to exclude fuel-lot and recipe changes. | State that those observations provide limited evidence against such changes. |
| Appendix E, 916–920 | A particular exponent is said to require post-flame NO formation. | Present the inference as a candidate explanation contingent on the assumed kinetics and mixing. |

## E. Excessive numerical precision and unfinished presentation

| Location | Problem | Recommended treatment |
|---|---|---|
| Fuel table | Jet A H/C = 1.900 despite its assumed origin | Use 1.90 and identify the assumed range. |
| Model inputs | \(a_{\rm pilot}=0.1362\) despite ±20% sensitivity | Retain the exact software input in a parameter table, use approximately 0.136 in physical interpretation. |
| Data reduction | \(2\times10^{-14}\) agreement | Describe as numerical agreement to machine precision. |
| Results | Breakpoint of 449 K with a 409–458 K interval | Use approximately 450 K outside the fitted-results table. |
| Results | HEFA and GS190 recovery of 106% and 101% | Use approximately 100%, given three test days per fuel. |
| Results | GS190 comparison of 0.0136 and 0.0139 | Use approximately 0.014 and provide both uncertainties. |
| Results | Efficiency of 99.92% without quantified systematic uncertainty | Supply uncertainty or use approximately 99.9%. |
| Model table | Interim parameter profiles and pending points | Complete the calculations before submission. |
| Experiment | Nominal geometry awaiting drawing verification | Verify before submission. |
| Appendix C | Unresolved citation comments for Fletcher–Heywood and Ballal–Lefebvre | Complete and verify the bibliography. |
| Acknowledgments | “Acknowledgments to be added.” | Complete before submission. |

For balance, I independently checked the reported duct volume. Integrating the stated rectangular geometry with a linear contraction gives approximately **4.6813 L**, consistent with the manuscript's 4.681 L. The test-matrix totals and the reported transformation from \(\kappa_d\) to \(f(589\,\mathrm K)\) also check out.

---

# 4. What this work makes me think of

## 4.1 The most interesting result may be the saturation itself

The observation that the NOₓ response declines from approximately 0.058 to 0.015 g kg⁻¹ K⁻¹ is a reduction in sensitivity of almost 75%.

That is potentially more informative than the overall 48–69% increase.

It suggests a change in the relative importance of a fuel-preparation process as temperature increases. A property-based explanation could be considerably more transferable between injectors than a fitted linear near-stoichiometric fraction.

I would investigate whether the response collapses more convincingly against:

- Fuel viscosity.
- Liquid density.
- Injection momentum.
- Estimated evaporation timescale.
- Fuel subcooling.
- A dimensionless ratio of evaporation to mixing time.

The most useful result would be discovering whether different fuels approach a common limiting response when described using the appropriate physical variable.

## 4.2 The model may be predicting a much larger change in total unmixedness than the fitted parameters suggest

This is an insight I think the authors should pursue quantitatively.

Consider the manuscript's representative main-zone mean \(\bar\phi=0.40\), with \(f=0.11\) of the fuel burning at stoichiometric conditions.

The fraction of main air assigned to that component is

\[
w=f\bar\phi=0.044.
\]

The remaining lean component must have mean equivalence ratio

\[
\phi_l=\frac{(1-f)\bar\phi}{1-f\bar\phi}
       \approx0.372.
\]

Even ignoring fluctuations within that lean component, the resulting relative standard deviation of the complete main distribution is

\[
S_{\rm total}
=
\frac{\sqrt{w(1-\bar\phi)^2+
(1-w)(\phi_l-\bar\phi)^2}}{\bar\phi}
\approx0.32.
\]

Thus, the proposed two-mode fit implies that overall main-stream unmixedness approximately doubles relative to the cold fitted value of 0.157, even though the hot Gaussian component narrows to 0.036.

This is a strong, physically testable prediction.

It also demonstrates why reporting only the fitted Gaussian width can be misleading. I would report the total variance, skewness and fuel fraction above selected local equivalence ratios for both formulations.

## 4.3 Fuel heating may be redistributing combustion between regions without changing global operating conditions

The reported sensitivity to heating the main circuit, combined with the previously observed inward movement of the main flame, makes me particularly interested in **pilot–main interaction**.

A hotter main spray could change:

- Where vaporized fuel first encounters pilot products.
- How rapidly lean main reactants consume hot recirculated gas.
- The residence time of near-stoichiometric gas.
- The fraction of pilot products exposed to oxygen during mixing.

These mechanisms can change NO formation without requiring the proposed discrete main-fuel population.

This is why the evidence for the main circuit is stronger than the evidence for the particular near-stoichiometric mechanism.

## 4.4 The nitrogen film may constitute a separate scientific contribution

If the CO prediction genuinely depends this strongly on nitrogen entrainment, the rig becomes an interesting experiment in post-flame quenching and extractive-emissions interpretation.

An especially valuable experiment would hold combustor operation fixed while varying nitrogen film flow or temperature within allowable rig operating limits.

The model predicts substantial changes in CO and comparatively little change in NOₓ. That is a clear discriminating prediction.

Such a result could establish how much of the measured CO belongs to primary combustion and how much develops through the downstream thermal history of this optical facility.

## 4.5 The pressure discrepancy could become a better model-validation target than absolute emissions

The network reproduces some NOₓ levels while substantially underpredicting the pressure exponent.

That is scientifically useful because matching an emission level can involve compensating errors. Matching its response to independent changes in pressure, equivalence ratio and fuel temperature is more demanding.

I would design the next campaign around the response surface

\[
EI_{\mathrm{NO_x}}(\phi,T_f,P,T_3)
\]

and particularly the mixed sensitivity

\[
\frac{\partial^2\ln EI_{\mathrm{NO_x}}}
{\partial T_f\,\partial\ln P}.
\]

This directly tests whether the additional NOₓ associated with heating has a different pressure dependence from the baseline NOₓ.

The predicted sign should remain open until competing mechanisms have been evaluated.

## 4.6 The broader engineering implication

The work raises a potentially important aircraft-engine design question.

Fuel heating may introduce a trade-off between thermal-management capability, soot reduction, combustion completeness and NOₓ formation. That trade-off could differ materially between conventional and paraffinic fuels.

A combined analysis of these gaseous-emissions measurements with the programme's existing soot, flame-imaging and combustion-dynamics measurements could be particularly compelling.

That is where I see the greatest opportunity for a lasting journal contribution.

---

# TOP 5 — Changes I would make before submission

1. **Correct the central mechanism claim.** The complete two-mode network reproduces 57% of the slope. Its incremental improvement is approximately 27 percentage points, with substantial pilot involvement.

2. **Correct the factor-of-2.54 wall-area error and rerun the final model.** Complete the parameter profiles and demonstrate sensitivity to the assumed flow-field inputs.

3. **Audit every comparison for pressure and case-selection contamination.** Resolve the eight hot lean cases, use the strictly 1 MPa Jet A slope and compare networks on identical observations.

4. **Establish experimental accuracy alongside repeatability.** Quantify campaign offsets, analyzer uncertainty and sampling limitations, then propagate them through fuel comparisons and heating trends.

5. **Make the nonlinear experimental response the central contribution.** Present the main-only experiment prominently, calculate the enthalpy-only response explicitly, and retain near-stoichiometric combustion and finite-rate mixing as testable physical hypotheses.