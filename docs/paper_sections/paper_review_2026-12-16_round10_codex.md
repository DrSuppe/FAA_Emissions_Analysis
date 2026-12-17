# Independent review — GT2027-203162

**Effect of Fuel Type and Temperature on Emissions in High-Pressure Swirl-Stabilized Flames**

| Recommendation | Verdict |
|---|---|
| Turbo Expo 2027, paper alone | **Major revision** |
| Turbo Expo 2027, including supplementary material | **Major revision, with a credible path to acceptance** |
| Direct recommendation for JEGTP | **No** |
| Technical relevance | High |
| Experimental contribution | Strong |
| Originality | Moderate to good |
| Mechanistic evidence | Interesting but insufficient |
| Statistical and numerical rigor | Uneven |

I read both LaTeX sources in full. The main manuscript ends after the bibliography. The supplement contains seven numbered sections, S1–S7, and eight tables, S1–S8. Neither the figure files nor the bibliography database were available, so I could assess captions, reported numerical results and internal consistency, but not independently inspect the plotted data, verify the page layout or reproduce the calculations from raw measurements.

I also checked selected external sources, particularly the earlier ASCENT results and HyChem documentation. Numerical checks below are my own calculations from the manuscript. I have not modified any files.

---

# 1. Conference recommendation

## Major revision

I would recommend retaining this paper in the review process. I would **not recommend acceptance in its current form**.

The experimental observation is significant, relevant to engine thermal management, and supported by considerably more evidence than is common in a conference paper of this kind. The authors also deserve credit for reporting unsuccessful model predictions and for comparing the reactor network with a simple regression.

My principal concern is that the manuscript makes several quantitatively stronger statements than its experimental and modeling evidence supports. The supplement reveals additional problems with calibration completeness and independence of validation.

The paper is publishable in principle. Most of the changes necessary for conference acceptance should be achievable with the existing data.

## Strengths

1. **A valuable experimental database.** The combination of elevated pressure, independently heated fuel circuits, three fuels, multiple operating modes and repeated test days is scientifically useful.

2. **The Jet A temperature effect is convincing.** The positive NOₓ slope survives removal of flagged cases, individual campaigns and changes in weighting. The broad experimental observation is unlikely to be a statistical artifact.

3. **The nonlinear response is more interesting than the average slope.** Demonstrating that most of the response occurs at relatively low fuel temperatures has direct implications for thermal-management strategies.

4. **The authors confront the campaign problem.** Recognizing the carbon-closure shift and withdrawing strong claims about fuel ordering substantially improves the credibility of the work.

5. **The model is subjected to meaningful adverse tests.** The lean branch, pressure dependence, pilot-only operation, concurrent species and regression benchmark provide much more information than calibration agreement alone.

6. **The main-circuit heating series is particularly valuable.** Although small, it offers experimental information about mechanism that cannot be obtained from the much larger collection of jointly heated cases.

## Weaknesses ranked by severity

### 1. The headline 48–69% NOₓ rise is insufficiently established

**Sections 5.1, 5.2, Abstract, Conclusion, S4 and S5**

This is my most important objection to the experimental presentation.

The paper contains several different estimates of the same apparent temperature effect.

| Basis | NOₓ increase from 366 to 589 K |
|---|---:|
| Reported level means, 14.6 to 18.8 g/kg | **28.8%** |
| Matched-band network comparison in S4 | 4.4 g/kg |
| Smooth day-adjusted fits | 6.4–7.0 g/kg |
| Piecewise fit reconstructed from S4 | 6.91 g/kg |
| Pooled linear slope, 0.041 × 223 K | 9.14 g/kg |
| Day-adjusted linear slope, 0.044 × 223 K | 9.81 g/kg |
| Headline result | **48–69%** |

These estimates can coexist because they use different statistical treatments. The manuscript never adequately reconciles them.

More seriously, the authors reject a straight-line response within sweep days, yet retain the straight-line result as the upper endpoint of their headline effect.

That is difficult to defend. A rejected functional form is useful as a comparison, but its prediction should not automatically define the plausible upper limit of the physical response.

The four hot-level cases make the issue particularly important.

**Required revision**

- Define one primary experimental quantity and its population.
- Report the fitted EI at both reference temperatures, including the denominator used for each percentage.
- Give a day-clustered confidence interval for the *difference or ratio itself*.
- Separate the observed level means, preferred nonlinear estimate and linear sensitivity estimate.
- Use the preferred estimate consistently throughout the paper.

I would accept a conclusion that fuel heating produces a substantial, diminishing increase in NOₓ even if the revised best estimate were appreciably smaller than 48–69%.

### 2. The sensible-enthalpy calculation is presented as a stronger bound than it establishes

**Section 5.2 and S5**

