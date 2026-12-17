# D44 quorum A, theorist 2: minimal spray and mixing models for the fuel-temperature NOx rise (2026-12-17)

Script: `quorumA_spray_model.py` (same folder; arithmetic, one Cantera equilibrium per phi, two small least-squares fits on the
60 sweep-day cases; no network runs). Outputs: `quorumA_spray_props.csv`, `_levers.csv`, `_fits.csv`, `_jointfit.csv`.
Every recalled constant is tagged [unverified]. Numbers marked [computed] come from the script.

> **Revision 2026-12-17 (after review).** Corrections from the Codex review (`docs/paper_sections/program_review_2026-12-17_codex.md`,
> sec. 4, "Spray size estimate 1/2" and "Two further errors affect R1"); script and CSVs rerun:
> 1. **Vaporised fraction.** f now integrates the partial mass loss 1 - max(1 - K tau/D^2, 0)^(3/2) over the initial
>    Rosin-Rammler mass distribution. The old f = Q(sqrt(K tau)) counted only drops fully evaporated by tau. At q = 2.5 the old
>    clock for 0.43 gives 0.81 [computed, matches Codex]. Sec. 3 (f(T), fitted regime, clock) is recomputed with the correct
>    integral, which is also now the link function of the fits (the probit fits are kept as a comparison).
> 2. **R1 residence penalty.** tau ~ 1/U_A shortens the flame-zone clock as U_A rises, so d ln(tau/t_v)/d ln U_A = 1.18,
>    not the 2.18 implicitly used. Temperature-equivalent sensitivities are divided by 1.18: +10 % U_A equals 19 / 35 / 12 K
>    of heating (atomisation / evaporation / both), not 35 / 65 K (sec. 6).
> 3. **Size estimates rest on restrictive attribution.** Estimate 1 (Zeldovich) gives the whole NOx increment to the displaced
>    fraction; estimate 2 (CO/NO elasticity) needs a = e0 = 0, i.e. all of the NOx *level*, not just its change, from f. With
>    the pilot NO share as floor (0.63-0.85), estimate 2 gives f = 0.10-0.21 instead of 0.42 (sec. 4). The two estimates are
>    not independent, and only the first uses equilibrium O.
> 4. **Units.** "EI_NO" from the Zeldovich estimate is NO2-equivalent (46 g/mol, as in the reduction code); relabelled.
> 5. **Scope of R1.** R1 tests a quantitative prediction. It does not uniquely identify the lever: airflow, spray slip,
>    convection, pilot loading and residence covary with U_A.

**Bottom line.** One variable explains the NOx rise, the CO fall and the NO2/NOx fall together: the fraction f of main fuel that is
vapour while it is still in the hot flame zone near the injector. That vapour burns in unmixed, near-stoichiometric plumes at the
shear layer with hot pilot and recirculated gas. The rest finishes evaporating downstream, in film-diluted cooler gas, and makes CO
and NO2. Heating the fuel raises f. Two size estimates bracket Delta f over 366 -> 589 K at about 0.13-0.33 of the main fuel, but they
are not independent and both rest on restrictive attribution (rev. 2026-12-17): Zeldovich at phi 1 for 1 ms gives 0.17 if f carries
the whole increment (0.13-0.15 after a 15-25 % pilot share); the CO/NO endpoint ratios give 0.20-0.21 with no floor and 0.28-0.34
with the pilot NO share (0.63-0.85) as floor [computed, Low-Medium].
- **The key assumption is the donor pool.** Fuel that is not vaporised early burns late and cool, not lean-premixed. The classic
  prevaporisation picture (early vapour premixes lean, late droplets burn near-stoichiometric) has the wrong sign: heating would then
  *lower* NOx.
- **The 1/T shape does not fix the property lever.** Standard airblast atomisation (dominated by surface tension) and d2-law
  evaporation with preheat both give a lever that is convex in 1/T. Mapped through a saturating burning fraction, every lever fits
  NOx and CO equally well (RMS 0.153-0.158 g/kg with the corrected spray link). That sharpens F51: the shape fixes the *regime* (f mid-range and saturating), not
  the lever.
- **The pure preheat lever is the weakest candidate.** It kinks at the droplet wet-bulb temperature, 514-577 K at 1 MPa, which is
  100+ K above the observed 400-450 K transition.
