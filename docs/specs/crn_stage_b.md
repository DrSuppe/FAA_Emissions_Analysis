# Spec: combustor reactor network, Stage B (modelling specialist draft, 2026-12-10; task T91, D31 = C)

Status: **forks decided by the user 2026-12-11 (D32): F1 = E1 two-mode main bank; F2 = 20-bar cases held out of the fit (pressure exponent is a prediction); F3 = linear f(T_fuel); F4 = smoothing and re-fit before the draft, E1 in the GT2027 draft only if the verifier passes it by 2026-12-18.** Phase 1 (smoothing, quadrature study) in coding. Nothing else implemented yet. Builds on `crn_stage_a.md` (network, sections 3, 11-16)
and `calibration.md` (2-4c). Problems addressed: F13, F14, D27-D31.

## 0. Summary
- **Smoothness:** an extinction-split quadrature. The main bank's Gaussian in phi is cut at the bank's extinction
  limit phi_ext, which is the turning point of the PSR S-curve. Above the cut, N_b nodes start on the burning
  branch; below it, one node starts on the extinguished branch. Panel weights are Gaussian CDF values, so they are
  smooth in theta. The max(S, 0) clip becomes a softplus.
- **Physics:** a two-mode main bank. A fuel-temperature-dependent fraction f(T_fm) of the main fuel burns in one
  near-stoichiometric bin D. The rest stays in the lean Gaussian bank. One new parameter, kappa_d.
- **Free set (5):** S_366, S_589, L_e, r_m, kappa_d. q is fixed at 2.0.
- **Fit:** bounded trust-region least squares with the Huber loss, 4 starts, a parameter-tolerance stop, a cliff
  check, an a-priori Jacobian rank check, and full profiles.

## 1. Smoothness of the objective

