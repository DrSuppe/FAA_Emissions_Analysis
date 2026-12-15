# GT2027-203162 — Reviewer 2 (reactor networks, emissions kinetics, calibration/UQ)

Draft reviewed: main.tex as of 2026-12-14 (533 lines), Figures/crn.pdf, Figures/model_meas.pdf. Placeholders [U6]/[U7] are noted as such and not held against the authors, but several conclusions depend on them.

## 1. Summary of the modeling claims

1. A seven-element Cantera CRN (3 fuel sections x 3 Gauss-Hermite unmixedness bins, one recirculation PSR, volumeless mixer, core/N2-film PFR pair merging at the probe) with HyChem A2 + Glarborg NOx (71 sp.) represents the combustor and sampling plane.
2. Four global parameters (S0, S1, q, Le) are calibrated on 57 Jet A P+M cases (366/589 K, phi >= 0.42) and tested on 478 K, HEFA-SPK, GS190, pilot-only and "era" hold-outs.
3. Claimed skill: NOx within a factor of two for every calibration and hold-out case in regime; CO within a factor of two for 68-100 % per set; only 11-42 % of NOx inside the 2-sigma replicate band.
4. NO forms only in the near-stoichiometric pilot banks and the recirculation PSR; the model captures 8 % of the measured NOx fuel-temperature slope and gives n = 0.33 vs measured 0.43-0.57. CO is controlled by a cold N2 film that freezes CO (Le dominant).
5. NOx is controlled more by five unfitted flow-field/air-split inputs than by any fitted parameter; lean branch (phi < 0.42) and pilot-only CO are declared model limits.

## 2. Conference verdict (Turbo Expo)

**Major revision.** The experimental half (262 cases, carbon-balance reduction with the film purge, metered-vs-carbon-balance probe check, matched-pair pressure exponents) is a genuine contribution and would on its own merit acceptance. The modeling half, as written, does not yet support the claims in the abstract and conclusion, and parts of it contradict the paper's own figure.

Strengths
- Unusually honest scoping: the authors state that the network does not explain the fuel-temperature NOx rise, that NOx depends on unfitted inputs, and that the lean branch is outside the model. Few CRN papers say this.
- Model and measurement share one EI basis (carbon balance applied to the merged model composition, "Inputs and Parameters"), so film dilution cancels. Correct and often neglected.
- Morris screening before fitting, profile bands rather than point values, and the chemistry diagnostic with the 201-species mechanism in "Model-Consistent Combustor-Exit Composition" are good practice.

Weaknesses, ranked
1. **Text and Fig. model_meas disagree.** The abstract and "Model-Consistent..." say NOx is "within a factor of two for every calibration and hold-out case". In model_meas.pdf several CAL points lie well below the factor-2 line (measured ~13 g/kg vs model ~3.5; ~14 vs ~5; ~17 vs ~8). In the CO panel, a cluster of CAL/H-T/GS190/HEFA points sits at model 50-100 g/kg against measured 4-30 g/kg (up to ~20x). The legend counts (CAL n=77, H-T 27, H-HEFA 44, H-GS190 28) do not match the text (57, 19, 38, 19). Either the figure includes the phi < 0.42 cases in the in-regime classes or the text is stale. This must be resolved before any skill statistic is quoted.
2. **The hold-out design is weaker than the word "hold-out" implies** (details in Sec. 4): 478 K is an interpolation between the two calibration levels on largely the same days and hardware; the "era" set overlaps the calibration set by construction; the fuel-transfer sets run the Jet A mechanism, so they test stoichiometry and injector, not fuel chemistry.
3. **Factor-of-two is the wrong headline metric** when the replicate scatter is sigma_ln = 0.017 (NOx). A factor of two is ln 2 = 0.69, i.e. ~40x the replicate scatter. The honest numbers (11-42 % inside 2 sigma_ln) should lead, together with per-set log bias and RMS log error, and a comparison against a trivial baseline (e.g. a regression ln EI ~ phi + T_fuel, which the paper already fits in "Effect of Fuel Heating"). If a 3-coefficient regression beats the CRN on hold-out RMS, say so and argue the CRN's value as interpretation only.
4. **Identifiability is the central result and is not yet numbers.** S0/Le bands, q bound, S1 band are all [U6]. The conclusion rests on them.
5. **"Physics-based" is overstated** (abstract). The five inputs that dominate NOx (r_m, a_pilot, b, r_p, flame-zone share) are assumed from "literature brackets" with ranges as wide as b 0-1 and r_p 0.2-0.8. The NOx level is therefore set by assumption.
6. **Internal contradiction in the conclusion:** "Every bound stated here is parametric and not structural" vs. "The excess is structural and not parametric" (pilot-only CO) and the structural NOx limitation stated in "Model-Consistent...".

