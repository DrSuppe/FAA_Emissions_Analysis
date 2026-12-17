# Independent review of the heated-fuel NOx mechanism

17 December 2026 · Combustion science and statistical inference

**Verdict.** I would support a journal paper on the measured response and on specific closures that fail to explain it.
I would recommend major revision of the proposed mechanism claim for *Combustion and Flame*.
The strongest result is that a particular redistribution of main fuel improves a nominal NOx slope yet predicts the wrong lean CO response.
The critical gap is the inference from a leaner residual stream to the sign of the *total* CO emission index.
The revised three layers help, but several assumptions still appear in the data layer.

**Single most valuable change.** Make a prospective measurement of where the heated main fuel goes the primary mechanism test.
On new Jet A days, pair a main-only temperature contrast with spatially registered fuel, liquid-spray and reaction-zone measurements.
Require competing explanations to predict that contrast before looking at the images. Section 3 gives the minimum useful design.

**Scope.** I used the Revision, §§3 and 4e–f and the evening addendum of the programme, both specifications, all three memos, the TeX and E3.
The supplied folder lacked `k6_screen.md`. I read the dated T201 file in the matching FAA project's `e2-burnout` worktree.
The three specifications, E3 and three memos match the project copies byte for byte. I also checked original tables and calculation code there.
I reran equilibrium calculations and reanalysed stored observations and residuals. I did not recalibrate the network or rerun the screens.
Below, E1 denotes the paper's two-mode element and M3 the programme's late-pool draw. The logic memo uses different labels.

## 1. What I would retain, qualify or strike in §3

### Layer 1 · Observations conditional on measurement and fitting

- **Retain the rise.** Say Jet A, pilot and main operating, nominally 1 MPa, *matched metered* global φ of 0.47–0.51.
  The 6.4–7.0 g/kg increase over 14.45 is 44.3–48.4%. This is a range across smooth fits, not a confidence interval.
  The 92-case linear comparison includes a 2 MPa point (TeX 300). Give the strict pressure subset and separate the 89-case network series.
  The 0.041 ± 0.007 g/kg/K pooled slope, 0.044 day-offset slope and smooth endpoint contrast answer different questions.
- **Retain predominantly NO at the probe.** The reported wet slopes give 59/(59 + 2.5) = 95.9% of the molar increase as NO.
  These are full-range slopes. Do not silently assign that exact split to the 366–589 K endpoint contrast or the flame front.
- **Retain flattening on two days.** T164 shows 304–478 and 308–549 K sweeps. Neither observes the 589 K endpoint.
  The changes of slope support curvature within the sweeps. Strike a unique transition, saturation, or identification of a property by 1/T.
  Plot elapsed time, sweep direction, inlet and film temperatures alongside residuals. A day intercept cannot remove within-run heat soak.
- **Move the entire sensible-heat clause to layer 2.** The calculation concerns a thermal production rate under specified conditions.
  “Stoichiometric sensitivity that governs most of the NO” imports a three-case network budget. The shares in §3 also need correction (§4).
  The specified fixed-state model falls well short. The evidence for an additional response is strong under those assumptions.
- **Retain the GS190 intervention at its actual scope.** One day, φ = 0.52, four usable points above 427 K, one drift flag.
  Pilot fuel ranged from 310 to 345 K. The first step had a 15 K inlet-air change. The comparison is two points on two other days.
  Slopes of 0.0136 and 0.0139 g/kg/K are close estimates. There is no equivalence test or Jet A attribution below 430 K.
  “Main heating can elicit a rise” is defensible. Strike “the main carries it” as a general quantitative or spatial conclusion.
- **Strike “at most a quarter”.** The 0.14–0.25 log-slope ratios are estimates across specifications for nine HEFA points on one day,
  at 0.5 MPa and φ ≈ 0.29 with the main off. They provide no upper confidence bound on pilot participation in the coupled flame.
  Transferring these two interventions needs A3 and especially A4. Main fuel can change NO made in pilot products.
- **Retain the matched-band association.** Identify the within-day log-slope ratio −0.79 [−1.45, −0.61] as a Jet A result.
  Replace “in the same cases” after the GS190 and HEFA clauses. Two responses to heating need not represent a CO-to-NO causal trade.