- **The one measurement:** NOx and CO against atomising-air velocity (liner dP) at fixed fuel temperature, at 366 and 589 K. It
  tests a quantitative prediction of the lever's size in t_v units and its sign tests the regime. It does not uniquely identify
  the lever, because airflow, slip, convection, pilot loading and residence covary with U_A (rev. 2026-12-17).

## 0. Operating point used [computed from data/processed/cases.csv, Jet A band, 89 cases]
P4 0.99 MPa, T3 758 K, air 0.590 kg/s, liner dP/P 3.3 %, main fuel 0.0142 kg/s (70 % of fuel), pilot air share 0.1362 (paper).
- rho_A = P/(R T3) = 4.54 kg/m3.
- Atomising-air velocity U_A = (2 dP/rho_A)^0.5 = 120 m/s. This assumes the full liner dP acts at the main swirler [Medium].
- Main air-to-liquid ratio ALR = 36. Main fuel dP_L = 0.6 bar (F-rows, spray plenum D1), so the main circuit is airblast.

Jet A properties:
- rho_L = 813.6 - 0.70 (T - 288) kg/m3 (COA [Verified], slope [Medium]).
- nu from the t170 Walther curve, with nu(-20 C) 5.87 mm2/s (COA) and nu(40 C) 1.3 [unverified]. Andrade variant through the same two points.
- sigma = 25.5 mN/m x ((T_c - T)/(T_c - 293))^1.2, with T_c = 680 K. Pseudo-critical T, sigma(20 C) and the exponent are all
  [unverified]. No Jet A sigma is on record; GS190 26 mN/m at 20 C is the only measured value.
- Clausius-Clapeyron p_v through T50 = 493.5 K at 1 atm (COA [Verified]), with h_v 275 kJ/kg [Medium, t115] and M 0.160 kg/mol
  [unverified]. This gives B_cc = h_v M/R = 5292 K and a T50 saturation temperature at 1 MPa of 626 K.

## 1. Model (a): evaporation-limited (d2 law with preheat)
**Symbols.** D0 initial diameter, K evaporation constant, k_g and c_pg gas conductivity and heat capacity (1/3-rule reference
state), c_pl liquid heat capacity, T_s droplet surface (wet-bulb) temperature, T_0 = T_fuel.

**Equations.**
- d2 law (Godsave/Spalding [High, textbook]): D^2(t) = D0^2 - K t, with lifetime t_v = D0^2/K.
- Evaporation constant: K = 8 k_g ln(1 + B)/(rho_L c_pg).
- Wet-bulb T_s from B_M = B_T. Spalding mass transfer number B_M = Y_s/(1 - Y_s), with Y_s set by p_v(T_s)/P. Thermal number
  B_T = c_pg (T_inf - T_s)/h_v.
- The fuel temperature enters only through the heat-up term of the effective transfer number (Lefebvre and Ballal 2010,
  evaporation chapter, form [unverified]): B = c_pg (T_inf - T_s) / [h_v + c_pl (T_s - T_0)].

**Numbers [computed].**
- Wet-bulb at 1 MPa: T_s = 514 K in 758 K air and 577 K in 1800 K gas. At 2 MPa: 544 and 622 K.
- K in 758 K air: 0.15 mm2/s at 366 K, 0.66 at 589 K.
- K in 1800 K gas: 0.64 mm2/s at 366 K, 1.46 at 589 K. Here B goes from 1.8 to 5.7, and the denominator collapses as T_0 passes
  T_s, a "thermal flash".
- Lifetimes for a 25 um droplet [Guess at size, see section 2]: about 4 ms in air before the flame and 1.0 ms in the flame zone.
  The premixing time is sub-ms [Guess: passage length / U_A], so little fuel vaporises before the flame. The competition is
  inside the flame zone, where the main-bank residence time is about 1-2 ms (network PSRs, crn_stage_a.md).

**Shape.**
- ln K(T_0) is convex in 1/T: F450 = 0.31 against the measured 0.53 (0.48-0.65) and 0.49 for exact 1/T.
- It is nearly flat below T_s and steep above, so a preheat-only lever puts the transition at or above T_s = 514-577 K, not at
  400-450 K [Medium].
- In this frame p_v(T_fuel) enters only during heat-up. Steady evaporation is set by T_s, which the gas fixes. So "Clausius-Clapeyron
  in the fuel temperature" is not the natural d2 lever. It would need evaporation dominated by the transient at the injected
  surface temperature, which these lifetimes (heat-up a large share of t_v) leave open but do not show [Low].

