# Independent technical review — GT2027-203162

**Manuscript:** *Effect of Fuel Type and Temperature on Emissions in High-Pressure Swirl-Stabilized Flames*

I read the entire 903-line manuscript, including Appendices A–E. I independently checked the arithmetic, physical reasoning, consistency of the reported results, and selected external references.

The directory contains the LaTeX source but no figures, bibliography database, experimental data, or model code. Consequently, I can evaluate the scientific arguments and internal consistency, but cannot independently reproduce the fits or assess the actual figures. I distinguish demonstrated errors from matters requiring verification below.

No files were modified.

# 1. Conference recommendation

## **Major revision — I would recommend acceptance after substantial revision.**

I would advocate for this paper in the Combustion, Fuels and Emissions track. The experiment is valuable, the engineering question is relevant, and there is enough substantive material for a good Turbo Expo paper.

I would **not accept the present manuscript without another review**. Several problems affect the central scientific conclusions, beyond presentation or completeness.

My assessment:

| Criterion | Rating | Assessment |
|---|---:|---|
| Relevance to Turbo Expo | 9/10 | Strong connection to engine thermal management and emissions |
| Experimental contribution | 8/10 | Valuable operating envelope and comparative dataset |
| Originality | 6/10 | Meaningful extension, considerable overlap with previous work |
| Experimental credibility | 6/10 | Good repeatability, unresolved systematic uncertainty |
| Modelling contribution | 6/10 | Interesting architecture, limited predictive validation |
| Physical interpretation | 5/10 | Plausible hypotheses presented too conclusively |
| Statistical treatment | 6/10 | Better than many experimental papers, but incomplete |
| Reproducibility | 4/10 | Essential information missing |
| Manuscript readiness | 4/10 | Numerous unresolved inconsistencies and placeholders |

### What I particularly like

1. **The experimental dataset is worth publishing.** Three fuels, 262 cases, 21 test days, independently heated circuits, pressure variation, and two operating modes constitute a useful experimental resource.

2. **The slowing of NOₓ formation with increasing fuel temperature is interesting.** This may be the strongest result in the paper. The apparent change in sensitivity around 450 K deserves more prominence than the fitted reactor-network parameters.

3. **The nitrogen-film investigation is unusually thoughtful.** Recognizing that a nitrogen purge approaching half the air mass flow affects interpretation of the exhaust is important. The distinction between metered and carbon-balance emission indices is useful.

4. **The authors make a serious attempt to falsify their model.** Reporting the regression comparison, failed pilot-only prediction, unidentified parameter, pressure-exponent discrepancy, and calibration dependence substantially increases my confidence in the authors' scientific judgment.

5. **The paper recognizes correlated measurements.** Resampling test days instead of treating hundreds of operating points as independent observations is appropriate.

6. **The disagreement between the model and experiment contains physical information.** The combination of the missing NOₓ temperature sensitivity, weak pressure exponent, and excessive pilot-only CO is potentially more interesting than the successful fits.

## Major weaknesses, ranked by severity

### 1. The evidence does not establish the proposed NOₓ mechanism

**Severity: Critical**

The manuscript repeatedly describes the near-stoichiometric main-fuel mechanism as *sufficient*.

It is not sufficient to reproduce the measured Jet A response.

| Quantity | Result |
|---|---:|
| Measured Jet A slope | 0.041 g/kg/K |
| Baseline model slope | 0.013 g/kg/K |
| Two-mode model slope | Approximately 0.026 g/kg/K |
| Remaining discrepancy | Approximately 36% |
| Two-mode recovery with baseline \(S_{589}\) retained | 35% |
| Two-mode recovery with \(S_{589}\) refitted | 64% |

The most damaging observation is in the limitations table. Holding the hot-fuel unmixedness at its baseline value reduces the improvement from 33 percentage points to approximately four.

Furthermore, of the modelled 4.9 g/kg increase, the manuscript attributes 2.8 g/kg to the pilot and 2.2 g/kg to the new main-fuel bin. More than half the modelled increase therefore arises through the pilot, partly because the shared unmixedness parameter changes to a poorly identified value.

The proposed mechanism is confounded with:

- Pilot unmixedness.
- Main-stream unmixedness.
- Recirculation.
- The assumed pilot air fraction.
- The imposed temperature dependence of the additional bin.

The test-day-grouped improvement in total misfit is also reported as statistically insignificant.

**Required revision:** Describe the result as a demonstration that introducing a hot main-fuel population can improve the calculated fuel-temperature sensitivity, conditional on the assumed network. Remove the claim of sufficiency for explaining the measured effect.

At minimum, compare three additional calculations:

- Variable pilot unmixedness with fixed main unmixedness.
- Variable main unmixedness with fixed pilot unmixedness.
- The additional main-fuel bin with independently constrained pilot unmixedness.

These would considerably strengthen the paper without requiring new experiments.

### 2. The experimental and calibration populations are internally inconsistent

**Severity: Critical**

I cannot reconstruct which cases produced several headline results.

The strongest example is the assertion that all 52 calibration cases belong to the 92-case Jet A temperature-slope dataset.

The temperature-slope dataset is restricted to

\[
0.47\leq\phi\leq0.51.
\]

The calibration cases reportedly have pilot equivalence ratios from 0.97 to 1.31 and main equivalence ratios from 0.36 to 0.46.

Using the paper's own definitions,

\[
\phi_p=\phi\frac{s_p}{a_p},
\qquad
\phi_m=\phi\frac{1-s_p}{1-a_p},
\]

with \(a_p=0.1362\) and \(0.288\leq s_p\leq0.315\), the maximum achievable values in that slope dataset are

\[
\phi_{p,\max}=1.180,\qquad
\phi_{m,\max}=0.420.
\]

The reported calibration extrema of 1.31 and 0.46 therefore cannot occur within the stated slope dataset under those definitions.

There are multiple additional inconsistencies involving 89 versus 92 cases, 1 versus 2 MPa, 38 versus 66 HEFA cases, and pressure-pair counts.

**Required revision:** Generate all population counts directly from one case-level analysis table. Include a supplementary table containing case ID, day, configuration, fuel, pressure, temperature, equivalence ratio, flags, calibration membership, and every analysis-set membership.

