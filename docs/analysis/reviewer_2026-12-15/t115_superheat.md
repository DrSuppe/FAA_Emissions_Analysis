# T115 (WP3): knee, superheat collapse, circuit attribution, sensible heat

Analyst output for WP3 of `docs/specs/reviewer_response_2026-12-15.md`, 2026-12-15.
Everything here is reproduced by `t115_superheat.py` (same folder; ~4 min; seed 0, B = 2000 day-bootstrap draws).
Numbers: `t115_results.json`. Figures: `t115_knee_jetA.png`, `t115_superheat_collapse.png`, `t115_circuits.png`.

**Case set** (F13/F25 slope definition, reproduces their counts): `emissions_cases.csv` (2026-12-08_0f94eda) joined to
`cases.csv` on `case`, `mode == pilot_and_main`, `phi_metered` 0.47-0.51 for Jet A (92 cases, 12 days) and HEFA (20, 3 days),
0.51-0.56 for GS190 (9, 3 days); x = `t_fuel_avg_k`. One Jet A case is at 2 MPa; all others at 0.9-1.0 MPa.
Model comparison by AICc (Gaussian, k includes sigma, breakpoint/tau). "Day FE" = one intercept per test day, which removes
the era/day offsets F25 warns about; a day bootstrap resamples whole test days.

## 1. Knee test

| Fuel, metric, offsets | n / days | AICc linear | AICc 2-segment | AICc saturating | breakpoint [K] | slope below / above [g/kg/K] | day-bootstrap breakpoint 68 % (95 %) | draws with dAICc(lin-2seg) > 2 |
|---|---|---|---|---|---|---|---|---|
| Jet A NOx, day FE | 92 / 12 | 14.9 | **-72.0** | -69.1 (tau 169 K) | **449** | 0.058 / 0.015 | 409-458 (363-524) | 97 % |
| Jet A NOx, pooled | 92 / 12 | 90.8 | 75.4 | 76.5 | 446 | 0.055 / 0.020 | 410-528 (330-570) | 84 % |
| Jet A CO, day FE | 92 / 12 | -52.8 | -67.1 | -50.1 | 570 (grid edge) | -0.006 / -0.23 | 389-570 (363-570) | 84 % |
| Jet A CO, pooled | 92 / 12 | **-16.6** | -13.2 | -14.7 | (330, edge) | -- | 330-459 | 32 % |
| HEFA NOx, day FE | 20 / 3 | 41.7 | **8.0** | 18.8 | 456 | 0.060 / -0.035 | 370-457 (370-570) | 84 % |
| HEFA CO, day FE | 20 / 3 | 9.8 | 4.8 | **0.1** (tau 24 K) | 376 | -0.031 / 0.002 | 367-570 | 80 % |
| GS190 NOx, pooled | 9 / 3 | **2.9** | 16.7 | 3.6 | 442 | 0.040 / 0.018 | 405-476 | 20 % |
| GS190 CO, pooled | 9 / 3 | -18.5 | -6.3 | **-19.8** | 438 | -0.008 / 0.000 | 401-438 | 37 % |

Single-day checks (Jet A, no day term needed): 2026-10-22 (34 cases, 310-550 K) two-segment AICc -137.7 vs linear -31.4,
break 443 K, slopes 0.055 -> 0.023; 2026-10-15 (27 cases, 300-480 K) -85.8 vs -42.6, break 400 K, 0.063 -> 0.040.

Reading:
- **Jet A NOx is concave, and the flattening is seen within single days** [Verified: computed]. With day offsets removed the
  two-segment fit beats the line by 87 AICc units, the break sits at 449 K (68 % day-bootstrap 409-458 K, 95 % 363-524 K), and the
  slope above it is about a quarter of the slope below (median ratio 0.27, below 0.5 in 83 % of draws). The two largest single
  days show the same bend on their own, so it is not built from stitching eras together.
- **A sharp knee and a smooth saturation are not distinguishable** (AICc -72.0 vs -69.1, difference < 3) [Verified: computed].
  The defensible statement is "the response flattens above roughly 450 K", not "there is a threshold at T*".
- **CO shows no knee at 450 K** [Medium]. Pooled, a line is best. The day-FE "break" at 570 K sits on the grid edge and is driven
  by the 2022-07-01 day (two cases near 365 K, one at 580 K, see the outlier in panel 2 of `t115_knee_jetA.png`).