## 2. Model (b): atomisation-limited (airblast SMD)
**Equation.** Prefilming airblast, El-Shanawany and Lefebvre 1980 form (Rizk-Lefebvre family) [unverified: coefficients 0.33/0.068,
exponents 0.6/0.1/0.5 recalled]:

  SMD/D_h = (1 + 1/ALR) [ 0.33 (sigma/(rho_A U_A^2 D_p))^0.6 (rho_L/rho_A)^0.1 + 0.068 (mu_L^2/(sigma rho_L D_p))^0.5 ]

Here D_h is the air-duct hydraulic diameter and D_p the prefilmer diameter (10 and 30 mm [Guess], injector drawing not public).

**Numbers [computed].**
- SMD = 6.3 um at 366 K and 2.8 um at 589 K.
- The absolute level is low against the 15-40 um usually quoted for high-pressure airblast [Guess]. The ratio is what matters:
  SMD(589)/SMD(366) = 0.44, driven by surface tension (19.9 -> 4.5 mN/m with T_c 680 K).
- The viscous term carries only 8-18 % of the SMD at 1 MPa. So Andrade viscosity, the one property exactly linear in 1/T, is a
  minor lever here [Medium, depends on the recalled coefficients].
- d ln SMD/d ln U_A = -1.09.
- Shape: ln SMD is convex in 1/T (F450 0.30), and ln sigma even more so (0.25).

**Both levers together.** Evaporation time t_v = SMD^2/K. d ln t_v/dT = -0.59 %/K from atomisation and -0.32 %/K from evaporation
over 366-478 K, so the two are of the same order [computed].

## 3. Model (c): the mixing clock and the burning fraction
Spray mass CDF, Rosin-Rammler: Q(D) = 1 - exp[-(D/X)^q], with SMD = X/Gamma(1 - 1/q) and q = 2.5 [Medium, typical 2-4]. Fuel
vaporised within the flame-zone clock tau burns early. Under the d2 law a drop of initial size D has lost the mass share
1 - (1 - K tau/D^2)^(3/2) by tau, so (corrected, rev. 2026-12-17)

  f(T) = int_0^inf [1 - max(1 - K tau/D^2, 0)^(3/2)] dQ(D) = F_q( ln(K tau) - 2 ln X(T) )

The superseded form f = Q((K tau)^0.5) counted only the fully evaporated drops and ignored the mass lost by larger ones: at the
same clock it gives 0.43 where the integral gives 0.81 [computed]. f still depends on T_fuel only through ln t_v = 2 ln SMD - ln K.
Three consequences:
1. **Linear in 1/T.** A response linear in 1/T needs ln t_v linear in 1/T (Andrade mu, ln p_v) with f mid-range, where the CDF is
   linear in its argument. A lever linear in the property itself (p_v, SMD) is the small-f regime, f ~ tau/t_v. It curves the wrong
   way (F51 p_v rows; here F450 = 0.06).
2. **Physical levers** (corrected integral, convex in 1/T). With f(366 K) anchored at 0.43, f(450 K) is 0.57 (atomisation),
   0.50 (evaporation) and 0.65 (both), and f(589 K) is 0.89, 0.68 and 0.99. The share of the 366 -> 589 K rise done by 450 K
   (F450) is 0.30, 0.30 and 0.39 against the measured 0.53, so the physical levers alone stay too convex. With the floor-corrected
   anchor f(366) = 0.21 (sec. 4): f(589) 0.60, 0.38, 0.85 and F450 0.23-0.27 [computed, `quorumA_spray_levers.csv`].
3. **Fitted to the 60 sweep-day cases.** EI = a_day + b F_q(c0 + c1 g(T)) with the corrected spray link F_q. The superseded
   probit link Phi is kept for comparison.

| lever g(T) | RMS lin. | RMS spray link | f366 | f589 | (probit: f366, f589) |
|---|---|---|---|---|---|
| 1/T (Andrade mu or ln p_v) | 0.201 | 0.156 | 0.54 | 0.96 | 0.42, 0.88 |
| ln sigma | 1.103 | 0.157 | 0.95 | 1.00 | 0.91, 1.00 |
| ln SMD airblast | 0.754 | 0.158 | 0.73 | 1.00 | 0.57, 1.00 |
| ln K preheat | 0.887 | 0.153 | 0.91 | 1.00 | 0.79, 1.00 |
| ln(1/t_v) both | 0.797 | 0.155 | 0.78 | 1.00 | 0.62, 1.00 |
| T (straight) | 0.627 | 0.153 | 0.81 | 1.00 | 0.66, 0.98 |