This is essential because the statistical interpretation depends on which observations are independent and which were fitted.

### 3. The uncertainty treatment does not adequately address systematic effects

**Severity: Major**

The treatment of repeatability is good. The treatment of measurement accuracy is incomplete.

The manuscript identifies:

- An unresolved 4.6% campaign-dependent closure change.
- No documented CO₂ span history.
- An unreliable oxygen measurement.
- A possible equivalence-ratio uncertainty of 3%.
- Condensation, drift, low signal-to-noise ratios, and short measurement windows.
- Different injector configurations.

These are individually acknowledged but insufficiently propagated into the scientific conclusions.

Consider the reported pooled NOₓ sensitivity of 5.5 g/kg per 0.1 in \(\phi\). At \(\phi=0.49\), the proposed campaign offset corresponds approximately to

\[
\Delta EI_{\mathrm{NO_x}}
\approx 55(0.49)(0.046)
=1.24\ \mathrm{g/kg}.
\]

That is approximately 14–18% of the fitted Jet A heating increase between 366 and 589 K. It is even more consequential for comparisons between fuels.

A fuel-temperature effect within one day is comparatively robust against a constant calibration offset. A comparison between fuels measured in different campaigns is substantially more vulnerable.

**Required revision:**

- Repeat the principal analysis using within-day variation.
- Report leave-one-day-out sensitivity.
- Repeat the fits excluding flagged cases.
- Perturb the campaign equivalence-ratio scales and analyzer spans over justified ranges.
- State which conclusions survive these perturbations.

I would retain the experimental temperature dependence even if some quantitative fuel rankings have to be withdrawn.

### 4. The claimed CO advantage over regression requires an urgent audit

**Severity: Major**

Lines 532–538 report that a regression using equivalence ratio and fuel temperature underpredicts HEFA-SPK and GS190 CO by factors of 200–300.

That result is sufficiently surprising that I would require additional evidence before accepting it.

The manuscript reports measured matched-condition CO ratios of approximately 1.30 and 0.83 relative to Jet A. It also reports similar measured temperature sensitivities for Jet A and HEFA-SPK. Many of the alternative-fuel cases occupy the nominal Jet A calibration temperature range.

A factor of 200–300 corresponds to a logarithmic discrepancy of approximately 5.3–5.7. It is difficult to reconcile with the rest of the reported behaviour.

Possible explanations to investigate include inconsistent preprocessing, different case populations, temperature units, unstable regression coefficients, index alignment, or a transcription error.

**Required revision:** Publish the regression coefficients, predictor units, calibration ranges, and bias/RMS results beside the network results for every set. Include several example case predictions and distinguish interpolation from extrapolation.

Until then, I would remove the regression-based claim of superior CO transfer from the abstract and conclusion.

### 5. The physical assumptions dominating the model remain inadequately constrained

**Severity: Major**

The sensitivity screening finds that five flow-field inputs influence NOₓ more strongly than the initially free parameters. Four remain assumed, yet the paper reports relatively precise fitted parameters and zone contributions.

The nominal pilot stoichiometric crossing illustrates the problem:

\[
\phi_{\mathrm{global,st}}=\frac{a_p}{s_p}
=\frac{0.1362}{0.30}=0.454.
\]

With the stated ±20% pilot-air-share screening range, that crossing moves between approximately **0.36 and 0.54**.

That encompasses almost the entire experimentally important range.

The interpretation of the change in NOₓ sensitivity around pilot stoichiometry therefore depends strongly on an input that has not been independently established.

The screening was also conducted on an earlier model version, and the wall areas contain an acknowledged factor-of-2.54 error.

**Required revision:** Correct the geometry, rerun the screening on the final network, and propagate the important assumed inputs into the reported slopes, zone fractions, pressure exponents, and fitted \(f\).

Parameter uncertainty conditional on a single assumed flow field is insufficient.

### 6. Novelty relative to earlier work is overstated

**Severity: Major**

This is an important issue that I checked externally.

The [ASCENT Project 067 2022 Annual Report](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/ASCENT-Project-067-2022-Annual-Report.pdf) already reports:

- Heated Jet A and GS190 measurements.
- Operation at approximately 1 and 2 MPa.
- Reduced temperature sensitivity at the upper heating interval.
- A proposed change in main-fuel distribution.
- Near-stoichiometric pockets as an explanation for additional thermal NOₓ.

The [April 2023 ASCENT presentation](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/1330-04_27_A67_FAA-HFC_ASCENTMeeting_20230427_final.pdf) explicitly reports the 72% increase currently associated with a missing citation.