### 1.1 The defect [Verified, REPORT.md section 2]
- Each bin PSR is time-marched from the HP-equilibrium (burning) start (network.py:360 in REPORT's reference; the
  block in `build_network` that equilibrates each bin's inflow).
- When a lean node falls below the bank's extinction limit, it lands on the lower branch. Case 62 flips M3
  (1572 -> 902 K, EI_CO x4.1) over a unit-box step of 0.0018, a jump of +0.221 in J.
- With 3 Gauss-Hermite (GH) nodes the flipping node carries 1/6 of the main air. Solver tolerances do not change it.

### 1.2 Options considered
| Option | Continuity | Cost | Verdict |
|---|---|---|---|
| (a) More GH nodes (N = 9, 17), branch choice unchanged | Still a staircase. The step shrinks to the weight of the node near threshold: at z of about -1.7, N = 9 gives about 0.05-0.09 [Medium: GH weights], so jumps of about 0.03-0.07 in J | bank solve x3-6 | Fails a 0.01 criterion on its own; interim fallback only |
| (b) Blend the two branches by a logistic "ignition probability" | Smooth only if p reaches 0 before the upper branch disappears, which needs the distance to the turning point anyway | x2 bins | Reduces to (c) with extra fudge |
| (c) **Extinction-split quadrature** | Continuous by construction (1.3) | about x1.3-2 | **Recommended** |
| (d) Arc-length continuation of every bin | Exact | high, intrusive in Cantera | Rejected |

### 1.3 Recommended: extinction-split quadrature (main section; pilot sections when needed)
- **phi_ext per section and case:** the lowest bin phi at which an isolated PSR still has a burning solution. The
  PSR has the bank's residence time, fresh air at T3, fuel at T_f, and the bin's share of the R recycle. Found by
  bisection to 1e-4 in phi: about 12 PSR solves of 0.05-0.2 s each [Medium: cost estimate].
- **Recycle state, two passes:**
  - Pass 0 uses the HP equilibrium of the whole fresh stream. The code already computes this as y_eq / t_eq, and it
    is continuous in theta.
  - Pass 1 recomputes phi_ext with R's state from pass 0.
  - The acceptance test (6.1) measures any jump that remains. A third pass runs only if that test fails.
- **Panels:**
  - Standardised cut: z_ext = (phi_ext / phi_mean - 1) / S.
  - Burning panel, z > z_ext: N_b Gauss-Legendre nodes in probability space (default N_b = 5). Mass weight
    1 - Phi(z_ext). Every node is interior, so no node sits at the turning point, where T ~ sqrt(phi - phi_ext).
  - Extinguished panel: one node at the truncated-normal conditional mean, phi_mean (1 - S phi_n(z_ext) / Phi(z_ext)),
    with mass weight Phi(z_ext). Here Phi is the normal CDF and phi_n the normal PDF. This node starts from the
    non-reacting mixed inflow.
- **Why it is continuous:**
  - The weights are smooth in (S, phi_mean, phi_ext), and phi_ext moves smoothly with theta.
  - Each node's branch is fixed by its panel, so no node can change branch between neighbouring theta.
  - When z_ext < -4, the extinguished weight is below 3e-5. The node is kept with its tiny weight, never dropped,
    so no switch appears.
- **Conservation:** the weights go on air (ruling 13.2). Fuel is rescaled to the section total, as for the
  PHI_FLOOR path in `bank_bins`, and asserted to 1e-12.
- **Physical reading:** the extinguished panel is the extinguished-pocket fraction of the lean tail, i.e.
  intermittency. This is the standard Swithenbank et al. 1973 PSR-stability picture
  (doi:10.1016/S0082-0784(73)80059-1, in the bib; [High] that the S-curve framing is standard, the panel
  construction is ours).
- **Fallback if the 2-pass phi_ext still jumps:** GH with N = 17 plus a cliff flag. This is honest but slower and
  only reduces the step.

### 1.4 The max(S, 0) clip (network.py:211)
- Replace it with S_eff = eps * log1p(exp(S / eps)), eps = 0.01, written in the overflow-safe form.
- Key `s_floor: {kind: hard | softplus}`. Default `hard` keeps Stage A bit-identical.
- Same treatment for f(T) (section 2), with an exact zero at kappa_d = 0.

### 1.5 Quadrature resolution study (before any fit)
- Schemes: legacy GH with N = 3, 5, 9, 17, and the split scheme with N_b = 3, 5, 9, 17.
- Cases: the 6 T90 lean CAL cases (62, 31, 21, 51, 15, 228).
- Parameter points: 2 (the D21 theta, and the same with S_589 = 0.05).
- Size: 96 single-case runs, about 10 min on 8 workers [Medium: 4-6 s per case measured today at 10 cells].
- Criterion: |ln EI(N) - ln EI(17)| <= 0.025 for NOx and <= 0.05 for CO, i.e. half the replicate floors of
  0.05 / 0.10. The smallest passing N_b becomes the default.

### 1.6 Architect ruling after the phase-1 verifier (2026-12-11): branch selection by continuation

The phase-1 verifier (FAIL; docs/analysis/stageb_phase1_verifier_2026-12-11/) found that the case-62 jump survives the
extinction split (EI_CO 2.82 -> 9.06 between S0 0.3895 and 0.390, dJ 0.183) because the steady state the network finds
depends on the transient start: the march starts R at the fresh-stream equilibrium (1420 K, not its steady 2230 K), the
lean node blows out within 3-4 ms and never reignites, although a burning steady solution exists (isolated PSR with the
real steady inflow: 1571 K). The jump in Stage A was therefore partly a solution-path artefact, not only physics.

Ruling (physical basis: the combustor is lit and runs on the upper branch of the S-curve; a node extinguishes only when
no burning steady solution exists, i.e. beyond its turning point; hysteresis selects the burning branch):
1. Continuation start: pass 1 (and every later pass) starts R at its pass-0 steady state (r_state) and every main-bank
   node that lies above the extinction cut at its burning state (pass-0 state, or the isolated-PSR burning state at its
   own inflow); nodes below the cut start from the non-reacting inflow. A node started burning that still extinguishes
   in the coupled solve is flagged (counter in the run record) and is a test failure in the phase-1 suite.
2. The extinction limit phi_ext is computed with the converged R state (pass >= 1) and interpolated between the last
   two bisection brackets (linear in the residual), so it is continuous in theta (verifier finding 5).
3. Passes: iterate R state and phi_ext until phi_ext changes by < 1e-3 (expected 2 passes); warm starts make each pass
   cheaper than the cold rebuild.
4. Spec test 3 as written: a network S0 scan of case 62 (12 points across the former jump) with |d ln EI_CO| per 2e-3
   unit-box step below the acceptance threshold; plus the N-resolution study re-run (N = 5, 9, 17) on the 6 cases, which
   must now converge (EI_CO change < 5 % from 9 to 17 nodes).
5. The W_EXT_FLOOR = 1e-8 mass floor is accepted (verifier: affine, weights sum to 1, bias about 1e-5 g/kg).

## 2. Physics for the fuel-temperature response

### 2.1 What the evidence constrains
- **Main circuit:** McDonald's main-only heating gives +5.5 g/kg against +4.9 g/kg with all circuits heated, so
  the main circuit carries the effect (`mcdonald_prior_work.md` 1b; unpublished manuscript, D15).
- **Spray:** spray penetration falls and evaporation speeds up as the fuel approaches its boiling point. Above about
  450 K the soot pockets vanish, attributed to rapid boiling. LII and the main-flame wings move downstream and inward
  (Murdock GT2026, doi:10.1115/1.4072536, Conclusion and p. 8; Philo 2023, doi:10.1016/j.fuel.2023.129142, via
  Murdock). Philo 2023 reports IRZ size insensitive to fuel temperature [Read, `comrad_flowfield_inputs.md`].
- **Fuel differences:** the slope is fuel-dependent. Jet A 0.042, HEFA 0.024, GS190 0.026 g/kg/K (F13).
  - HEFA has the LOWER mean boiling point (467.5 vs 493.1 K, Murdock Table 1). A volatility scaling therefore
    predicts the wrong fuel order.
  - Jet A's 240 K viscosity is 4.9x HEFA's (5.87 vs 1.195 mm2/s, same table). That favours atomisation and
    penetration as the fuel-specific scale [Low: inference].
- **Pilot unmixedness is already tested and fails:** the global S law acts on the pilot banks too, since
  `solve_mass_flows` applies S per section. The fitted S1 drops S from about 0.40 to about 0.02 across the levels,
  yet the model slope is 8 % of the measured one (F13) [Medium].
- **Soot radiation is too small (computed):**
  - Formula: q = 4 sigma a_P T^4 with a_P = 1862 f_v T.
  - The constant 1862 is a commonly used soot Planck-mean constant, [Low: recalled].
  - Inputs: f_v = 1 ppm, T = 2000 K, 0.05 L of sooting volume.
  - Result: about 0.7 kW against about 200 kW of pilot heat release.
  - HEFA and GS190, which are nearly soot-free, still show half the slope. **Dropped.**

### 2.2 Candidates
| | Element | Form (new params) | NOx T_f slope | Pressure exponent n | Lean CO T_f trend | Falsified by |
|---|---|---|---|---|---|---|
| **E1** | Two-mode main bank: fraction f of the main fuel burns in a near-stoichiometric bin D (phi_D = 1.0) | f = kappa_d * softplus_5K(T_fm - 366 K); 1 param | + (test 2.3: +31-34 % NOx at f = 0.2) | about unchanged in the test (0.40 -> 0.37); a stoichiometric PSR has n 0.14-0.30 (2.3) | sign open [Low]: the leaner remainder lowers main ignition (CO up), hot D products via R lower it | HEFA/GS190 slopes predicted >= 1.5x measured (the element is fuel-agnostic); no slope in pilot-only NOx vs T_f is REQUIRED; OH* or PLIF showing no inward shift where NOx rises (D30) |
| E2 | r_m(T_f) or flame-zone fraction (T_f) | linear, 1 param | + (r_m is the top Morris NOx lever, F12) | unchanged (same PSR zones) | weak | Philo 2023: IRZ size insensitive to T_f [Read]; the T86 per-level fit |
| E3 | Pilot premixedness (S_pilot(T_f)) | 1 param | about 0 (2.1) | - | - | already failing (F13) |
| E4 | Flash/superheat fraction p_v(T_f)/P4 | 1 param + vapour-pressure curve | + at 10 bar, smaller at 20 bar | **lowers** n at 589 K (wrong direction) | - | n; p_v of Jet A not in the repo [Low] |

**Recommendation: E1. Fallback: E2** (already scheduled as the T86 per-level fit, which is its cheapest test).

E1 is the network form of McDonald's conclusion: spray-pattern change, thermal NO in the hottest regions. It is
also consistent with the inward and upstream movement of the reaction zones toward the IRZ shear layer.

### 2.3 Design check run today (scratch, `/tmp/crnb/exp_b.py`, `psr.py`; 10 network runs, D21 theta (0.40, -0.0017, 3.0, 0.52), 10 cells)
- **Emulation of E1:** 20 % of the main fuel plus its stoichiometric air was moved into the pilot circuits through
  the `a_pilot` override. [Medium: the pilot volume gives D a pilot residence time, longer than E1's main-bank
  residence time.]

| Case | Condition | NOx base -> f 0.2 [g/kg] | CO base -> f 0.2 |
|---|---|---|---|
| 244 | 366 K, 9.6 bar, phi 0.47 | 13.70 -> 18.08 (+32 %) | 5.86 -> 26.2 |
| 245 | 583 K, 9.5 bar, phi 0.47 | 17.62 -> 23.38 (+33 %) | 1.88 -> 5.65 |
| 49 | 568 K, 9.1 bar, phi 0.47 | 18.36 -> 24.60 (+34 %) | 2.22 -> 6.15 |
| 63 | 585 K, 19.6 bar, phi 0.47 | 24.87 -> 32.59 (+31 %) | 1.12 -> 1.34 |
| 62 | 589 K lean, phi 0.43 | 21.5 -> 31.4 (+46 %) | 11.3 -> 3.5 |

- **NOx:** E1 moves NOx in the right direction and by the right order of magnitude.
  - The measured rise from 366 to 589 K is about +56 % beyond the model's own slope (F13: 0.042 g/kg/K x 223 K on
    about 15 g/kg).
  - Matching it needs a change in f of about 0.35 at pilot residence time. Main-bank residence time is shorter:
    the stoichiometric PSR makes 1496 ppm NO at 0.7 ms against 2179 ppm at 2 ms (below). That raises the
    requirement to about 0.5, i.e. kappa_d of about 1.5-2.3e-3 per K [Medium].
  - If the fit needs f(589 K) > 0.6, E1 is physically implausible and the fallback takes over. This is a stated
    falsifier.