- **Qualify lean CO and demote UHC.** The CO slope ratio 1.23 [0.37, 2.13] establishes no ordering. See the paired analysis below.
  T194 finds lean UHC −0.30 [−0.67, −0.04] in ln EI per 100 K after dropping three nonpositive readings on four days.
  Keeping all 21 gives −0.076 [−0.154, +0.013] g/kg per 100 K. About 3 ppm is a lean median, not a validated detection limit.
  The sign is suggestive. Neither a hard falsifier nor an independent efficiency measurement follows from it.
- **Strike the general pocket exclusion and “therefore needs”.** Greater net NOx yield and less exhaust CO are observations.
  Lower initial CO production, less quenching, more oxidation time and altered sampling weights can each reduce exit CO.
  Greater hot exposure and better burnout are a plausible interpretation. Two separate physical changes are not entailed.

### Layer 2 · Conditional kinetic constraints

- **Keep the scale argument.** At φ = 0.50 and 1830 K the detailed calculation adds (20.5 − 18.4)/3 = 0.70 ppm/ms.
  At that rate +59 ppm per 100 K takes 84 ms. Even 7 extra ms supplies only 4.9 ppm before film dilution.
  Compare increments on the same wet, dilution and fuel basis. A local rate is not a plane-averaged EI.
  This strongly disfavors adding a few milliseconds of *that* gas. Strike “cannot” for all hotter or longer reacting regions.
- **Strike 2300 K as a measured lower limit.** It is an illustrative crossover for an equilibrium-O initial rate, about 1 ms,
  a specified mass available to shift, negligible donor yield and an assigned thermal fraction. Time, temperature and mass trade off.
  A hot residence-time tail, excess O near a lean front, prompt, NNH and N₂O routes relax the inversion. The skeletal CRN lacks NNH.
  The detailed PSR calculation and the equilibrium-O estimate are distinct exercises. Neither locates the source.
- **Keep “consistent with” for HO₂.** The CO-rich quench calculation permits a subproportional NO₂ response.
  A falling fraction already follows if NO grows relatively faster. It cannot identify HO₂ limitation or the NO source.
  Bound conversion and losses through the vessel and 7.6 m line at 464 K with residence and recovery data before using T4a quantitatively.
  Keep N₂O exploratory. Common failure flags a shared discrepancy or measurement problem without isolating its cause.

### Layer 3 · Testable hypotheses

- Early vapour must meet hot oxidising gas and react before dilution, while the displaced fuel would have reacted cooler or later.
  Faster vaporisation alone supplies neither condition. Pilot-interface burning, changed residence and altered fluctuations remain open.
- Withdraw the current list as universal falsifiers. A null R1 can reflect cancellation, and an unresolved UHC slope has little power.
  A failed M3 screen rejects a routing and parameter combination. A physical rejection needs a verified change in the proposed mediator
  and a response interval narrow enough to exclude the prediction. The film implementation has already missed its stated target.
- **Suggested conclusion.** “Heating Jet A increased mainly NO and reduced CO. The calculated sensible-enthalpy response was smaller.
  The tested two-mode network improved NOx slope recovery but reversed the lean CO trend. The exhaust does not establish where
  the extra NO formed or whether earlier vaporisation coupled the two responses.”

## 2. The remaining-stream lemma and the missing implication

Let F and A be fresh main fuel and air, s the stoichiometric fuel/air ratio and m = φₘ = F/(sA).
A pocket takes fF and fF/s = fmA. The remainder has r = m(1−f)/(1−fm).
Thus dr/df = −m(1−m)/(1−fm)² < 0 for 0 < m < 1. Strict leaning requires f > 0.
At f = 0.11, m = 0.36 and 0.46 give 0.33361 and 0.43122. **The algebra is correct.**
Those are calibration means. The lean test is a different population. With the nominal splits, m ≈ 0.70φ/0.8638.
At global φ = 0.40 this gives m = 0.324 and r ≈ 0.299. The fresh-stream lemma says nothing about recycled enthalpy or radicals.