The calculation is worthwhile, and the transparent derivation in S5 is one of the better parts of the supplement. The interpretation is too strong.

The authors calculate a local thermal-NO production-rate sensitivity at specified equilibrium flame conditions, then compare it with an integrated exhaust emission index.

Several assumptions must hold for this to constitute an upper bound on the measured response.

- The relevant temperature distribution must be known.
- The temperature response of the NO-producing regions must be represented by the selected equilibrium states.
- Their residence times and volumes must remain sufficiently constant.
- The temperature sensitivities of the other NO pathways must be bounded.
- The selected liquid enthalpy increment must represent the actual fuel.

These conditions are assumed or incompletely established.

There is also a direct numerical problem.

| Assumption | Predicted rise | Fraction of the minimum claimed 48% rise |
|---|---:|---:|
| Nominal stoichiometric calculation | 19% | 40% |
| Higher liquid heat capacity | 23% | 48% |
| Lean calculation | 29% | 60% |

The lean contribution may be negligible in absolute terms, but that requires quantitative weighting. It cannot simply be omitted when asserting a universal upper limit.

The result is also sensitive to the experimental denominator. Against the actual level-mean increase of 28.8%, the nominal 19% prediction represents approximately 66%.

**I believe the qualitative conclusion is plausible. I do not believe the paper has demonstrated that sensible heat accounts for at most two fifths of the measured effect.**

Required revision: call this a conditional thermal-NO sensitivity estimate, include its governing assumptions in the paper, and reserve the stronger bound language for a calculation that establishes it.

### 3. The reactor-network analysis is unfinished

**Sections 4, 5.5, 5.6 and S3**

The authors acknowledge that the configured wall areas are too small by a factor of 2.54.

The supplement establishes that the intended heat-transfer coefficient of approximately 200 W m⁻² K⁻¹ is effectively about 79 W m⁻² K⁻¹ on the actual geometry.

This is especially problematic because the survival of CO depends on the thermal history of gas entrained by the film.

The issue is compounded by the following.

- The final corrected calibration is still pending.
- The sensitivity screening applies to an earlier model.
- Two random starts of the two-mode optimization fail to recover the reported optimum.
- The profile interval for the central new parameter is incomplete.
- The pilot unmixedness parameter is unidentified at high temperature.
- The reported slope bootstrap holds fitted networks fixed.

Disclosure is commendable. It does not resolve the numerical issue.

**Required revision:** correct the geometry, repeat both calibrations, finish the profile and demonstrate whether the principal conclusions survive. A concise before-and-after table would suffice.

If that cannot be completed, I would substantially reduce the prominence of the reactor-network results in the abstract and conclusion.

### 4. The mechanism test does not independently identify the proposed mechanism

**Section 5.6**

The 31% to 57% improvement is interesting. Its interpretation requires considerable restraint.

The added element is explicitly designed to increase the population of near-stoichiometric main fuel as temperature increases. It is calibrated using the temperatures that largely determine the measured slope.

Furthermore:

- 34 of the 92 experimental slope cases belong to the calibration.
- Approximately two thirds of the slope data originate from two days.
- The pilot-only results informed the decision to constrain \(r_m\).
- The lean cutoff was selected following earlier model failures.
- Holding \(S_{589}\) at its baseline value substantially reduces the apparent improvement in the alternative fit.
- The model predicts the wrong direction of the lean CO and N₂O responses.

The strongest counterargument appears in the authors’ own zone budget. Of the modeled 4.83 g/kg increase, 2.6 g/kg comes from the pilot and 2.0 g/kg from the new main-fuel bin.

Thus, approximately **54% of the modeled temperature increment is assigned to the pilot**, whose behavior is governed by a poorly identified parameter.

That is a major limitation on the physical interpretation.

The GS190 main-only comparison improves the case for some main-side effect. Four points on one day, compared with a both-circuits slope derived from two cases on different days, cannot establish that pilot heating contributes nothing.

**Required revision:** describe the two-mode model as a demonstration of one possible explanation. Perform at least one recalibration-based leave-day-out or leave-campaign-out assessment of the slope improvement.

### 5. The experimental uncertainty budget is incomplete

**Section 3.1 and S1–S2**

The treatment of repeated measurements is better than a conventional pointwise regression. The total uncertainty budget still combines quantities with fundamentally different meanings.

The reported slope uncertainty appears to follow

\[
\sqrt{0.005^2+0.002^2+0.002^2+0.003^2}
=0.00648\ \mathrm{g\,kg^{-1}\,K^{-1}}.
\]

Rounding to 0.007 is reasonable. Combining a bootstrap standard deviation, assumed bounds, possible expanded uncertainties and a difference between regression specifications requires justification.

The resulting ±0.007 has no clearly defined coverage probability.

