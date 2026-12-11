# Why the calibration optimum keeps moving (D21 -> D27 -> restart)

**Direct answer.** The objective has two defects that compound. (a) A near-flat valley in (S0, S1, q): its curvature is about 0 in the unit box, so the data barely fix where the optimum sits along it. (b) Deterministic step jumps of +0.22 in J. These are not solver noise: one lean 589 K case flips its lean main bin M3 between the burning and extinguished branch. Nelder-Mead stops "converged" when its simplex is boxed in by these cliffs. The restart then slides further down the flat valley, toward q 6.4 and S0 toward its bound 0.5. This is a different mechanism from LNG (there: solver noise plus a flat valley plus an unconverged quadrature), but it is the same systemic outcome: J-based convergence was declared on a parameter set the data do not identify.

## 1. Optimiser behaviour [Verified unless tagged]
Script: `analyze_logs.py`. Inputs: `fit.log` of the D21 and D27 runs.
- **D21:** q crawled from 2.29 to 3.0, its upper bound, and J fell from 1.678 to 1.580. Over the last ~100 evaluations every coordinate moved less than 0.001 in the unit box.
- **D27 main fit:**
  - J went from 1.580 to 1.5527 as q went from 3 to 4.55. S0 stayed between 0.390 and 0.397 and L_e between 0.50 and 0.52.
  - Simplex at the stop (best 5 of the last 25 evaluations): per-coordinate spread ≤ 0.0015 in the unit box, J spread 8e-5. It met xatol = fatol = 1e-3, so the simplex genuinely collapsed.
- **D27 restart:** moved from (0.390, -0.00167, 4.55, 0.5025) to (0.490, -0.00221, 6.40, 0.510).
  - In unit-box coordinates the step is du = (+0.20, -0.054, +0.23, +0.004): a correlated move of S0 up, S1 down and q up.
  - Its last evaluations sit at S0 = 0.5, the bound. The restart simplex had not collapsed (q spread 0.11), so the restart did not converge.
- **Local quadratic fit** around the D27 main optimum: 101-115 evaluations; jump outliers dropped; rms 1e-4. Hessian eigenvalues in the unit box:
  - 1330: L_e, well identified.
  - 18-20: mostly S1.
  - 3.0-3.8: S0 and q mixed.
  - **-0.06 to -0.6: the direction (S0 +0.52, S1 -0.28, q +0.81).** A 0.1 step along it changes J by 3e-4 to 3e-3.
  - The restart step lies along this flat direction (cosine ≈ 0.99).
- **What the flat direction means physically:** S(T_fuel) = S0 + S1(T_fuel - 366). At 589 K the restart drives S to -0.003, which the code clips to 0 (`max(...,0)`, network.py:211). That collapses the three hot-fuel main bins into one: M1 = M2 = M3 = 1596 K for case 62 and 1720 K for case 471 in my runs.

## 2. Non-smoothness [Verified]
- **J quantum from the logs.** For pairs of evaluations closer than 3e-3 in the unit box, |dJ| is quantised:
  - 22-24 % of evaluations in tight clusters sit +0.221 ± 0.002 (some +0.111) above their neighbourhood median.
  - That is 302 such jump pairs in D27 and 1237 in D21.
  - Example: D27 evaluations 74 and 101 differ by |du| = 0.0018 but give J 1.5541 vs 1.7754.
- **Reproduced on 6 lean CAL cases** (`exp_jump.csv`; cases 62, 31, 21, 51, 15, 228; thetas of evaluations 74 and 101):
  - Only **case 62** changes (589 K fuel, phi 0.426). T_M3 goes from 1572 to 902 K, i.e. M3 extinguishes. EI_CO goes from 2.82 to 11.56 (×4.1) while EI_NOx changes only -1.1 %.
  - In residual terms, r_co goes from 1.86 to 8.17 (σ_fit 0.224). Δrho = 25.2, so ΔJ = 25.2/114 = **0.221**, exactly the logged quantum.
- **Same flip in 1D slices of case 62** (`exp_c62.csv`):
  - q slice: the switch lies between q 5.0 and 5.5 (CO 2.84 to 11.8).
  - S0 slice at q 4.55: the switch lies between S0 0.385 and 0.395.
  - Outside the switch, CO is smooth in q (+1.3 %/unit) and NOx falls about 1.6 %/unit.
- **Not solver noise.** Evaluations 74 and 101 rerun at final-stage tolerances (rtol 1e-9, atol 1e-15) give values identical to the fit-stage runs to the printed digits. It is a deterministic bistable-PSR branch choice: the Newton solve starts from the HP-equilibrium "burning" guess (network.py:360) and lands on either branch.
- The +0.111 quantum probably comes from a second, partial flip elsewhere. I have not identified it [Low].

