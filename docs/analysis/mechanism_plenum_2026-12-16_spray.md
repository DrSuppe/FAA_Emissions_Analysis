# D41 plenum, specialist 1: spray, atomisation, evaporation. How far can the data in hand narrow the mechanism? (2026-12-16)

Scope: the Jet A pilot-and-main fuel-temperature NOx rise (0.041 g/kg/K, phi 0.47-0.51, 1 MPa; concave, roughly half to 0.7 of the
fitted 366-589 K rise done by 450 K, F50/F52). This note uses no optical data and no new rig time. Read-only. The numbers marked
"computed here" come from quick within-day (day-demeaned) regressions on `data/processed/cases.csv`. The case set was
`has_ftir`, main fuel flow > 0, P4 0.90-1.05 MPa, phi_total 0.47-0.51, which gave Jet A 87 cases on 11 days and HEFA 27 on 3. That is close to,
but not identical with, the paper's 92-case set, and no script was saved. Treat them as screening numbers [Medium] until a
script reproduces them.

**Bottom line.** The data in hand cannot separate atomisation (i) from volatility (ii) on shape alone. F51 already showed that both are
log-Arrhenius in T, so a response linear in 1/T fits either one. The data can (a) weaken the placement/momentum route (iii), because it
predicts the wrong curvature and the main hydraulics are pure density; (b) put a weak, three-day lean toward volatility through
the HEFA-Jet A shift; and (c) constrain the flame-position picture through NO2/NOx and CO. Settling (i) against (ii) needs viscosity and
volatility varied independently. The way to do that is injector pressure drop or air pressure drop at constant T, or a fuel pair matched in
viscosity, which the test plan in `future_test_design_2026-12-16.md` partly covers.

## 1. Candidate mechanisms and the property scaling each implies

| # | Mechanism | Property lever and scaling | Shape in T it implies | Source / status |
|---|---|---|---|---|
| (i) | Finer atomisation, so more fuel burns in small near-stoichiometric pockets (more droplet-scale or group burning) | Pressure-swirl (simplex) SMD ~ sigma^0.25 mu_L^0.25 mdot^0.25 dP_L^-0.5 rho_A^-0.25. Airblast/prefilming SMD (Rizk-Lefebvre type) = A (sigma/(rho_A U_A^2 D))^0.5 (1+1/ALR) + B (mu_L^2/(sigma rho_L D))^0.5 (1+1/ALR), with ln mu ~ a + b/T (Andrade) and sigma falling about linearly with T | Concave in T if the response is linear in ln mu, linear in 1/T. A response linear in mu or SMD is excluded (F51) | Lefebvre and Ballal 2010, *Gas Turbine Combustion* 3rd ed., atomisation chapter [unverified: chapter, exponents from recall]; Rizk and Lefebvre 1980/1985 airblast SMD [unverified] |
| (ii) | Faster evaporation: fuel vaporises earlier, the main flame base moves upstream or inward into the region the hot pilot products dominate, and burns hotter or less diluted | d^2 law t_evap = D0^2/lambda, lambda = 8 k_g ln(1+B)/(rho_L c_pg). Heat-up time is set by T_boil - T_fuel. ln p_v ~ -h_v/(R T) (Clausius-Clapeyron) | Saturating: once t_evap << t_res, more heating does nothing. Linear in ln p_v is linear in 1/T. Linear in p_v curves the wrong way and is rejected (F51) | Godsave/Spalding d^2 law [High, textbook]. Lefebvre and Ballal 2010 evaporation chapter [unverified]. No flash boiling: subcooled by 100-190 K at the knee (t115, F29) |
| (iii) | Fuel placement changes through momentum or density: jet penetration and cone angle | At fixed mdot, u_L ~ 1/rho_L, so the momentum-flux ratio q ~ 1/rho_L. Jet-in-crossflow penetration y/d ~ q^0.5 (Wu et al. 1997 type) [unverified]. Simplex cone angle widens as mu_L falls (thinner film) [Medium]. Evaporation shortens penetration near boiling (Murdock GT2026, in-repo text) | rho_L falls about linearly with T, so 1/rho_L and q are slightly **convex** in T. Unless the NOx(placement) map is strongly concave, the response would be linear or convex, not saturating | Lefebvre and Ballal 2010 [unverified]; Murdock 2026 (references/) [Verified as quoted in main.tex src note] |

