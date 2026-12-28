# Anticipated review: experimental combustion / emissions reviewer

Paper: GT2027-203162, "Effect of Fuel Type and Temperature on Emissions in High-Pressure Swirl-Stabilized Flames"
Reviewer profile: senior experimentalist (optical rigs, FTIR emissions, fuel effects, SAF)
Source reviewed: papers/2027_TurboExpo_Kayser_Emissions/main.tex (as submitted), plus Figures/t115_knee_jetA.png
Date: 2026-12-28

## Summary of the contribution

The authors report FTIR exhaust emissions from a piloted, partially premixed liquid swirl injector in the COMRAD optical rig at about 1 MPa (some points at 2 MPa), for Jet A, HEFA-SPK and a GTL solvent (GS190) with fuel temperatures from ambient to about 600 K, assembled from 262 cases over 21 test days spanning 2020 to 2026. The main experimental result is a concave, day-adjusted rise of EI NOx with fuel temperature (44 to 48 % from 366 to 589 K, pooled slope 0.041 g/kg/K) that exceeds a sensible-heat estimate, together with a decrease of CO, an apparent NOx pressure exponent of 0.5 to 0.6, and no resolved difference between the fuels. A chemical reactor network calibrated on Jet A is then used to test whether a temperature-dependent near-stoichiometric share of the main fuel can explain the remainder, recovering 40 to 58 % of the measured slope.

## Recommendation

**Major revision.** The dataset is valuable and the statistical treatment of day effects is unusually honest, but the measurement representativeness (single-point probe in a duct carrying a nitrogen film of about 47 % of the air flow), the unexplained 5 % carbon-closure step, undocumented hardware changes across a six-year campaign, and a reactor network that the authors themselves call provisional (unit slip in the wall areas, incomplete multistart) must be resolved before the experimental conclusions and the mechanism claims can be accepted.

## Numbered comments (ranked)

### 1. Sampling representativeness with a heavy nitrogen film (single probe location, no traverse)
- **Location:** Sec. 2.1, "The purge adds a nitrogen mass flow equal to ≈0.47 times the air flow"; Sec. 2.3, "five 0.38 mm (0.015 in) sampling holes at the sampling plane"; Sec. 4.1, "With the fitted L_e of about 0.71 m, the film has entrained only about half of the core flow by the probe."
- **Concern:** The duct carries nearly half as much nitrogen as combustion air and the probe sits at a single axial station 500 mm downstream. The data-reduction section argues the sample is "consistent with the mean composition of a fully mixed film", while the network section states the film has entrained only about half of the core by the probe and "The film is what allows CO to survive". These two pictures cannot both describe the sampled gas, and if the second is right the measured CO (and the CO trend with fuel temperature, given that heating shifts the main flame inward per Philo et al.) may reflect where the flame products meet the film rather than combustion efficiency. The authors themselves note "Agreement in the mean composition does not by itself show that each species is uniform across the sampling plane."
- **Severity:** must fix
- **Authors should supply:** the radial/lateral positions of the five holes relative to the walls and film slots; any traverse or hole-by-hole (unmixed) sample data, even at one condition; a CO2/O2 profile check across the plane; a sentence reconciling the "fully mixed film" statement in Sec. 3.1 with the half-entrained film in Sec. 4.1. If no traverse exists, CO conclusions should be explicitly limited to "at the sampling plane".

