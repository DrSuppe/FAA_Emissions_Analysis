# D44 quorum A, theorist 1: the logical structure of the fuel-temperature NOx argument (2026-12-17)

Inputs: `docs/paper_ideal/main.tex` (all), `docs/analysis/mechanism_plenum_2026-12-16.md`, `docs/findings.md` F13, F43, F47, F49-F52,
F55-F61. No new data or runs; the only computation is the two lemmas in Sec. 3 (shown). Read-only analysis.

**Inference rules used.** MT = modus tollens (H -> O, not O, so not H). DS = disjunctive syllogism (H1 or H2, not H1, so H2).
DQ = Duhem-Quine: a failed prediction refutes the conjunction H and Aux, never H alone; a test that fails for *every* H,
including the null, refutes Aux. ABD = abduction (inference to the best explanation): not deductive, flagged where used.
A statistical premise becomes a proposition only after a threshold (sign with a day-bootstrap 95 % interval excluding 0);
the confidence tag says how safe that step is.

## 1. Premises

Matched band = Jet A, pilot-and-main, P4 0.91-1.03 MPa, phi 0.47-0.51 (92 cases / 12 days in the paper, 89 / 9 in the network list).

| # | Premise (as a proposition) | Evidence | Population | Conf. |
|---|---|---|---|---|
| P0 | The rise is a fuel-temperature effect, not drift of T3, phi, P4 or the closure step: T3 sd 7.5 K, phi covariate moves the slope < 1 %, T3 drift fakes <= 1/4 on the worst day and a few % on sweep days, closure step is a per-day/era offset removed by day offsets | main.tex results_pm; plenum (statistics E); F58 | matched band | [Medium-High] |
| P1 | At fixed phi, EI_NOx rises with T_fuel: pooled slope 0.041 +/- 0.007 g/kg/K; 366 -> 589 K rise 44-48 % (smooth day-offset fits), 69 % (line) | main.tex; F52 | 92 cases, 12 days | [Verified: computed] |
| P2 | The response is concave (flattening): line rejected within each sweep day (AICc gain 138 pooled), 0.53-0.77 of the 366 -> 589 K rise done by 450-478 K; transition a 400-450 K band; no plateau demonstrated | F47c, F49, F50, F52 | sweep days 2026-10-15 (n 27), 10-22 (n 34); full 89 | concave [High]; location [Medium] |
| P3 | Linear in 1/T is the best one-parameter shape (concavity vanishes on 10-22, pooled, full set; not on 10-15); linear in nu, SMD, p_v and 1/rho fit worse; but quadratic in T still beats 1/T by 26 AICc (sweep days) | F51, F59(3) | as P2 | [Medium] |
| P4 | Sensible heat through flame temperature gives <= +29 % thermal NO (stoich +15-19 %, phi 0.5 +22-29 %); the sensible-only network gives +10.5 % | main.tex sensible bound; F60 | computation (Aux A1); network on 11 paired cases | [High] bound; [Medium] network |
| P5 | CO falls: d ln EI_CO/dT = -0.0021 +/- 0.0004 /K at phi 0.49; at the lean end (phi < 0.42) at least as fast (-0.0026 +/- 0.0009, ratio 1.23, 95 % 0.37-2.13) | F47a,b | 88 cases / 10 days; lean 22 / 5 days (hot level 6 cases, 3 one day) | [Verified] at 0.49; [Medium] lean |
| P6 | The added NOx is almost all NO: per 100 K NO +59 ppm [45, 69] (+80 %), NO2 +2.5 ppm (+29 %), NO2/NOx -0.012 [-0.017, -0.005] | F56 | 89 / 9 days | [Verified: computed] |
| P7 | FTIR N2O falls -0.084 ppm/100 K [-0.124, -0.062], 3.4 SE, but partial r with CO 0.73, half the trend gone with CO held, no detection limit, ambient unmeasured | F56, F61 | 89 / 9 days; HEFA, GS190 1 day each | [Low-Medium] indicative |
| P8 | d ln CO / d ln NOx = -0.79 [-1.45, -0.61] | F56 (follows from P1, P5) | 89 / 9 days | [Verified: computed] |
| P9 | Main-only heating (pilot fuel 310-345 K) reproduces the both-heated slope above 427 K: 0.0136 +/- 0.0008 vs 0.0139 | F43; main.tex results_model | GS190, phi 0.52, one day, 4 points (1 drift-flagged); comparator 2 cases on 2 other days | [Medium] main carries it; [Low-Medium] pilot part ~ 0 |
| P10 | Pilot-only flame at flat T3: ln slope ratio to pilot-and-main 0.14-0.25 (0.12-0.20 with phi control) | F59(1) | HEFA, 2025-11-12, one day, n 9, phi 0.29, 0.5 MPa | [Medium] |
| P11 | phi x T: the fuel-temperature ln slope grows toward lean (0.039 at phi 0.50 -> 0.147 at 0.38 per 100 K) | F59(2); main.tex results_phi | 77 cases / 9 days; day bootstrap excludes 0, day+case does not | sign [Medium], size [Low] |
| P12 | Fuel contrast uninformative: HEFA 0.024, GS190 0.026 (3 days each, MDE ~50 % of the slope, era confound); HEFA shift interval -78 to +80 K | F13, F59(4), plenum | 3 + 3 days | [Low] (= silent) |
| P13 | n = 0.5-0.6 (Jet A) at 589 K only; no 366 K exponent | main.tex results_pressure | 9 pairs / 2 days | [Medium]; n(366) absent |
| P14 | CO rises steeply as phi falls; efficiency < 99.8 % at every phi <= 0.41 | main.tex results_phi; F47b | all pm 1 MPa | [High] |