Hybrid: (i) and (ii) act through the same droplet lifetime (t_evap ~ D0^2), so "finer atomisation" and "faster evaporation" both shorten the
time until the fuel exists as vapour. Physically they are not exclusive. The real question is whether the controlling property is mu/sigma (set
at break-up) or p_v/h_v (set during heat-up and evaporation) [High on the logic].

## 2. Discriminating observables, ranked by feasibility with the data in hand

### D1. Main-circuit hydraulics: in-situ check of what heating does to the main injection (feasible now, partly done here)
- **Columns:** `main_fuel_pressure_pa`, `p4_pa`, `mdot_fuel_main_kg_s`, `t_fuel_main_k`, and the same for the pilot primary and secondary.
- **Computed here (Jet A, within-day):** main dP_L = 0.62 bar mean, rising 0.054 bar per 100 K. Density alone (dP ~ 1/rho at fixed mdot)
  predicts about +10 %/100 K, or +0.06 bar. **Matches** [Medium: 0.6 bar sits near transducer resolution, HEFA noisy at 0.33 bar/100 K].
  The pilot primary is a high-dP circuit (11.6 bar), and its dP rises 13.7 %/100 K against 9.7 % from density alone. The density-corrected flow
  number mdot/sqrt(rho dP) falls about 2.5 %/100 K (r -0.61 Jet A, -0.72 HEFA). Density used: rho15 - 0.70 (T - 288 K) kg/m3 [Medium, generic
  kerosene slope].
- **Reading:** the main injection is a low-dP circuit, so its atomisation is air-driven (airblast or prefilming class). Heating changes its
  liquid momentum only through 1/rho. Fuel-side dP does not atomise this fuel, which points the atomisation lever to the mu and sigma
  terms of the airblast correlation [Medium: injector internals not public]. The pilot primary behaves like a simplex whose discharge coefficient
  falls slightly with heating, which is the signature of a thinner film and a wider cone as viscosity drops [Low-Medium]. That is an in-situ sign that viscosity
  acts on the **pilot** spray. F43 and the main-only series put the response above 427 K on the main side, though, so this pilot
  signal is not where the NOx comes from.
- **Favours:** against a strong (iii) on the main circuit, because the momentum change is only about +10 %/100 K and linear-convex.
- **To finish:** a saved script, a per-day plot of dP/dP_density against T, and a check of transducer range and zero offsets.

### D2. Curvature argument extended to density and momentum (feasible now, desk only)
- F51 established that the response is about linear in 1/T, which is consistent with ln mu and ln p_v. Add 1/rho_L and q^0.5 as transforms in the
  t170 script (`t170_transform_fits.csv`). Since rho_L(T) is close to linear, both are slightly convex. **Prediction:** they fit worse than T
  itself, with the quadratic term still large and negative.
- **Result that would favour what:** if 1/rho or q^0.5 fit as well as 1/T, then (iii) stays alive. If not, (iii) needs an ad-hoc concave map,
  which is evidence against it [High logic, Medium until run].
- **Caveat:** a placement change that saturates geometrically, for example fuel reaching the shear layer and then no further, could be concave
  in any lever. The curvature argument lowers the prior on (iii). It does not exclude it.

### D3. HEFA vs Jet A at matched temperature: the shift test (feasible now, weak: 3 HEFA days)
- **Idea:** if NOx = f(property(T)) with a common f, the HEFA curve is the Jet A curve shifted in T by the property offset. The offsets
  differ by mechanism:
  - volatility: HEFA T10/T50 are 21/26 K lower than Jet A (fuel table, D86) [Verified, fuel_table.md], so the shift is about **20-26 K**;
  - viscosity: HEFA nu40 = 1.195 mm2/s (COA) against Jet A about 1.3 (recalled, F51) [unverified], about 8 % lower. At |d ln nu/dT| ~ 1-1.5 %/K
    that is a shift of about **5-10 K** [Low];
  - surface tension: no data for Jet A or HEFA (GS190 26 mN/m at 20 C only) [not determinable].