Additional concerns include the absence of exhaust-level span checks, the treatment of temperature measurement uncertainty, and the assumption that sampling biases remain unchanged with fuel heating.

The carbon-closure agreement constrains bulk dilution. It does not establish representativeness of a spatially nonuniform NOₓ or CO field.

**Required revision:** distinguish experimentally estimated uncertainty, assumed systematic bounds and model-form sensitivity. Demonstrate robustness of the principal temperature result to plausible correlated measurement errors.

### 6. The pressure exponent is useful but overinterpreted

**Section 5.4 and S6**

The reported Jet A exponent of 0.57 is plausible. The precision and mechanistic interpretation exceed the evidence.

The supplement reveals that:

- Several pairs reuse reference cases.
- The high-pressure cases have systematically higher inlet temperature.
- One pair crosses injector configurations and campaigns.
- Four of nine Jet A pairs are on the lean branch.
- Pressure was varied only at the highest temperature level.

The manuscript estimates an inlet-temperature contribution of 0.05–0.10 to the fitted exponent. This is comparable with the entire width of the advertised 0.5–0.6 range.

I would report an **apparent exponent near 0.55 under the investigated conditions**, with the relevant sensitivity range, and retain the more precise result in the table.

---

# 2. Suitability for JEGTP

## Recommendation against direct journal publication

The subject is appropriate for JEGTP. The current evidence does not support a direct journal recommendation.

The distinction is important because the underlying experimental work has genuine archival potential.

### What is already journal-worthy

- A multi-year, elevated-pressure experimental database.
- An experimentally supported nonlinear fuel-temperature response.
- The possibility of separating circuit-specific thermal effects.
- A quantitative attempt to test a previously proposed mechanism.
- A modeling framework that exposes important deficiencies in the representation of mixing, quenching and residence time.

### What limits its originality

I independently checked the earlier programme material.

The [2022 ASCENT Project 67 annual report](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/ASCENT-Project-067-2022-Annual-Report.pdf) already describes the fuel-temperature response and the proposed penetration/unmixedness explanation.

