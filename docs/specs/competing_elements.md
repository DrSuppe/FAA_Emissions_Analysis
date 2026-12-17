# Spec: competing network elements for the fuel-temperature response (D44, journal; quorum B researcher 1, 2026-12-17)

> **Revision 2026-12-17 (after review).** Source: `docs/paper_sections/program_review_2026-12-17_r2_modeling.md` (r2) and
> `_r4_insight.md` (r4); programme `journal_mechanism_program.md` 4e/4f. Changes: (1) new elements **E6** (main fuel reacting
> at the pilot interface, the direct competitor of the film draw) and **S_main(T)** (main-bank unmixedness varying with fuel
> temperature), each with equation, one parameter, config keys and runtime (2.6, 2.7); (2) **M3 = E1 + E2** (film-side draw:
> E2's late film pool as donor, E1's phi-1 bin as sink) made explicit (2.0); **E2 kept as the burnout-only control** (it
> alone cannot make the NO); (3) **N2O (T4c) dropped** from the tests for every element (indicative only, until R3); T4b
> names the as-run two-mode definition (F65); **T5 unavailable** (F68: undetermined); mass-budget check **MB** added;
> (4) every test tagged **accommodated / predicted** per element (3a); (5) Sec. 4 decision rule replaced by a pointer to the
> single rule DR; (6) E3 a 1 h screen only; E4, E5 and tier 2 deferred; ranking and totals updated (5).

Status: **design draft, nothing implemented, no runs.** Builds on `crn_stage_b.md` (E1 = 2.4, saturating 2.5, S_pilot 2.6),
`../analysis/mechanism_plenum_2026-12-16.md` (open fork: pockets vs flame position / burnout), T184 (F60), F43, F47, F56, F59.
Label note: E2-E5 here **replace** the labels of the `crn_stage_b.md` 2.2 table inside this spec; the finite-rate quench mixer
stays "quench mixer (T44)".

## 0. Goal and principle
- The journal version must test the near-stoichiometric pocket element E1 against competitors with the **same parameter count**,
  calibrated identically and scored on tests **none of them was fitted to**. A mechanism claim is made only if the pass/fail
  pattern separates the elements robustly across each element's profile band (DR, `journal_mechanism_program.md` 4f).
- Two tiers of equal count. **Tier 1 (one element parameter), after review:** competitors E1-lin (kappa_d), M3 = E1 + E2
  film draw (g_366), E6 (kappa_h), S_main(T) (lambda_s); control E2 (g_366, burnout-only); screen only E3 (lambda_b).
  Deferred: E5 (A_v; weak tests, B unsourced). **Tier 2 (two), deferred:** E1-sat (f_max, tau_d), E2-free (g_366, tau_g),
  E4 (kappa_d, m). E4 nests E1-lin (m = 0).
