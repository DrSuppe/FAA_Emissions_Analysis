# D44 quorum A, theorist 2: minimal spray and mixing models for the fuel-temperature NOx rise (2026-12-17)

Script: `quorumA_spray_model.py` (same folder; arithmetic, one Cantera equilibrium per phi, two small least-squares fits on the
60 sweep-day cases; no network runs). Outputs: `quorumA_spray_props.csv`, `_levers.csv`, `_fits.csv`, `_jointfit.csv`.
Every recalled constant is tagged [unverified]. Numbers marked [computed] come from the script.

**Bottom line.** One variable explains the NOx rise, the CO fall and the NO2/NOx fall together: the fraction f of main fuel that is
vapour while it is still in the hot flame zone near the injector. That vapour burns in unmixed, near-stoichiometric plumes at the
shear layer with hot pilot and recirculated gas. The rest finishes evaporating downstream, in film-diluted cooler gas, and makes CO
and NO2. Heating the fuel raises f. The model needs Delta f about 0.17-0.21 of the main fuel over 366 -> 589 K, and two independent
estimates agree: Zeldovich at phi 1 for 1 ms gives 0.17, the CO/NO ratio gives 0.21 [computed, Medium].
- **The key assumption is the donor pool.** Fuel that is not vaporised early burns late and cool, not lean-premixed. The classic
  prevaporisation picture (early vapour premixes lean, late droplets burn near-stoichiometric) has the wrong sign: heating would then
  *lower* NOx.
- **The 1/T shape does not fix the property lever.** Standard airblast atomisation (dominated by surface tension) and d2-law
  evaporation with preheat both give a lever that is convex in 1/T. Mapped through a saturating burning fraction, every lever fits
  NOx and CO equally well (RMS 0.153-0.160 g/kg). That sharpens F51: the shape fixes the *regime* (f mid-range and saturating), not
  the lever.
- **The pure preheat lever is the weakest candidate.** It kinks at the droplet wet-bulb temperature, 514-577 K at 1 MPa, which is
  100+ K above the observed 400-450 K transition.
- **The one measurement:** NOx and CO against atomising-air velocity (liner dP) at fixed fuel temperature, at 366 and 589 K. It gives
  the lever's size in t_v units, so it identifies the property, and its sign tests the regime.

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
vaporised within the flame-zone clock tau burns early:

  f(T) = Q(D_crit),  D_crit = (K tau)^0.5,  i.e. f = Phi_q( 0.5 ln(K tau) - ln X(T) )

f depends on T_fuel only through ln t_v = 2 ln SMD - ln K. Three consequences:
1. **Linear in 1/T.** A response linear in 1/T needs ln t_v linear in 1/T (Andrade mu, ln p_v) with f mid-range, where the CDF is
   linear in its argument. A lever linear in the property itself (p_v, SMD) is the small-f regime, f ~ tau/t_v. It curves the wrong
   way (F51 p_v rows; here F450 = 0.06).
2. **Physical levers.** With the physical levers (convex in 1/T) and f(366 K) anchored at 0.43, the fraction by 450 K is 0.38
   (atomisation), 0.30 (evaporation) and 0.57 (both). The last value only comes from f saturating at 1.00 by 589 K [computed].
3. **Fitted to the 60 sweep-day cases.** EI = a_day + b Phi(c0 + c1 g(T)).

| lever g(T) | RMS lin. | RMS CDF | f366 | f589 |
|---|---|---|---|---|
| 1/T (Andrade mu or ln p_v) | 0.201 | 0.160 | 0.42 | 0.88 |
| ln sigma | 1.103 | 0.153 | 0.91 | 1.00 |
| ln SMD airblast | 0.754 | 0.153 | 0.57 | 1.00 |
| ln K preheat | 0.887 | 0.153 | 0.79 | 1.00 |
| ln(1/t_v) both | 0.797 | 0.152 | 0.62 | 1.00 |
| T (straight) | 0.627 | 0.154 | 0.66 | 0.98 |

[computed, `quorumA_spray_fits.csv`; AICc spread 5.4 among CDF fits]

