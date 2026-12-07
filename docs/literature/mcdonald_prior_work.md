# McDonald et al. prior work on COMRAD fuel-temperature emissions

Source: the two text extractions in `references/`. "[inferred]" = not read in the text. Page/figure data were not extracted (figures garbled), so only text-stated numbers appear.

## 1a. AIAA 2021-3480 (key `mcdonald2021aiaa`)
- Venue: AIAA Propulsion and Energy Forum, 9-11 Aug 2021 (virtual), DOI 10.2514/6.2021-3480. "Effect of Fuel Temperature on Emissions and Structure of a Swirl-Stabilized Flame"; McDonald, Philo, Shahin, Gejji, Slabaugh, Lucht (Purdue).
- Fuel: Shell GTL GS190 only. T3 = 755 +/- 17 K; pilot/total 30.0 +/- 1.0 %.

| P3 [MPa] | air [kg/s] | phi_total | T_fuel,av [K] |
|---|---|---|---|
| 1.00 +/- 0.12 | 0.585 | 0.37-0.50 / 0.37-0.47 / 0.36-0.51 | 373 / 473 / 568 |
| 2.00 +/- 0.06 | 1.170 | 0.33-0.47 | 584 |

- Measurement: probe with five 0.89 mm holes, 514 mm downstream of injector, "the combined sample flow from all the holes chokes upon exiting the test rig"; "wrap-heated lines maintained at 464 K" to an MKS FTIR measuring "CO2, H2O, CO, NOX, and UHC"; 30 s of 1 Hz data, uncertainty = 1 sigma. EI in g/kg fuel; efficiency per SAE ARP1533 (EI_CO/10.109 + EI_UHC/1000 form). Wet/dry basis: not stated. Also 50 kHz OH* imaging.
- Results: NOx EI +20-30% (373 to 473 K), +10-15% at low phi (473 to 568 K), slight decrease at phi>0.45; efficiency up, CO/UHC down with fuel T; pressure exponent 0.4-0.8; NO2 only weakly P-dependent. Pilot and main heated together (pilot-main dT max 20/44/49 K).
- Mechanism: "the thermal NOX mechanism alone cannot be responsible for the observed increase in NOX" (adiabatic flame T rises only ~5 K per 100 K fuel T, ~0.16 g/kg). "Further imaging studies or chemical kinetics-based modeling are needed to explain this phenomenon". Future work lists reactor network modeling.

## 1b. Journal manuscript (key proposed: `mcdonald2023emsens` [inferred year])
- Venue/status: the extraction states no journal, year, DOI or "in review" mark. Text contains unfilled placeholders ("residence time ... was X.X ms", "below XXX K", "Figs. 1(a) and ??"), so it is a draft [inferred]. Funding: FAA ASCENT Project 67. Get venue/DOI from Tim before citing.
- Fuels Jet A, FT-SPK (GS190). T3 755 K, pilot/total 0.30.

| Cond. | air [kg/s] | P3 [bar] | phi_total | T_fuel,avg [K] |
|---|---|---|---|---|
| 1-A | 0.59 | 9.7 | 0.39-0.52 | 366 |
| 2-A | 0.59 | 9.7 | 0.37-0.52 | 478 |
| 3-A | 0.59 | 9.7 | 0.37-0.51 (+0.56, 0.61 FT-SPK) | 589 |
| 3-B | 1.18 | 19.4 (text: 18.4) | 0.37-0.51 | 589 |
| main-only | 0.59 | 9.7 | 0.52 | main 366-603, pilot <345 K |

- Measurement: probe with five 0.38 mm holes, choked, water-cooled, TBC-coated; "maintained at 464 K by wrap-heated tubing to prevent water condensation" to MKS MG2030 FTIR; CO2, O2, H2O, CO, NO, NO2, UHC; 20 s of 1 Hz data. NOx = NO + NO2; EI g/kg; carbon balance mean 1.017, all within 5%. Basis (wet/dry) not stated.
- Results: Jet A NOx EI +16-45% (366 to 478 K) and +2-25% (478 to 589 K); FT-SPK +16-21%, then "little change". Up to +72% total (abstract). Efficiency +0-1% for Jet A, none for GS190. Pressure exponent ~0.5 (Jet A), ~0.4 (FT-SPK). NOx EI falls beyond phi ~0.51 (pilot rich). Main-only heating (366-603 K): +5.5 g/kg vs +4.9 g/kg all circuits (366 to 589 K).
- Fuel difference: "NOX emissions are also similar, with no clear trend in fuel sensitivity observed." (at 589 K, 3-A); but heating response differs (above), and "It is hypothesized that differences in the two fuels' thermophysical or chemical properties are contributing factors."
- Mechanism: "It is concluded that the main flame is responsible for most of the rise in NOX associated with fuel heating." Conclusion: "the increased NOX emissions were caused primarily by changes to the spray pattern from the injector, increasing the reaction rate of the thermal NOX mechanism in the hottest regions of the flame." Also: since NOx EI vs CEA flame temperature is not colinear, enthalpy alone does not explain it. Spray/mixing mechanism is argued, not measured [inferred].

## 3. Sampling line
Both: multi-hole choked in-duct probe (water-cooled in 1b) -> wrap-heated line at 464 K -> MKS FTIR. 464 K is stated as water-condensation prevention only. Neither paper discusses NO-NO2 conversion or NO2 loss in the line, line length/material, residence time, or wet/dry correction. 2021 paper does report NO/NOx ratio (rises with phi, levels near 0.50) and speculates on rich pilot oxygen deficit, without considering sampling artefacts.

## 2. McDonald vs GT2027

| Topic | McDonald claim | Gap for GT2027 |
|---|---|---|
| Fuel T on NOx | +20-30% (373-473 K) GS190 (2021); +16-45% Jet A (1b) | Phi sweeps at three T_fuel with HEFA-SPK added |
| Fuel T on CO/UHC | Down with T; Jet A efficiency +0-1%, GS190 none | Adds HEFA; line-aware CO/UHC |
| Jet A vs GS190 | "no clear trend in fuel sensitivity" at 589 K | HEFA third fuel; response differences explained in model |
| Pressure | exponent 0.4-0.8; ~0.5/0.4 | Not extended unless GT2027 varies P3 [inferred] |
| Mechanism | main flame dominant; spray pattern; "Further ... modeling are needed" | Model-based test of attribution |
| Sampling line | 464 K line, no conversion discussed | Model of line chemistry |
| NO2 speciation | NO/NOx ratio vs phi, NO2 not explained | Speciated NO/NO2 with line effect |
| Pilot-only | Not run (pilot fixed 30%; main-only heating) | Pilot-only operation |
| Phi sweeps | Yes, 0.33-0.61 | Three T_fuel sweeps, extended fuels |
| Model | Listed as future work | Reactor network of combustor plus sampling train |

## 4. Introduction sentences
1. Earlier studies on this injector measured higher NOx emission indices with heated fuel for Shell GTL GS190 (mcdonald2021aiaa) and for Jet A and GS190 at 10 and 20 bar (mcdonald2023emsens), with the main-circuit heating attributed as the dominant contributor.
2. These works argued that fuel enthalpy alone does not explain the increase and proposed spray-pattern changes as the cause, while noting that imaging or kinetics modeling would be needed to confirm it (mcdonald2021aiaa; mcdonald2023emsens).
3. The present study extends this dataset with HEFA-SPK, pilot-only operation, phi sweeps at three fuel temperatures and speciated NO/NO2, and uses a reactor-network model of combustor and sampling train to test these attributions.