- **Computed here:** a Jet A day-offset quadratic (b1 0.0354, b2 -1.30e-4 about 450 K) evaluated at the HEFA case temperatures with a shift D
  gives a linear HEFA slope of 0.0445 (D 0), 0.0381 (25 K), 0.0342 (40 K), 0.0290 (60 K). The measured HEFA slope is **0.034 within-day**
  (computed here, 27 cases) and 0.024 pooled (paper). The within-day value needs a shift of about 40 K, closer to the volatility offset than to the
  viscosity offset. The pooled value cannot be reached by any plausible shift, so an amplitude difference is also present
  (chemistry, aromatics, or day scatter of about 0.02 g/kg/K, future_test_design Sec. 0).
- **Reading:** a weak lean toward a volatility-type (shift-dominated) control [Low]. Three days, and the slope difference sits inside the
  day-to-day scatter.
- **Make it sharper:** fit Jet A and HEFA jointly with a shared shape and a free T-shift plus a free amplitude, with a day bootstrap. Report the shift
  interval and whether it contains 5-10 K, 20-26 K, or neither. GS190 is a useful third point because its distillation is narrow (IBP 187 C, FBP 205 C):
  light-end (T10) control predicts it behaves close to Jet A, mid-cut (T50) control close to HEFA. Its 9 cases sit at phi 0.51-0.56, so it needs
  phi handled as a covariate [Low].

### D4. NO2/NOx and absolute NO2 as a flame-structure proxy (feasible now, interpretation limited)
- **Computed here (Jet A, within-day):** NO2/NOx = 0.080 mean, falling 0.012 per 100 K (r -0.86). HEFA falls by the same amount. Absolute
  EI_NO2 **rises** about 14 %/100 K, while EI_NO (as NO2) rises about 28 %/100 K.
- **Physics:** NO2 forms from NO + HO2 where hot NO-bearing gas mixes into cooler, HO2-rich gas: lean or quench zones, and the probe and sample line
  (Hori et al. type mechanism [unverified]). Added NO from a hotter, more compact, closer-to-stoichiometric zone with fast burnout would show a
  falling ratio. Added NO formed on a lean, extended, quench-exposed flame front would keep the ratio flat or raise it.
- **Favours:** a falling ratio fits (i) near-stoichiometric pockets and (ii) a flame moved upstream into hot pilot products, where the added NO
  is born in hot gas and leaves through the same quench path. It does **not** separate (i) from (ii) [Medium]. It mildly argues against a
  placement change that pushes main fuel into cooler, wall- or film-quenched regions [Low].
- **Caveat:** sample-line NO to NO2 conversion depends on line temperature and residence time (`t_line_up_k`, `t_line_down_k` exist). Check
  that these do not co-vary with fuel temperature before quoting any of this. That check is cheap and still open.

### D5. CO and UHC shape relative to NOx (feasible now, mostly done in F29/F47)
- **Known:** ln EI_CO falls linearly (-0.0021/K) **without** a knee near 450 K (F29), and the networks reproduce it (F47a). UHC sits at 0.03-0.08 g/kg,
  near the detection floor. Within-day UHC slopes are not resolved (computed here: Jet A r 0.05, HEFA r -0.23).
- **Reading:** if the NOx flattening came from droplet lifetime saturating, as in (ii) with t_evap << t_res, the CO burnout would
  saturate too. CO does not, which suggests CO is set by pilot or flame-temperature chemistry rather than by evaporation completeness.
  That weakens a pure "evaporation finishes earlier" reading of the NOx plateau [Low-Medium]. UHC is useless as a discriminator here [High].
- **To strengthen:** a joint fit of the NOx and CO curvature with a shared transition temperature. Test whether CO's curvature is zero at
  the NOx transition, using the day bootstrap.

