# Spec: competing network elements for the fuel-temperature response (D44, journal; quorum B researcher 1, 2026-12-17)

Status: **design draft, nothing implemented, no runs.** Builds on `crn_stage_b.md` (E1 = 2.4, saturating 2.5, S_pilot 2.6),
`../analysis/mechanism_plenum_2026-12-16.md` (open fork: pockets vs flame position / burnout), T184 (F60), F43, F47, F56, F59.
Label note: E2-E5 here **replace** the labels of the `crn_stage_b.md` 2.2 table inside this spec; the finite-rate quench mixer
stays "quench mixer (T44)".

## 0. Goal and principle
- The journal version must test the near-stoichiometric pocket element E1 against competitors with the **same parameter count**,
  calibrated identically and scored on tests **none of them was fitted to**. A mechanism claim is made only if the pass/fail
  pattern separates the elements robustly across each element's profile band (section 4).
- Two tiers of equal count. **Tier 1 (one element parameter):** E1-lin (kappa_d), E2 (g_366), E3 (lambda_b), E5 (A_v).
  **Tier 2 (two):** E1-sat (f_max, tau_d), E2-free (g_366, tau_g), E4 (kappa_d, m). E4 nests E1-lin (m = 0).
- Why these four: they span the plenum's two layers. E1/E4 = where (near-stoich pocket); E2 = where (cool late burnout);
  E3 = where (flame position / exchange with pilot products); E5 = which property (volatility law, P2) on the E2 sink.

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

### E2 late burnout (spray reaches the film-cooled wall layer)
- Physics [Medium]: cold fuel penetrates further (penetration falls as T_fuel nears boiling, Murdock GT2026 doi:10.1115/1.4072536)
  and part of it burns late and cool in the wall layer, making CO and N2O; heating shrinks that share, so CO and N2O fall and the
  retained fuel burns in a richer, hotter main bank (NO up). Predicted signature: NOx up, CO down, N2O down, lean CO down.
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
- Falsifier: as E1 (f(589 K) > 0.6), plus N2O: bin D is a net N2O source (F60), so E4 is predicted to fail T4c whatever m is [Medium].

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
| T4b | CO-NO coupling, paired 11 cold cases at 589 K | d ln CO/d ln NOx -0.79 [-1.45, -0.61] | inside the CI | `t184_counterfactual_runs.py` |
| T4c | N2O sign (same pairs) | -0.084 ppm/100 K [-0.124, -0.062] | sign negative (level not scored: model has no ambient N2O) | `t184_zone_budget_n2o.py` |
| T5 | phi x T interaction, Jet A 1 MPa sweep days (77 cases) | d -0.089 per 0.1 phi per 100 K [-0.127, -0.033] | d < 0 and inside the day-bootstrap CI | `t183_discriminators.py` (2) on model EI |
| T6 | Pressure exponent, 589 K, 9 Jet A matched cases | n 0.57 +/- 0.03; baseline model 0.18-0.29 | **directional:** dn vs the re-run baseline >= +0.05 counts "toward", <= -0.05 "away" | `run_pressure_exponent.py` on model EI |
| C | Calibration | J at the 20-cell final | element parameter identified (band excludes the null value), not at a bound, falsifier not triggered | fitter output |

- T4c caveats carried into the paper: skeletal N2O chemistry without NNH, no sampling line, FTIR N2O limit (t181). If T181's
  detection-limit check fails, T4c is dropped for all elements alike.
- T6 is directional because no element is expected to reach n 0.57; that needs the quench mixer (T44) [Medium, `crn_stage_b.md` 2.3].
- HEFA/GS190 hold-out slopes are reported but not decisive (MDE ~50 % of the slope, 3 days; plenum complication 4), except as the
  E5 falsifier.

## 4. Decision rule: "journal-worthy discrimination"
1. Within a tier, element X is **supported** if it passes C and robustly passes T1-T5 (T4c only if kept), and T6 is not "away".
2. **Discrimination** is claimed if X is supported and every other element of the same tier robustly fails at least one of T1-T5.
   The paper then names the failing test per element (the pattern is the result, not J).
3. J enters only as a guard: X must not be worse than the best competitor by Delta chi2 = N_CAL x Delta J > 3.84 (same convention
   as F40); a better J alone never decides.