- **HEFA**: the two-segment fit with a falling upper branch wins, but the points above 480 K all come from the two 2025 days,
  and 2026-10-19 stops at 480 K, so "HEFA turns down above ~455 K" rests on one era [Low]. **GS190**: n = 9, too few to tell; the
  line is preferred by AICc.

![knee](t115_knee_jetA.png)

## 2. Saturation temperature and superheat collapse

A multicomponent fuel has no single boiling point. It boils over a range, from the bubble point (first vapour) to the dew point.
The atmospheric D86 points are used as proxies: **T10 = onset** (light ends flash first), **T50 = bulk**. D86 temperatures are
not true-boiling-point or bubble-point values, so this is a proxy at the 10-20 K level [Medium].

Sources for the 1 atm points:
- Jet A: two AmSpec COAs (`docs/data/fuel_purchases.md` Table 2; terminal tank, linkage to our lots by date only [Medium]):
  T10 176.0/179.6 C, T50 214.1/220.3 C; means used (451.0 K, 490.4 K).
- HEFA: SwRI letter report to Rolls-Royce, 2024-02-26, sample "100 % HEFA SAF TS720"
  (`references/fuel/Letter Report_Rolls-Royce_24-023_02262024.pdf`, Table 2): T10 158.9 C, T50 194.4 C. Whether this is the lot
  burned on our HEFA days is not documented [Medium].
- GS190: Shell datasheet (`references/fuel/Shell_GTL_GS190_Properties.pdf`): IBP 187 C, FBP 205 C (a narrow cut), plus Antoine
  constants (kPa, C: A 6.05658, B 1574.4, C 189.198, valid 50-200 C). T10/T50 interpolated in the IBP-FBP span [Low, but the span
  is only 18 K].

Pressure dependence: Clausius-Clapeyron with constant latent heat, 1/T_sat = 1/T_b - R ln(p/p0)/(h_v M), M from the paper's
Table 2. h_v: Xu, Wang, Colket and Edwards, "Thermochemical properties of jet fuels", NJFCP report 2015
(`references/fuel/Report_Jet_Fuel_Thermochemical_Properties_v6.pdf`, Table 2 and eq. 1, from Chickos and Zhao, Energy Fuels 19,
2064, 2005) give 0.36 MJ/kg for Jet A (POSF 10325) at 298 K [Verified: in the report]. Latent heat falls with temperature; the
Watson form h_v(T) = h_v(298) ((T_c - T)/(T_c - 298))^0.38 with an assumed pseudo-critical T_c ~ 670 K gives ~0.27 MJ/kg at 490 K
[Medium: T_c assumed, exponent textbook]. So 250-300 kJ/kg is used as the band (also the range already in the paper's model
section). Cross-check: GS190's own Antoine equation gives T_b 472.6 K and T_sat(1 MPa) 599 K; Clausius-Clapeyron from that T_b
with 275 kJ/kg gives 590 K. The two agree within 9 K, although both are extrapolations past the Antoine fit range [Medium].

| Fuel | T_sat,10 at 1 MPa [K] | T_sat,50 at 1 MPa [K] | T_sat,10 at 2 MPa [K] | T_sat,50 at 2 MPa [K] |
|---|---|---|---|---|
| Jet A | 550-576 | 610-641 | 590-628 | 659-707 * |
| HEFA | 521-543 | 573-600 | 555-588 | 615-656 |
| GS190 | 562-588 | 573-600 (Antoine 599) | 602-641 | 614-655 (Antoine 655) |

\* Above a plausible kerosene pseudo-critical temperature (~650-680 K [Medium], with p_c ~2.3 MPa [Medium]); Clausius-Clapeyron
is not valid there, read it only as "far above any tested temperature".

Consequences [Medium, on these proxies]:
- **No Jet A case is superheated in bulk.** The hottest cases (up to 593 K) are 17-48 K below T_sat,50; they pass the T10
  onset (550-576 K) by up to 17-43 K, so light-end flashing is possible only at the top temperature level, about 130 K above the knee.
  **At the 449 K knee, Jet A is 100-127 K subcooled relative to its T10 onset and 160-190 K relative to T_sat,50.** Flash
  boiling at chamber pressure cannot produce a knee at 450 K. (The fuel lines sit above p4, so the fuel is even further from
  boiling before it leaves the injector.)
- Only HEFA and GS190 at 589 K reach roughly T_sat,50 (superheat -1 to 0 K at the band midpoint), and they disagree: GS190 rises
  to 21.6-22.0 g/kg there, HEFA drops to 14-17 g/kg.