### 2. The carbon-closure step of 5 % is unexplained and touches every cross-campaign comparison
- **Location:** Sec. 3.1, "The dry carbon ratio ... went from 1.018 in 2022 ... to 0.964 at the 1 MPa points of 2025–2026"; "The step is observed, but its cause is not established."
- **Concern:** A 5 % carbon deficit together with a rise in measured O2 points to either air/fuel metering or sample dilution, and the authors cannot separate them. They state that "Trends within a campaign and the carbon-balance emission indices are unaffected", yet the headline Jet A slope pools 12 days from 2020 to 2026 (Fig. 3 legend) and selects cases by metered φ within a 0.47–0.51 band, which is only about ±4 % wide. A 5 % shift in φ moves cases into or out of that band and, by the authors' own conversion, is worth about 0.12 in ln NOx. A sampling cause (more film reaching the probe) would also violate the premise of comment 1. Also inconsistent: Sec. 3.1 reports "median wet measured-to-predicted ratios of 1.000 for CO2" over "the 96 Jet A cases of 2020 to 2025", which includes 2025 cases that the next paragraph says are 3.4–5.3 % low.
- **Severity:** must fix
- **Authors should supply:** a diagnosis attempt (venturi calibration record, Coriolis zero checks, sample-line leak check, comparison of O2 rise against what each hypothesis predicts quantitatively); the Jet A slope recomputed with φ corrected by the closure ratio per campaign, and with each era alone; clarification of which years enter the 1.000 CO2 ratio.

### 3. Analyzer calibration: "Calgas verifies" versus "no span on record"
- **Location:** Sec. 3.1, "Calgas measurements verify nominal FTIR operation." versus "The analyzer gains have no span on record and enter as assumed bounds." (and Table 3, "gain* 0.002").
- **Concern:** These two statements contradict each other. For an FTIR emissions paper the reader needs zero/span records per test day, the calibration gas concentrations and uncertainties, and the NO, NO2, CO detection limits at the diluted concentrations sampled here (the film halves the concentrations). An assumed gain bound of 0.002 g/kg/K cannot be accepted without a source. The O2 cell is described as "notably less accurate" without a number.
- **Severity:** must fix
- **Authors should supply:** calibration gas records (cylinder certificates, dates, measured vs certified); stated detection limits and noise for each species at the sampled levels; the O2 sensor accuracy; justification of FTIR in lieu of the reference methods (chemiluminescence NOx, FID for HC) named in ARP1256, ideally with a cross-check against a chemiluminescence analyzer on at least one day.

### 4. Undocumented hardware changes across the six-year dataset
- **Location:** Sec. 5.5, "These comprised two Jet A days on two injector configurations and one GS190 day"; Table 3, "configuration"; Sec. 2.1 describes a single injector.
- **Concern:** This is the only place a second injector configuration is mentioned. Over 21 test days from November 2020 to October 2026 a reviewer will want to know what changed (injector hardware, probe, sample line, film slots, FTIR firmware/method) and on which days. The large day-to-day slope scatter (SD 0.017, 44 % of the slope) may partly be hardware, which would change how the pooled slope should be interpreted.
- **Severity:** must fix
- **Authors should supply:** a table of test days with fuel, injector configuration, probe/sample-line configuration, and operating envelope; the slope by configuration where possible.

### 5. Headline magnitude is analysis-dependent and rests on few hot cases in band
- **Location:** Abstract, "heating Jet A from 366 to 589 K increases NOx by 44 to 48 % in day-adjusted fits"; Sec. 5.1, "Only a difference in EI NOx of 29 % separates the raw means ... the four 589 K cases come from three days"; "A straight line with the same day offsets gives 9.8 g/kg, or 68 %"; "The two 2026 sweep days hold 61 of the 92 cases."
- **Concern:** Depending on the analysis the rise is 29 % (raw), 42 % (day-offset level means), 44–48 % (nonlinear), or 68–70 % (linear), and the bootstrap intervals span 22–60 %. Inside the matched band only four cases are at 589 K and two days carry two thirds of the cases. The abstract presents one number. Also, the 2023 programme presentation reported "up to 72 %" on the same rig, which the paper does not reconcile.
- **Severity:** should fix
- **Authors should supply:** the abstract should give the range with its interval and say which fit is preferred and why; a leave-one-day-out plot of the slope; a sentence reconciling with the 72 % earlier value.