Auxiliary (bridge) premises, named so that DQ can point at them: **A1** equilibrium thermochemistry + Zeldovich (Ta 38,400 K),
textbook [High]; **A2** the global CO-phi relation (P14) holds locally for a lean main sub-stream at unchanged mixing [Medium];
**A3** the GS190 main-only result transfers to Jet A (injector-, not fuel-controlled) [Medium, inductive]; **A4** the isolated pilot
flame (phi 0.29, 0.5 MPa) represents the pilot zone of the pilot-and-main flame [Low-Medium]; **A5** the NO increment is thermal
(0.97-1.27 of it in every network variant, F60) [Medium, model]; **AN** the network (HyChem skeletal, no NNH, no sampling line).

## 2. Mechanisms and their predictions

Where layer (where the extra NO is made) and property layer (which fuel property drives it); a full account needs one of each.
Symbols: + rises, - falls, 0 flat, ~ any/unspecified, (m) the prediction comes from the network only.

| Mechanism | NOx shape | CO (0.49) | NO2/NOx | N2O | main-only | pilot-only bound | phi x T | fuel | n(589) vs n(366) | lean CO |
|---|---|---|---|---|---|---|---|---|---|---|
| M0 artefact (operating drift) | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ |
| M1 sensible heat only | convex, <= +29 % | - small | 0/- | - small | rise <= bound | ~ | ~ | none | equal | - small |
| M2 pilot zone, pilot fuel T | ~ | ~ | - | ~ | ~ 0 rise | pilot-only ~ full | ~ | ~ | ~ | ~ |
| M3 main fuel diverted into pilot zone | ~ | + (m, Low) | - | ~ | full rise | ~ | ~ | ~ | ~ | ~ |
| M4 near-stoich main share, mixing of the rest unchanged (as built) | linear (concave only if share saturates) | + or 0 | - | 0/+ (m) | full rise | small | ~ | none | lower | + (Lemma L3) |
| M4' share grows **and** remainder burns out better | as M4 | - | - | - | full rise | small | ~ | none | lower | - |
| M5 flame position / residence (main reaction moves into hot pilot products) | concave if position saturates | - | - | - | full rise | small | larger toward lean (weak) | none | higher | - |
| M6 dynamics change (825 Hz instability suppressed) | smooth only | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ | ~ |
| Q1 atomisation (ln nu ~ 1/T) | linear in 1/T, transition T fixed with P | - | | | | | | HEFA shift 5-10 K | | |
| Q2 volatility (ln p_v ~ 1/T) | linear in 1/T, saturates; transition moves up with P | -, knee with NOx | | | | | | HEFA shift 20-26 K | | |
| Q3 placement by density/momentum | ~ linear (1/rho) | ~ | | 0/+ | | | | | | |

The prediction "n lower at 589 K for pockets, higher for post-flame NO" is the paper's own argument (results_pressure) [Medium].

## 3. Derivations

**Lemmas (shown).** L1: if NOx = a + b X(T) and X is affine in T, NOx is affine, so not concave. L2: exp(-Ta/T) has second
derivative exp(-Ta/T)(Ta^2/T^4 - 2Ta/T^3), positive for T < Ta/2 = 19,200 K; with T_ad affine in T_fuel, Zeldovich NO is convex
in T_fuel; a linear response in a convex increasing property (p_v ~ exp(-B/T)) is convex. L3 (fuel and air conservation): if a
share f of the main fuel burns at phi = 1 with its stoichiometric air, the remainder has phi_rem = phi_m (1-f)/(1 - f phi_m) < phi_m
for every phi_m < 1; at phi_m 0.36-0.46 and f 0.11, phi_rem = 0.33-0.43 (computed).