- A coincidence worth one line, not a mechanism: the Jet A knee (449 K) equals its *atmospheric* D86 T10 (451 K) [Low].

Collapse test (EI_NOx, all 121 cases, superheat = t_fuel_avg - T_sat,50(p4) with h_v = 275 kJ/kg and each case's own p4):

| Model | x = t_fuel_avg: RMSE [g/kg] (AICc) | x = superheat: RMSE (AICc) |
|---|---|---|
| one common line, no fuel terms | **1.88** (158.5) | 2.11 (186.8) |
| one common two-segment curve, no fuel terms | **1.55** (116.4) | 1.61 (125.1) |
| fuel offsets + common two-segment curve | 1.45 (105.6) | **1.35** (87.8) |
| same, without the single 2 MPa case | 1.10 (36.7) | 1.08 (33.2) |
| day offsets + common two-segment curve | 0.73 (-20.7) | **0.69** (-37.4) |
| reference: separate line per fuel | 1.68 (140.2) | -- |

Reading: **the fuels do not collapse onto one curve in superheat** [Verified: computed]. Without fuel offsets superheat is
worse than plain fuel temperature (RMSE 2.11 vs 1.88), because the paraffinic fuels' lower T_sat shifts them right without
lifting their EI. With offsets, a common bend placed in superheat units fits somewhat better, but that gain disappears when the one
2 MPa case is dropped (1.08 vs 1.10) and, with day offsets, it comes from HEFA's 2025 hot points (Jet A + GS190 alone: 0.535 vs
0.554). The common bend in superheat units then sits near -120 K, i.e. well inside the subcooled range, not at zero. Net: no support
for a saturation-controlled threshold [Medium].

![collapse](t115_superheat_collapse.png)

## 3. Circuit attribution (Jet A, matched phi, day FE)

EI_NOx = day_i + b_m T_main + b_pp T_pilot,primary + b_ps T_pilot,secondary; 92 cases, 12 days; CIs = 95 % day bootstrap.

| Coefficient [g/kg/K] | estimate | 95 % CI |
|---|---|---|
| main | 0.019 | -0.046 to 0.041 |
| pilot primary | -0.007 | -0.037 to 0.045 |
| pilot secondary | 0.030 | 0.024 to 0.070 |
| sum (all circuits +1 K) | 0.043 | 0.034 to 0.058 |

Collinearity, within day (what the day-FE fit sees): correlation main/pilot-primary 0.976, main/pilot-secondary 0.942,
primary/secondary 0.946; VIF 23, 25, 10; condition number 11. The main circuit runs between 20 K colder and 100 K hotter than the
pilot primary (median +13 K), and -74 to +63 K relative to the pilot secondary (median -1 K) [Verified: computed].
HEFA is worse (within-day correlations 0.95-0.99, VIF 77-343).

Reading: **the data cannot separate the circuits** [Verified: computed]. Only the sum is identified (0.043 g/kg/K, the familiar
F13 slope). The individual coefficients have CIs spanning zero and of order the whole effect, and the pilot-secondary
"significance" is what one expects when three nearly collinear regressors share one effect; I would not quote it [Medium].
The main-only (and pilot-only) heating test at fixed phi and split is needed to say where the rise lives.

![circuits](t115_circuits.png)

## 4. Sensible-heat arithmetic

Method: Cantera 3.2 HP equilibrium, gri30 thermochemistry (only elements and total enthalpy matter for equilibrium, so the fuel
enters as its C and H atoms with the liquid-fuel enthalpy set by the energy balance). Jet A from the paper's Table 2: H/C 1.900,
LHV 43.18 MJ/kg, giving h_f(liquid, 298 K) = -1.57 MJ/kg and FAR_st = 0.0683. Air O2/N2/Ar 0.2095/0.7808/0.0093 at T3 = 758 K,
p4 = 1 MPa. Heated fuel: h = h_f + cp (T_fuel - 298 K) with cp 2.0-2.6 kJ/kg K [Medium: typical liquid kerosene values; no
source in the repo; liquid cp rises with T to ~2.8-3.0 near 550 K [unverified], which would raise the dT_ad below by up to ~15 %].
Thermal-NO rate: 2 k1 [O]_eq [N2] with k1 = 1.8e14 exp(-38 370/T) cm3/mol/s for O + N2 -> NO + N (Hanson and Salimian 1984, as
tabulated in Turns, An Introduction to Combustion [unverified]). The equilibrium-O factor adds roughly 30 000 K more effective
activation; the "38 000 K only" column is the brief's simpler estimate.