### 6. Sensible-heat attribution depends on the arbitrary choice of a stoichiometric reference
- **Location:** Sec. 5.2, "the thermal-NO response estimated for the fuel's sensible heat amounts to roughly 30 to 40 %"; "The lean-flame sensitivity would give half to two thirds and is not a bound"; and "With everything else frozen in the network it accounts for about a quarter".
- **Concern:** Three estimates (a quarter, 30–40 %, half to two thirds) are offered, and the abstract and conclusion quote only the middle one. The stoichiometric choice is motivated by NO forming near stoichiometric, but that itself is a network result, so the "data alone" claim that "The addition exceeds what sensible heat can supply" is not independent of the model. Liquid heat capacity of kerosene near 589 K is likely above the 2.0–2.6 kJ/kg/K range used, which should be checked against a property source.
- **Severity:** should fix
- **Authors should supply:** the full range in the abstract, a cited enthalpy (not constant c_p) for Jet A from 366 to 589 K, and a statement of which reference flame temperature is defended and why.

### 7. Fuel property provenance is thin and partly inconsistent
- **Location:** Sec. 2.2, "The reduction uses H/C = 1.900, 2.162, and 2.153 ... The corresponding net heating values are 43.18 MJ/kg, 44.064, 44.00 MJ/kg" versus Table 1, "Net heat of combustion [MJ/kg] 43.243, 44.108, 44.00" and "H/C 1.89 ± 0.04". Also Sec. 2.2, "Impact ... on φ less than 0.1 %" versus Table 1 caption, "Changing H/C by ±0.04 alters the equivalence ratio by about 0.4 %."
- **Concern:** The values used in the reduction differ from the tabulated ones without explanation, and the two sensitivity statements disagree. Jet A H/C is estimated by ASTM D3343 (a correlation) with ±0.04, which is large for a paper concluding that fuel differences are unresolved; HEFA-SPK and GS190 H/C have no stated source. Over six years there were several Jet A deliveries ("delivery certificates", plural); were they the same batch? The aromatics row mixes vol %, an unlabeled 0.1 and mg/kg, and footnote a ("Weight percent") is attached to a heat of combustion. The paper argues that viscosity and vapour-pressure proxies "fit no better" and that Jet A at 450 K is "100 to 190 K below its estimated saturation range", but gives no source for those properties. GS190 is a GTL solvent, not an approved SAF; its use as a SAF proxy should be justified.
- **Severity:** should fix
- **Authors should supply:** a property table per batch with test method (D5291 or NMR hydrogen content preferred, D4809 heat of combustion, D86 distillation, D445 viscosity, D1319/D6379 aromatics) and source; a single consistent set of values used in the reduction; sources for the saturation and viscosity estimates.

### 8. Thermal stability of the heated fuel is not addressed
- **Location:** Sec. 2.2, "The fuel tanks are sparged briefly with nitrogen ... The residence time between heater and injector is kept short to limit thermal decomposition".
- **Concern:** 589–605 K is well above the usual thermal-oxidative stability range for Jet A. Deposits in the injector passages accumulating over campaigns would change the spray and could contribute to both the flattening above 400–450 K and the day-to-day slope scatter. The residual dissolved O2 after "brief" sparging, the heater-to-injector residence time, and any post-test injector inspection or flow checks are not reported.
- **Severity:** should fix
- **Authors should supply:** dissolved O2 (or sparge procedure), residence time, injector flow-number checks before and after heated campaigns, and any evidence of deposits.

### 9. Pressure exponent: confounded by configuration and T3, and the abstract drops the qualifier
- **Location:** Sec. 5.5, "Matched pairs give n = 0.57 ± 0.03 for Jet A (9 cases on 2 days ...)"; "The higher T3 is worth 0.06–0.11 in n and acts one-sided"; "the apparent Jet A exponent, uncorrected for the T3 difference, to be 0.5 to 0.6"; Abstract, "At 589 K, the Jet A pressure exponent is 0.5 to 0.6."
- **Concern:** If the T3 effect is one-sided and worth 0.06–0.11, the corrected exponent is about 0.46–0.51, so "0.5 to 0.6" is the upper rather than central estimate; the abstract should say "apparent". The two Jet A days are on two injector configurations (comment 4), and the regression over 38 cases gives 0.45 ± 0.08. Also, the stated constant m_air/P4 within 5 % should be checked against Sec. 2.1 (0.59 kg/s at 0.91 MPa versus 1.2 kg/s at 2.02 MPa differ by about 8 % in m_air/P4, unless pairs were at a different low pressure). Was the film nitrogen scaled with air flow?
- **Severity:** should fix
- **Authors should supply:** the T3-corrected exponent with its uncertainty; the exponent per configuration; the actual m_air/P4 and film-to-air ratio for each pair.