- Why these: they span the plenum's two layers. E1/E4 = where (near-stoich pocket); E2 = where (cool late burnout); M3 = the
  two joined (the convergent picture); E6 = the same hot NO source fed by another donor and air source (pilot interface);
  S_main(T) = conventional unmixedness (the referee's first question); E3 = a weak form of flame position (exchange share b);
  E5 = which property (volatility law, P2) on the E2 sink.
- Structural choices are hidden parameters (r2): donor, sink, air source and held constants of every element are frozen in
  the D6 commit, and the core/recirculation variants are reported as forward sensitivities.

## 1. Common base (identical for every element, incl. a re-run of E1)
- Network `crn_stage_b_lowfloor_rmfix_areafix.yaml` (corrected wall areas; the paper says the final calibration is repeated with them).
- Free: S_366, S_589, L_e + element parameter(s). Held: r_m 0.0819, q 2.0, r_p 0.5, b 0.5 (except E3), flame-zone 0.4, a_pilot sheet.
- Objective, data, fitter: unchanged (52 CAL cases, Huber delta 2 on ln residuals with sigma_model 0.2, trf, 4 starts,
  cliff flag, 7-point profiles, 10-cell fit and 20-cell final; `crn_stage_b.md` 3-4). Restart-check gate before any use (F14 rule).
- **Fork F1 (user):** the S_589 pilot channel (F43: twice too strong). Options: (a) keep S_589 free as in the paper; (b) S_pilot
  separate (2.6) for all elements, if `_spilot` passes its restart check; (c) S frozen in T (S_589 := S_366), so the element alone
  carries the T response. Repercussion: (a) lets every element borrow the same pilot channel, blurring discrimination; (c) is cleanest
  but reduces the free set by one for all. **Recommend (b), fallback (c).** Whatever is chosen applies to all elements.

## 2. The elements

### 2.0 M3 film-side draw = E1 + E2 (the convergent-picture element)
- Donor: E2's late pool g(T) m_fm (`target: film`); sink: E1's phi-1 bin. Heating moves fuel from the late film-side pool
  into near-stoichiometric burning, so NO rises through the sink and CO falls through the donor. One parameter g_366
  (tau_g fixed 170 K as E2). Config: `late_fuel: {enabled: true, target: film, sink: stoich_bin}`. Code: E2's
  `solve_mass_flows`/`march_two_stream` path plus routing the drawn share to bin D of `crn_stage_b.md` 2.4. Runtime: coder
  0.75-1 d + verifier 0.5 d; screen 1 h; fit 12.5 h; score 1.5 h. Tags (3a): T3 and T4b accommodated (built because E1 failed
  them). Falsifier: g_366 > 0.3 or at a bound; MB fail (the late pool must burn out nearly completely).

### E2 late burnout (spray reaches the film-cooled wall layer) -- burnout-only control
- Role after review (r2): retained fuel leans the whole main bank (phi ~0.40 -> 0.45); Zeldovich at phi 0.5 for 1 ms gives
  ~0.03 g/kg, so E2 alone **cannot carry the NO**. It is kept as the "(d) alone" control; the NO-carrying form is M3 (2.0).
- Physics [Medium]: cold fuel penetrates further (penetration falls as T_fuel nears boiling, Murdock GT2026 doi:10.1115/1.4072536)
  and part of it burns late and cool in the wall layer, making CO and N2O; heating shrinks that share, so CO and N2O fall and the
  retained fuel burns in a richer, hotter main bank (NO up). Predicted signature: NOx up, CO down, lean CO down (N2O down: exploratory only).
- Equations: g(T) = min(g_max, g_366 exp(-(T_fm - 366 K)/tau_g)), g_max 0.5 (cap, reported if hit).
  Main bank fuel (1 - g) m_fm with **all** main air: phi_rest = (1 - g) m_fm / (air_main FAR_st). Late fuel g m_fm enters the target
  stream as vapour at T_fm (no latent heat, as elsewhere). g is smooth and nonzero below 366 K (steepest data region, F50).
- Parameters: tier 1 g_366 in [0, 0.4], tau_g fixed 170 K (data saturation scale, F50 / plenum `_sat` comparison: 96-248 K);
  tier 2 tau_g free in [40, 600] K.
- Config: `defaults.late_fuel: {enabled: false, target: film|core|recirculation, t_ref_k: 366, tau_g_k: 170, g_max: 0.5,
  driver: exponential|volatility}`; `FreeParameters.g_366`, `FreeParameters.tau_g`.
- Code: `solve_mass_flows` (main section: sec_fuel reduced, air kept; store `flows["late_fuel"] = (mdot, T)`); `march_two_stream`
  (`target: film`: add to `add[idx_set1]`; `core`: mix into `core` before cell 0; include it in `h_in`); `recirculation` needs a fresh
  inlet on R in `build_network` (optional, forward sensitivity only). `film_model: distributed` with E2 on: raise.
- Fit uses `target: film`. Forward sensitivity (no refit): `core`. **Falsifier (stated now):** g_366 > 0.3 or g at a bound.

### E3 flame position (exchange of main reactants with hot pilot/IRZ products)
- Physics [Medium]: main flame wings move inward/upstream with T_fuel while IRZ size is unchanged (Philo 2023 via `crn_stage_b.md` 2.1),
  so the main reactants meet more recirculated hot products; r_m (IRZ size) stays fixed, the exchange share b moves.
- Equation: b(T) = sigmoid(logit(b_ref) + lambda_b (T_fm - 366 K)), b_ref 0.5 (current value). One parameter lambda_b in
  [-0.02, 0.02] /K (b(589 K) 0.011-0.989 at the bounds). Smooth, bounded, no threshold.
- Config: `defaults.flame_position: {enabled: false, lever: r_back_main|main_volume, b_ref: 0.5}`; `FreeParameters.lambda_b`.
  `main_volume` (V_M(T) = V_M,ref (1 + lambda_v sp(T_fm - 366)) taken from R's volume) is a forward sensitivity only.
- Code: one helper `r_back_of(cfg, inputs, params)` replacing `default_r_back_main` in `solve_mass_flows` and `_section_phi_ext`
  (both closed forms already take r_back; lines 341, 401, 426, 490-511). No change to the march.
- Falsifier: b(589 K) outside [0.1, 0.9] (literature brackets, plenum note C) or lambda_b at a bound. Sign of the effect on NOx is
  open [Low]: settled by the screen (section 5) before any fit.

### E4 pocket share depending on main-bank phi
- Physics: E1 with f scaled by the local mixture. m < 0 (more pockets toward lean, e.g. air-defined pocket structure) is what the
  F59 interaction asks for; m > 0 (fewer pockets when lean) is what lean CO asks for (F47b: E1 gives +59 % vs -42 %). E4 tests
  whether **one** m satisfies both. If no m does, the pocket family fails on its own terms, which is the decisive result.
- Equation: f = kappa_d sp_5K(T_fm - 366 K) (phi_main / 0.40)^m (0.40 = median CAL phi_main). Bin D as `crn_stage_b.md` 2.4.
- Parameters kappa_d [0, 3e-3] /K, m [-3, 3]. Config: `defaults.stoich_main.phi_exponent_free: false|true`, `phi_ref: 0.40`;
  `FreeParameters.m_phi`. Code: `stoich_fraction(..., phi_main)` (5 lines, plenum run list item 5); pass phi_mean of the main section.
- Identifiability risk: CAL phi_main spans only 0.355-0.464, so m will be weak from CAL alone [High]. Report the m profile; a band
  that covers both signs means E4 cannot be calibrated, and its tests are scored at both band ends.
- Falsifier: as E1 (f(589 K) > 0.6). (Former N2O falsifier via T4c dropped with T4c; bin D remains a net N2O source, F60,
  reported as exploratory only.) **Deferred** after review (with tier 2).

### E5 vaporisation-limited (volatility driver on the E2 sink)
- Physics: the unvaporised fraction at the flame u = exp(-t_res/t_evap) with t_evap ~ P4/p_v(T) (d2-law with a Spalding number
  linear in p_v/P at small B [Medium: plenum spray note (ii)]); p_v by Clausius-Clapeyron.
- Equation: u(T, P4, fuel) = min(0.5, exp(-A_v (1 MPa / P4) exp(-B (1/T_fm - 1/T_b,fuel)))). u replaces g of E2 (same sink, `target: film`).
  One parameter A_v (log10 A_v in [-1, 4]); B and T_b fixed per fuel: T_b mean boiling point Jet A 493.1 K, HEFA 467.5 K (Murdock
  Table 1), GS190 to be read from the same table or the fuel certificate; B = h_v M / R_u, about 4500-6500 K [Low: recalled
  h_v ~ 250 kJ/kg, M ~ 0.16 kg/mol]. **B must be pinned from a cited vapour-pressure source (CRC 635 or Murdock) before the fit.**
- Config: `late_fuel.driver: volatility`, `late_fuel.volatility: {B_k: ..., t_b_k: {jet_a: 493.1, hefa: 467.5, gs190: ...}}`;
  `FreeParameters.a_v`.
- Built-in predictions (no fit needed, computed with B = 6000 K, u(366 K) = 0.3): u(420 K) about 5e-5, i.e. the whole response is
  complete below ~420 K [Medium: arithmetic in the design note, verify in code]. Data: 2/3-3/4 done by 450-478 K (F52). So E5 is
  expected to be too sharp unless B is near 4500 K; the 478 K set and the knee decide it. It also predicts HEFA's knee ~25 K lower
  and a smaller response at 2 MPa (n lowered at hot fuel).
- Falsifier: HEFA predicted slope > Jet A's (the measured order is the reverse, `crn_stage_b.md` 2.1); A_v at a bound.
- **Deferred** after review (r2: weak tests, B unsourced).

### 2.6 E6 main fuel reacting at the pilot interface (new, r2; the direct competitor of M3)
- Physics [Low-Medium; logic M3, chemist (b)]: heated main fuel vaporises earlier and part of it burns at the shear layer
  with hot pilot/IRZ products before it meets its own air. Same near-stoichiometric NO source as M3, different donor (the
  lean premixed main, not the film pool) and air source (residual O2 of pilot/IRZ gas, not main air).
- Equation: h(T) = min(h_max, kappa_h sp_5K(T_fm - 366 K)), h_max 0.5 (cap, reported if hit). Fuel h m_fm leaves the main
  section and enters an interface PSR I together with pilot/IRZ products in the mass needed for phi_I = 1 on their residual O2
  (capped by the available recirculated flow; the cap is reported). Main bank keeps all its air: phi_rest = (1 - h) m_fm /
  (air_main FAR_st). Sensitivity variant `sink: pilot_bank` (fuel into the pilot bank instead of PSR I), forward only.
- Parameter: kappa_h in [0, 3e-3] /K (same range as E1's kappa_d). Held (frozen in D6, disclosed as design choices, not
  data): phi_I 1.0; PSR I volume a fixed share of the pilot flame-zone volume [value to be set in D6 before any screen].
- Predictions (distinct from M3): the response fades where the pilot zone runs lean (pilot products cooler, less O2 at
  phi_I 1); no burnout leg, so no lean UHC fall and lean CO not falling (predicted to fail T3 unless the pilot side
  compensates) [Medium, r2]; NOx up through PSR I.
- Config: `defaults.interface_fuel: {enabled: false, sink: interface_psr|pilot_bank, phi_i: 1.0, v_frac_pilot: ..., h_max:
  0.5}`; `FreeParameters.kappa_h`.
- Code: `solve_mass_flows` (main section fuel reduced by h m_fm; store `flows["interface_fuel"]`); `build_network` (PSR I fed
  by fuel h m_fm and a split of R's outflow; its outlet joins the main stream before cell 0 of `march_two_stream`).
  Tests: h = 0 bit-identical to the base; mass and `enthalpy_rel` balance; no cliff at +/- 2e-3 in kappa_h.
- Runtime: coder 0.5 d; screen 1 h (~100 case-runs); fit 12.5 h; score 1.5 h.
- Falsifier: kappa_h at a bound, h(589 K) > 0.4, or the recirculated-flow cap binding on CAL cases.

### 2.7 S_main(T) main-bank unmixedness varying with fuel temperature (new, r2; referee control)
- Physics [Medium, conventional]: heating changes atomisation and evaporation and so widens (or narrows) the main bank's
  phi-PDF; the pilot S is held. A wider main PDF raises NOx (convex in the PDF width) and puts more fuel in the lean tail,
  so lean CO is predicted to rise, i.e. fail T3 like E1 [Medium, r2: "probably fails lean CO"]. It must be shown anyway.
- Equation: S_main(T) = S_main,366 exp(lambda_s (T_fm - 366 K)), applied to the main section's phi-PDF only; the pilot
  section keeps the base S (S_366 under base (c), S_pilot under (b)). Under base (a) the free S_589 already lets S vary in T
  for all sections, so S_main(T) is distinct from the base only under (b) or (c).
- Parameter: lambda_s in [-5e-3, 5e-3] /K (S_main(589) / S_main(366) in 0.33-3.05 at the bounds). One parameter.
- Config: `defaults.main_unmixedness: {enabled: false, t_ref_k: 366}`; `FreeParameters.lambda_s`.
- Code: one helper `s_main_of(cfg, inputs, params)` used where the main section's phi-PDF width is set (the same place S is
  interpolated in T today; the coder locates it in `solve_mass_flows` / `_section_phi_ext`). Tests: lambda_s = 0 bit-identical
  to the base; no cliff at +/- 2e-3.
- Runtime: coder 0.25 d (config flag + ~10 lines); screen 0.5-1 h; fit 12.5 h; score 1.5 h.
- Falsifier: lambda_s at a bound.

## 3. Scoring protocol (all forward, none fitted; same scripts for every element)
Each element is scored at its optimum **and at both ends of the J <= J_min + 1 profile band of its element parameter** (tier 2: the
band corners of the 2-D profile). A test counts as passed/failed only if the outcome is the same at all three points ("robust");
otherwise "band-dependent". Measured targets use day offsets and the day bootstrap (B 2000) already in the source scripts.

| # | Test (set) | Measured target | Pass rule (stated now) | Script to adapt |
|---|---|---|---|---|
| T1 | Main-only series, GS190 285-288, pilots cold | +2.41 g/kg, slope 0.0136 | ln-ratio recovery in [0.5, 1.5] **and** pilot channel < 30 % of the heated rise (counterfactual pilots heated) | `reviewer_2026-12-15/t148_pilot_channel.py` |
| T2 | 478 K set H-T (19 cases) | fraction of rise by 478 K 0.66-0.79 (F52) | day-bootstrap 95 % CI of mean ln NOx residual contains 0 **and** model fraction at 478 K in [0.5, 0.95] | `reviewer_2026-12-16/t172_*` |
| T3 | Lean-end CO, Jet A 1 MPa phi < 0.42 (22 cases) | d ln CO/dT -0.0026 +/- 0.0009 /K | model slope < 0 and inside the measured 95 % CI | `t164_co_lean_knee` (b) |
| T4a | NO2/NOx sign, matched band | -0.012 /100 K [-0.017, -0.005] | sign negative | `t181` scoring |
| T4b | CO-NO coupling, paired 11 cold cases at 589 K | d ln CO/d ln NOx -0.79 [-1.45, -0.61] | model quantity = the **as-run two-mode** definition (each cold case as run vs the same case at 589 K with all other inputs as run; E1 today -1.84, F65), not the paired fuel-temperature-only -0.81; inside the CI | `t184_counterfactual_runs.py` |
| ~~T4c~~ | ~~N2O sign~~ **dropped for every element** (indicative only until R3; former falsifier of E4) | - | - | - |
| T5 | phi x T interaction | **unavailable**: F68 undetermined (interaction +0.003 [-0.058, +0.072] per 0.1 phi per 100 K, 12 days); the former -0.089 target is withdrawn | not scored until D3 bounds the lean CO slopes | - |
| MB | Mass budget of the late pool (new) | efficiency 99.92 %; UHC near a ~3 ppm floor; CO levels at the lean and matched bands | model CO and UHC levels at 366 and 589 K consistent with the measured floors (bounds frozen in D6); for M3/E2 the unburnt share of the late pool must not exceed the measured inefficiency | `t164_co_lean_knee` + U3 EI |
| T6 | Pressure exponent, 589 K, 9 Jet A matched cases | n 0.57 +/- 0.03; baseline model 0.18-0.29 | **directional:** dn vs the re-run baseline >= +0.05 counts "toward", <= -0.05 "away" | `run_pressure_exponent.py` on model EI |
| C | Calibration | J at the 20-cell final | element parameter identified (band excludes the null value), not at a bound, falsifier not triggered | fitter output |

- N2O (former T4c) is reported as exploratory only, with its caveats (skeletal N2O chemistry without NNH, no sampling line,
  FTIR N2O limit, t181), for all elements alike.
- T6 is directional because no element is expected to reach n 0.57; that needs the quench mixer (T44) [Medium, `crn_stage_b.md` 2.3].
- HEFA/GS190 hold-out slopes are reported but not decisive (MDE ~50 % of the slope, 3 days; plenum complication 4), except as the
  E5 falsifier.

### 3a. Accommodated / predicted tags per element
A = accommodated (structure, driver or a held constant chosen with that test's outcome in view), P = predicted. Only P counts
as confirmation; tags frozen in D6, disputed tags default to A. The CAL slope is the fit target (A) for all.

| Element | T1 | T2 | T3 | T4a | T4b | T6 | MB |
|---|---|---|---|---|---|---|---|
| E1-lin | A | P | P | P | P | P | P |
| M3 (E1 + E2) | A | A | A | P | A | P | P |
| E6 | A | P | P | P | P | P | P |
| S_main(T) | A | P | P | P | P | P | P |
| E2 (control) | A | A | A | P | A | P | P |
| E3 (screen only) | A | P | P | P | P | P | P |

T1 is A for all: the driver T_fm was chosen after the GS190 main-only series. T2 is A where tau_g 170 K was taken from the
data saturation scale (F50). Out-of-data predicted tests (R1 step, R2 ordering, new days) carry the highest weight.

## 4. Decision rule: replaced by the single primary rule DR
After review the decision rule is stated once, as **DR in `journal_mechanism_program.md` 4f** (gate; consistent =
robust pass of every scorable predicted test; supported = consistent AND the day-held-out ELPD rule; discriminated = every
other tier-1 competitor robustly fails a predicted test or loses by more than the MDE; J as guard only; reporting of zero or
two passes). The former items 1-5 of this section (pattern rule) and `journal_statistics.md` 1.6 (ELPD rule) are merged
into it; neither is used on its own.

## 5. Order of work, runtime and ranking
Runtime basis: calibration chain 12.5 h [Verified: queue.log, `_hpo`]; forward ~25 s per case-run on 2 workers (T184, 102 runs)
[Verified]; 4-6 s per case-worker x1.5 on 8 workers [Medium]. Per element: **screen -> fit -> score**.
- **Screen (no fit, ~0.5-1 h):** at the D21/rmfix theta, element parameter at 3 values to its bound, on the 11 paired cold cases
  (as run and at 589 K) + 4 GS190 main-only + 6 lean cases: ~ 3 x 32 = ~100 case-runs. **Reachability kill:** if no value gives the
  measured NOx rise lower CI and the right lean-CO sign is not reachable either, the element is dropped without a fit (N2O
  no longer used).
- **Fit:** 12.5 h per tier-1 chain; ~15-17 h per tier-2 chain [Guess: one more profile and a 2-D band].
- **Score:** ~160 case-runs x 3 band points = ~480 runs: ~1.5 h on 2 workers, ~15 min on 8.
- Coder: E3 0.25 d; E4 0.25 d; E2 0.75-1 d (march injection, enthalpy bookkeeping, tests); E5 0.25 d on top of E2; scoring
  wrapper 0.5 d. Tests for the coder: element off = current outputs bit-identical; mass balance and `enthalpy_rel` as now;
  g = 0 / lambda_b = 0 / m = 0 recover the base; no cliff at +/- 2e-3 in the element parameter (section 4 of stage B).

**Ranking by decisiveness per compute hour (after review)**
| Rank | Element | Why | Compute |
|---|---|---|---|
| 1 | M3 film draw (E1 + E2) | The network form of the convergent picture; but its in-data predicted tests are only T4a, T6, MB | coder 0.75-1 d + verifier; screen 1 h, fit 12.5 h, score 1.5 h |
| 1 | E6 interface | Direct competitor of M3; without it an M3 pass is not discrimination | coder 0.5 d; screen 1 h, fit 12.5 h, score 1.5 h |
| 2 | S_main(T) | Referee's first question; cheap on base (c) | coder 0.25 d; screen 0.5-1 h, fit 12.5 h, score 1.5 h |
| ref | E1-lin re-run on the common base | required for equal footing (areafix, fork F1) | 12.5 h, score 1.5 h |
| control | E2 burnout-only | the "(d) alone" control; screen, fit only if it survives | screen 1 h |
| screen | E3 | weak form of flame shift (changes b); 1 h screen, no fit | screen 1 h |
| deferred | E4, E5, tier 2 (E1-sat, E2-free) | r2: weak tests, B unsourced; tier 2 only on a tie or no winner | - |

**Total:** screens ~4.5 h (M3, E6, S_main, E2, E3); fits for screen survivors among E1-lin, M3, E6, S_main(T): at most
4 x 12.5 = 50 h; scoring ~6 h on 2 workers. About **60 h of queue at most** [Medium; fewer if screens kill], plus ~2-2.5 coder
days and one verifier day. LOO only for B, E and screen survivors.

## 6. Open decisions for the user
- F1 pilot channel base (section 1): recommend S_pilot separate. After review r2 recommends (c) S frozen in T as the primary
  base, (b) as sensitivity; open for the user.
- F2 E2 target: film (recommended, "late and cool", ties to the paper's CO-survival argument) vs core vs recirculation.
- F3 whether to fit tier 2 at all, or only if tier 1 ends with zero or two supported elements.
- F4 B for E5: which source (CRC 635 vapour pressures vs distillation-derived); E5 waits on it.