- **Pressure exponent:** model n from the pair 63/49 is 0.40 at f 0 and 0.37 at f 0.2. E1 does **not** fix n.
- **Isolated adiabatic PSR (skeletal mechanism, T3 757 K):** these are kinetic, not equilibrium, values
  (NO/NO_eq 0.13-0.53).

| Mixture | NO at 0.2 / 0.7 / 2 ms [ppm, 10 bar] | n_NO (10 -> 20 bar) |
|---|---|---|
| phi 1.0 | 976 / 1496 / 2179 | 0.14-0.17 |
| phi 0.9 | 747 / 1345 / 2205 | 0.26-0.30 |
| phi 0.9, undiluted post-flame gas | - | 0.41 at 1 ms, falling to 0.27 at 4 ms |

- **What the PSR numbers imply:** n of about 0.57 (F10) is reached only by post-flame thermal NO in hot,
  moderately lean gas with a finite residence time before dilution. Correa 1993 (doi:10.1080/00102209208947221,
  Fig. 18) gives the same argument. Stage A's volumeless mixer X removes that residence time, and it is also the
  cause of the pilot-only CO error (ruling 13.4).
- **So n belongs to element E5, a finite-rate quench mixer (T44):** flame-zone products entrain the lean products
  over a length L_q, with the same exponential law as the film. That is follow-up work (section 8), not part of E1.