[computed, `quorumA_spray_fits.csv` (column `link`); AICc spread 3.9 among spray-link fits]

The corrected link has a long upper tail (large drops keep losing mass), so the fitted f sits higher than with the probit: about
0.5 -> 0.96 for the 1/T lever and 0.7-0.95 -> 1.0 for the physical levers. The data fit any lever once the fraction may saturate.
A joint NOx + ln CO fit with one f (spray link) and a free CO floor gives chi2 117.7-122.1 for all levers, so CO does not separate
them either. Its fitted f(366) of 0.54-0.95 is well above the floor-corrected elasticity value (0.10-0.21, sec. 4): the joint fit
assumes NOx = a + b f with a free a, and CO absorbs the mismatch through a large fitted floor e0 (0.12-0.91) [computed]. The
regime statement survives (f mid-to-high and saturating by 589 K); the f-values themselves are not identified. The F51 statement therefore sharpens: "linear in 1/T" is one way
to get the concave shape. A convex property lever driving a saturating burning fraction is another, and it fits equally well. What
the two predict differently is where f sits: about 0.5 -> 0.96 for the 1/T lever, against about 0.7-0.95 -> 1.0 for the physical
convex levers (corrected link) [High on the logic, Medium on the numbers].

**Required clock** (corrected integral). tau that puts f(366) at 0.43 is 0.024 ms at the correlation's 6.3 um, or 0.38 ms if
SMD(366) is 25 um (scales as SMD^2); for f(366) = 0.21 it is 0.008 / 0.14 ms. The superseded count-only clocks were 0.086 / 1.37
ms (Codex checks these). A 1-2 ms main-bank residence time now needs SMD(366) of about 40-57 um at f = 0.43, or 67-94 um at
f = 0.21 [computed from the SMD^2 scaling; sizes Guess]. Without size data the clock remains free, so a mid-range f is possible
but not shown [Low].

**Sign.** The sign is set by the donor pool, not by the clock:
- Early vapour that premixes to phi_main of about 0.4 while the late liquid burns as droplet envelope flames gives NOx falling
  with heating, the opposite of the data.
- The data need early vapour to burn hotter than the late fuel. That is plausible if (i) vapour released at the injector lip
  meets hot recirculated and pilot gas before it mixes down, and (ii) small droplets with high slip and group effects at 1 MPa
  evaporate without envelope flames [Medium on (ii), Lefebvre and Ballal 2010, unverified].

## 4. Model (d): thermal consequence and the CO paradox
**Zeldovich initial rate.** d[NO]/dt = 2 k1 [O]_eq [N2], with k1 = 1.8e14 exp(-38370/T) cm3/mol/s (Hanson and Salimian 1984 via
Turns [unverified]). Equilibrium is from Cantera with the HyChem A2 + Glarborg skeletal mechanism, T3 758 K, 1 MPa [computed]:

| phi | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1.0 |
|---|---|---|---|---|---|---|
| T_ad [K] | 1879 | 2060 | 2226 | 2373 | 2491 | 2564 |
| EI_NO (as NO2, 46 g/mol), 1 ms [g/kg] | 0.03 | 0.5 | 4.0 | 18 | 45 | 55 |

Equilibrium O and no reverse step, so this is an order-of-magnitude estimate. Superequilibrium O would raise the lean values.

**Required shift.** The measured rise is 6.7 g/kg (F52, 6.4-7.0) on total fuel. Burning a fraction Delta f of the main fuel at
phi 1 for 1 ms instead of at phi 0.4 needs Delta f = 0.17; at phi 0.8, 0.53; at phi 0.6 for 3 ms, impossible (6.6). So the shifted
fuel must burn above about 2300 K. **Restrictive attribution (rev. 2026-12-17):** this assigns the whole 6.7 g/kg increment to the
displaced fraction. Other contributions must be deducted before the number is read as a burning mass: with the pilot carrying
15-25 % of the rise (F59(1)) Delta f at phi 1 is 0.13-0.15 [computed]; the sensible-heat share (about a fifth, F60) would lower it
further. A "more of it burns lean-premixed" reading cannot carry the rise [High on the ordering]. This
agrees with the network's two-mode share, f about 0.11 at 589 K giving 57 % of the slope.