The [April 2023 ASCENT presentation](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/1330-04_27_A67_FAA-HFC_ASCENTMeeting_20230427_final.pdf#page=8) already presents the main-only heating experiment and attributes most of the NOₓ increase to the main flame. It also reports increases reaching 72%.

The present manuscript appropriately acknowledges both. Consequently, the archival contribution must come primarily from the new experimental coverage, quantification of response shape, uncertainty analysis, and meaningful discrimination between mechanisms.

At present, the first three are promising. The fourth remains incomplete.

### What I would expect from a journal version

| Priority | Additional work | Scientific purpose |
|---|---|---|
| Essential | Repeat or independently verify the emission analyzer calibration at representative concentrations | Establish absolute and differential measurement uncertainty |
| Essential | Correct and fully recalibrate the network | Remove the known numerical inconsistency |
| Essential | Independent day-grouped model validation with recalibration | Establish transferability of the mechanism improvement |
| Essential | Separate pilot and main unmixedness laws | Determine whether the inferred main-fuel effect survives removal of the shared pilot response |
| High | Repeat main-only and pilot-only heating with Jet A | Resolve the principal attribution problem |
| High | Matched pressure sweeps at two or more fuel temperatures | Test pressure–temperature interaction |
| High | Simultaneous fuel-distribution or reaction-zone diagnostics | Test whether local near-stoichiometric regions actually grow |
| High | Same-campaign Jet A/HEFA comparison | Separate fuel chemistry and physical properties from campaign effects |
| Desirable | Fuel-specific chemistry and thermophysical properties | Give the cross-fuel model comparison physical meaning |

I would not require every additional experiment for publication. A journal paper needs one decisive advance that resolves a major ambiguity.

My preference would be **independently controlled circuit heating combined with spatially resolved measurements and a recalibrated network**.

---

# 3. Assessment of the 12-page compaction

## (a) Was anything essential lost?

**Yes.** The compression retained most of the qualifications, but it removed several pieces of evidence necessary to evaluate them.

| Material relegated to supplement | Importance | Recommendation |
|---|---|---|
| S4, Table S5, slope robustness | Essential | Restore a compact four-row version |
| S4, individual sweep-day response | Essential | Restore at least two small panels or report the separate quantitative results |
| S5, sensible-enthalpy calculation | Essential | Restore the mixture enthalpy equation, heat-capacity range and rate sensitivity |
| S3, Table S4, fitted parameters | Essential | Restore the parameter table, potentially without all uncertainty columns |
| S1, window lengths and quality flags | Essential | Restore a three-sentence summary |
| S6, pressure matching and confounding | Essential | Restore pairing tolerances and inlet-temperature sensitivity |
| S4, actual lean-end temperature response | Important | Include the measured and predicted hot/cold NOₓ levels |
| S1, complete carbon-balance equations | Appropriate in supplement | Retain there |
| S3, detailed quadrature | Appropriate in supplement | Retain there |
| S1, extended fuel properties | Appropriate in supplement | Retain there |
| S4, complete hold-out metrics | Appropriate in supplement | Retain there |

### Where I would recover space

The manuscript devotes a surprisingly large amount of space to repeating limitations.

The uncertainty discussion, model interpretation, limits table and conclusion repeatedly explain the same qualifications. The limits table also contains alternatives already discussed in the text.

I would:

- Shorten the limits table by approximately half.
- Remove nomenclature entries used exclusively in the supplement.
- Consolidate the repeated campaign-closure explanation.
- Reduce the general introductory motivation.
- Shorten the model comparison narrative where the table already provides the numbers.

I would use the recovered space for experimental robustness and model reproducibility.

**The present compression has preserved conclusions more effectively than the evidence supporting them.**

## (b) Are the numbers consistent between the paper and supplement?

**Largely yes at the level of copied tables. Less consistently at the level of interpretation, statistical population and derived quantities.**

I checked the following directly.

| Check | Result |
|---|---|
| Test matrix totals | Correct, 262 cases |
| Fuel totals | Correct, 166 Jet A, 66 HEFA-SPK, 30 GS190 |
| Operating-mode totals | Correct, 224 pilot-and-main, 38 pilot-only |
| Shared fuel-property entries | Agree |
| Shared uncertainty-budget entries | Agree |
| Baseline hold-out bias and RMS values | Agree across all rows |
| Two-mode NOₓ bias and RMS values | Agree |
| Regression comparison values | Agree |
| Baseline and two-mode fitted parameters quoted in text | Agree |
| Near-stoichiometric share, \(4.9\times10^{-4}\times223\) | Correct, 10.93% |
| Main-only model fractions | Correct, 0.20/2.41 = 8.3%, 1.71/2.41 = 71.0% |
| Objective changes reported in S3 | Correct, 5.93 and 7.07 on the stated scale |
| Model case-set bookkeeping | Reconciles to 262 when overlaps are removed |
| Temperature-rise percentages | Insufficiently reconciled |
| Uncertainty interpretation | Inconsistent |
| Supplement section references | Several incorrect |

The most serious discrepancies are documented below.

## (c) Verdict on the paper alone

**Major revision.**

The experimental temperature trend survives the compaction. The quantitative bound, the strength of the mechanism evidence and the independence of the pressure comparison are substantially more difficult to assess from the paper alone.

The supplement improves transparency. It also reveals weaknesses that prevent me from changing my recommendation to minor revision.

---

# 4. Detailed factual, numerical and consistency audit

The following distinguishes demonstrable errors from unsupported or insufficiently specified claims.

## A. Numerical errors and internal contradictions

| Location | Problem | Concrete fix |
|---|---|---|
| Abstract, Introduction, §5.2, Conclusion | Sensible heat is limited to half in the abstract and two fifths elsewhere. | State the nominal and high-\(c_p\) conditional estimates consistently. |
| §5.1, §5.2, S4 | Level means imply 28.8% growth, whereas the headline says 48–69%. | Show the fitted endpoints and explain differences in adjustment and case selection. |
| §5.1, S4 Table S5 | The 9.8 g/kg linear increase follows from 0.044, not the headline slope of 0.041. | Explicitly label pooled and day-adjusted slopes wherever used. |
| §5.1, S4 | A straight line is rejected but supplies the upper endpoint of the headline response. | Use the preferred nonlinear model for the primary estimate. |
| §5.1, S4 | The 300–350 K slope is 0.072, while the piecewise low-temperature slope is 0.058. | Identify the fit and differentiation procedure producing each value. |
| §5 opening, §5.1 | Results are introduced as 1 MPa comparisons, but the primary 92-case slope includes a 2 MPa observation. | Use the strictly 1 MPa result as primary, or explicitly declare the exception. |
| §5 opening, §5.1 | \(T_3=758\pm7\) K becomes a variation of only 7 K. | Define whether 7 K is a standard deviation, half-range or full range. |
| §2.1, §5, S3 | The 224 pilot-and-main cases, 203 near 1 MPa and 16 near 2 MPa leave five cases unexplained in the paper. | State the disposition of the remaining five, including whether they are the missing-temperature cases. |
| §2.4, §5.4, S3 | There are 16 high-pressure cases, 12 matched cases and five pressure hold-outs. | Add a one-sentence breakdown distinguishing matching from hold-out assignment. |
| §3.1, Tables 3/S2 | A HEFA CO ratio of 1.16 is described as within ±0.10 in log EI, although \(\ln(1.16)=0.148\). | Give the confidence level and distinguish one-standard-deviation scatter from a detection threshold. |
| §3.1, §5.3 | The phrase that fuels never shared a campaign conflicts with same-era Jet A comparisons and the description of 2022 Jet A and GS190. | Define campaign, era and day separately. State which fuels shared hardware and measurement periods. |
| §4.3, S3 | Four assumed inputs are said to rank above the free parameters, while the free parameter \(r_m\) ranks first. | State that they outranked the original free parameters in the earlier screening. |
| §4.2 | The softplus is said to be inactive through 366 K. At 366 K, \(f=\kappa_d\varepsilon\ln2\approx0.00170\). | Say the effect is negligible below the reference temperature. |
| §4.2 | The baseline is said to respond to heating only through \(S\), despite admitting fuel at measured temperature. | Include the direct reactant-enthalpy pathway. |
| §4.4 | The two-mode network is described as containing the baseline, although \(r_m\) is constrained. | Specify that it recovers the fitted baseline at the inherited \(r_m\), rather than the entire free baseline family. |
| §5.5, hold-out table | CO is said to be reproduced within roughly 0.15 in log units, but calibration RMS is 0.34 and HEFA RMS is 0.21. | Explicitly say *mean log bias*, and report RMS separately. |
| §5.5, Abstract | The network is generally compared unfavorably with regression, but two-mode NOₓ RMS beats regression at 478 K and 2 MPa. | Restrict the blanket comparison to the baseline network. |
| §5.6, Conclusion | The baseline and two-mode percentages describe fitted slopes, but the conclusion describes them as fractions of the rise. | Use “fraction of the measured linear slope” consistently. |
| §5.6, Conclusion | The main-only series is described as starting at 427 K, although operation began at 366 K. | Say the evaluated portion begins at 427 K. |
| §2.4, §5.6 | Four GS190 cases are called clean, although one retains a drift flag. | Describe four usable cases, including one flagged case. |
| §5.6 | The pilot contribution disappears experimentally based on a statistically indistinguishable comparison with only two reference cases. | State that a pilot contribution cannot be resolved. |
| §5.6 | A modeled response of 71% is described as matching the measured slope. | Say it captures approximately 70% and quantify the residual. |
| §5.6 | The level-means rise in S4 is 4.4 g/kg versus 4.2 from the main-text means. | Give the particular case lists or explain the model-availability filter. |
| Conclusion | Half to 70% completed by 450 K is attributed to smooth fits, although 70% belongs to the segmented fit. | Say “across the fitted response functions.” |
| S4 | Lean CO is said to fall at least as fast as nominal CO, despite a slope-ratio interval of 0.4–2.1. | Say the observations are consistent with similar slopes. |
| S1, S4 | The 96-case fully mixed comparison and the complete-data closure medians appear to conflict without a population definition. | Identify the 96-case subset and distinguish wet, dry, metered and carbon-balance metrics. |

## B. Unsupported quantitative values and physical assumptions

| Location | Problem | Concrete fix |
|---|---|---|
| §2.1, network figure | Dimensions are presented to 0.1 mm while explicitly awaiting drawing verification. | Verify the dimensions before submission and provide justified precision. |
| §2.3 | Heated-vessel setpoint is missing. | Supply the actual operating temperature and its tolerance. |
| §2.3, S1 | A single probe description covers six years without a hardware history. | Provide a campaign-by-campaign probe and sampling-system record. |
| §2.3 | Compliance with ARP1256 is asserted without identifying the revision or scope of compliance. | Identify the revision and state any departures, including the FTIR measurement approach. |
| §3.1 | Facility humidity is assigned exactly zero. | Give the dew point or a bound and show its sensitivity. |
| §3.1 | 412 ppm ambient CO₂ is used without a source or campaign dependence. | State whether it was measured or assumed and demonstrate negligible effect. |
| §3.1, S1 | Carbon closure is taken as evidence that the film is oxygen-free while the oxygen measurement is declared unreliable. | Establish film composition from the supply system and use carbon closure as a dilution consistency check. |
| §3.1 | Within-campaign trends are declared unaffected unless the CO₂ channel is wrong. | Qualify for temperature-dependent sampling, metering and species-specific analyzer errors. |
| §3.1, S1 | A 2026 bottle check is used against possible analyzer bias in earlier campaigns. | State explicitly in the paper that it cannot establish historical calibration. |
| §3.1, S2 | Gain, linearity, sampling and within-campaign \(\phi\) bounds lack sufficient provenance. | Cite the applicable specification or report the actual check and its conditions. |
| §3.1 | A 5% closure discrepancy is translated into a one-sided 5% equivalence-ratio error. | Derive this mapping under separate air, fuel and sampling error scenarios. |
| §4.1 | Pilot air fraction 0.1362 has no stated measurement or derivation. | Cite the air-split determination and report uncertainty. |
| §4.1 | Fixed \(r_p\), \(b\), zone fractions and residence times are missing. | Supply actual nominal values and ranges. S3 promises ranges without providing most of them. |
| §4.1 | Film-free temperature of 1430 K, CO oxidation within 9 ms and tenfold CO deficit lack a defined case. | Provide one reproducible comparison with operating condition and model variant. |
| §4.2 | The hard physical interpretation of a bin at \(\phi=1\) is arbitrary. | Test alternative rich-bin locations, e.g. 0.9 and 1.1. |
| §4.3 | The latent-heat penalty of approximately 15 K is unsupported. | Derive it from \(h_{vap}\), FAR and mixture heat capacity. |
| §4.3 | The claimed 2.5% model equivalence-ratio difference may use the physical Jet A composition instead of the mechanism composition. | Verify against the actual mechanism species formula and fuel mass conversion, as detailed below. |
| §4.4, S3 | Huber threshold and parameter bounds are unspecified. | Report the numerical threshold and all optimization bounds. |
| §5.1 | Percentage changes in NO, NO₂ and N₂O lack sample sizes, regression definitions and uncertainties. | Add a compact supporting table or remove the quantitative claims. |
| §5.1 | N₂O changes of approximately 0.2 ppm are interpreted without detection limits or water-interference uncertainty. | Report low-concentration analyzer performance before using N₂O as a model rejection criterion. |
| §5.1, S4 | Saturation temperature 100–190 K above 450 K is inferred from atmospheric distillation without a described pressure correction. | Supply a pressure-dependent vapor–liquid equilibrium calculation or remove the numerical margin. |
| §5.2, S5 | Liquid \(c_p=2.0\)–2.6 and maximum 3.0 kJ kg⁻¹ K⁻¹ are unsourced. | Use a documented temperature-dependent correlation and integrate enthalpy. |
| §5.3 | Combustion-efficiency values are reported without the defining equation or energy-loss terms. | Provide the equation, assumed UHC heating value and treatment of other combustible species. |
| §5.4, S6 | Isolated-reactor pressure exponents lack reactor residence times, temperatures and calculation details. | Specify the reactor states and explain how pressure variation was imposed. |
| §5.5 | The approximately 25% prompt-NO contribution lacks a pathway attribution method. | Report reaction-flux or sensitivity methodology and the classification of competing pathways. |
| §5.6 | The 60% upper bound on plausible \(f\) lacks a physical justification. | Explain its origin or identify it explicitly as a permissive optimization constraint. |
| §5.6 | The predicted 35–85% range for the main-only effect is not derived. | Evaluate the series at the profile endpoints and report the actual predictions. |
| S1 | A “flame-ionization-equivalent” hydrocarbon sum is used without explaining the FTIR conversion. | List included species, carbon weighting and response-factor assumptions. |
| S3 | The pipe-flow estimate of 166 W m⁻² K⁻¹ lacks supporting calculation. | Provide correlation, hydraulic diameter and gas-property conditions. |
| S3 | Constant coolant heat fraction is taken to rule out hidden heat-loss effects. | Report the measured slope, uncertainty and sensitivity of the emissions to local heat transfer. |
| S4 | The typical 40°C Jet A viscosity used in the proxy analysis is unspecified. | Give its numerical value, source and fitted correlation. |

### Two external checks of particular importance

**1. The HyChem stoichiometry deserves immediate investigation.**

The [Stanford HyChem thermochemical property report](https://web.stanford.edu/group/haiwanglab/HyChem/approach/Report_Jet_Fuel_Thermochemical_Properties_v6.pdf) distinguishes between the measured A2 composition, approximately \(C_{11.4}H_{21.7}\) with a molar mass of 158.6 g/mol, and the approximate kinetic representation \(C_{11}H_{22}\), with a molar mass of 154.3 g/mol.

For a hydrocarbon represented by \(CH_r\), oxygen demand per unit fuel mass is proportional to

\[
D(r)=\frac{1+r/4}{M_C+rM_H}.
\]

Using the paper’s reported hydrogen-to-carbon ratios, I obtain the following equivalence-ratio discrepancies if the mechanism uses the standard \(C_{11}H_{22}\) representation at unchanged fuel mass flow.

| Fuel | Model \(\phi\) relative to reported \(\phi\) |
|---|---:|
| Jet A | +1.06% |
| HEFA-SPK | −1.50% |
| GS190 | −1.41% |

The manuscript's approximately −2.5% follows from comparing the paraffinic fuels directly with Jet A at \(H/C=1.89\).

The actual implementation is **[unverified]**, since the mechanism file and processing code were not supplied. This is a specific potential error worth checking before repeating the calibration.

**2. The historical sampling hardware needs clarification.**

The [2022 ASCENT annual report](https://s3.wp.wsu.edu/uploads/sites/2479/2023/04/ASCENT-Project-067-2022-Annual-Report.pdf) describes replacement of an earlier sampling probe because of concerns about choking and water condensation, followed by repeated GS190 measurements.

The [2025 ASCENT annual report](https://s3.wp.wsu.edu/uploads/sites/2479/2026/04/ASCENT-Project-067-2025-Annual-Report.pdf) also records a substantial facility reconfiguration.

This does not establish that the present dataset mixes incompatible probes. It establishes that the instrumentation history needs to be documented before attributing the closure step solely to a small set of measurement hypotheses.

I would also qualify the ARP1256 statement. [SAE ARP1256E](https://saemobilus.sae.org/standards/arp1256e-procedure-continuous-sampling-measurement-gaseous-emissions-aircraft-turbine-engines) places responsibility on the analyst to establish comparable performance when using alternative measurement technologies.

### Additional check on the sensible-heat estimate

A published [NASA Jet A modeling presentation, slide 5](https://ntrs.nasa.gov/api/citations/20240005602/downloads/Ajmani_CombInst2024_presentation.pdf?attachment=true#page=5) gives the liquid-property correlation

\[
c_p=4.28T+723
\quad \mathrm{J\,kg^{-1}\,K^{-1}}.
\]

Integrating this correlation between 366 and 589 K gives

\[
\overline{c_p}=2.77\ \mathrm{kJ\,kg^{-1}\,K^{-1}},
\qquad
\Delta h_f=0.617\ \mathrm{MJ/kg}.
\]

This is above the manuscript's nominal upper enthalpy increment of approximately 0.58 MJ/kg.

The correlation is not necessarily the correct one for the tested batch. It demonstrates that the authors’ nominal range requires a defensible source and that the high-\(c_p\) sensitivity is consequential.

## C. Over-specified numbers, editorial errors and incomplete statements

| Location | Problem | Concrete fix |
|---|---|---|
| Abstract | Too many competing percentages and insufficient distinction between fitted slope and endpoint rise. | Retain one experimental effect size and one model comparison. |
| §2.1 | Pilot fuel fraction of 30.0% lacks a spread. | Report approximately 30% and its observed range. |
| Fuel tables | Hydrogen-to-carbon ratios reported to three decimals despite uncertain fuel-property provenance. | Retain calculation precision internally, report appropriate physical precision. |
| §3.1 | CO₂ bottle “reading 0.997” is dimensionally ambiguous. | State measured/reference ratio of 0.997 or approximately 1.99 vol% measured. |
| §3.1 | Exact manufacturer discontinuation reason is unsupported. | Cite manufacturer documentation or simply report the calibration and reliability limitations. |
| §5.6 | \(0.0136\pm0.0008\) from four points may suggest substantially greater reproducibility than available. | Label the formal within-series regression error and distinguish day-to-day uncertainty. |
| §5.6 | Model shares of 106% and 101% convey excessive precision for three-day fuel comparisons. | Report approximately 100% for both. |
| S1 | Agreement to \(2\times10^{-14}\) validates numerical replication only. | Say agreement to floating-point precision and separately discuss experimental validation. |
| S1 | Stray sentence fragment “hydrogen-to-carbon ratio is accounted for.” | Restore the missing context or delete. |
| S3 | “The fitted values stay below 0.22” conflicts with discussion of a local minimum near 0.6 unless qualified. | Specify that the statement concerns the selected optima. |
| S3 | Elemental closure is described as the numerical uncertainty. | Distinguish solver conservation residuals from grid and model-output convergence. |
| S3 | A model-temperature sensitivity of 10.1 is given without units. | State the response variable and units. |
| S4 | Figure S3 caption contains a manuscript-editing note about moving panels. | Delete the editorial note. |
| S5 | Refers to §5.5 for the sensible-heat calculation. | Change to §5.2. |
| S3 and S7 | Mechanism-test references point to §5.5. | Change to §5.6. |
| Supplement | There are seven sections, although the accompanying description refers to S1–S8. | Distinguish seven sections from eight tables or restore the missing section. |
| §2.1, §2.3, §3.1, S3, Acknowledgments | Drawing verification, vessel setpoint, analyzer span, final calibration and acknowledgments remain pending. | Complete these before submission. |

---

# 5. What this paper makes me think of

## 5.1 The most interesting physical result may be the decoupling of NOₓ and CO

The NOₓ response flattens, whereas the CO response apparently continues.

That is potentially a much more informative experimental observation than their simple anticorrelation.

It suggests investigating at least two characteristic processes:

- A temperature-sensitive process influencing the distribution or residence of gas at high flame temperatures.
- A separate process governing oxidation and survival of CO in colder, partially mixed regions.

The model provides a plausible framework for separating them. The film represents a particularly interesting experimental opportunity because its thermal and dilution effects could, in principle, be varied independently of fuel temperature.

## 5.2 The two-mode model is actually predicting a substantial increase in main-stream unmixedness

There is a useful result hidden in the fitted parameters.

For a mean main equivalence ratio \(\bar\phi_m=0.4\), a near-stoichiometric fuel fraction \(f=0.11\) requires approximately

\[
w_{\mathrm{air,stoich}}=f\bar\phi_m=0.044
\]

of the main air to accompany that fuel.

The remaining main stream then has a mean equivalence ratio

\[
\phi_{\mathrm{remaining}}
=\frac{\bar\phi_m(1-f)}{1-f\bar\phi_m}
\approx0.372.
\]

Even if that remaining stream were perfectly uniform, the resulting two-point distribution would have a relative standard deviation of approximately

\[
S_{\mathrm{effective}}\approx0.32.
\]

Compare this with the fitted baseline \(S_{589}=0.092\), and the two-mode background \(S_{589}=0.036\).

This is a sizeable physical prediction. The two-mode network combines a very uniform background with a strongly segregated rich component.

**That effective variance is potentially measurable.** It provides a more discriminating target for future fuel-distribution measurements than the fitted value of \(\kappa_d\) alone.

I would strongly consider adding this analysis.

## 5.3 The lean branch may be more informative than the nominal calibration region

At the lean end, the measured NOₓ increases from 8.2 to 12.6 g/kg, whereas the two-mode model increases from only 7.1 to 7.4 g/kg.

Meanwhile, measured CO falls by 42%, and the two-mode prediction increases by 59%.

This is a particularly valuable falsification result. It suggests that whatever mechanism explains the nominal temperature response does not apply uniformly across equivalence ratio.

Possible interpretations worth distinguishing include:

- A change in the fraction of burning main-stream mixture.
- Temperature-dependent interaction between main reactants and pilot products.
- A shift in local extinction and subsequent re-ignition.
- A change in the residence-time distribution of hot products.

The lean data currently have substantial day and equivalence-ratio confounding. A dedicated matched experiment in that region could be exceptionally informative.

## 5.4 The pressure and pilot-only failures may point to a common model deficiency

I find the argument in S6 concerning the volumeless mixer one of the most promising modeling insights.

The model simultaneously:

- Produces insufficient pressure dependence of NOₓ.
- Quenches pilot-only products too rapidly.
- Substantially overpredicts pilot-only CO.

A finite-rate mixing region is a plausible common explanation.

I would test this structural change before introducing further flexibility into the temperature-dependent near-stoichiometric share. A model modification that independently improves multiple observables would provide considerably stronger mechanistic evidence.

## 5.5 A useful engineering extension would be operation at constant delivered thermal power

The current matched-\(\phi\) comparison is appropriate for isolating a fuel-temperature response.

An engine-level question is somewhat different. If preheated fuel supplies additional enthalpy, less fuel may be required to achieve the same combustor exit condition.

I would therefore calculate emissions on two operating bases:

1. Constant metered equivalence ratio.
2. Constant combustor exit enthalpy or delivered thermal power.

This could establish how much of the measured NOₓ penalty persists under realistic engine control and whether the fuel-temperature region of diminishing NOₓ sensitivity is advantageous for thermal management.

---

# Overall assessment

The strongest paper available from these results is an experimental study of the nonlinear dependence of gaseous emissions on fuel temperature, supported by an explicitly exploratory reactor-network investigation.

The evidence establishes a substantial Jet A temperature response, decreasing CO and meaningful shortcomings in conventional reactor-network representations.

It does not yet establish a universal quantitative sensible-heat bound, a unique mechanism, or a reliable ranking of the three fuels.

The authors' willingness to report unsuccessful predictions is a strength. The next revision should use those failures more selectively to build the scientific argument and remove the numerical and statistical ambiguities surrounding the successful results.

# TOP 5 — Changes I would make before submission

1. **Resolve the 29% versus 48–69% NOₓ increase.** Establish one defensible primary experimental effect size with fitted endpoints and a day-clustered uncertainty interval.

2. **Correct the wall areas and repeat the model calibration.** Finish the parameter profile and verify the actual HyChem stoichiometry.

3. **Recast the sensible-heat bound as a conditional estimate.** Use documented temperature-dependent fuel enthalpy and restore the essential derivation to the paper.

4. **Test the mechanism with independent recalibration and separate pilot unmixedness.** Establish how much of the 31% to 57% improvement survives these changes.

5. **Rebalance the 12 pages toward evidence.** Restore the slope robustness results, individual sweep-day evidence, fitted parameter table and critical measurement-quality information by shortening repeated limitations and discussion.