### D6. Pressure dependence of the slope (SMD ~ P^-0.5 for airblast through rho_A; evaporation constant weakly P-dependent) (not feasible)
- Airblast SMD falls roughly as rho_A^-0.5 to -0.7 (Lefebvre and Ballal [unverified]). Evaporation at higher P gives a higher boiling point and a
  longer heat-up, so the saturation temperature should move **up** with P under (ii). Under (i) the transition temperature does not move with P, only
  the amplitude.
- **Data:** the matched band holds one 2 MPa Jet A case, and the lean 2 MPa cases are hot only, with no cold counterpart (main.tex). **Cannot be
  done.** Cheapest new-data discriminator (Sec. 3).

### D7. Pilot-split dependence (not feasible)
- Computed here: the main fuel fraction is 0.701 +/- 0.004 and the pilot primary/secondary split 31.8 +/- 0.9 %. Neither varies enough within the
  band to resolve anything. The GS190 main-only series (4 clean points, one day) is the only circuit lever, and it is already used (F43).

## 3. What cannot be settled without new measurements

1. **(i) against (ii) in general.** Both are log-Arrhenius in T (F51), both shorten droplet lifetime, both predict a falling NO2/NOx and a falling CO.
   Discriminators that need the rig:
   - **injector or air dP at constant T_fuel:** changing atomising-air velocity at fixed T changes SMD (term A) without changing volatility. If NOx follows
     the SMD change at the rate the T-sweep implies, then (i). If NOx does not respond, then (ii). Cheapest decisive lever [Medium];
   - **a viscosity-matched, volatility-different fuel pair**, for example the HEFA + SAK blends in the plan. These need nu(T) and sigma(T) measured for each
     fuel, which the plan should add;
   - **the transition temperature at 2 MPa:** under (ii) it moves up by the saturation shift (about tens of K) [Low magnitude]; under (i) it stays.
2. **Placement (iii) against pocket burning.** Penetration and cone angle need Mie or PLIF at 366/589 K. The `is_plif_day`/`is_mie_day` flags exist, but **no
   FTIR emissions case falls on those days** (computed here), so no optical data can be paired with the emission data in hand.
3. **Surface tension.** It is not measured for Jet A or HEFA. Its share of the atomisation lever cannot be separated from viscosity.
4. **Main-circuit injector type.** The SMD correlation family (airblast against plain jet) is inferred from the 0.6 bar dP, not documented. The
   injector drawing or the vendor's flow-number data would fix the exponents.
5. **Pilot share below 427 K.** The steep part of the response lies in the confounded first step of the main-only series. Only circuit-selective
   heating across 366-450 K (plan Sec. 1.3) settles it.

## 4. Recommended order of work (data in hand)
1. Save a script for D1 and D4. Run the sample-line temperature check, then the transducer zero check [cheap, 1 session].
2. Add 1/rho_L and q^0.5 to the t170 transform fits (D2) [cheap].
3. Joint Jet A/HEFA (+GS190) shift and amplitude fit with day bootstrap (D3) [moderate, highest information].
4. Joint NOx/CO curvature fit (D5) [moderate].

## Sources
- Lefebvre, A. H., Ballal, D. R., 2010, *Gas Turbine Combustion: Alternative Fuels and Emissions*, 3rd ed., CRC Press. Atomisation and
  evaporation chapters. Correlation forms above are recalled [unverified]. Verify the exponents against the book before quoting them in the paper.
- Rizk, N. K., Lefebvre, A. H., airblast SMD correlation (J. Propulsion / ASME, 1980s) [unverified].
- Wu, P.-K., Kirkendall, K. A., Fuller, R. P., Nejad, A. S., 1997, liquid jet in crossflow penetration, J. Propulsion Power [unverified].
- Hori, M., et al., 1992, NO to NO2 conversion in mixing of hot and cool gases [unverified].
- In repo: findings F13, F29, F43, F47, F49-F52; `docs/analysis/reviewer_2026-12-16/t170_viscosity_collapse.md`;
  `docs/analysis/reviewer_2026-12-15/t115_superheat.md`; `docs/paper_draft/addition/fuel_table.md` (D86, density, viscosity);
  `docs/analysis/future_test_design_2026-12-16.md`; `docs/paper_ideal/main.tex` Table `tab:alternatives`, Sec. `results_pm`, main-only series.