- **CO:** the CO responses above are dominated by bistable main bins (the case-62 flip), so no CO sign is claimed
  until the smoothing lands [Low].

### 2.4 E1 definition (for the coder)
- **Scope:** main section only. Only when main fuel > 0 and kappa_d > 0.
- **Bin D:**
  - Fuel f * m_fuel,main at T_fm.
  - Air f * m_fuel,main / (phi_D FAR_st), taken from the main section air.
  - Volume share by fresh flow (the existing convention), so D has the main bank's residence time.
  - Recycle exactly as for a main bin: r_m of its outflow goes to R, and it receives its share of r_back_main.
  - Wall area by volume.
- **The rest:** the Gaussian/split bank at phi_rest = (1 - f) m_fuel / ((air_main - air_D) FAR_st).
- **Shape choices:**
  - phi_D = 1.0: the stoichiometric surface of a non-premixed pocket [Guess]. A sensitivity run at 0.85 and 0.9 is
    reported.
  - T_ref = 366 K: the coldest CAL level. The baseline near-stoichiometric burning is absorbed by r_m and S. Cases
    below 366 K get f of about 0.
  - Linear in T_f: the measured Jet A slope is linear and equal at lean and nominal phi (A_mechanisms 1.1). The
    478 K level (H-T) tests the linear shape against saturation.
