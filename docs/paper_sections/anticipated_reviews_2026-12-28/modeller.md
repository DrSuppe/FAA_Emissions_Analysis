# Anticipated review: CRN modeller / statistician (GT2027-203162)

Reviewer profile: builds chemical reactor networks (CRNs) and calibrates them against rig data; statistics background (bootstrap, hold-out validation, identifiability). Read from `papers/2027_TurboExpo_Kayser_Emissions/main.tex` as of 2026-12-28.

## Summary of the contribution

The paper reports FTIR emissions from a piloted, partially premixed liquid swirl injector at about 1 MPa for Jet A, HEFA-SPK and GS190 over fuel temperatures of 291 to 596 K. It finds a day-adjusted, concave Jet A NOx rise of 44 to 48 % from 366 to 589 K, about 30 to 40 % of which a stoichiometric thermal-NO estimate attributes to sensible heat, a CO fall of 15 to 20 % per 100 K, no resolved fuel differences, and a pressure exponent of 0.5 to 0.6. A provisionally calibrated eight-element Cantera network with four free parameters reproduces 31 % of the Jet A slope, and adding a temperature-dependent near-stoichiometric share of the main fuel raises this to 40 to 58 % and reproduces 71 to 81 % of a main-only heating series.

## Recommendation

**Major revision.** The experimental findings are careful and useful, but the paper's modelling claim rests on a calibration that the authors call provisional and on an unidentified parameter, and the separate-pilot bracket changes two things at once. The paired comparison also holds both fitted networks fixed, so it does not yet show that the near-stoichiometric element is responsible for the gain.

## Comments (ranked)