### 10. Flagging criteria: counts and effect not reported
- **Location:** Sec. 2.4, "A case is flagged when its trend during the hold exceeds 2 % of the mean CO2 or 5 % of the NOx ... or when the film-nitrogen share inferred from the carbon balance falls outside 0.85 to 1.15. Flagged cases remain in the data set."
- **Concern:** The number of flagged cases per criterion, fuel and day is not given, so the reader cannot judge the robustness claims. Keeping flagged cases in the headline fit is unusual; removing them drops the Jet A set from 92 cases on 12 days to 62 on 8. A 0.85–1.15 window on the film share is loose relative to the 5 % closure step it should be detecting. Flags for "condensed water" suggest sample-line cold spots, which also affect NO2. There is also an internal inconsistency on HEFA-SPK: Sec. 3.1, "When the flagged cases are excluded, HEFA-SPK retains two days and its slope increases to 0.048–0.051 ... above Jet A" versus Sec. 5.1, "The HEFA-SPK value hinges on only four cases of one day and does not survive removal of flagged cases."
- **Severity:** should fix
- **Authors should supply:** a flag table (criterion × fuel × day); the headline numbers with flagged cases excluded given alongside; one consistent statement of what happens to the HEFA-SPK slope.

### 11. Fuel-effect conclusions: matrix coverage too thin to support a bound
- **Location:** Table 2 (HEFA P+M 6 cases at 589 K, GS190 P+M 7 at 366 K, HEFA P 0 at 589 K); Sec. 5.1, "Each rests on three test days and is therefore considered a point estimate"; Sec. 3.1, "The CO ordering of the fuels is therefore an observation, not a result ... Although the CO ratios are not resolved within an era, their signs persist."
- **Concern:** The paper is careful not to claim a fuel effect, but the title and abstract foreground fuel type. With three days per alternative fuel, no shared campaign between them, and the carbon step separating eras, what is actually shown is "no difference larger than about X % was detectable". That bound should be stated quantitatively (the minimum detectable difference), rather than mixing "not resolved" with "signs persist".
- **Severity:** should fix
- **Authors should supply:** a minimum detectable difference for NOx level, NOx slope and CO for each fuel pair; consider retitling or reframing so that fuel temperature is the primary variable.

### 12. Main-only (circuit attribution) evidence is a single GS190 day against two Jet A-day points
- **Location:** Sec. 5.7, "On a single GS190 test day, the main-circuit fuel was heated in steps ... The four-point slope, 0.0136 ± 0.0008 ... is numerically close to the both-circuits estimate of 0.0139 from two cases on two other days"; Sec. 5.3, "An isolated pilot flame heated alone responds with only 15 to 25 % as strongly".
- **Concern:** The main-versus-pilot attribution rests on four points on one day (one drift-flagged), compared with a two-point slope from other days, and only above 427 K where the response has already flattened. The pilot-only comparison is a different flame (0.52 MPa, T3 648 K, main off) and Sec. 5.4 notes "T3 co-varies with the fuel temperature" in pilot-only operation. The ± 0.0008 is a formal fit error, not including day-to-day scatter (SD 0.017 on the full slope).
- **Severity:** should fix
- **Authors should supply:** the day-to-day uncertainty applied to both slopes; explicit statement in Sec. 5.3 that the pilot-only result is a different operating mode; ideally a Jet A main-only series.