4. **No element supported:** report the pass matrix as the result ("no single element of this kind reproduces the joint signature")
   and name the tests every element fails. **Two or more supported:** "not separable with these data"; name the measurement that
   would split them (X11, cold 2 MPa, PLIF).
5. Tier 2 vs tier 1 (E4 vs E1-lin, E2-free vs E2): likelihood-ratio guard as in 3, and the extra parameter must change at least one
   test outcome to be worth reporting.

## 5. Order of work, runtime and ranking
Runtime basis: calibration chain 12.5 h [Verified: queue.log, `_hpo`]; forward ~25 s per case-run on 2 workers (T184, 102 runs)
[Verified]; 4-6 s per case-worker x1.5 on 8 workers [Medium]. Per element: **screen -> fit -> score**.
- **Screen (no fit, ~0.5-1 h):** at the D21/rmfix theta, element parameter at 3 values to its bound, on the 11 paired cold cases
  (as run and at 589 K) + 4 GS190 main-only + 6 lean cases: ~ 3 x 32 = ~100 case-runs. **Reachability kill:** if no value gives the
  measured NOx rise lower CI and the right N2O/lean-CO signs are not reachable either, the element is dropped without a fit.
- **Fit:** 12.5 h per tier-1 chain; ~15-17 h per tier-2 chain [Guess: one more profile and a 2-D band].
- **Score:** ~160 case-runs x 3 band points = ~480 runs: ~1.5 h on 2 workers, ~15 min on 8.
- Coder: E3 0.25 d; E4 0.25 d; E2 0.75-1 d (march injection, enthalpy bookkeeping, tests); E5 0.25 d on top of E2; scoring
  wrapper 0.5 d. Tests for the coder: element off = current outputs bit-identical; mass balance and `enthalpy_rel` as now;
  g = 0 / lambda_b = 0 / m = 0 recover the base; no cliff at +/- 2e-3 in the element parameter (section 4 of stage B).

**Ranking by decisiveness per compute hour**
| Rank | Element | Why | Compute |
|---|---|---|---|
| 1 | E3 flame position | Screen runnable today with config copies only (plenum run list item 6, b in {0.5, 0.7, 0.9}); predicted to pass N2O and lean CO where E1 fails; one parameter, closed-form code | screen 1 h, fit 12.5 h, score 1.5 h |
| 2 | E2 late burnout (film) | Only element built to flip the N2O sign and the lean-CO sign together, the two tests every current variant fails; costs more code | screen 1 h, fit 12.5 h, score 1.5 h |
| 3 | E4 f(T, phi_main) | Cheapest code; decides whether the pocket family can meet F59 and lean CO with one m; but predicted to fail N2O regardless, so it mostly confirms E1's limits; screen at m = +/-1 may settle it without a fit | screen 0.5 h, fit ~16 h, score 1.5 h |
| 4 | E5 volatility | Discriminates the property (P2) via knee position, fuels and pressure, but those tests are weak (fuel MDE ~50 %, pressure only hot) and B needs a source first; its sharp-knee prediction can be checked in the screen | screen 0.5 h, fit 12.5 h, score 1.5 h |
| ref | E1-lin and E1-sat re-run on the common base | required for equal footing (areafix, fork F1) | 12.5 + ~16 h, score 3 h |

**Total:** screens ~3 h; fits 4 x 12.5 h (E1-lin, E2, E3, E5) + 2 x ~16 h (E1-sat, E4) = ~82 h; scoring ~9 h on 2 workers.
About **94 h of queue (~4 days serial; ~2 days with two chains in parallel if workers allow)**, plus ~2.5-3 coder days and one
verifier day. Minimum decisive set: screens + E1-lin, E3, E2 fits + scoring = ~3 + 37.5 + 4.5 = **~45 h**.
If the screens kill E4 and E5, the total drops to that minimum.

## 6. Open decisions for the user
- F1 pilot channel base (section 1): recommend S_pilot separate.
- F2 E2 target: film (recommended, "late and cool", ties to the paper's CO-survival argument) vs core vs recirculation.
- F3 whether to fit tier 2 at all, or only if tier 1 ends with zero or two supported elements.
- F4 B for E5: which source (CRC 635 vapour pressures vs distillation-derived); E5 waits on it.