**1. The 58 % recovery depends on an unidentified parameter.** *Must fix.*
Location: Sec. 4.4, "$S_{589} = 0.036 \pm 0.037$" and "This two mode network leaves $S_{589}$ unidentified"; Table 5, "With $S_{589}$ held at the baseline value, $f(589~\mathrm{K})$ is only 0.03 and 35 % of the slope is recovered".
Only eight calibration cases sit at 589 K, and they are asked to fix both $\kappa_d$ and $S_{589}$. Table 5 shows that with $S_{589}$ held, the element nearly vanishes (f = 0.03, 35 % against the baseline's 31 %). The headline gain therefore comes from $\kappa_d$ and an unidentified $S_{589}$ moving together, with $S_{589}$ going toward near-perfect mixing of a heated liquid spray. The leave-one-day-out spread ("$S_{589}$ by 62 %") supports this.
Authors should supply: a joint ($\kappa_d$, $S_{589}$) profile or contour of the objective, slope recovery as a function of fixed $S_{589}$ over a physically motivated range, and a justification (or a prior) for $S_{589}$ near 0.04.

**2. The paired bootstrap does not test the gain against recalibration, and the fit improvement is not significant at the day level.** *Must fix.*
Location: Table 7 caption, "Gains are paired over the baseline with both networks held fixed"; Table 5, "It shows that two fixed predictions differ consistently, not that the gain would survive recalibration"; Sec. 4.4, "$t(10) = 1.24$ and $p = 0.24$, and one test day carries 75 % of it"; Sec. 5.7, "34 of the 92 Jet A slope cases, drawn from 9 of the 11 calibration days, are calibration cases".
The interval "27 (20–40)" covers resampling of evaluation days only, not calibration uncertainty. A third of the slope cases are in-sample, and the improvement in the objective is not significant once days are the unit. Saying that "no resample gives a gain at or below zero" therefore overstates the evidence.
Authors should supply: a day-level bootstrap or leave-one-day-out that refits both networks in each replicate and scores slope recovery on the held-out days only, or else a restatement of the gain as conditional on the fitted parameters, in both the abstract and the conclusion.

**3. The separate-pilot refit changes two things and is not held to the r_m standard.** *Must fix.*
Location: Sec. 5.7, "A separate, temperature-independent pilot unmixedness, refitted together with the element and with $r_m$ also free"; "The pilot-only NOx of this refit is not evaluated here"; Table 7 caption, "The separate-pilot network uses the 10-cell fit grid"; versus "A fit with $r_m$ also free reached 64 % ... raised the pilot-only NOx ... to 2.4 times the measurement ... This is why $r_m$ is held."
The lower end of the "40 to 58 %" bracket comes from a fit that frees both the pilot law and $r_m$. Freeing $r_m$ was rejected elsewhere because of its pilot-only cost, and that cost is not checked here. The fit also uses a different grid. The 18-point drop therefore cannot be assigned to the pilot channel.
Authors should supply: a separate-pilot refit with $r_m$ held at 0.082 on the 20-cell grid, or the pilot-only NOx and 20-cell numbers for the existing refit, and $S_{589}$ (main) together with its identifiability, since it "runs to the lower edge of its range".

**4. The wall-area error: the prose contradicts itself, and the corrected-area refit is incomplete.** *Must fix.*
Location: Sec. 4.3, "The configured wall areas are 2.54 times smaller than the geometric areas ... equivalent to a multiplier of 0.79"; Table 5, "A refit at the geometric areas gives $S_{366}$ within 10 % and $\kappa_d$ within 4 % ... Its multistart check is incomplete"; Conclusion, "This result is heavily depended on the wall area correction."
The table implies insensitivity and the conclusion claims heavy dependence, so both cannot be right. Section 4.3 states the area error as a modelling choice and does not say it was a unit slip found after calibration. A heat-loss model whose effective multiplier is 0.79 rather than the intended 2.0 changes flame temperatures in exactly the near-stoichiometric zones that carry the NO.
Authors should supply: the completed corrected-area calibration with a full multistart, with Tables 6 and 7 regenerated on it, or a side-by-side column, and one consistent statement of how sensitive the result is.

**5. The network is not described well enough to reproduce.** *Must fix.*
Location: Sec. 4.1, "the three main bins are the burning nodes of the quadrature ... also includes an extinguished node"; Sec. 4.3, "These values represent a flame zone where 40 % of the window volume is split ... The sectioning ... is shown by $r_p = b = 0.5$"; "Residence times are derived from the geometry"; "Each reactor includes a heat-loss wall with a fixed multiplier $q = 2$"; "Window and metal wall temperatures of 900 and 600 K"; "can be obtained from the authors".
The quadrature (number of nodes, truncation, the extinction criterion), the zone volumes and residence times, the heat-transfer coefficient that q multiplies, and the source of $a_{pilot} = 0.1362$ are not given. The sentence on the volume split is unclear. The fitted parameters and profile bands are offered only on request, which ASME reviewers generally do not accept for a central model.
Authors should supply: a network table (element, volume or residence time, inlet streams, wall area, h, T_wall), the quadrature definition, and the source of $a_{pilot}$, with the parameter and profile-band table in the paper or in supplementary material.

**6. Calibration statistics and multistart are under-reported.** *Should fix.*
Location: Sec. 4.4, "normalized by $(\sigma_{\ln}^2 + \sigma_{model}^2)^{1/2}$ ... $\sigma_{model} = 0.2$"; "1σ errors that treat the cases as independent"; "When starting from an earlier optimum two of these four runs found their minimum. The other two random starts ..."; "Eleven refits were conducted, each with one warm start."
With $\sigma_{model} = 0.2$ much larger than $\sigma_{\ln}$, the weighting is close to uniform and the stated σ_ln has almost no role. The "four runs" are never introduced. Two random starts that land in a worse minimum, together with warm-started leave-one-day-out refits, do not show that the optimum is global. Errors that treat the cases as independent understate uncertainty when the data cluster by day, as the authors' own t(10) test shows.
Authors should supply: the number of multistarts and the spread of their final J values, day-clustered parameter uncertainties (day bootstrap or sandwich), and a sensitivity of the results to σ_model.

**7. The hold-out logic: say which sets informed choices.** *Should fix.*
Location: Table 6, which labels "Lean, φ < 0.42" and "Pilot-only" as "extrapolation" and "mode extrapolation"; Table 5, "$r_m$ held: Held at the baseline value after the pilot-only result was seen" and "Lean cut ... Set after earlier failures at the lean end"; Sec. 4.3, "A screening run on an earlier version of the network was used only to select which inputs to leave unconstrained"; Sec. 4.4, "The HEFA-SPK and GS190 cases are a campaign-era set that overlaps the calibration and therefore only serves as a consistency check".
The text is candid, but Table 6 still presents as hold-outs the sets that shaped the calibration. HEFA-SPK and GS190 are labelled "fuel, Jet A chemistry" tests in the table and "only a consistency check" in the prose. The free-parameter selection used an unreported screening run on the same data.
Authors should supply: a column in Table 6 marking whether each set informed a modelling choice. Only Jet A at 478 K and the main-only series appear to be clean hold-outs, and the paper should say so in one sentence.

**8. The shared unmixedness law contradicts the main-only data and the stated hypothesis.** *Should fix.*
Location: Sec. 4.1, "A single pair is used for all sections and all fuels"; baseline $S_{366} = 0.155$ falling to $S_{589} = 0.092$; Sec. 1, heated fuel "produces a less uniform mixture"; Table 7, baseline zone budget "2.22 / 0 / 0.03" and "Main-only ... 8 %" against "Both-circuits slope ... 1.0 (0.0139)"; Sec. 5.7, "the shared pilot channel seem to be too strong".
In the baseline the whole fuel-temperature response comes through the pilot, from mixing that becomes more uniform with heating. The main-only experiment shows no resolvable pilot part. The two-mode network then combines a near-perfectly mixed main with an 11 % stoichiometric pocket, which is a bimodal picture that has no independent support. Fixing the bin at φ = 1 is admitted as an assumption, but its sensitivity is not shown.
Authors should supply: a physical justification for the sign of dS/dT_fuel, a sensitivity of the recovery to the bin φ (0.9, 1.1), and a discussion of whether the baseline's 31 % is an artefact of the shared law, since the authors note that "the 31 % base is itself subject to uncertainty".

**9. The pressure-exponent comparison mixes a one-sided bias into the uncertainty.** *Should fix.*
Location: Sec. 5.5, "The higher $T_3$ is worth 0.06–0.11 in n and acts one-sided. We therefore take the realistic uncertainty of n to be 0.06–0.11 and the apparent Jet A exponent, uncorrected ..., to be 0.5 to 0.6"; "two Jet A days on two injector configurations"; Table 4, "resolved as 0.5–0.6".
A one-sided T3 effect is a bias. Correcting for it would put n at roughly 0.46 to 0.51, not "0.5 to 0.6", and that changes how it compares with He et al. and with the network's 0.29. The "two injector configurations" appear nowhere else in the paper. Only five 2 MPa cases test the network, all at 589 K, so the network's failure to match n is informative but thinly supported.
Authors should supply: a T3-corrected exponent (from the regression with T3, or a Zeldovich-based correction), a description of the two configurations, and network exponents computed at matched T3.

**10. The sensible-heat estimate uses a reference state that differs from where the network forms NO.** *Should fix.*
Location: Sec. 5.2, "raises the adiabatic flame temperature of a stoichiometric mixture at 1 MPa and 758 K by only 12 to 16 K"; "With everything else frozen in the network it accounts for about a quarter"; "The lean-flame sensitivity would give half to two thirds and is not a bound"; Sec. 4.3, "The energy of vaporization is neglected".
The estimate assumes φ = 1 at 2400–2500 K. The network puts 85 % of the NO in a pilot zone at φ 0.97–1.31 and the remainder in recirculated gas, and the share computed by the frozen network (about 25 %) falls outside the quoted 30–40 %. The sentence about lean-flame sensitivity is unclear: it seems to say that a lean reference would roughly double the attributed share, which would weaken the claim that sensible heat cannot explain the rise. Percentages are also compared linearly when the rise is large enough that log ratios differ.
Authors should supply: the sensible-heat share computed at the network's own pilot-zone and recirculation conditions, its stated range given in ln terms, and a rewritten sentence on the lean case that says whether 30–40 % is a lower or upper bound.

**11. The lean-CO argument rests on extrapolations and on one day of pairs.** *Should fix.*
Location: Sec. 5.3, "Three same-day pairs on the one test day that contains both temperature levels give a 35 % fall"; "The network's f is about 0.11 ... fitted at φ ≥ 0.42 and extrapolated to the lean end"; "That deduction corresponds to a factor of 0.883 ... from the 11 paired cases in the element screening. If only the lean pair were used, the factor would be 0.99"; "If the fall were only 20 %, ... the margin would disappear"; versus Table 5, "Lean-end CO (Jet A, 1 MPa, 5 days)".
The argument chains three uncertain inputs: f extrapolated outside the calibration range, a sensible-heat factor that moves from 0.883 to 0.99 depending on which cases are chosen, and a measured fall that only one day pairs directly. It also assumes the pocket does not heat its surroundings. In the network, lean CO is set largely by a film-quench parameter ($L_e$), so CO-based arguments inherit that structural choice. The "5 days" in Table 5 and the "one test day" in the prose need reconciling.
Authors should supply: an explicit propagation of the margin over these inputs (a short table: fall × factor × f), and a reworded conclusion, "suggests a second change" rather than "is needed".

**12. Table 6 and the prose disagree on content.** *Should fix.*
Location: Sec. 5.6, "It is worse for CO at 2 MPa (0.97 against 0.54) and for HEFA-SPK (0.32 against 0.21)"; "The mean ln bias of CO is within 0.15 on the calibration, 478 K, HEFA-SPK and era sets. For GS190, CO is over-predicted by a factor of 1.6"; versus Table 6, which has NOx columns only and no "era" row.
The NOx statements match the table: the regression matches or beats the network on every row, for example lean 0.18 against 0.65 and pilot-only 0.35 against 0.59. Every CO number in the prose, however, is unsupported by any table, and the "era" set is not defined in Table 6. Table 6 lists HEFA-SPK and GS190 as "fuel" tests while the text calls them consistency checks (see comment 7).
Authors should supply: CO bias/RMS columns for the network and the regression, an era row or the removal of that reference, and consistent labels for the sets.

**13. The zone budget and the mechanism's coverage.** *Should fix.*
Location: Sec. 5.6, "The NOx level is set mainly by the recirculation" versus "about 85 % of the exit NOx forms in the pilot zone and 10–15 % in the recirculation zone"; "The budget rests on three cases, one per level"; "The skeletal mechanism has no NNH route"; "One zone then contributes a negative share".
The two statements about the recirculation zone can be reconciled only if $r_m$ acts by vitiating the pilot root (1 − b), but the paper does not say so. A zone budget built on three cases, with a negative share, is fragile. At 1 MPa in lean-premixed main gas, the NNH and N2O routes can matter, so leaving out NNH could bias the main-zone share, which is exactly the zone at issue.
Authors should supply: the mechanism by which $r_m$ sets the level, budgets over more cases (or a range), and a check of the skeletal NOx chemistry against the detailed Glarborg mechanism at main-zone conditions.

**14. Grid convergence of the plug-flow discretisation is not shown.** *Optional.*
Location: Sec. 4.4, "10 during the fit and 20 in the final evaluation. The objectives J are 1.121 and 1.053 on the final 20-cell grid (1.124 and 1.067 on the 10-cell fit grid ...)".
The ΔJ between the networks shifts by about 20 % between grids (0.057 against 0.068), which is comparable to the effect being tested. Optimising on one grid and reporting on another can bias the comparison.
Authors should supply: a 40-cell check of J and of slope recovery, or a refinement study for the film and core PFR chains.

**15. Wording in the abstract and conclusion.** *Optional (should be fixed before the final version).*
Location: Conclusion, "The mechanism is not demonstrated, because the main-only series captures most of the flatter slope above 427 K despite it not confirming the element's size below that temperature"; "The baseline does not manage to reproduce and of the rise"; "fuel heating composes part of the main fuel burn"; Sec. 5.1, "CThe day-adjusted"; Sec. 4.2, "funtion"; Sec. 3.1, "senors"; Sec. 5.7, "specially resolved", "only from the reported from the baseline network", "marginaly", "detectably(Table".
The key hedge sentence in the conclusion does not parse, and a reader cannot tell what is and is not claimed. The abstract also does not mention that the network numbers are provisional because of the wall-area issue.
Authors should supply: a careful edit, with one sentence in the abstract on the provisional calibration.

## What the reviewer would praise

1. **An unusually candid limits table (Table 5).** It separates choices made after seeing the data ($r_m$ held, the lean cut, the paired-bootstrap caveat) from structural and parametric limits. This is rare in CRN papers and makes the calibration auditable.
2. **A regression benchmark for the network.** Comparing the network with a two-variable regression on every set, and stating plainly that "the baseline network's value is therefore not predictive skill over a smooth fit", is the right standard and one CRN papers seldom apply.
3. **Day-aware statistics and a discriminating experiment.** Day fixed effects, mixed models with random slopes, the day-to-day SD of the slope (0.017), and the main-only heating series run as a frozen-model test on cases outside every calibration give the experimental conclusions a sound basis. The carbon-balance film check (O2 ratio 1.04 against 0.56 for an air film) also adds credibility.