- **D0, not M0** (MT): M0 -> the slope collapses with T3, phi, P4 as covariates; P0 says it does not. Data only. [Medium-High]
- **D1, not M1 as sole cause** (MT, twice). (i) M1 and A1 -> rise <= 29 %; P1 -> >= 44 %. (ii) M1 and A1 and L2 -> convex; P2 ->
  concave. Two independent contradictions, each needing only textbook thermochemistry, not the network. M1 survives as a component
  (~1/5 in the network, F60, model-dependent). [High]
- **D2, not M2 above ~430 K** (MT): M2 -> heating only the main fuel gives ~0 rise; P9 -> the full slope. Data only, but needs A3 and
  rests on 4 points and a 2-case comparator. Below 430 K only P10 speaks, and only via A4: pilot share <= ~1/4 [Medium-Low].
  M2 is out as the main cause above 430 K [Medium]; its share in the steep part is bounded, not excluded.
- **D3, M3 weakened only by the model**: its CO-up prediction comes from a network emulation [Low]; P9 is consistent with M3 by
  construction (main fuel temperature is the lever). Data are silent. Status: open, untested.
- **D4, not M4 as built** (MT with L3 and A2): M4 -> remainder leaner -> (P14, A2) lean-end CO rises; P5 -> it falls 42 %.
  Contradiction depends on A2, not on the network; the network confirms it (two-mode lean CO +0.15 vs -0.25 ln, F56; +59 %, F47b).
  Shape: a share linear in T contradicts P2 (L1) - a form failure, repairable by a saturating share (`_sat`), not a refutation of pockets.
  **N2O does not count against M4**: every network variant, including sensible-only (M1), predicts N2O rising (F60); by DQ the
  failure belongs to AN (skeletal N2O chemistry, no sampling line), and P7 is itself half tied to CO (F61). Using N2O to reject M4
  would be a fallacy; the plenum's "rejected on N2O" should be restated as "the network's N2O is wrong for every hypothesis".
- **D5, M4' consistent** with every premise, at the price of an extra clause (burnout of the rest improves) that the data require
  but the pocket idea does not supply. Less parsimonious than M5 for CO, not contradicted.
- **D6, M5 consistent** with P1, P5-P11 and with the measured inward shift of the main flame (Philo 2023, cited in main.tex, not
  re-read here). Silent on P13 (n(366) missing) and on shape unless saturation is assumed. Caution: M5 has never been made to
  produce numbers (no residence grid run); M4 was exposed to a quantitative test and partly failed. Survival without exposure is
  not corroboration, so "the exhaust favours M5" is ABD, not deduction [Medium at best].
- **D7, M6 silent**: the smooth trend over 304-549 K excludes only an abrupt switch-off; no fast pressure record.
- **D8, property layer.** Q3: L1 + P2, and F59(3) (density/momentum 15-37 AICc worse than T) -> weakened by logic and data
  [Medium-High]; momentum q^0.5 is mildly nonlinear, so the logic alone does not close it. Q1 vs Q2: both predict P3; the linear-in-p_v
  form is excluded by L2 + P2, but ln p_v is not. P3 itself is weaker than the plenum states: a quadratic in T beats 1/T, and a
  saturating *where* mechanism (M4 sat, M5 sat) produces concavity without any log-Arrhenius property, so shape constrains the
  conjunction (linear response AND property X), never X alone. P12 is silent. CO showing no knee (plenum, F29) leans weakly against Q2
  [Low-Medium].
- **Evidence-base inconsistency to settle first**: two-mode d ln CO / d ln NOx is -1.7 to -1.8 in F56 (stored outputs, day-offset
  regression) but -0.81 in F60 (paired forward runs, 11 cases). Until reconciled, "only the two-mode hits the CO/NOx ratio" is unsafe.

## 4. What the premises entail jointly, and what they leave open

**Entailed statement (S\*)**, from P0-P2, P4-P6, P8-P10, P14 with A1, A3, A4 (thermochemistry, not the network):

> Near 1 MPa and at fixed global phi, heating the fuel adds NO, not NO2, by more than the fuel's sensible heat can supply through
> flame temperature, along a concave curve. Above about 430 K the increment follows the main-circuit fuel temperature; the pilot
> fuel temperature adds no resolvable part, and an isolated pilot flame responds at most about a quarter as strongly. In the same
> cases CO falls, by about 0.8 % per 1 % of NOx, and at least as fast at the lean end. Therefore heating the main fuel increases the
> combustor's exposure to NO-forming conditions while making oxidation more complete, and no mechanism that raises NO only by
> moving main fuel to near-stoichiometric burning while the rest is leaned at unchanged mixing can be the whole effect.