**A2 carries the physical extrapolation.** The global CO–φ curve changes pilot loading, recirculation and quench as well as main φ.
At fixed global φ, diverting main fuel and air does something else. Transferring even the local sign requires an auxiliary.
Transferring only that sign still leaves a missing mass weighting. Let c(r) and p be exit CO per kg of remaining and pocket fuel.
With fixed pilot contribution, fixed main fraction w and additive yields, main CO per kg total fuel is
`C = w[(1−f)c(r) + fp]`. For constant p, `C′/w = p − c + (1−f)c′(r)r′`.
Even if c′ < 0, the positive last term must exceed c − p. For p ≈ 0 the finite condition is c(r)/c(m) > 1/(1−f).
At f = 0.11 this requires a 12.36% increase. A 5% local increase gives 0.89 × 1.05 = 0.9345, a *fall* at unchanged mixing.
At m = 0.40 the required mean magnitude of the local log gradient is 4.22 per φ. The global value near 22 would suffice **if transferable**.
If A2 asserts the full steep local law and other terms are fixed, the sign test works. If it asserts monotonicity alone, it fails.

There is a stronger **magnitude** argument. If c cannot fall, p ≥ 0, f starts at zero and other sources stay fixed,
even eliminating all CO from the diverted fuel cuts total CO by at most f, hence at most 11% for this example.
The observed group means fell 42%. Test that bound against matched contrasts with uncertainty in f, baseline burnout and sensible heating.
The fitted f is conditional on the network. It is not a data-only bound. E1 itself varies shared S from 0.157 to 0.036.
Its wrong sign is evidence against the fitted implementation. It is not a controlled experiment holding mixing fixed.

### Independent lean check using T164b

I used `t164b_lean_cases.csv`, Jet A φ < 0.42, identical rows for measurement and frozen predictions.
Of 22 cases on five days, one singleton supplies no within-day contrast. The remaining days span 102, 193, 115 and 2.63 K.
I demeaned ln EI and T within day, then repeated with metered φ also demeaned and included linearly.

| ln CO slope per 100 K | Measured | Baseline | E1 | E1 minus measured |
|---|---:|---:|---:|---:|
| Day offsets | −0.247 | −0.004 | +0.175 | +0.422 |
| Day offsets and φ | −0.302 | −0.028 | +0.143 | +0.445 |

Enumerating all 4⁴ ordered day resamples gives an approximate central 95% range [−0.48, +0.14] for unadjusted measured CO.
With φ adjustment, dropping each day gives measured slopes −0.385 to −0.260 and E1 +0.074 to +0.161.
Resampling four days with replacement and then cases within each selected day (original counts, Python random seed 17, 20,000 draws,
five singular fits discarded) gives percentile ranges [−0.472, −0.206] measured and [+0.196, +0.601] for the paired E1 error.
These are exploratory sensitivities. Three days carry essentially all the temperature leverage. Resampling cannot create more.
A transparent example is 12 May 2021, cases 46 and 53, φ 0.3836 and 0.3849. CO falls 24.90 → 16.84 g/kg while E1 rises 17.28 → 30.96.
Show all such pairs. The paired error is a better target than declaring a population sign known from a few days.

## 3. Prospects, screens and the decision rule

**Prospects.** Good for a JEGTP paper quantifying a response and delimiting model adequacy. Low for unique physical identification
from the present archive. Three memos reuse the same exhaust data. The regression matches or beats baseline NOx on the reported sets.
Of the modelled +4.83 g/kg, +2.6 comes through the pilot and +2.0 through the bin. A 57% slope recovery is not a pocket fraction.
The 71% GS190 recovery covers the flatter range. Main and pilot temperatures normally move together. A better fit cannot separate them.

**E3.** Deprioritise the particular recycle split. On the old fixed base, b = 0.3 gives +0.0824 log/100 K versus +0.0789 at 0.5.
The proposed direction makes it worse. The 27% recovery divides a paired endpoint slope by a full-range +0.30 regression.
The smooth measured endpoint equivalent is ln(1.44–1.48)/2.23 = 0.164–0.176 per 100 K, giving roughly 47–50% instead.
That is a sensitivity illustration. Score identical cases and contrasts before applying a 50% gate.
No lean case, no refit and no tests at b = 0.1 or 0.9 were run. Changing b is a weak proxy for moving a flame.
The screen does not exclude flame displacement. Its tiny incremental gain over baseline is the persuasive negative result.