**CO paradox.**
- The two-mode element takes its stoichiometric air out of the main bank. The remaining main bins get leaner and colder, so lean CO
  rises (F47b).
- In the f-model the near-stoichiometric fuel is taken from the *late* pool, which would otherwise burn in cool, film-entraining gas.
  That gives ln CO = c + ln(1 - f + e0) and NOx = a + b f.
- General form: d ln CO/d ln NOx = -(a/b + f)/(1 - f + e0) = -f/[h (1 - f + e0)], with h = b f/N the share of the NOx *level*
  carried by f. The superseded simplification -f/(1 - f) needs a = e0 = 0: all of the NOx level from f, not just its change
  (rev. 2026-12-17).
- With a = e0 = 0 (h = 1), the measured -0.73 (sweep days, within day [computed]; -0.7 to -1.0 in the plenum) gives f = 0.42
  (0.41-0.50). This is a level of f, not a change.
- **With a floor.** Taking the pilot NO share as the floor, 1 - h = 0.63-0.85 (0.63 the two-mode pilot share of the increment,
  F60; 0.85 the pilot share of exit NOx, F28), -0.73 gives f = 0.10-0.21 (0.10-0.27 over -0.7 to -1.0) [computed].
- **Endpoints.** Solving both endpoints with R = NOx ratio 1.44-1.48 and Q = CO ratio exp(-0.0021 x 223) = 0.626 gives
  f_cold = (1 - Q)/(r - Q), r = f2/f1 = 1 + (R - 1)/h. No floor: f 0.44-0.46 -> 0.65-0.66, Delta f 0.20-0.21. Floor 0.63:
  0.22-0.24 -> 0.51-0.52, Delta f 0.28-0.29. Floor 0.85: 0.11 -> 0.44, Delta f 0.33 [computed]. A floor lowers f but raises
  Delta f, because the f-borne share must grow faster to carry the same NOx ratio.
- The endpoint identity and the within-sweep slope are different contrasts: ln Q/ln R = -1.28 to -1.19, not -0.73. Do not use the
  slope as an endpoint identity (Codex).

**Minimal mechanism, network form.** Move fuel from a late, film-side burnout stream into the phi = 1 bin, not from the lean main
bins. Prediction: a two-mode variant with this donor gets the lean-end CO sign right where E1 fails (F47b). Testable in the network,
not here.

## 5. Testable predictions against existing data (pass / fail / untestable)
| # | Prediction of the f-model | Evidence | Verdict |
|---|---|---|---|
| 1 | NOx concave in T, about linear in 1/T if f stays mid-range | F50, F51: F450 0.53, 1/T 0.49 | pass (not unique, sec. 3) |
| 2 | CO falls, without a knee, as NOx rises: d lnCO/d lnNOx = -f/[h(1-f+e0)] | -0.73 within day [computed]; F29, F47a | pass on sign; f 0.42 only if a = e0 = 0, 0.10-0.21 with the pilot floor (rev. 2026-12-17) |
| 3 | NO2/NOx tracks (1-f), like CO: d ln(NO2/NOx)/d ln CO = 1 for e0 = 0, < 1 with a CO floor | 0.66, r 0.98 within day [computed]; ratio 0.095 -> 0.066 vs (1-f) 0.63 predicted | pass on sign and order; collinear with T, so weak |
| 4 | Slope grows toward lean: hot-plume EI is phi-independent while the background NOx falls | F59(2): ln slope 0.039 -> 0.147 (phi 0.50 -> 0.38); background ratio predicts x1.9 | pass on sign, under-predicts size about 2x [Low] |
| 5 | Pilot carries little: 12-bar simplex spray is fine (SMD ~ dP^-0.4 to -0.5 [unverified]) and the pilot zone already burns at phi 1.0-1.3 | F59(1): 15-25 %; F43 main-only 0.0136 vs 0.0139 | pass |
| 6 | Pressure: SMD ~ rho_A^-0.7 at fixed U_A, so 2 MPa sits about 0.86 further up in ln t_v (about 146 K of equivalent heating); the T-slope at 2 MPa is smaller and the transition lower, so n(366 K) > n(589 K) | no cold 2 MPa case; n(589) 0.5-0.6 only | untestable now; the pocket-chemistry reading predicts the opposite ordering (main.tex pressure section) |
| 7 | Fuel contrast: a more volatile or finer-atomising fuel sits higher on the CDF, so lower slope | HEFA 0.024-0.034 vs 0.041; F59(4) shift -78 to +80 K | consistent, not discriminating |
| 8 | Preheat-only lever: transition at T_s = 514-577 K | observed 400-450 K (F49, F50) | fail for a pure preheat lever |