The data fit any lever once the fraction may saturate. A joint NOx + ln CO fit with one f and a free CO floor gives chi2
117.6-122.7 for all levers, so CO does not separate them either. The F51 statement therefore sharpens: "linear in 1/T" is one way
to get the concave shape. A convex property lever driving a saturating burning fraction is another, and it fits equally well. What
the two predict differently is where f sits: about 0.4 -> 0.9 for the 1/T lever, against about 0.6-0.9 -> 1.0 for the physical
convex levers [High on the logic, Medium on the numbers].

**Required clock.** tau that puts f(366) at 0.43 is 0.09 ms at the correlation's 6 um, or 1.4 ms if SMD(366) is 25 um (scales as
SMD^2). The 25 um case matches the 1-2 ms main-bank residence time, so a mid-range f is physically plausible [Low-Medium].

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
| EI_NO, 1 ms [g/kg] | 0.03 | 0.5 | 4.0 | 18 | 45 | 55 |

Equilibrium O and no reverse step, so this is an order-of-magnitude estimate. Superequilibrium O would raise the lean values.

**Required shift.** The measured rise is 6.7 g/kg (F52, 6.4-7.0) on total fuel. Burning a fraction Delta f of the main fuel at
phi 1 for 1 ms instead of at phi 0.4 needs Delta f = 0.17; at phi 0.8, 0.53; at phi 0.6 for 3 ms, impossible (6.6). So the shifted
fuel must burn above about 2300 K. A "more of it burns lean-premixed" reading cannot carry the rise [High on the ordering]. This
agrees with the network's two-mode share, f about 0.11 at 589 K giving 57 % of the slope.

**CO paradox.**
- The two-mode element takes its stoichiometric air out of the main bank. The remaining main bins get leaner and colder, so lean CO
  rises (F47b).
- In the f-model the near-stoichiometric fuel is taken from the *late* pool, which would otherwise burn in cool, film-entraining gas.
  That gives ln CO = c + ln(1 - f + e0) and NOx = a + b f.
- With e0 = 0 and all of the NOx rise carried by f (h = 1): d ln CO/d ln NOx = -f/(1 - f). The measured -0.73 (sweep days, within
  day [computed]; -0.7 to -1.0 in the plenum) gives f = 0.41-0.50.
- Two points 0.43 -> 0.64 give NOx x1.49 (measured 1.45-1.48) and CO x0.63 (measured exp(-0.0021 x 223) = 0.63) [computed].
- If only half the NOx rise is f-borne (h = 0.5), f is 0.26-0.33.

**Minimal mechanism, network form.** Move fuel from a late, film-side burnout stream into the phi = 1 bin, not from the lean main
bins. Prediction: a two-mode variant with this donor gets the lean-end CO sign right where E1 fails (F47b). Testable in the network,
not here.

## 5. Testable predictions against existing data (pass / fail / untestable)
| # | Prediction of the f-model | Evidence | Verdict |
|---|---|---|---|
| 1 | NOx concave in T, about linear in 1/T if f stays mid-range | F50, F51: F450 0.53, 1/T 0.49 | pass (not unique, sec. 3) |
| 2 | CO falls, without a knee, as NOx rises: d lnCO/d lnNOx = -f/(1-f+e0) | -0.73 within day [computed]; F29, F47a | pass, gives f about 0.4-0.5 |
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
- **Atomising-air velocity at fixed T_fuel.** This moves the SMD (-1.09 per ln U_A) and the clock (tau ~ 1/U_A), net +1.18 in ln
  (tau/t_v), without touching mu, sigma or p_v. The ratio R = (dNOx/dT)/(dNOx/d ln U_A) measures d ln t_v/dT directly:
  0.59 %/K means atomisation, 0.32 %/K evaporation, 0.91 %/K both, and about 0.1 %/K the viscous (Andrade) term alone.
  +10 % U_A is equivalent to +35 K of fuel heating for the atomisation lever and +65 K for the evaporation lever [computed].
  Run it at 366 K (steep part) and 589 K: the f-model predicts the U_A response nearly vanishes at 589 K. A null at 366 K rejects
  the spray-limited model outright.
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