- **Literature [Low: recalled; verify from the PDF before citing]:** Rizk & Mongia 1993 (doi:10.1115/1.2906750)
  carry an evaporation time in their NOx correlation, i.e. faster evaporation leads to more NOx.

### 2.5 Saturating share (D39)
Config `defaults.e1_shape: linear | saturating` (default `linear`, the 2.4 form, unchanged). For `saturating` the share of the main fuel in bin D is
f(T_fuel) = f_max (1 - exp(-sp(T_fuel - 366 K) / tau_d)), with sp(x) = eps ln(1 + exp(x/eps)), eps = 5 K (the same softplus at the threshold as 2.4),
so f is 0 below 366 K, rises with initial slope f_max/tau_d and plateaus at f_max. Free parameters (kind `free`): `f_max` (0 to 0.6) and `tau_d` (20 to 600 K);
kappa_d is used by the linear form only, f_max and tau_d by the saturating form only. Cap f <= 1 and the 2.3 report keys (`e1_f_589K`, `e1_falsified`) follow the active shape.
Implementation: `stoich_fraction` in `model/network.py`. Motivation: the measured knee near 450 K (F29); the 478 K level tests the linear shape against saturation (2.4).

### 2.6 Separate pilot unmixedness (D39)
Config `defaults.pilot_unmixedness: shared | separate` (default `shared`: one S law for all sections, as before). For `separate`, S of `pilot_primary` and
`pilot_secondary` is the constant free parameter `S_pilot` (0.02 to 0.6, `FreeParameters.S_pilot`, no T_fuel dependence, used raw, i.e. without the softplus floor, which is negligible above 0.02),
while the main section keeps S = softplus_floor(S0 + S1 (T_fuel - t_ref)) with S0 = S_366, S1 from S_589. Purpose: test the reviewer's point that part of the modelled NOx
rise rides on the shared law narrowing the pilot distribution as T_fuel rises. Implementation: `solve_mass_flows` in `model/network.py`, after the S law.

## 3. Parameterisation and identifiability
- **Free set (5):**
  - S_366 and S_589, both in [0.02, 0.6]. S is fitted at the two fuel-temperature levels directly; the mapping
    layer sets S0 = S_366 and S1 = (S_589 - S_366) / 223 K, so the network keeps its S law. This removes the
    (S0, S1) correlation of F14.
  - L_e in [0.1, 2] m.
  - r_m in [0, 0.3]: the top Morris NOx lever, which sets the NOx level.
  - kappa_d in [0, 3e-3] per K: sets the NOx T_f slope.
  - Each parameter has its own observable signature: NOx level (r_m), NOx T_f slope (kappa_d), NOx phi-slope and
    main ignition (S_366, S_589), CO level (L_e).
- **Fixed:**
  - q = 2.0. The reasoning:
    - Dittus-Boelter in the window duct gives h of about 166 W/m2K, i.e. q of about 1.7. Inputs: Dh 0.117 m,
      G of about 43 kg/m2s, Re of about 9e4; mu 5.5e-5 and k 0.105 at 1700 K, [Medium: recalled properties].
    - Gas radiation adds an equivalent of about 85 W/m2K (emissivity about 0.2) [Low].
    - The nitrogen film shields the walls.
    - q mainly moves T_sample (Morris mu* 10.1 vs 0.07 on NOx, F12), and the coolant load does not bound it (F14).
  - Sensitivity runs at q = 1 and 4 are reported.
  - The coolant heat fraction is flat in T_f within a day (computed today: dq/d100 K = +0.0006, +0.0014, -0.0019 on
    the three cleanest Jet A days; median heat fraction 0.089). There is no T_f-dependent loss in the data, so q
    cannot carry the T_f effect.
  - Also fixed: r_p 0.5, r_back_main 0.5, flame-zone fraction 0.4 (kept as the 6th column in the rank check),
    a_pilot from the sheet, phi_D 1.0.
- **A-priori check (before the fit, about 6 CAL evaluations):**
  - Compute the scaled residual Jacobian at the start point by forward differences, unit-box step 1e-2, at fit
    tolerances, then its SVD.
  - Pass: condition number < 100, and the Brun et al. 2001 collinearity index < 15 (Water Resour. Res. 37:1015,
    doi:10.1029/2000WR900350 [unverified; not in the bib]).
  - Report the weakest singular vector. If it fails, fix the weakest parameter and report its sensitivity band.
  - Repeat the check at the optimum.