**K6.** At g₃₆₆ = 0.10 the film case predicts 106.16 versus 4.88 g/kg CO on cold case 244, yet lean case 14 has the right CO ratio (0.598).
The first core cell gives 11.86/4.88 = 2.43 times cold CO and lean CO 24.19 → 31.46 (1.301). Recirculation gives lean NOx ratio 0.717.
At g = 0.01 the core lean ratio is 0.987, essentially flat. Case 14 is the only lean pair and its hot point is simulated.
Under the 170 K law the additional bin share at 589 K is 0.7307g₃₆₆. Reaching 0.10 takes 0.137, reaching 0.173 takes 0.237,
outside the proposed 0.20 box if the bin must carry the full rise. State how much is assigned to the other channels.
The spray memo's late fraction near 0.57 at 366 K cannot simply be identified with g₃₆₆. Define the participating subpopulation.
A warmer sink trades away the original CO explanation. Restoring it with S(T) creates a compound hypothesis. The screen already used varying S.
Relabel the core variant and its mass test as developed on these outcomes. Resist choosing another cell until it fits.

**Repair §4f before D6.** Keep the single rule, the accommodated/predicted distinction, the convergence gate and an explicit unresolved outcome.

1. Reconcile statistics §1.8 (exploratory NO₂/NOx, pressure and CO response) with scored T4a, T6 and T3/T4b.
   T4b still describes the 11 counterfactual pairs. Implement F65 on the 89 as-run cases, −1.84 versus −0.79. The paired value is −0.81.
   Freeze the case IDs, denominator, φ adjustment, temperature range and handling of small slopes. F68 supersedes §5's interaction claim.
2. Refit a common corrected-area null with S frozen in T, then allow a separate pilot response as sensitivity.
   Specify whether 0.42 means global or main φ. Re-estimate inherited quantities such as rₘ inside each training fold or fix them externally.
   If using base (c), update the parameter count. E6 needs a residual-O₂ and enthalpy budget. Leaner products can have *more* oxygen.
3. A post-screen freeze cannot make archived outcomes blind. For M3, T4a is easy even for the null, T6 rewards +0.05 despite large bias,
   and MB shaped the sink. The programme's §6 requirement of a new prediction belongs in DR itself. Freeze all candidates before selection.
4. The Gaussian day-block formula is correct for one species. Summing species scores assumes independence for a joint density.
   Report marginal contributions and a covariance sensitivity. Training sets overlap, so t(10) on 11 fold differences is approximate.
   Holm cannot repair selection or inaccurate individual p-values. Report the day table, influential-day deletions and eligible slope days.
5. A wide interval covering 100% rewards imprecision. Require the interval for a slope *difference* to fit a justified tolerance.
   An MDE is a planning quantity. §5 gives no paired ELPD margin and lists lean NOx where the cost gate needs lean CO.
   Define loss margins and a neutral T6 outcome. Three profile points do not certify a nonmonotone band. Check the interior.
6. Replace the 3.84 guard by a stated predictive loss allowance. With 104 residuals, one nominal unit means ΔJ = 1/104, not 1.
   DR uses 52ΔJ, the statistics note 104ΔJ and the element spec Jmin + 1. None has automatic χ² coverage for clustered Huber losses.
   For MB, compare fuel-weighted CO energy loss plus UHC against each band's measurements. The 99.92% median is not the lean target.
   A pool containing fraction wg with residual energy fraction u contributes wgu. Comparing u alone with whole-combustor loss is wrong.
   T164 reports no stored model UHC. Supply a comparable observable or label this part unscorable.

**Decisive experiment.** Randomise or counterbalance repeated main-cold/main-hot blocks with pilot temperature held, then reverse the circuits.
Include a both-heated condition to estimate interaction, repeat on independent days, and hold φ, T₃, pressure, fuel split and film state.
Prioritise 366–450 K plus a hot anchor at φ ≈ 0.49 and 0.40. Register fuel PLIF, Mie and OH with velocity and exhaust.
Calibrate temperature, quenching and liquid interference. OH alone is no thermometer and raw fuel fluorescence is no local φ map.
Predeclare changes in late liquid flux, rich-tail probability near the reaction zone and reaction centroid relative to the pilot shear layer.
A receding liquid tail with increased near-stoichiometric overlap supports the draw. A translating front at unchanged conditional mixture
favours displacement. Both may occur. If their prediction bands overlap, report that explicitly before commissioning more fits.

## 4. Numerical audit and corrections

**Zeldovich.** I called the T165 equilibrium functions with Cantera 3.2, GRI thermochemistry, H/C 1.89, LHV 43.243 MJ/kg,
1 MPa, air at 758 K and liquid heat capacities 2.0 and 2.6 kJ/kg/K. The fuel adds 446–580 kJ/kg over 223 K.
For the volumetric initial rate use `w₂/w₁ = exp[38400(1/T₁−1/T₂)] [O]₂[N₂]₂/([O]₁[N₂]₁)`.