### 13. The reactor network numbers are self-declared provisional
- **Location:** Table 6, "with a unit slip found after calibration ... Its multistart check is incomplete, so the network numbers remain provisional"; Sec. 4.5, "The other two random starts were only able to reach a decidedly worse local minimum"; Conclusion, "This result is heavily depended on the wall area correction" versus Table 6, "A refit at the geometric areas gives S366 within 10 % and κd within 4 % of this fit".
- **Concern:** A reviewer will not accept mechanism percentages (31, 40, 58, 71, 81 %) from a calibration that the authors say contains a known unit error and an incomplete optimization. The conclusion and the limits table also disagree on how much the wall-area issue matters. The two-mode improvement over baseline is not significant once days are the unit (t(10) = 1.24, p = 0.24). The network adds two pages of interpretive material that the experimental conclusions do not need.
- **Severity:** must fix
- **Authors should supply:** a refit at the correct wall areas with a completed multistart, and the mechanism table regenerated; or move the network to a companion paper and keep only the zone budget here.

### 14. The lean-end CO argument mixes data and model and rests on one day
- **Location:** Sec. 5.3, "Three same-day pairs on the one test day that contains both temperature levels give a 35 % fall"; "The argument depends on the network's f, which is fitted at φ ≥ 0.42 and extrapolated to the lean end"; Abstract, "At the lean end, an observed decrease of 35 to 45 % ... exceeds what the fitted near-stoichiometric share could remove."
- **Concern:** This section is titled "What the Data Alone Show", yet the lean-CO conclusion uses the network's f and a sensible-heat factor from "the 11 paired cases in the element screening", and the authors note the margin disappears at a 20 % fall. With one day of direct pairs and CO near the lean limit (combustion efficiency below 99.8 %), the statement belongs in the model section and the abstract should say "on one test day".
- **Severity:** should fix
- **Authors should supply:** move the f-based argument out of the data-only section; state the one-day basis in the abstract; give uncertainty on the 35 % fall.

### 15. Reporting details, UHC method, figure artefact and editorial issues
- **Location:** Sec. 5.1, "The measured UHC stays small, with a median of 0.035 g/kg"; Fig. 3 (center panel, day-adjusted EI CO values below zero for 2022-07-01); Sec. 2.3, "about ≈10 m of PTFE line heated to 191 °C"; Sec. 4.5, "The reduction equations, the complete uncertainty budget ... can be obtained from the authors."
- **Concern:** The instrument that measured UHC is not stated (an FTIR cannot measure total hydrocarbons like an FID). Additive day offsets on CO give negative EI CO in Fig. 3, which is unphysical; CO should be day-adjusted in ln. The sample-line temperature and probe residence time should be related to the ARP1256 specification, and NO2 losses in the 10 m line discussed. Making the reduction equations and case table "available from the authors" is weak for an archival paper; supply them as supplementary material. Editorial: "CThe day-adjusted", "senors", "funtion", "marginaly", "specially resolved" (spatially), "heavily depended", "reproduce and of the rise", "only from the reported from", "about ≈10 m"; hard-coded "Sec. 5.7" in the nomenclature; the "work in progress" comment block at the top of main.tex.
- **Severity:** optional (the UHC method and Fig. 3 CO artefact are should fix)
- **Authors should supply:** the UHC method; a ln-scale day adjustment for CO; supplementary case table and reduction equations; a copy edit.

## What the reviewer would praise (do not touch)

1. **Day-aware statistics.** Treating the test day as the unit (day offsets, day bootstrap, mixed model with random slope, the reported day-to-day SD of 0.017) is much more honest than the usual pooled regression, and the explicit statement that two-mode gains are not significant once days are the unit is commendable.
2. **Explicit uncertainty budget per comparison (Table 3) and the limits table (Table 6).** Stating for each claim which terms do not cancel and whether the result is resolved, and listing calibration choices made after seeing the data, is exactly what experimental papers should do.
3. **Careful, non-overclaimed fuel comparison and the regression benchmark.** Reporting fuel differences as unresolved rather than forcing a ranking, and benchmarking the network against a two-variable regression (Table 5) and admitting the network has no predictive skill over it for NOx, both build trust.