What S\* does **not** contain, though it is often said: (a) "NO forms on the main side": P9 shows the *lever* is the main fuel's
temperature, not the *location*; M3 and M5 put the extra NO where main gas meets pilot products. (b) "in a zone whose temperature
rises": with A5, the data entail more mass x time at NO-forming temperature, which hotter gas, more hot gas or longer residence all
satisfy. (c) "the lean main gas burns out better": CO is an exhaust quantity; placing it in the main gas uses the network's zone
budget (CO set by the film, main.tex results_zones).

**Underdetermined forks.** F1 property: atomisation vs volatility (vs any other log-Arrhenius lever). F2 where/how: pockets with
better burnout (M4') vs flame position/residence (M5) vs main fuel into the pilot zone (M3). F3 the pilot share below ~430 K, where
the curve is steepest. F4 what saturates (the property's effect, or the geometry). F5 the role of dynamics.

## 5. Minimal decisive tests, ranked by cost

| Rank | Fork | Test | Decision rule | Cost |
|---|---|---|---|---|
| 0 | (evidence) | Reconcile F56 vs F60 two-mode CO/NOx elasticity (same population, same estimator) | if the paired value holds, CO/NOx discriminates; else drop it as a discriminator | minutes, no runs |
| 1 | F2 (in model) | M5 grid: flame-zone fraction / main residence vs T_fm, kappa_d 0, settings inside literature brackets; score on slope, CO/NOx, lean CO sign, main-only - **not N2O** (DQ) | if some M5 setting meets slope >= 50 %, d ln CO/d ln NOx in [-1.45, -0.61], lean CO falling, main-only >= 70 %, then M5 is sufficient in-model and F2 needs the rig; if none does while a saturating M4' does, the model favours M4' | ~1 h spare workers |
| 2 | F2 (data) | Jet A, 366 K, 2 MPa, paired with 1 MPa at constant m_air/P4, >= 3 pairs (target sd(n) <= 0.05) | if n(366) - n(589) > 2 sd -> pocket NO (M4'); if < -2 sd -> post-flame/residence (M5); else undecided | half a rig day |
| 3 | F3 | Jet A, pilot-and-main, main-only and pilot-only heating at 366/400/430/450 K, flat T3 | if main-only gives >= 75 % of both-heated rise over 366-430 K -> main lever across the range (M2 out everywhere); else pilot share = 1 - ratio | one rig day |
| 4 | F1 | Atomising pressure drop varied at fixed T_fuel and phi (X11 b) | predict dSMD from the same airblast correlation for the dT and the dP steps; if dNOx/dSMD agrees within error -> Q1; if the dP step moves SMD by at least the 366 -> 420 K amount and NOx stays within the replicate scatter (0.017 ln) -> Q2 or a non-spray lever | one rig day, if the hardware allows dP at fixed flows |
| 5 | F1 | Fuel pair at equal volatility, different viscosity (X11 a), with measured nu(T), sigma(T) | slope tracks nu -> Q1; tracks p_v -> Q2 | fuel procurement + rig days |
| 6 | F2, F4 | Fuel PLIF/Mie + OH* at 366/589 K paired with emissions | near-stoich tail grows in the main phi-PDF -> M4'; heat release moves inward with unchanged phi-PDF -> M5; main fuel signal in the pilot zone -> M3 | diagnostics campaign |
| 7 | F5 | Fast pressure across the sweep | NOx steps where the 825 Hz mode dies -> M6 contributes; smooth -> not | instrumentation |

## 6. Is a proof assistant worth it?

No, not for credibility. Once each premise is thresholded, the elimination in Sec. 3 is propositional (a truth table of ~10 hypotheses
x 11 observables); Lean would certify that a truth table is a truth table. Everything that can be wrong sits outside the formal
part: the statistical thresholding (P7, P9, P10, P11 are one-day or CI-edge results), the bridge premises A2-A4, and DQ (which
auxiliary takes the blame). The three lemmas L1-L3 are two lines of algebra each and belong in the paper as stated, not in Lean.
What does pay: (i) a structured argument table in the paper (premise -> rule -> conclusion, with the auxiliary named), and (ii) a
~50-line script holding the prediction matrix and the premise states with tags, which recomputes the survivors when a premise
changes (e.g. N2O dropped, `_sat` or test 2 arrives). That makes the elimination auditable and keeps it current. A Lean version is
a fine learning exercise for the user, not evidence a reviewer will weigh.