## 3. Mechanism of the q drift
- **The lever is NOx at the 366 K level** (44 of the 57 cases), not CO.
  - From D21 to D27: Σrho_NOx 34.7 → 29.0 and Σrho_CO 145.4 → 148.0 [Verified].
  - Mean r_NOx at 366 K went from +0.51 to +0.28. At 589 K it went from -0.64 to -0.80 [Verified].
- **How q produces it.** More wall loss lowers NOx: about -12 % for case 21 and -13 % for case 471 over q 3 → 8, with T_sample falling 17-21 K (`exp_two.csv`). That reduces the 366 K over-prediction at the cost of the already under-predicted 589 K cases [Verified].
- **So q is a proxy.** It stands in for a missing NOx-lowering mechanism and for the T_fuel trend: 366 K is over-predicted and 589 K under-predicted. It is not a quench/CO proxy [Medium]. This is consistent with crn_stage_a.md 16.2(3): the adiabatic duct moves lean CO only 2 %.
- **Coolant bound.** cases.csv `cooling_water_heat_rejection_btu_s` equals flow × cp × (T_exit,dump - T_in). For cases 21, 62 and 471 that gives 93, 107 and 44 kW [Verified arithmetic], i.e. 6-15 % of thermal power.
- **Network wall loss, from the T_sample drop extrapolated to q = 0:**
  - case 21: about 11, 17 and 23 kW at q = 3, 4.55 and 6.4;
  - case 62: about 14, 22 and 32 kW [Medium, linear extrapolation, cp 1.2 kJ/kg K].
- The measured load is larger than the model's at q ≤ 6.4. But it includes the exhaust dump downstream of the probe, and the circuit plumbing (series vs parallel, three exit temperatures and one flow) is unknown. As things stand the coolant does **not** bound q from above [Medium]. A plumbing map would turn it into a prior.

## 4. LNG comparison
- **Same:** flat or unidentified directions with parameters at bounds (LNG: S at 0.8, h, tau_mix, tau_int), and J-based stops declaring progress while the parameters barely moved. Sources: LNG calibration.md 8.6a and 8.7, F32-F40.
- **Different:** LNG's roughness was finite-difference-amplified solver noise (~1e-4) plus an unconverged 7-node Gauss-Hermite quadrature (F13, F14). FAA's roughness is a deterministic O(0.2) ignition cliff. FAA uses only 3 Gauss-Hermite bins, so one flip moves 1/3 of the main fuel. That puts it in the same quadrature-coarseness family [Medium].
- **Lineage:** both use the same Gauss-Hermite idea. No code derivation is documented [Medium].
- **What LNG fixed:** a parameter-tolerance stop, damped Gauss-Newton/LM with priors, a panelled quadrature, fixing or priors on unidentified parameters, and profile likelihood.

## 5. Recommendations, ranked
1. **Before any fitted value is quoted:** report profile likelihoods, or a "set" along the flat direction, not point estimates. Mark q and S0 "at limit / unidentified" per calibration.md:235. The D27 restart point is not converged and touches S0 = 0.5. **Mandatory.**
2. **Remove the discontinuity:**
   - make main-bin ignition continuous (a probability or blend weight in T_M3), or solve both branches and take the stable or weighted one;
   - increase the main-bank bins, or use a panelled rule, so one flip is not 1/3 of the fuel;
   - smooth the `max(S, 0)` clip (softplus).
   **Mandatory before re-fitting.** Tightening tolerances does nothing: verified identical at 1e-9/1e-15.
3. **Reparameterise or fix the flat combination:** fit S at 366 K and S at 589 K (the U9-style set) and give q a prior or fixed value. Then decide whether the NOx T_fuel trend belongs to S1 or to a missing mechanism rather than to q.
4. **Optimiser and stopping:** parameter-tolerance plus a multi-start rule, or LM/Gauss-Newton on the residual vector (smooth only after item 2). Flag any vertex set that contains a +0.22 outlier as "cliff-bounded", not converged.
5. **Physical prior on q** from the coolant heat load once the circuit map is known. Currently it is weaker than needed [Medium].

## Compute used
37 single-case runs, 1-2 workers each, 10 cells: 12 for the jump pair, 15 for case 62 (q and S0 slices, final-tolerance repeats, restart point), and 10 for the q slice of cases 21 and 471. A first launch crash-looped (no `__main__` guard) and ran no cases. There were no full-objective evaluations.

## Process actions
- `kill 70903`: my own `exp.py` process, crash-looping its spawn pool because the script lacked a `__main__` guard. It was started by me.
- I touched no other process, including the LNG line search (PID 94696 and its children).