## 6. What would distinguish (a) from (b), and the one measurement
- **Pressure (slope vs P).** d ln t_v/dT is -0.59 %/K for atomisation at both 1 and 2 MPa, and -0.32 -> -0.30 %/K for evaporation
  [computed]. The lever's pressure dependence hardly differs. Pressure tests the regime (spray-limited f saturating earlier at
  2 MPa), not the property.
- **Atomising-air velocity at fixed T_fuel.** This moves the SMD (-1.09 per ln U_A) and the clock (tau ~ 1/U_A), net
  d ln(tau/t_v)/d ln U_A = +1.18 at fixed K, without touching mu, sigma or p_v. The ratio R = (dNOx/dT)/(dNOx/d ln U_A) =
  |d ln t_v/dT|/1.18 (corrected, rev. 2026-12-17): 0.50 %/K means atomisation, 0.27 %/K evaporation, 0.77 %/K both, and about
  0.12 %/K the viscous (Andrade) term alone [computed]. +10 % U_A is equivalent to 19 K of fuel heating for the atomisation lever,
  35 K for evaporation and 12 K for both. The superseded 35 / 65 K omitted the residence penalty.
  Run it at 366 K (steep part) and 589 K: the f-model predicts the U_A response nearly vanishes at 589 K. A null at 366 K rejects
  the spray-limited model in this form.
  **Scope.** R1 tests a quantitative prediction; it does not uniquely identify the lever. At fixed P4 and phi a U_A step also
  changes airflow, spray slip and convective evaporation (K), pilot loading and residence, all of which covary with U_A.
- **Fuel pair.** A pair matched in viscosity but different in volatility (HEFA + SAK blends, future_test_design) separates mu from
  p_v. It needs nu(T), sigma(T) and D86 measured per fuel, and sigma(T) is the lever this note finds dominant and that nobody has
  measured.

## 7. Caveats
- The SMD coefficients and exponents, the sigma(T) law, T_c, k1 and M are all recalled [unverified]. Verify them against Lefebvre
  and Ballal 2010 (atomisation and evaporation chapters), El-Shanawany and Lefebvre 1980 (J. Eng. Power), Rizk and Lefebvre 1980,
  and CRC 635 for Jet A sigma, nu and p_v.
- The absolute SMD (6 um) is suspect. Only ratios and the tau-SMD^2 scaling are used.
- Single-component evaporation ignores light ends, which make the effective T_s lower and the lever smoother.
- The donor-pool assumption, that late fuel burns cool and film-side, is what the model rests on. It is consistent with the paper's
  statement that the film carries CO (sec. Network Structure), but it is not shown.
- The fits use the two sweep days only (n 60), day offsets, no bootstrap: screening, not quotable.
- Both size estimates use the NOx data and restrictive attribution (sec. 4); the floor shares (F28, F60) come from network runs,
  not measurements.

## 8. Paper paragraph (corrected, rev. 2026-12-17)
> A minimal spray model links the three trends through one variable, the fraction f of main fuel that has vaporised while it is
> still in the hot zone near the injector [Hypothesis]. Under the d2 law, integrating the mass each droplet has lost over the
> initial size distribution, a concave response to fuel temperature follows once f is mid-range and saturating; the data fit
> every candidate property lever equally well, so the shape fixes the regime but not the lever. The size of the shift depends on
> how the NOx is attributed: assigning the whole increment to the displaced fuel burning near stoichiometric needs about 0.17 of
> the main fuel (0.13-0.15 after the pilot's share), and the CO/NOx endpoint ratios give 0.20-0.33 depending on the NOx floor
> left to the pilot. These estimates are not independent. An atomising-air step at fixed fuel temperature tests the model's
> quantitative prediction (+10 % air velocity equivalent to about 12-35 K of fuel heating, by lever) but does not by itself
> identify the lever, since air flow, residence and pilot loading change with it.