## 4. Fit procedure
- **Optimiser:** `scipy.optimize.least_squares(method='trf', loss='huber', f_scale=delta)` on the residual vector.
  - delta = 2 is the calibration.md 2c Huber loss.
  - Equivalence [Verified by algebra]: f_scale^2 (2 sqrt(z) - 1) with z = (r / delta)^2 equals 2 delta |r| - delta^2,
    and delta^2 z = r^2 inside delta. So J is unchanged.
  - Bounds come from the unit box; diff_step 1e-2. That step is 100x the cliff scale and 1e4x the solver noise of
    about 1e-4 (the LNG lesson).
  - Valid only after section 1 passes. Nelder-Mead stays available.
- **Stop:**
  - Every parameter step < 0.1 sigma_theta. sigma_theta comes from the Gauss-Newton covariance (J^T W J)^-1 at
    the iterate, with the robust weights.
  - Plus a gradient-norm check.
  - Maximum 60 iterations.
- **Multi-start:** 4 starts.
  - Two are the D21 theta mapped, with kappa_d = 0 and kappa_d = 1.5e-3.
  - Two are Latin-hypercube points.
  - Converged only if all 4 agree within 0.1 sigma_theta in every parameter and within 0.005 in J. Otherwise the
    report says "multimodal" and lists the modes.
- **Cliff flag:** at the stop, evaluate +/- 2e-3 (unit box) in each coordinate. If |dJ| > 0.01, record
  `cliff_bounded: true` and do not quote the point.
- **Profiles:** full (re-optimised) profiles, 7 points per parameter, warm-started, about 10-15 evaluations each.
  The band is J <= J_min + 1 (unchanged convention). A band at a range limit is reported as "at the limit" (D5).
- **Validation, none of it fitted:**
  - The hold-outs as now (H-T, H-ERA, H-LEAN, HEFA, GS190, H-PO).
  - The measured Jet A NOx T_f slope at phi 0.47-0.51 (F13 regression).
  - The HEFA and GS190 slopes (pure predictions: CAL is Jet A only).
  - The pressure exponent n on the 8 F10 matched pairs (with fork F2).
  - The lean CO T_f slope on H-LEAN.
  - The T65 variants re-run at the new theta (T85).
  - Pilot-only NOx vs T_f: E1 predicts no D contribution there.

## 5. Interfaces and invariants (coder)
- **Network config** (`network_config.py`, `configs/crn_stage_b.yaml`, new; `crn_stage_a.yaml` untouched):
  - `defaults.quadrature: {scheme: gauss_hermite | extinction_split, n_burning: 5, phi_ext_tol: 1.0e-4, passes: 2, sections: [main]}`
  - `defaults.s_floor: {kind: hard | softplus, eps: 0.01}`
  - `defaults.stoich_main: {enabled: false, phi_d: 1.0, t_ref_k: 366.0, eps_k: 5.0}`
  - `FreeParameters.kappa_d` (default 0.0)
- **Calibration config** (`configs/calibration_b1.yaml`, `calibration_b2.yaml`):
  - `free` entries of `kind: s_level` (S_366, S_589), `kind: free` (L_e, kappa_d) and `kind: override` (r_m).
  - `fixed: {q: 2.0}`.
  - `optimizer: {kind: least_squares | nelder_mead, xtol_sigma: 0.1, starts: 4, diff_step: 1e-2, cliff: {delta: 2e-3, dj_max: 0.01}}`
  - `identifiability: {jacobian_check: true, cond_max: 100}`
  - optional `holdout_pressure: true` (F2).
- **Files changed:**
  - `model/network.py`: `bank_bins` split scheme, `extinction_limit()`, bin D in `solve_mass_flows`, branch-specific
    initial states in `build_network`, softplus.
  - `model/network_config.py`.
  - `calibration/` theta mapping, plus a new `lsq_fit.py`.
  - `scripts/run_calibration.py` stage `jacobian`.
  - `scripts/quadrature_study.py` (new).
- **Invariants:**
  - With all new keys at their defaults, every Stage A output is bit-identical. Regression on 3 stored cases at
    10 cells, plus today's toy-table objective.
  - Section fuel and air totals hold to 1e-12. Network mass, O and N closure hold to Stage A tolerances.
  - f = 0 exactly at kappa_d = 0, and for pilot-only cases.
  - Extinguished-panel weight in [0, 1]; node phi strictly inside its panel.