Required for acceptance
- Reconcile model_meas.pdf with the text (counts, classes, factor-2 claims); plot in-regime and lean cases separately.
- Fill [U6]; report per-set bias and RMS(ln ratio) alongside the band fractions; add a regression baseline.
- Relabel the 478 K and era sets as interpolation / consistency checks; state that HEFA/GS190 hold-outs use the Jet A mechanism in the abstract.
- Drop "physics-based" or justify the flow-field inputs from the existing PIV (Zhang 2019, Philo 2021 are cited; reverse mass flux can be integrated from them).
- Shorten the modeling section to what is established: the CO-film result, the NO-location argument, and the negative result on the fuel-temperature slope. Negative results are publishable if stated as the main finding.

## 3. Journal verdict (JEGTP / Combustion and Flame)

Not in the present form. For JEGTP the data set plus a tightened model could make it after one serious revision; for Combustion and Flame the modeling would need to explain something the data alone cannot, which at present it explicitly does not (8 % of the NOx slope, n = 0.33). A journal version needs:
- **Flow-field basis.** Recirculation fractions and zone volumes from the PIV (or from a RANS/LES of the injector), with the CRN zoning derived from the velocity/temperature field (CFD-to-CRN clustering) rather than chosen. Then a_pilot from flow-bench Cd measurements, since it ranks second for NOx at +-20 %.
- **Uncertainty treatment.** A calibration that includes an explicit model-discrepancy term (Kennedy-O'Hagan) or a Bayesian/bound-to-bound treatment, with residual correlation by test day. Propagate the five flow-field inputs as distributions, not as "carried ranges", and report predictive intervals on hold-out sets.
- **Validation breadth.** Leave-one-day-out (not leave-one-level-out) cross-validation; the model's phi slope and pressure exponent reported as predictions with intervals; the 2 MPa cases as a true extrapolation hold-out.
- **Mechanism evidence.** A per-zone NO budget (announced as "forthcoming") split by pathway (thermal, N2O, NNH, prompt), and a paraffinic surrogate or HyChem-type model for the SAFs.
- **Alternative models.** At least one competing topology (e.g. explicit near-stoichiometric main-fuel class, or a finite-rate quench mixer) compared on the same objective, with an information criterion or cross-validated error, so the reader sees what the data discriminate.

## 4. Modeling scrutiny

**Topology and flow-field basis.** Lumping inner and corner recirculation into one PSR R with a return split b in [0, 1] has no measured basis here; the cited PIV papers are used only qualitatively. Since the PIV exists for this injector at 1 MPa, I expect at least an estimate of IRZ reverse mass flux relative to the main flow. The volumeless adiabatic mixer is the identified cause of the 23-49x pilot-only CO excess; it also matters for P+M because it instantaneously quenches pilot products into lean main gas, which kills any post-pilot thermal NO. The film model (one-way exponential entrainment, Eq. entrain) is new as a CRN element and is an assumption, as the authors say. The claim that full merge at the probe "is measured" (N2 share 1.03 +- 0.09) sits awkwardly next to the era drift of beta from 0.84-0.88 to 1.07-1.14 in "Metered Basis"; the merge test is confounded with metering span.

**Zone stoichiometry (my estimate, [Medium], from the stated a_pilot = 0.1362 and 30 % pilot fuel; film is N2 so excluded):** phi_pilot = 0.30 phi / 0.1362 ~ 1.08 and phi_main = 0.70 phi / 0.864 ~ 0.40 at phi = 0.49. Two consequences the paper should state:
- The pilot crosses stoichiometric within the tested range (phi_pilot ~ 1.23 at phi = 0.56). If NO comes only from near-equilibrium pilot gas, model NOx should flatten or turn over at high phi, whereas the data rise linearly (5.5 g/kg per 0.1). Please show the model phi slope at each level; I suspect it is also missed.
- With a Gaussian of relative width S <= 0.5 discretised by three nodes, the richest main bin is phi_main(1 + sqrt(3) S) <= 0.75. The model therefore cannot, by construction, place any main fuel near stoichiometric. This, more than "S1 acts on the main bins where no NO forms", is the structural reason the fuel-temperature NOx slope is missed. A three-node Gauss-Hermite rule also integrates an Arrhenius-like NO source poorly: the expectation of exp(-E/RT(phi)) is dominated by the tail that three nodes do not resolve. Use more nodes or a beta/clipped-Gaussian PDF (Fric 1993 is the standard reference for unmixedness-NOx).

**Chemistry and fuel surrogate.** HyChem A2 + Glarborg is a defensible choice for Jet A. Running HEFA-SPK (H/C 2.16) and GS190 with the Jet A model means the "fuel transfer" hold-outs carry no fuel-chemistry information; the HEFA CO ordering (1.30 x Jet A) cannot be tested by this model. Please state how the model fuel is metered: equal mass flow of the A2 lumped species or equal phi? With H/C 1.90 vs 2.16 these differ by ~1-2 % in FARst and shift phi_pilot accordingly [Medium]. Prevaporised fuel entering at circuit temperature without latent heat is acceptable for the level (~15 K), but it removes exactly the physics (vaporisation, flash boiling) that is the leading candidate for the fuel-temperature effect. The statement that "the main bins and the post-flame chain add none" of the NO is surprising at 1 MPa, T3 758 K, phi_main ~0.4: the N2O and NNH routes typically give a few ppm in lean premixed gas at these pressures (Rutar and Malte [unverified details]). Please report the main-bin NO and its pathway split; if it is truly ~0, check the bin residence times.

**Free parameters and identifiability.** Four free parameters on 57 cases sounds comfortable, but (a) the cases come from a handful of days and share hardware, so the effective sample size is far below 57; (b) the model structure itself was selected against the same data (the film was added because "predicted CO is then ten times below the measurement in every variant ... tried"), which is a hidden degree of freedom; (c) for NOx none of the four fitted parameters ranks above the five fixed inputs, so NOx agreement is not evidence of calibration at all, it is evidence that the assumed recirculation happens to give the right level. q has mu* = 10.1 on sample temperature, which is "not an observable", so it is unidentified by construction and should be fixed, not bounded. The proposed re-parameterisation (free r_m and flame-zone share, fixed q, S1) is the right next step, but expect r_m and S0 to be correlated for NOx; report the profile correlation.

**Profile bands.** "The interval where the objective stays within one unit of its minimum" is not calibrated when the objective is the *mean* Huber loss: Delta(mean) = 1 corresponds to Delta(sum) ~ 114 over 57 cases x 2 observables, which gives very wide bands; conversely, if the sum is meant, the residual correlation by day makes Delta = 1 too narrow. Define the threshold explicitly (e.g. Delta chi2 = 1 or 3.84 on the sum, after inflating sigma for day clustering), and say "profile likelihood interval under sigma_fit" rather than "bound". Also Nelder-Mead on a steady-state solver objective can stall on solver noise; report restarts from distinct starts and the objective change between them.

**Hold-out honesty.** sigma_model = 0.2 in the fit but the pass band uses 2 sigma_ln = 0.10 (NOx) — two different error models in one section; pick one and justify it. The 478 K set is interpolation. The era set overlaps calibration. Leave-one-fuel-out folds are meaningless for chemistry when every fuel uses the A2 mechanism. Leave-one-day-out is the out-of-sample test that matters here.

**Fuel-temperature mechanism.** The draft (correctly) does not claim a mechanism: S1 is weakly identified and moves NOx < 0.1 in ln. If the intended hypothesis is a temperature-dependent near-stoichiometric fraction of main fuel, the paper has no evidence for it beyond the fit, and the current parameterisation cannot express it (see above). Alternatives to rule out before attributing anything:
- Vaporisation / flash boiling: at 589 K and ~1 MPa, the lighter fractions of Jet A are likely above their bubble point on injection [Medium], changing spray angle and the main-fuel distribution between the shear layer and IRZ. The fuel-dependent slope (Jet A > HEFA 0.57 > GS190 0.34 relative) invites a test against each fuel's distillation curve.
- Flame position: the cited Philo 2023 shows the main flame moving downstream and inward with heating, which changes main-flame/IRZ/pilot interaction and the hot-gas residence time. This is a topology change, not a parameter change.
- Unmixedness scaling: heated fuel may premix *better* (lower NOx) or burn as a diffusion flame around droplets (higher NOx); the sign is not obvious, which is why the hypothesis needs local fuel-air data.
- Pilot/main split of the effect: T_fuel is a mass-weighted mean, but the rig heats pilot and main independently. Cases with unequal circuit temperatures are the single cheapest discriminator; please use them.
- Surrogate chemistry / pre-injection decomposition: [Medium] unlikely at <= 596 K with N2 sparging, but the main-heater exit reached 689 K; state the residence time or show the fuel was not altered.
- Sensible enthalpy alone: ~5 K on Tad (McDonald), already excluded; good.

**Pressure exponent.** The matched-pair design with m_air/P4 held is the best part of this section. The model's n = 0.33 is consistent with its own NO being formed near equilibrium (equilibrium NO is pressure-independent, kinetically limited thermal NO scales roughly as P^0.5), so the low exponent and the missed fuel-temperature slope have the same root: the model lacks a kinetically limited, high-temperature, finite-residence-time NO source. The measured n ~ 0.5-0.6 points to such a source (rich main pockets or pilot products not quenched instantly). Say this; it is the paper's most useful modeling insight. The T3 confound (10-20 K) is handled transparently.

## 5. What the paper makes me think of

Related work to engage with:
- CRN construction from CFD: Novosselov et al. 2006 (cited); Fichet et al. 2010 (cited); Monaghan et al. and Stagni/Cuoci et al. on automatic CRN generation [unverified details]; Perpignan, Gangoli Rao and Roekaerts on CFD-CRN for low-NOx burners [unverified details].
- NOx pathways in lean high-pressure combustion: Correa 1993 (cited); Rutar and Malte, JEGTP ~2002, N2O/NNH in high-pressure jet-stirred reactors [unverified].
- Unmixedness and NOx: Fric, J. Propulsion Power 1993 [unverified year/venue, confident it exists]; Lyons 1981 [unverified].
- Calibration and UQ of combustion models: Kennedy and O'Hagan 2001, J. R. Stat. Soc. B (model discrepancy); Frenklach et al. bound-to-bound data collaboration; Sheen and Wang 2011, C&F (MUM-PCE). Sobol indices would complement Morris for interaction effects.
- Fuel effects and surrogates: Colket et al. 2017, AIAA J., National Jet Fuels Combustion Program [confident it exists]; HyChem C1/C5 models for alternative fuels [unverified which exist for HEFA]; Dooley et al. 2010 C&F Jet A surrogate.
- Correlation baselines: Lefebvre and Ballal, Gas Turbine Combustion (3rd ed.), NOx correlations; Rizk and Mongia (cited).

Over-fitting risk: four parameters is few, but the real flexibility is in the five assumed inputs, the zoning, the film law and the choice of which cases are "in regime". Excluding the lean branch and pilot-only after seeing the misfit, then reporting skill on the rest, is a selection on the outcome. Pre-register the regime boundary (e.g. from a physical criterion such as phi_main or combustion efficiency) and report skill on all cases alongside.

Follow-up and falsification:
- Heat pilot and main circuits independently at fixed phi: a main-only NOx response falsifies any pilot-zone explanation, a pilot-only response falsifies the main-unmixedness hypothesis.
- If the mechanism is a near-stoichiometric main-fuel fraction, NOx pressure exponent should rise with T_fuel (more kinetically limited hot NO). Measure n at 366 K; an unchanged n weakens the hypothesis.
- Fuel-PLIF or Mie/PDPA of the main spray at 366 vs 589 K (local mixture fraction PDF), and OH/NO-PLIF for flame position and NO location.
- A radial probe traverse at the sampling plane to test the film-merge assumption and the CO-in-film claim directly; also a second axial probe station, which would constrain Le independently of CO level.
- A volatility test: a fuel with a different distillation curve at the same H/C; if the NOx slope tracks bubble point rather than chemistry, vaporisation is the mechanism.

Minor: duplicated sentence "Each fuel enters at its own measured circuit temperature."; duplicated "\subsection{Combustor}" under Diagnostics; slot position given in inches (8.61 in) while Table 1 uses mm; CITE-NEEDED for Fletcher-Heywood and Ballal-Lefebvre; "[U6] evaluations" for the fit.