| φ | Cold adiabatic T (K) | ΔT (K) | k₁ alone | w with equilibrium O |
|---|---:|---:|---:|---:|
| 1.0 | 2550–2551 | 12.20–15.82 | +7.43–9.72% | +14.63–19.31% |
| 0.5 | 1864–1865 | 10.70–13.90 | +12.47–16.44% | +22.08–29.49% |

The rounded sensitivities check. For 300–480 K the stoichiometric result is +11.76–15.50%.
Against 44–48%, the rounded 15–19% gives **31–43%**, the separate 10.5% CRN result **22–24%**, and 22–29% **46–66%**.
Strike “at most three fifths” and separate the one-fifth forward estimate. These ratios of rises assume a common reference.
At 3.0 kJ/kg/K as a sensitivity only, I get +22.5% and +34.7%. Neither 29% nor a source fraction is a universal bound.
The 67,000 K approximation gives 1.98%/K at 1840 K and a linearised doubling increment of 34.6 K at 1830 K.
L2's second derivative for exp(−a/T) is correct for T < a/2. Convexity of that factor does not prove convexity of integrated EI
with varying O₂, dissociation, residence, heat loss, NO destruction and pathway weights. The magnitude and curvature checks share assumptions.

**Day gain.** Summing the two stored Huber contributions per case by day for 11 Dec B and 14 Dec E1-rmfix gives 116.934 − 110.970 = 5.964.
Mean 0.5422, sample SD 1.5016, t = 0.5422√11/1.5016 = 1.1975, df 10, p = 0.259 two-sided or 0.129 one-sided.
1 July 2022 contributes 4.687 (79%), leaving 1.277. This checks §0, conditional on fixed fits. It is a different statistic from slope gain.
TeX 289 instead gives 104(1.121 − 1.053) = 7.07. Reconcile run IDs, evaluation grid and wall areas before attaching the day test to that result.

**Spray size estimate 1.** I recomputed the memo's initial rates at 0.987 MPa using its A2 skeletal file, 758 K premixed reactants
and 46 g/mol NO₂-equivalent, consistent with the reduction code. Relabel “EI_NO”. The main mass fraction is 0.0142/0.02023 = 0.702.
At φ = 1, 0.8 and 0.6 the 1 ms yields are 55.02, 18.14 and 0.483 g/kg. The 5 ms donor at 0.4 yields 0.0032.
Thus Δf = 6.7/[0.702(E_hot − E_donor)] gives **0.1735, 0.526 and 6.60** respectively, using 3 ms for the last. Arithmetic correct.
The last is infeasible. The first assigns the entire increment to displacement. Deduct other contributions before interpreting a fitted mass.

**Spray size estimate 2.** For N = a + bf and C = k(1−f+e₀), the elasticity is −(a/b+f)/(1−f+e₀).
The memo's simplification needs a = e₀ = 0. All of the *change* coming from f does not imply all of the *level* comes from f.
For h = bf/N the elasticity is −f/[h(1−f+e₀)]. At h = 1 and zero floor, −0.73 gives f = 0.422, not a change in f.
The interval 0.41–0.50 comes from trying −0.7 to −1.0. The example 0.43 → 0.64 gives ratios 1.488 and 0.632, correctly.
Solving both endpoints with R = 1.44–1.48 and Q = exp(−0.0021 × 223) = 0.626 gives f_cold = (1−Q)/(R−Q), Δf = 0.202–0.210.
But ln Q/ln R is −1.28 to −1.19. The within-sweep slope −0.73 is a different contrast. Do not use it as an endpoint identity.
Both estimates use the NOx data and restrictive attribution. Contrary to programme §2, only the first uses equilibrium O.