Interestingly, the [2023 Annual Report](https://s3.wp.wsu.edu/uploads/sites/2479/2024/04/ASCENT-Project-067-2023-Annual-Report.pdf) discusses stronger temperature sensitivity in the pilot as another explanation.

This earlier disagreement is scientifically useful. It provides an excellent motivation for the present modelling exercise.

**Required revision:** Clearly identify reused measurements, newly acquired measurements, new reductions, and new interpretations. Position the contribution around the expanded dataset, HEFA comparison, quantified slowing, improved reduction, and quantitative testing of previously proposed mechanisms.

### 7. The manuscript is unfinished

**Severity: Major for submission readiness**

The missing citation, unconfirmed geometry, missing probe dimensions, unknown heater setpoint, incomplete acknowledgments, broken sentence, and references to future journal work are unacceptable in a submitted technical paper.

These are straightforward to correct, but their collective presence suggests the manuscript has not undergone a final scientific consistency check.

## Minimum changes for conference acceptance

I would require the following before recommending acceptance:

- Reconcile the experimental populations and numerical inconsistencies.
- Establish the incremental contribution over earlier publications and reports.
- Demonstrate that the principal experimental trends survive reasonable uncertainty and case-selection changes.
- Correct the heat-transfer geometry and audit the regression comparison.
- Reframe the model as a conditional hypothesis test.
- Complete the experimental methods and references.

**I would not require a new experimental campaign for conference acceptance**, provided the authors narrow the unsupported claims appropriately.

---

# 2. Suitability for the Journal of Engineering for Gas Turbines and Power

## **Recommendation: Do not recommend direct journal publication in its present form.**

The subject is squarely within [JEGTP's technical scope](https://www.asme.org/getmedia/431975b0-e898-41b7-aae9-a83b3e36d5ab/2025_asmedc_catalog.pdf). The work has journal potential, particularly because heated-fuel effects connect propulsion thermal management with combustion performance.

The present manuscript contains a promising journal research question, but it does not yet resolve it convincingly.

### Journal-level strengths

- A relatively extensive high-pressure experimental dataset.
- A physically relevant connection between fuel preheating and emissions.
- Potentially valuable measurements with paraffinic fuels.
- A genuinely interesting treatment of the nitrogen film.
- A reactor network whose failures expose limitations in conventional combustion zoning.
- Explicit recognition of alternative explanations.

### Journal-level weaknesses

#### A. Mechanistic discrimination is missing

The paper cannot currently distinguish between:

- More near-stoichiometric main-fuel pockets.
- Changes in pilot combustion.
- Altered flame anchoring.
- Changes in recirculation.
- Changes in the residence time of hot gases.
- Changes in combustion dynamics.

Adding a prescribed temperature-dependent source of NOₓ to a model that underpredicts temperature sensitivity is a reasonable modelling experiment. It is weak evidence for identifying the actual mechanism.

#### B. The fuel comparison lacks independent physical representation

All three fuels use essentially the same chemical mechanism and the same unmixedness relationships.

The model consequently cannot establish why the fuels respond differently. It predicts nearly identical absolute temperature slopes, which happen to agree more closely with the two smaller measured slopes.

For a journal paper with fuel type prominently in the title, I would expect either substantially stronger experimental evidence of fuel-specific behaviour or a physical model capable of representing that behaviour.

#### C. The validation is insufficiently independent

The calibration targets the two endpoints that largely determine the slope being investigated. Most of the Jet A comparison is concentrated in two days. The interpolation cases share hardware and campaign history with the calibration cases.

The screening itself has already used non-Jet-A and pilot-only cases.

A journal-level validation should demonstrate performance when both fitting and model selection are separated from the evaluated data.

#### D. The reduced model has unresolved physical and numerical limitations

These include the instantaneous mixer, gas-phase fuel injection, shared unmixedness, assumed recirculation, inappropriate pilot-only CO prediction, missing pressure dependence, and unvalidated film-entrainment law.

The model can still be useful. The paper needs to establish which conclusions remain stable when these assumptions change.

## What I would want in a journal version

| Priority | Addition | Scientific purpose |
|---|---|---|
| 1 | Independently heat pilot and main circuits | Identify which circuit produces the additional NOₓ |
| 2 | Measure at multiple pressures and fuel temperatures | Determine whether the NOₓ pressure dependence changes with heating |
| 3 | Apply spatially resolved NO, fuel-distribution, or flame diagnostics | Locate the additional NO-forming regions |
| 4 | Introduce finite-rate mixing and validate it independently | Test the proposed common cause of the pressure and pilot-only CO discrepancies |
| 5 | Establish measurement-system accuracy and sample recovery | Separate combustion effects from sampling effects |
| 6 | Perform day-blocked model validation and input-uncertainty propagation | Establish predictive capability |
| 7 | Improve fuel thermodynamics and fuel-specific representation | Distinguish physical and chemical fuel effects |

I would not insist that every item be completed. A carefully controlled experiment that discriminates between the leading mechanisms would do more for the journal paper than adding several additional adjustable model parameters.

**My preferred journal version would centre on identifying the origin of the heated-fuel NOₓ increase.** It would retain the expanded emissions dataset as supporting evidence.

---

# 3. What this work makes me think of

## 3.1 The diminishing NOₓ sensitivity may be the most important result

The reported piecewise slopes are

\[
\frac{dEI_{\mathrm{NO_x}}}{dT_f}
=
\begin{cases}
0.058,&T_f<449\ \mathrm K,\\
0.015,&T_f>449\ \mathrm K.
\end{cases}
\]

The sensitivity decreases by a factor of approximately **3.9**.

Using the reported fit, I obtain

\[
\Delta EI_{366\rightarrow589}
=0.058(83)+0.015(140)
=6.914\ \mathrm{g/kg}.
\]

The increase reached by 478 K is

\[
0.058(83)+0.015(29)=5.249\ \mathrm{g/kg},
\]

or **75.9%** of the predicted total. That particular manuscript claim checks out.

This has a potentially important engineering implication. The incremental emissions penalty associated with absorbing additional heat into the fuel may diminish considerably at higher temperatures.

I would investigate whether the relevant independent variable is actually fuel temperature, or a temperature-dependent quantity such as:

- Fuel density at injection.
- Liquid viscosity.
- Injection momentum ratio.
- Droplet evaporation time relative to mixing time.
- The fraction of the fuel vaporized before reaching the reaction zone.

A collapse of the three fuels onto a physically motivated variable would be a substantially stronger result than three separate linear slopes.

## 3.2 The pilot may still be responsible for much of the effect

The paper's own model provides an argument for investigating the pilot more seriously.

At nominal conditions,

\[
\phi_p\approx1.08,\qquad \phi_m\approx0.40
\]

for a global equivalence ratio of 0.49.

A change in the distribution of fuel around an approximately stoichiometric pilot can affect the hot reacting population substantially. In fact, the model already produces much of its improved response through this route.

The reduced pilot-only heating sensitivity is insufficient to dismiss the pilot mechanism. Pilot-only operation has different pressure, inlet temperature, pilot equivalence ratio, surrounding flow, and mixing conditions.

The cleanest experiment would be a factorial heating matrix:

| Pilot temperature | Main temperature | Information obtained |
|---:|---:|---|
| 366 K | 366 K | Reference |
| 589 K | 366 K | Pilot heating effect |
| 366 K | 589 K | Main heating effect |
| 589 K | 589 K | Combined effect and interaction |

This would answer a question the current dataset fundamentally cannot resolve.

## 3.3 The pressure exponent could become a diagnostic of the mechanism

The measured and modelled exponents differ substantially. I would treat that discrepancy as a primary result.

For two additive NOₓ contributions with approximate pressure dependences \(P^{n_1}\) and \(P^{n_2}\),

\[
n_{\mathrm{eff}}
=
\frac{n_1EI_1+n_2EI_2}{EI_1+EI_2}.
\]

The measured effective exponent can therefore constrain competing contributions if their individual pressure dependences are independently characterized.

The particularly informative quantity would be

\[
\frac{\partial^2\ln EI_{\mathrm{NO_x}}}
{\partial T_f\,\partial\ln P}.
\]

Does the pressure exponent increase, decrease, or remain constant with fuel heating?

That is a much stronger mechanism question than whether a network reproduces a single pressure exponent at 589 K. The proposed interpretation in Appendix E is promising, although the manuscript overstates how uniquely the answer would identify a mechanism.

## 3.4 The nitrogen film deserves its own experimental investigation

The film adds approximately 47% of the combustion air mass. Ignoring the comparatively small fuel flow, it represents approximately

\[
\frac{0.47}{1+0.47}=32\%
\]

of the exhaust mass.

That is a very substantial intervention in post-flame chemistry.

If the model is correct, the measured CO depends strongly on the experimental rig's particular cooling arrangement. This would limit the applicability of the measured CO levels to an engine combustor with a different liner-cooling system.

A controlled film-flow or film-temperature variation, subject to the rig's operating constraints, would provide a direct test of the most distinctive part of the reactor network.

It could also establish whether the observed fuel-temperature dependence of CO survives changes in the wall-quenching environment.

## 3.5 A combined soot–NOₓ–CO study could be especially valuable

The laboratory already has related soot, flow-field, and flame-dynamics investigations.

The [2025 ASCENT Annual Report](https://s3.wp.wsu.edu/uploads/sites/2479/2026/04/ASCENT-Project-067-2025-Annual-Report.pdf) also describes development of a high-speed NO PLIF diagnostic.

Combining those measurements at genuinely matched conditions could address whether fuel heating redistributes carbon and nitrogen chemistry through a common change in flame structure.

The broader engineering question is compelling:

**Can fuel thermal management improve combustion efficiency and particulate emissions while limiting the associated NOₓ penalty?**

That is a potentially strong journal contribution.

---

# 4. Detailed factual and consistency audit

Line numbers refer to `main_nocomments.tex`.

I use **Error** for demonstrable problems, **Conflict** for incompatible or unreconciled manuscript statements, and **Unsupported** when the conclusion or numerical value lacks sufficient evidence. The latter does not necessarily mean the value is false.

## A. Abstract, introduction and experimental description

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Abstract, 76 | **Conflict.** The opening suggests operation at about 1 MPa throughout, despite substantial 0.5 MPa and 2 MPa subsets. | State the complete pressure range and identify the principal comparison pressure. |
| Abstract, 76 | **Unsupported.** The 48–69% increase looks like an uncertainty interval but represents two different fitted models. | Explicitly identify the two model-dependent estimates and provide statistical uncertainty separately. |
| Abstract, 76 | **Conflict.** GS190's slope is presented alongside the other two without disclosing its different \(\phi\) interval. | Give the GS190 interval or remove the direct numerical comparison. |
| Abstract, 76 | **Unsupported.** The sensible-heat contribution is presented as an established physical partition. | Describe it as a conditional thermal-NO estimate. |
| Abstract, 76 | **Unsupported.** The proposed mechanism is described as sufficient despite recovering 64% of the Jet A slope. | State that it partially recovers the measured sensitivity. |
| Introduction, 112 | **Error.** The cited [14 CFR §34.31](https://www.law.cornell.edu/cfr/text/14/34.31) concerns smoke from in-use engines. | Cite applicable gaseous-emission requirements, including [40 CFR §1031.30](https://www.law.cornell.edu/cfr/text/40/1031.30). |
| Introduction, 112 | **Conflict.** The absence of heated paraffinic-fuel emissions measurements is contradicted by the GS190 work described four lines later. | Narrow the claim to the particular HEFA-SPK dataset or comparison genuinely missing from the literature. |
| Introduction, 116 | **Error.** Missing follow-on citation. | Cite the 2022 ASCENT report and 2023 presentation identified above, or the corresponding published paper if available. |
| Introduction, 120 | **Unsupported.** The text announces three research gaps but develops only the first explicitly. | Enumerate the three gaps or remove the count. |
| Introduction, 122 | **Conflict.** The paper promises every EI on both bases, while Results explicitly reports only carbon-balance EIs. | Supply both in supplementary material or narrow the stated contribution. |
| Introduction, 122 | **Unsupported.** The EI ratio is said to directly establish probe representativeness. | Call it a carbon-closure diagnostic sensitive to multiple error sources. |
| Nomenclature, 92–105 | **Error.** Fixed equation numbers 1–3 refer to equations located after the two main-text equations. | Use `\eqref` for all equation references. |
| Nomenclature, 99 | **Conflict.** \(S\) is described as main-stream unmixedness although it is imposed on all three fuel sections. | Define it as shared section-relative unmixedness. |
| Nomenclature, 87–106 | **Omission.** \(P_4\), the principal pressure variable in the analysis, is undefined. | Define measurement station, static/total basis, and absolute pressure. |
| Combustor, 143–145 | **Unsupported.** The manuscript says film mixing is established while the geometry remains provisional. | Verify the physical dimensions and distinguish mean composition from spatial mixing. |
| Fuel table, 149–175 | **Conflict.** HEFA hydrogen content is certificate-based, but Results says its H/C awaits a certificate. | Identify which lots the certificate represents and whether all campaign fuels are covered. |
| Fuel table, 152 | **Attribution.** Jet A reference values are attributed inconsistently. | Cite the actual property source. The [Stanford HyChem A2 data](https://web.stanford.edu/group/haiwanglab/HyChem/fuels/A2_spec.html) confirm H/C 1.90 and 158.6 g/mol. |
| Fuel table, 152–175 | **Unsupported.** The HEFA molecular mass and reinterpretation of misprinted viscosity labels lack traceable derivations. | Supply report identifiers, calculation methods, and corrected documentation. |
| Fuel heating, 178 | **Unsupported.** Thermal decomposition is presumed prevented without residence-time or chemical evidence. | Report estimated exposure time and temperature, or acknowledge possible decomposition. |
| Diagnostics, 182–184 | **Incomplete.** Probe hole diameter and vessel heater setpoint are missing. | Verify against drawings and logs. The 2022 ASCENT report specifies five 0.38 mm holes for its probe. |
| Diagnostics, 182–188 | **Omission.** Probe configuration history is unclear. Earlier project reporting documents a replacement sampling probe. | Map probe design and sampling configuration to campaigns and cases. |
| Diagnostics, 186–188 | **Omission.** No species-specific FTIR calibration, detection limit, interference, or uncertainty information. | Add measurement ranges and validation records for at least CO₂, CO, NO and NO₂. |
| Test matrix, 192–216 | **Omission.** Five missing fuel temperatures are identified without showing their treatment in subsequent datasets. | Include explicit exclusion and availability rules in the analysis-set table. |

## B. Data reduction and uncertainty

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Reduction, 232–240 | **Conflict.** Exact dilution independence is asserted before acknowledging a finite ambient-CO₂ correction. | State approximate independence under chemically inert dilution. |
| Reduction, 236 | **Unsupported.** The 96 Jet A cases used to establish film closure are not defined. | Specify selection criteria, pressure, campaign and configuration. |
| Reduction, 236–238 | **Overclaim.** Agreement of an integrated carbon measurement cannot establish spatially complete mixing. | State that the result is consistent with the expected integrated carbon concentration. |
| Reduction, 238–240 | **Conflict.** CO₂ closure is presented as independently establishing oxygen-free film, despite uncertainty in the O₂ channel. | Establish the supplied gas from facility records and use carbon closure to assess dilution. |
| Reduction, 240 | **Quantitative concern.** The quoted 0.26–0.38% film correction appears too narrow for the full \(\phi=0.26–0.61\) range. | Report case-level extrema. A simple stoichiometric estimate gives approximately 0.23–0.54% at the nominal film flow. |
| Reduction, 240 | **Unsupported.** Sensor discontinuation for poor reliability is attributed to the manufacturer without a source. | Cite a dated manufacturer communication or remove the attribution. |
| Reduction, 242 | **Qualification.** Both EIs are called linear in species concentration even though carbon-containing species also enter the denominator. | Derive cancellation in the ratio using the common case-specific normalization. |
| Reduction, 244–250 | **Error.** The assertion that only CO₂ span error affects carbon-balance EIs is false. | Include species-specific span, sample loss, UHC conversion, carbon completeness and fuel-composition errors. |
| Reduction, 248–265 | **Unsupported.** A 3% one-standard-deviation equivalence-ratio uncertainty appears without a metering uncertainty budget. | Derive it from measured uncertainties or label it as an assumed sensitivity range. |
| Reduction, 256 | **Omission.** Same-day replicate groups do not explicitly require the same fuel and injector configuration. | State all grouping constraints and distinguish independent repeats from adjacent windows. |
| Reduction, 256 | **Omission.** The 123 cross-day sampling-train candidates are mentioned but no completed comparison is presented. | Report the check or remove the unused analysis. |
| Reduction, 258–268 | **Unsupported.** Sample standard deviation is treated as within-case measurement uncertainty without addressing autocorrelation. | Separate temporal variability, uncertainty of the mean, and systematic accuracy. |
| Reduction, 266–267 | **Overstatement.** CO₂ span errors do not necessarily scale every EI by exactly the same campaign-wide factor. | Quantify the approximation using the actual carbon-species fractions. |
| Reduction, 272 | **Interpretation.** Reproducing legacy processing to machine precision validates implementation agreement only. | Distinguish software verification from physical validation of the equations and instruments. |
| Appendix A, 746 | **Unsupported.** The FTIR window offset is equated with transport time. | Determine delay using measured sample flow, internal volumes, or a transient response test. |
| Appendix A, 746–767 | **Omission.** No sensitivity analysis for the 24 drifting, 14 low-signal, 87 short-window, and four condensed-water cases. | Recompute principal results with these flags excluded individually and collectively. |
| Appendix A, 763 | **Unsupported.** Ambient CO₂ of 412 ppm is used across six years without source or explanation. | Identify it as a fixed processing assumption and quantify its sensitivity. |
| Appendix A, 763 | **Omission.** The FTIR-to-flame-ionization-equivalent hydrocarbon conversion is undefined. | Provide species weights, treatment of the diesel surrogate, and carbon-number convention. |
| Appendix A, 767 | **Omission.** The re-wetting correction, low-SNR definition, and \(\beta\) calculation are absent. | Provide equations, thresholds, and a worked example. |
| Appendix B, 772–777 | **Quantitative concern.** Carbon closure of 1.018 implies approximately \(\beta=0.95\) under a simple nominal dilution balance, unlike the quoted early value of 0.84–0.88. | Provide the exact \(\beta\) equation and reconcile matched campaign populations. |
| Appendix B, 780–784 | **Unsupported.** Similar density and heating values do not exclude a fuel-lot effect on carbon closure. | Compare actual elemental composition and avoid categorical exclusion. |
| Appendix B, 782–784 | **Unsupported.** Identical logged columns cannot exclude changes in instrument processing or calibration. | Check analyzer method files, calibration records and software versions. |

## C. Reactor-network model

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Model introduction, 277–282 | **Conflict.** Residence times are described as geometry-fixed although zone volumes are assumed over a fourfold range. | Distinguish measured geometry from assumed allocation of reactive volume. |
| Network structure, 287–290 | **Unsupported.** A shared unmixedness law for every fuel and circuit is justified by saying the injector does not know the fuel. | Treat this as a simplification and test sensitivity to circuit-specific unmixedness. |
| Network structure, 290 | **Unsupported precision.** A pilot-air fraction of 0.1362 is imposed across operating conditions and configurations. | Document its derivation, configuration dependence and uncertainty. |
| Network structure, 290–292 | **Omission.** The air allocation between the primary and secondary pilot banks is unclear. | Provide the complete section air and fuel balance. |
| Network structure, 294–299 | **Omission.** It is unclear how the two slot-specific entrainment laws combine without double-counting core flow. | Provide the discrete mass-transfer equations across both slot stations. |
| Network structure, 301 | **Ambiguity.** Removing the film could mean removing nitrogen or instantaneously mixing it. These are physically different experiments. | Define the counterfactual and keep total mass and inlet enthalpy comparable. |
| Network structure, 301 | **Unsupported.** The 1430 K, 9 ms, and factor-of-ten results lack identified conditions and supporting calculations. | Provide a representative axial temperature and CO profile with the reference case. |
| Near-stoichiometric share, 306–308 | **Quantitative concern.** The reported 7–10 standard deviations and richest bin of 0.46 are inconsistent with the stated full ranges of mean and width. | Report actual bin distributions per calibration temperature and representative case. |
| Near-stoichiometric share, 310–312 | **Error.** Heating is said to affect baseline NOₓ only through \(S\), although fuel enters at its measured temperature. | Include the direct inlet-enthalpy pathway. |
| Near-stoichiometric share, 316–322 | **Conflict.** The printed equation predicts negative \(f\) below 366 K, whereas the implementation reportedly applies a smoothed floor. | Print the implemented piecewise or regularized equation. |
| Near-stoichiometric share, 319–324 | **Omission.** Removing main fuel and stoichiometric air changes the lean-bank equivalence ratio. | State \(\phi_{\rm lean}=\phi_m(1-f)/(1-f\phi_m)\) for the fresh-stream split. |
| Chemistry, 337 | **Unsupported.** Latent heat of 250–300 kJ/kg and its 15 K effect lack temperature, reference state and calculation. | Use consistent liquid-fuel enthalpy data and document the thermodynamic reference. |
| Chemistry, 337–339 | **Omission.** Experimental Jet A H/C is 1.90 while the HyChem A2 model formula is \(C_{11}H_{22}\). | Explicitly document the model-versus-experimental stoichiometric mapping using the [HyChem specification](https://web.stanford.edu/group/haiwanglab/HyChem/fuels/A2_spec.html). |
| Chemistry, 337 | **Omission.** The combination producing 71 species and 538 reactions is insufficiently documented. | Supply the mechanism file, version, reaction-selection procedure and validation cases. |
| Inputs, 344 | **Conflict.** Pilot air share is described both as a facility-derived fixed input and an assumed influential input. | State what was actually measured, calculated, or assumed. |
| Inputs, 344–355 | **Omission.** Ranges are given for several fixed inputs without the nominal values used for the reported calculations. | Add a complete model-input table including volumes, \(r_p\), \(b\), and wall temperatures. |
| Inputs, 354–355 | **Error.** The physical justification for \(q=2\) is incompatible with the acknowledged factor-of-2.54 wall-area error. | Correct area and rerun at the intended physical heat-transfer coefficient. |
| Inputs, 355 | **Error.** The claim that no result changes only holds when the erroneous \(hA\) product is deliberately preserved. | Separate numerical equivalence from correction of the physical model. |
| Inputs, 356 | **Error.** Orphaned sentence beginning “a day”. | Restore the missing sentence or delete it. |
| Calibration, 363–374 | **Conflict.** Alternative fuels and pilot-only cases participated in the earlier screening that informed model selection. | Distinguish parameter hold-outs from completely untouched validation data. |
| Calibration, 375–381 | **Unsupported.** The model discrepancy of 0.2 and reporting floors are adopted without showing their effect on the fit. | Repeat calibration with alternative reasonable weighting choices. |
| Calibration, 391–400; Appendix C | **Conflict.** Uncertainty is variously described as curvature, profile loss, and clustered covariance. | Specify the method for each parameter and model version consistently. |
| Appendix C, 806–812 | **Error.** A reactor below its defined leanest burning equivalence ratio is described as having both burning and extinguished steady states. | Correct the description of the extinction boundary and branch-selection procedure. |
| Appendix C, 814 | **Unsupported.** The threshold \(1/\sqrt3\) for clipping is unexplained. | Derive it for the actual quadrature or remove it. |
| Appendix C, 826–835 | **Conflict.** The network is described as having eight elements, while the table lists nine including the additional bin. | Label the eight baseline elements and one optional element explicitly. |
| Appendix C, 842–859 | **Limitation.** Screening results derive from an earlier parameterization and topology. | Repeat screening for the final baseline and two-mode networks. |
| Appendix C, 846–854 | **Statistical concern.** A unit increase in robust Huber loss with assumed discrepancy is identified directly with a 1σ confidence interval. | Describe conditional objective bands or validate coverage with clustered refitting. |
| Appendix C, 867 | **Unsupported.** A generic FTIR resolution of \(10^{-2}\) has no defined observable or units. | Compare numerical convergence against species-specific measurement uncertainty and predicted EI convergence. |

## D. Results, statistics and conclusions

| Section / lines | Problem | Concrete fix |
|---|---|---|
| Results, 428; figure caption, 466 | **Conflict.** The analysis is restricted to approximately 1 MPa but the 92-case fit includes a 2 MPa case. | Exclude it from the primary fit and report the sensitivity. |
| Heating, 434–446 | **Qualification.** A \(\phi\) band of 0.47–0.51 is described as fixed equivalence ratio. | Use “restricted equivalence-ratio band” and report adjusted slopes for all fuels. |
| Heating, 446 | **Overclaim.** Little \(T_3\) variation does not establish that the effect is independent of all operating-point changes. | Provide day-adjusted multivariate results with uncertainties and configuration controls. |
| Heating, 450 | **Unsupported.** The 100–190 K separation from saturation is inferred from atmospheric distillation without a pressure-dependent calculation. | Provide a flash calculation with documented composition and local pressure, or soften the conclusion. |
| Heating, 450 | **Unsupported.** Flash boiling is categorically excluded from a fuel-mean temperature and chamber pressure alone. | Discuss circuit temperatures and the relevant local thermodynamic state. |
| Heating, 450 | **Omission.** Evidence supporting the segmented model over a single line and smooth saturation is missing. | Report model-comparison scores, slope uncertainty and leave-day-out stability. |
| Heating, 461 | **Mathematical ambiguity.** A fall of 0.20 in \(\ln EI\) corresponds to an 18.1% fall in EI. | Report fitted logarithmic coefficients and \(100(e^b-1)\) percentage changes. |
| Heating, 461 | **Omission.** The Jet A CO sample contains 90 cases versus 92 for NOₓ. | Explain missing, censored, nonpositive, or excluded CO measurements. |
| Pilot-only, 474 | **Omission.** Reported slope uncertainties lack a stated calculation method and number of independent days. | State the estimator and distinguish pointwise errors from day-cluster uncertainty. |
| Pilot-only, 474; sweeps, 481 | **Unsupported.** Combustion efficiency is reported to hundredths of a percent without its defining equation. | Provide the chemical-energy-loss calculation and treatment of unmeasured combustibles. |
| Equivalence sweeps, 479, 490 | **Conflict.** The response is described as linear at every level and subsequently as flattening above pilot stoichiometry. | Explain pooled versus within-day response, and compare linear and segmented fits. |
| Equivalence sweeps, 481 | **Unsupported.** Fuel CO rankings are inferred using bins of width 0.04 despite strong CO sensitivity to equivalence ratio. | Adjust continuously for \(\phi\), campaign, and configuration and report matched differences. |
| Equivalence sweeps, 481, 669–670 | **Conflict.** Conditions below 99.8% efficiency are associated exclusively with the lean branch later, although failures extend to \(\phi=0.48\). | State the actual contingency counts for both thresholds. |
| Pressure, 496 | **Overclaim.** Constant \(\dot m/P\) with changing inlet temperature does not hold velocity and residence time exactly constant. | Report the actual corrected velocity and residence-time variation. |
| Pressure, 496 | **Unsupported.** Two pressure levels cannot establish that CO does not follow a power law. | State that no transferable CO exponent was identified. |
| Pressure, 503 | **Error.** The measured GS190 exponent of 0.43 is outside the quoted literature range of 0.46–0.60. | State that Jet A lies inside and the GS190 point estimate lies slightly below. |
| Pressure, 503; Appendix E | **Overclaim.** The low model exponent is attributed definitively to missing post-flame residence time. | Present this as a hypothesis and demonstrate it through a controlled model modification. |
| Model results, 522 | **Conflict.** The statement that no parameter reaches a limit requires qualification given the hot unmixedness profile reaching the box boundary. | Specify the baseline optimum separately from the two-mode profile. |
| Model results, 526–530 | **Numerical inconsistency.** A −0.30 log bias implies 25.9% low, and −0.44 implies 35.6% low. | Convert log biases consistently or explicitly identify separately calculated medians. |
| Model results, 532–538 | **Unsupported.** The regression's factor-of-200–300 CO failure lacks coefficients, per-set scores, and a coherent explanation. | Audit the calculation and provide the complete benchmark table. |
| Zone budget, 563–571 | **Overgeneralization.** Three representative cases support quantitative conclusions for the entire network. | Report distributions across the relevant calibration and validation cases. |
| Zone budget, 565 | **Unsupported.** The approximately 25% prompt-NO contribution has no pathway-attribution method. | Define the reaction-path analysis, nitrogen flux accounting and treatment of recycle. |
| Thermal estimate, 585–590 | **Unsupported.** The 12–16 K and 15–19% increments cannot be reproduced from the information supplied. | Provide the equilibrium calculation, thermodynamic model, baseline temperatures and rate expression. |
| Thermal estimate, 585–590 | **Physical overclaim.** A local thermal-NO rate increase is divided by the increase in integrated total NOₓ. | Include baseline thermal fractions, residence-time and spatial weighting, or call it an order-of-magnitude comparison. |
| Mechanism, 599–601 | **Unsupported.** The 60% physical plausibility threshold has no independent justification. | Remove the threshold or motivate it with independent measurements or a physical constraint. |
| Mechanism, 602–604 | **Error under stated definitions.** All 52 calibration cases cannot belong to the 92-case slope sample. | Recompute the set intersection by case ID. |
| Mechanism, 606–608 | **Numerical inconsistency.** The reported point improvement is 35 percentage points, while 64−31 gives 33. | Identify the bootstrap statistic separately or correct the point estimate. |
| Mechanism, 606–608 | **Limitation.** Fixed-model resampling excludes parameter and model-selection uncertainty. | Perform a day-blocked refit bootstrap or clearly label the interval conditional. |
| Mechanism, 615–619 | **Unsupported.** Residual bias at 478 K is identified uniquely as the signature of saturation. | Describe the result as consistent with saturation and test competing explanations. |
| Limitations table, 631 | **Conflict.** 89 Jet A cases appear instead of 92 without explanation. | Specify the three missing cases and why they were omitted. |
| Limitations table, 633 | **Conflict.** Day-grouped total improvement is insignificant, yet the main narrative states that the data favour the hypothesis. | Report the grouped statistic and temper the conclusion. |
| Limitations table, 636 | **Arithmetic concern.** 71% cannot be obtained by rounding an integer success count out of 19 GS190 cases. | Report the numerator and denominator and identify any missing predictions. |
| Mechanism, 644–646 | **Minor discrepancy.** The components 2.8 and 2.2 sum to 5.0 rather than 4.9 g/kg. | State that values are rounded or use consistent unrounded calculations. |
| Alternatives, 664 | **Overclaim.** Fuel PLIF at two temperatures alone is assumed to distinguish a broad distribution from a second reacting mode. | Specify the spatial statistics and complementary reaction-zone measurements needed. |
| Pilot-only, 667 | **Unsupported.** A finite-length mixer is called the identified remedy without having been tested. | Call it a candidate remedy. |
| Pilot-only, 667, 703–704 | **Error in interpretation.** A factor-of-seven overprediction does not establish a physical upper bound. | Describe pilot-only CO as an unsuccessful prediction unless a monotonic bounding argument is supplied. |
| Sampling comparison, 676 | **Overclaim.** Similar NO₂ fractions at the model plane and analyzer do not independently validate the sampling train. | State that agreement is compatible with several combinations of model and line errors. |
| Conclusion, 692–699 | **Omission.** The conclusion gives model recovery percentages without restating the principal measured Jet A slope or slowing. | Lead with measured absolute changes and their uncertainty. |
| Conclusion, 707–709 | **Unsupported.** An exponent near 0.5–0.6 is treated as identifying post-flame NO formation. | State that additional hot residence time is one possible explanation. |
| Conclusion, 721–722 | **Conflict.** The baseline model is said to be unable to respond to heating despite reproducing 31% of the slope. | State that it underpredicts the response substantially. |
| Appendix D, 876–878 | **Overgeneralization.** A 17-case comparison of earlier-model median CO is used to dismiss chemistry more broadly. | Restrict the claim to the tested CO conditions and model version. |
| Appendix E, 885–887 | **Conflict.** Twelve matched high-pressure cases become fourteen pairs and then nine Jet A pairs. | Distinguish unique high-pressure cases, individual pairs and aggregated partners. |
| Appendix E, 887 | **Concern.** One pressure pair crosses injector configurations and years and gives \(n=0.84\). | Repeat the analysis using same-configuration, preferably same-day, partners. |
| Appendix E, 894 | **Unsupported.** Isolated-reactor exponents are presented without reactor conditions or calculation details. | Give residence time, inlet state, heat loss, equivalence ratio and pressure points. |
| Appendix E, 899–901 | **Overclaim.** Measuring the exponent at 366 K is said to separate the two mechanisms uniquely. | Describe it as a discriminating experiment conditional on the assumed pressure responses. |

## E. Case populations requiring explicit reconciliation

These warrant a separate audit because they affect multiple central claims.

| Population | Manuscript values | Problem |
|---|---|---|
| Total cases | 262 | Matrix totals correctly |
| Cases with fuel temperature | 257 | Consistent with five missing temperatures |
| Pilot-and-main | 224 | Matrix totals correctly |
| Pilot-only | 38 | Matrix totals correctly |
| Jet A heating analysis | 92, 90, 89 | Different subsets unexplained |
| Jet A pressure range in slope fit | Approximately 1 MPa, one 2 MPa case | Main text and caption disagree |
| Calibration overlap | 52 of 92 | Incompatible with stated section equivalence-ratio ranges |
| HEFA | 66 total, 44 P+M, 38 model | “All cases with valid reduction” is inconsistent with 262 reduced cases unless model eligibility differs |
| GS190 | 30 total, 19 model | Eligibility rules incomplete |
| Pressure cases | 16 total, 12 matched, 14 pairs, 5 model | Multiple levels of selection require explicit definitions |
| Era comparison | 71, 33 | The table reports 71 while text describes 33 unique cases |
| Pilot-only model | 16 of 38 | Fuel and configuration selection unclear |
| Lean branch | 43 | Clarify overlap with fuel-specific sets and exclusion of pilot-only cases |

The matrix itself is arithmetically sound. The problem is the transition from that matrix to the analysis populations.

---

# 5. Over-specified numbers and false precision

These are particularly worth correcting because the manuscript otherwise makes a serious effort to communicate uncertainty.

| Reported value | Assessment | Suggested reporting |
|---|---|---|
| \(a_\mathrm{pilot}=0.1362\) | Four significant digits despite ±20% sensitivity range | 0.136 nominal, with derivation and uncertainty |
| Chamber volume 4.681 L | Calculable from the stated geometry, but dimensions remain provisional | 4.68 L nominal |
| Break at 449 K | Precision unsupported by the 409–458 K interval | Approximately 450 K |
| Jet A H/C = 1.900 | Reference assumption without lot measurement | 1.90 assumed |
| GS190 H/C = 2.153 | More precision than the 15.3% hydrogen input warrants | Approximately 2.15 |
| GS190 LHV = 44.00 MJ/kg | Legacy property without certificate | Approximately 44 MJ/kg |
| \(S_{589}=0.014\) | Best-fit value is poorly identified | Report the upper constraint and label the optimum conditional |
| NOₓ pressure exponent \(0.57\pm0.03\) | Formal uncertainty understated as a practical measure | 0.57 with separate pairing and systematic sensitivities |
| Combustion efficiency 99.92% | Accuracy not established at this resolution | Provide propagated uncertainty or round appropriately |
| Processing agreement \(2\times10^{-14}\) | Software precision with little physical significance | Agreement to floating-point precision |
| Mass closure \(5\times10^{-16}\) | Numerically useful, scientifically unnecessary in main text | Move to numerical verification appendix |
| Carbon closure 1.000 | Risks implying exact physical agreement | Approximately 1.00, with distribution and uncertainty |
| Percent recovery 109%, 115%, 165% | Ratios of uncertain slopes with sparse independent days | Report absolute slopes and uncertainty alongside ratios |

One independent geometry check is favourable. Assuming linear contraction of the rectangular dimensions, I calculate a total volume of **4.6813 L**, consistent with the manuscript. The volume calculation itself is sound.

---

# 6. My overall scientific assessment

I believe the following observations are sufficiently credible to form the foundation of a strong conference paper:

- Jet A NOₓ increases substantially with fuel heating under the studied pilot-and-main conditions.
- The sensitivity decreases considerably toward higher fuel temperatures.
- CO generally decreases with fuel heating.
- The baseline reactor network struggles to reproduce the measured NOₓ heating response.
- Introducing a near-stoichiometric main-fuel population improves that response under the selected model assumptions.
- The nitrogen cooling film is potentially important to the interpretation of measured CO.

I would currently reserve judgment on:

- The quantitative ranking of fuel-temperature sensitivities.
- The attribution of 20–40% of the measured effect to fuel sensible heat.
- The actual fraction of main fuel burning near stoichiometric.
- The physical validity of the predicted NOₓ zone distribution.
- The interpretation of pressure dependence as proof of post-flame NO.
- The asserted predictive advantage for CO.
- The identification of a finite-length mixer as the remedy for both major model discrepancies.

The manuscript would become stronger by making the experimental results its central contribution and using the reactor network to establish what a plausible combustion model can and cannot explain.

# TOP 5 — Changes with the greatest scientific return

1. **Audit every analysis population and regenerate all reported results from a single case manifest.** Resolve the impossible calibration overlap, pressure-pair counts, and the factor-of-200–300 regression discrepancy.

2. **Correct the heat-transfer geometry and establish model robustness.** Rerun the final network with corrected areas, independently varying pilot and main unmixedness, and uncertainty in the dominant flow-field assumptions.

3. **Demonstrate experimental robustness to campaign and measurement uncertainty.** Prioritize within-day slopes, leave-day-out analysis, flagged-case sensitivity and campaign-scale perturbations.

4. **Rewrite the mechanism claim and establish novelty precisely.** The near-stoichiometric hypothesis predates this manuscript. The new contribution is its quantitative evaluation, improvement in calculated sensitivity, and demonstrated limitations.

5. **For the journal paper, independently heat the pilot and main circuits.** This is the single experiment I would prioritize above further model refinement. It directly addresses the most important unresolved physical question in the manuscript.