- **Tests:**
  1. Bit-identity (above).
  2. Conservation with D and panels.
  3. Continuity: synthetic lean case, 41-step S scan across the lowest node's extinction. Max |d ln EI_CO| between
     neighbours <= 3x the median step.
  4. phi_ext falls with T3 and with tau (monotonicity).
  5. Softplus forms, plus the zero at kappa_d = 0.
  6. Least-squares Huber equals calibration 2c's J on the toy table.
  7. Toy fits: the smooth one recovers theta within 0.1 sigma, and a step function triggers `cliff_bounded`.
  8. Mapping: S_366 / S_589 give the right S0 / S1.

## 6. Acceptance (numbers)
1. **J steps:** on 21-point slices (+/- 0.02 unit box) through the start point in each free coordinate, on the full
   CAL set, max |dJ| between neighbours <= 0.01. That is 4.5 % of the observed 0.221 quantum, and one case's rho
   changing by <= 1.1. On the 6 study cases, per-case |d ln EI_CO| <= 0.02 per 2e-3 step.
2. **Quadrature:** the chosen N_b meets 1.5 on all 6 cases.
3. **Identifiability:** condition number < 100 at the start and at the optimum.
4. **Convergence:** 4 starts agree within 0.1 sigma_theta and 0.005 in J; no `cliff_bounded`. Every free parameter
   has a profile band inside its range, or is reported as at the limit.
5. **NOx T_f slope (Jet A, phi 0.47-0.51):** model >= 60 % of the measured 0.0419 g/kg/K, i.e. >= 0.025, against
   8 % now. H-T (478 K) NOx median model/measured in [0.85, 1.15].
6. **Pressure exponent:**
   - B1 (E1 alone): model n on the 8 F10 pairs >= 0.30 (no regression from 0.33) and reported.
   - B2 (with E5): 0.57 +/- 0.10. The ±0.10 is F10's realistic uncertainty.
7. **Hold-outs and CO:**
   - CAL NOx stays 100 % inside a factor 2.
   - CAL CO stays >= 89 % inside a factor 2.
   - The lean CO T_f slope sign on H-LEAN is reported (target negative, measured -0.42 per 100 K).
   - T65 is re-read under rule (c) at the new theta.
8. **Fuel dependence:** predicted HEFA and GS190 slopes are reported against the measured 0.024 and 0.026. A
   prediction > 1.5x measured triggers fork F3.

## 7. Forks for the user
- **F1 Element.** (a) E1 two-mode main bank; (b) E2 T_f-dependent r_m / flame-zone fraction; (c) both.
  Recommendation: (a). It is the only candidate tied to the measured spray changes and to the main-circuit
  attribution, and (b) is tested anyway by T86.
- **F2 Pressure cases.** (a) Move the 20 bar Jet A cases out of CAL into H-P, so n is a true prediction (CAL loses
  about 9 cases); (b) keep them in CAL. Recommendation: (a). A fitted n cannot support the paper's pressure claim.
- **F3 Shape of f(T_f).** (a) Linear and fuel-agnostic, 1 parameter; (b) tied to a fuel property: viscosity or an
  atomisation (SMD) scale per fuel from the D7 certificates, still 1 parameter. Recommendation: (a) first, with the
  HEFA/GS190 prediction as the test, and (b) only if the test fails. A volatility (boiling-point) scaling is ruled
  out by the fuel order (2.1).
- **F4 Scope before 12-21.** (a) B1 only in the draft: smoothing, the reparameterisation, q fixed, the new fitter
  and a re-fit without E1 (kappa_d = 0); (b) B1 plus E1 in the draft. Recommendation: (a), with E1 run in
  parallel. E1 enters the draft as a "hypothesis test" paragraph only if the verifier passes it by 12-18.

## 8. Effort, compute, order of work
| Step | Content | Coder | Compute | Target |
|---|---|---|---|---|
| B1a | softplus; S at two levels; q fixed; extinction-split quadrature; tests 1-5, 8 | 1.5-2 d | study 96 runs (10 min) | 12-13 |
| B1b | least-squares fitter, multi-start, cliff flag, Jacobian stage; tests 6-7 | 1 d | Jacobian about 6 evaluations (5-10 min) | 12-14 |
| B1 fit | free S_366, S_589, L_e, r_m (kappa_d = 0); 4 starts plus profiles | - | about 4 x 80 + 4 x 7 x 12 evaluations at about 40-80 s each [Medium: 4-6 s per case x 57 cases / 8 workers, x1.5 for panels], i.e. 8-14 h, one night | 12-15 |
| E1 | bin D, kappa_d; test 2; then a 5-parameter fit | 0.5-1 d | one night | 12-17 |
| Verifier | spec-adversarial review plus recomputation; codex-review | 0.5-1 d | - | 12-18 |
| Follow-up | E5 quench mixer (T44, for n and pilot-only CO); F3(b); PIV-based r_m (T69); per-level fits (T86) on the B1/E1 model | journal | - | 2027 |