| phi | T_fuel [K] | T_ad cold [K] | dT_ad [K] | NO rate ratio, k1 [O]_eq | ratio, exp(38 000 dT / T^2) |
|---|---|---|---|---|---|
| 1.0 | 300 -> 480 | 2544 | 9.9-12.9 | 1.12-1.16 | 1.06-1.08 |
| 1.0 | 366 -> 589 | 2547-2548 | 12.2-15.8 | 1.15-1.19 | 1.07-1.10 |
| 1.0 | 300 -> 589 | 2544 | 15.9-20.6 | 1.20-1.26 | 1.10-1.13 |
| 0.5 | 300 -> 480 | 1859 | 8.6-11.2 | 1.18-1.23 | 1.10-1.13 |
| 0.5 | 366 -> 589 | 1862-1863 | 10.7-13.9 | 1.22-1.30 | 1.12-1.16 |

d ln(NO)/dT from the 38 000 K term alone: 0.0059 /K at 2544 K, 0.011 /K at 1859 K [Verified: computed].

Measured Jet A (matched phi, day FE): 300 -> 480 K +71 % (linear) to +87 % (two-segment); 366 -> 589 K +69 % (linear) to +48 %
(two-segment); 2026-10-22 alone +65 % for both intervals [Verified: computed].

Reading [Medium on the cp range and the reaction rate, arithmetic Verified]:
- The flame-temperature rise is 10-16 K for a stoichiometric mixture, smaller than the 20-30 K in the r4 review sketch, because
  dissociation absorbs part of the added enthalpy.
- Near-stoichiometric thermal NO rises by 12-19 %, against a measured 48-87 %. In log terms the fuel's sensible heat explains
  about 20-30 % (300 -> 480 K) of the measured rise. Even the 300 -> 589 K upper bound (+26 %) is a third of the measured effect.
- At phi 0.5 the relative sensitivity is higher (+18-30 %), but a 1860 K lean flame makes little thermal NO in absolute terms and
  its NO comes largely through other routes (N2O, prompt) [Medium], so it cannot carry 10-20 g/kg of EI_NOx.

**Paper text (three sentences)**, anchor: after the sentence that introduces the measured fuel-temperature NOx rise in the results:
> Heating the fuel from 300 to 480 K adds 0.36 to 0.47 MJ per kg of fuel, which raises the adiabatic flame temperature of a
> stoichiometric mixture at 1 MPa and 758 K by only 10 to 13 K, because dissociation takes up part of the heat. With the Zeldovich
> rate and equilibrium oxygen atoms, that is 12 to 16 % more thermal NO, while the measured Jet A NOx rises by 65 to 87 % over the
> same range. So the fuel's sensible heat accounts for a quarter of the effect at most, and the rest has to come from where and
> how the fuel burns.

(Source comment for the addition file: `docs/analysis/reviewer_2026-12-15/t115_results.json`, keys `sensible` and
`jetA_measured_ratio_*`. The Zeldovich rate citation must go through WP6 before it is printed.)

## What this means for the paper

1. **Knee:** Jet A NOx flattens above about 450 K (day-bootstrap 68 % 409-458 K), seen within single days, but a smooth saturation fits as well as a sharp knee. Say "the rise slows above ~450 K", and do not report a single linear slope over 300-590 K without that caveat. CO has no such bend.
2. **Superheat:** at chamber pressure the bulk of every fuel stays subcooled (only the light ends reach saturation, and only at the ~589 K level). At the knee Jet A sits 100+ K below even its light-end (T10) saturation temperature, and superheat does not collapse the three fuels. Flash boiling is not the explanation for the knee, and the paper can say so in one sentence.
3. **Circuits:** the three circuit temperatures move together within a day (r 0.94-0.98), so the data identify only the total effect (0.043 g/kg/K). Pilot vs main cannot be separated, and the main-only heating test is the experiment that would.
4. **Sensible heat:** it explains roughly a fifth to a quarter of the rise near stoichiometric (12-19 % vs 48-87 % measured). This is the cleanest argument that the effect is about fuel placement and mixing, and it belongs in the paper.
5. **Caveats to carry:** HEFA's hot points come from one era, GS190 has n = 9, D86 points are bubble-point proxies, h_v and cp are [Medium], and the k1 citation is [unverified] until WP6.