**Two further errors affect R1.** Q(√Kτ) counts mass in drops completely evaporated by τ. Larger drops have also lost mass.
Integrate `1 − max(1−Kτ/D²,0)^(3/2)` over the initial mass distribution. At q = 2.5 and Q = 0.43 this gives 0.811 under the same d² law.
The threshold clocks at 6.3 and 25 μm check at 0.087 and 1.37 ms. Without size data the clock remains free.
With τ ∝ U⁻¹, SMD ∝ U⁻¹·⁰⁹ and fixed K, d ln(τ/tᵥ)/d ln U = 1.18. Divide the temperature sensitivities by 1.18.
R is then 0.50, 0.27 or 0.77%/K. A 10% velocity increase corresponds to 19, 35 or 12 K, respectively, for the stated local slopes.
The memo's 35 and 65 K effectively omit the residence penalty. Airflow, spray slip, convection, pilot loading and residence can also covary.
A pressure exponent likewise mixes pathway and mixing effects. R1 and R2 test quantitative predictions, neither uniquely identifies a lever.

## 5. What prior work settles and what remains original

- [Cooper, NASA (1979)](https://ntrs.nasa.gov/citations/19790015794) found less NOx with greater vaporisation at φ = 0.60 and little effect at 0.72.
  [Baessler, Mösl & Sattelmayer (2007), 10.1115/1.2718570](https://doi.org/10.1115/1.2718570) separated preheat from prevaporisation in atmospheric kerosene flames.
  Lean NOx fell nonlinearly with prevaporisation, with little effect near stoichiometry. The sign depends on where vapour mixes and burns.
- [Rink & Lefebvre (1989), 10.1080/00102208908924066](https://doi.org/10.1080/00102208908924066) is the spray/NO reference. DOI checked.
  The precise droplet-envelope interpretation attributed to this paper is **unverified recall**. Avoid a universal SMD law.
- [Izadi et al. (2024), 10.1115/1.4066234](https://doi.org/10.1115/1.4066234) found CO and flame geometry more sensitive to evaporation than NOx in atmospheric swirl-assisted jets.
  The burden here is to show why staging produces a different local mixture history. Pressure alone is insufficient explanation.
- [Lu et al. (2020), 10.1115/GT2020-14341](https://doi.org/10.1115/GT2020-14341) already simulated NO +48.15% and CO −5.45% over 350–550 K with changes in mixing and recirculation.
  The shared signs are prior art. Their outlet NO and CO mass fraction are different observables from these EIs. Check the six-author byline.
- [Philo et al. (2023), 10.1016/j.fuel.2023.129142](https://doi.org/10.1016/j.fuel.2023.129142) directly observed main-flame motion and velocity changes.
  [Hodge et al. (2025), 10.2514/1.B39592](https://doi.org/10.2514/1.B39592) makes stability a live competitor. The 100 Hz log cannot resolve 825 Hz.
- [Fric (1993), 10.2514/3.23679](https://doi.org/10.2514/3.23679) motivates temporal unmixedness alongside spatial nonuniformity.
  [Biagioli & Güthe (2007), 10.1016/j.combustflame.2007.04.007](https://doi.org/10.1016/j.combustflame.2007.04.007) show pressure scaling depends on unmixedness and pathway in gas burners.
- [Glarborg et al. (2018), 10.1016/j.pecs.2018.01.002](https://doi.org/10.1016/j.pecs.2018.01.002) motivates checking nitrogen pathways before inverting NO to temperature.
  [Bengio & Grandvalet (2004)](https://www.jmlr.org/papers/v5/grandvalet04a.html) explain the cross-validation variance problem behind the caution on DR.
- The novel result could be a measured redistribution that predicts the joint emissions change in this staged injector, or a quantitative limit on that explanation.

## 6. Five next actions ranked by information per effort

1. **Within hours, prepare the paired lean comparison.** Add day plots, φ-adjusted residual contrasts, direct pairs and UHC floor sensitivity. Correct §3 and the abstract.
2. **Before more fits, reconcile the estimators and freeze the revised rule.** Use the same endpoint or slope for each comparison. Report the corrected-area B and E1 results together.
3. **Spend one screen cycle on physical feasibility.** Bound required hot yield against cold CO for film, core, E6 and S_main(T) on a common base. Plot the feasible ranges before queuing LOO.
4. **Use the first available rig time for replicated Jet A circuit contrasts.** Prioritise the steep range with flat inlet and film temperatures, matched lean pairs, high-rate pressure and span checks.
5. **Add the spatial test in §3 to those contrasts.** First seek reusable registered images, then acquire the missing fields. Highest absolute mechanistic value, highest effort.

---

**Delivery note.** The read-only, non-interactive workspace automatically rejected both attempts to write `codex_review.md`. The complete review is provided above. No file write, Git commit or push could be completed.