- **Total effort:** 3.5-5 coder days and 1 verifier day before 12-18, plus two overnight runs.
- **Do not change:** the U9 and T86 configs keep their semantics. They should be re-run on the B1 model, not on the
  Stage A staircase.

## 9. Phase 2 implementation notes (coder, 2026-12-11)
- **Mapping:** `kind: s_level` entries S_366, S_589 in `calibration/params.py`: S0 = S_366, S1 = (S_589 - S_366) / 223 K (inverse `s0_s1_to_s_levels`). Both names must be present; S0/S1 may not also be free.
- **Fitter:** `calibration/lsq_fit.py`. `scipy.optimize.least_squares(method='trf', loss='huber', f_scale=delta)` on (r_nox, r_co) per CAL case; J = mean huber_rho = 2 cost / n_residuals. Jacobian passed as a callable (forward differences, unit-box step 1e-2, backward at an upper bound), so scipy asks for it at the accepted iterates, where the stop is tested: every step < 0.1 sigma_i, sigma from (J^T W J)^-1 with Huber weights min(1, delta/|r|). Cap 60 iterations. Cliff check (+/- 2e-3 per coordinate, |dJ| > 0.01) at the best end point only. fit.log lines carry ` start=<k>`.
- **Starts:** `optimizer.starts: {explicit, lhs, seed}`. Without kappa_d the spec's two D21 starts (kappa 0 and 1.5e-3) coincide, so the config has one D21 start plus 3 LHS points.
- **Identify stage:** `run_calibration.py --stage identify` writes identify.json (SVD, condition number, weakest singular vector, Brun collinearity index, the flame-zone fraction as an extra 6th column in `extended`). The gate is the condition number of the free set; the chain script stops if it is >= cond_max.
- **Hold-out:** `holdout_pressure: true` moves CAL cases with P4 > 15 bar to the set H-P20.
- **Network:** a pass that follows a failed pass is restarted cold (r_state None, no warm bins); `closure["recovered_after_failure"]` records it.
- **Configs:** `configs/calibration_stageb.yaml`, `configs/crn_stage_b.yaml` (the Stage A network plus quadrature extinction_split N_b = 5 and softplus S). kappa_d is not in the config: E1 is not implemented.

## 10. Phase 3 implementation notes (coder, 2026-12-11): E1 two-mode main bank
- **Keys:** `defaults.stoich_main: {enabled, phi_d 1.0, t_ref_k 366, eps_k 5}` (off by default; on in `crn_stage_b.yaml`, inert at kappa_d = 0); `FreeParameters.kappa_d` (default 0). `ParamSet`: kappa_d is an optional `kind: free` field, so phase-2 configs map unchanged (kappa_d = 0). `configs/calibration_stageb_e1.yaml` = stageb plus kappa_d in [0, 3e-3], starts: D21 at kappa_d 0 and 1.5e-3 plus 2 LHS.
- **Network:** f = kappa_d softplus_5K(T_fuel_main - 366 K) (`network.stoich_fraction`), cap f <= 1 only. Bin D (fuel f m_fuel, air f m_fuel/(phi_D FAR_st), branch burning, `stoich: True`) is appended after the extinguished bin of the main section; the rest is the extinction-split bank at phi_rest. Volume, recycle and wall share follow the fresh-flow convention. Section fuel and air totals unchanged (1e-12).
- **Falsifier:** `network.e1_falsified` (f(589 K) > 0.6, i.e. kappa_d > 2.69e-3). With E1 active the closure dict carries `e1_f_main`, `e1_f_589K`, `e1_falsified`; nothing is clipped. Note the spec box upper bound 3e-3 lies inside the falsified zone.
- **Design check (10 cells, D21 theta, q 2, N_b 3):** see the coder report; kappa_d 1.0e-3 / 2.0e-3 give model slopes 0.030 / 0.044 g/kg/K between cases 30 and 245 against 0.042 measured.
