# Journal mechanism paper: prior art on fuel-temperature effects (D44, quorum B, researcher 3)

Date 2026-12-17. Search depth: about 9 web searches plus 8 page fetches, one session. "Verified" = abstract or catalogue page opened this session; "(repo)" = already in repo bib/notes. Full texts of the external papers were NOT read, so mechanisms below are as stated in abstracts only. Bib: `journal_mechanism_lit_2026-12-17.bib`.

## 1. Primary studies (mechanism claimed; evidence type)

### 1a. Heated liquid fuel, gas-turbine combustors
| # | Study | Mechanism claimed | Evidence |
|---|---|---|---|
| 1 | McDonald et al., AIAA 2021-3480, DOI 10.2514/6.2021-3480 (repo, notes in mcdonald_prior_work.md) | Thermal NOx alone cannot explain the rise (adiabatic T up ~5 K per 100 K fuel T); elongated flame, main flame shifts toward injector | Emissions + OH* imaging, GS190 only |
| 2 | McDonald et al., "Emission Sensitivity of a Gas Turbine Combustor to Fuel Temperature" (repo, references/ .pdf; venue/year unconfirmed, draft-like) | Main flame responsible for most NOx rise; "changes to the spray pattern ... increasing the reaction rate of the thermal NOx mechanism in the hottest regions"; hypothesises fuel property differences (Jet A vs FT-SPK) | Emissions only (spray argument not measured) |
| 3 | Philo et al. 2023, Fuel 354:129142, DOI 10.1016/j.fuel.2023.129142 (repo) | Same injector, structure vs fuel T (optical) | Optical; abstract not re-read here |
| 4 | Hodge et al. 2025, JPP, DOI 10.2514/1.B39592 (repo); Murdock et al. 2026 JEGTP, DOI 10.1115/1.4072536 (repo) | Stability and soot vs fuel T, same rig | Optical/LII; not NOx |
| 5 | Wiest and Heister 2014, JEGTP 136(12), DOI 10.1115/1.4027907 (repo) | Efficiency loss when chamber pressure is below fuel vapour pressure (flashing) | Emissions, 5 MW rig, to 600 F |
| 6 | Marchionna 1974, NASA TM X-2931 (Jet-A) [Verified, NTRS 19740007546]: ambient to 700 K, NOx EI +6 % per 100 K; no mechanism in abstract | Emissions only |
| 7 | Marchionna 1973, NASA TM X-2930 (natural gas) [Verified, NTRS 19740006540]: ambient to 800 K, 6 atm, NOx EI +4 to 9 % per 100 K, smallest at highest T3 | Emissions only. Gas fuel has no atomisation, so a fuel-T NOx rise exists without any spray change (see section 3) |
| 8 | Izadi et al. 2024, JEGTP 146:121022, DOI 10.1115/1.4066234 [Verified, DLR elib metadata; abstract via search snippet]: Jet A-1, liquid vs superheated injection; CO and flame length controlled by degree of evaporation, NOx "little change" across configurations | Emissions + flame imaging |

### 1b. Atomisation, evaporation, flashing (not emissions)
| 9 | Lefebvre and Ballal 2010 book, ISBN 9781420086041 [Verified, publisher page] (repo): fuel T lowers viscosity and surface tension, smaller SMD, faster evaporation; standard background | Textbook correlations |
| 10 | Wijesinghe and Khandelwal 2021, Aeronaut. J. 125(1288), DOI 10.1017/aer.2021.6 [Verified, abstract]: SMD correlates with density, viscosity, surface tension across alternative fuels and aromatics | Spray, Rolls-Royce Tay injector, cold |
| 11 | Sher, Bar-Kohany, Rashkovan 2008, PECS (repo) and Lee et al. 2009 Proc. Combust. Inst. DOI 10.1016/j.proci.2008.06.153 (repo, "Flashing flow of superheated jet fuel"): flash-boiling thresholds, superheat raises breakup/atomisation | Review; optical/modelling |
| 12 | Corn et al. 2010, JEGTP, DOI 10.1115/1.4001978 (repo): superheated jet in crossflow, penetration/spray change | Optical |
| 13 | HEFA vs Jet A spray: lower surface tension and higher vapour pressure give slightly smaller droplets; HEFA viscosity can be higher (search snippets only, source pages not opened) [unverified, not in bib] | Spray |

### 1c. Staged / LDI NOx and heated fuel
| 14 | Lu et al. 2020, ASME GT2020-14341 (repo): CFD LDI, 350 to 550 K, NO +48 %, CO -5 %, via better evaporation and mixing | Modelling only; the only heated-fuel LDI NOx study found |
| 15 | He, Chang, Follen 2015, AIAA SciTech, NTRS 20150019481 [Verified, abstract]: multipoint LDI NOx correlation in T3, phi, weak in P3; no fuel T term | Emissions correlation. Also Tacina 2002 (repo) |

### 1d. Supercritical / near-critical
| 16 | Jiang et al. 2026, Aerospace 13(1):13, DOI 10.3390/aerospace13010013 [Verified, abstract]: supercritical vs ambient kerosene (CCA, LPP-type combustor), CO -66.6 %, UHC -68.3 %, efficiency +2 %, better outlet temperature profile | Emissions + temperature; the NOx trend (about -40 % from 500 to 740 K, better mixing, fewer hot spots) came from a search summary of a related BUAA RP-3 LPP paper whose citation I could not open [unverified] |

### 1e. Fuel placement and unmixedness
| 17 | Lyons 1979, NASA TM/NTRS 19790016833 [Verified, abstract]: Jet A flame tube, 600-800 K; non-uniform fuel/air profiles (centre- or edge-peaked) raise NOx strongly vs uniform. Also Lyons 1982 AIAA J. (repo). Evidence: emissions, profile sampling |

## 2. Separation of atomisation from volatility
- Closest: Marchionna 1973 (gas fuel, +4 to 9 %/100 K, no spray) vs 1974 (Jet A, +6 %/100 K). Same combustor family, similar slope: suggests a spray-independent component. Caveat: different test campaigns [High reasoning, abstracts only].
- Izadi 2024 varies evaporation degree, finds NOx nearly unchanged: counter-evidence that evaporation alone drives NOx [Medium].
- No study found that independently sets spray quality and fuel temperature (e.g. heated vs unheated at matched SMD, or gas-phase fuel substituted) in a staged swirl injector at pressure. One search pass: say "to our knowledge".

## 3. Gap statement
Already shown (do not claim as new):
1. NOx EI rises with fuel T in liquid-fuelled combustors (Marchionna 1974; McDonald 2021, draft; Lu 2020 CFD), and in gas fuel (Marchionna 1973).
2. Fuel enthalpy/adiabatic flame T alone is too small (McDonald 2021).
3. CO/UHC fall and efficiency rises with fuel T (McDonald, Wiest, Jiang, Izadi).
4. Spray/mixing change as the proposed cause (McDonald draft, Lu 2020); flashing below vapour pressure (Wiest).
5. Fuel-air nonuniformity raises NOx (Lyons 1979/1982).
6. Pressure dependence of the heated-fuel effect on this rig (McDonald).

Not shown in anything found, which this data set plus planned analyses could show (needs to be backed by the actual results first):
1. The functional form: NOx vs 1/T_fuel is concave (stated in the brief; no prior study reports it; Marchionna gives only a linear %/100 K slope) and what it implies (saturation, a threshold such as flashing, or competing elements).
2. The joint NO, NO2 and CO signature as a mechanism discriminator. McDonald reports NO/NOx vs phi but no mechanistic use. Caution: any NO2 claim must state sampling-line conversion/loss (464 K line).
3. A quantitative network (reactor-network) test of competing elements (spray/placement, pilot-main split, volatility, enthalpy). McDonald 2021 lists this as future work; I found no such published test.
4. A pilot-share bound: how much of the rise can the pilot circuit supply. McDonald main-only heating (+5.5 vs +4.9 g/kg all circuits) gives a direct measurement, so the novelty is the quantitative bound within the model, not the finding that main dominates.
5. Third fuel (HEFA) response vs fuel T, at pressure above 10 bar (positioning_sources.md; one search pass).
Do not claim: first heated-fuel NOx measurement; first evidence that enthalpy is insufficient; first attribution to the main flame.

## 4. Journals (what each expects: [Medium], from general familiarity, NOT checked against current author guidelines; verify before submitting)
- JEGTP (ASME): fits rig-based emissions with engineering relevance; accepts well-documented data plus model; Turbo Expo paper lineage; same venue as Murdock 2026 and Wiest 2014 (the group's prior home). Expects uncertainty analysis, operating-condition tables, engine relevance.
- Proc. Combust. Inst.: expects a new fundamental insight and a clear mechanism, strong tie to chemistry/physics; engineering rig data alone is weak; length limited. Only after the symposium cycle.
- Combustion and Flame: expects mechanism demonstrated by measurement or validated modelling; a reactor-network test with sensitivity analysis suits it, but needs a fundamental claim beyond one rig.
- Fuel: broad, accepts fuel-property and emissions work; Philo 2023 is there; lower bar for mechanism, higher for fuel characterisation (composition, properties of Jet A and HEFA).
- Energy and Fuels: fuel-chemistry focus; weaker fit unless the SAF-property angle dominates.
Suggested fit: Combustion and Flame if the model-based discrimination of mechanisms is the headline; JEGTP if the headline is the dataset and engineering bound.

## 5. Caveats
- External full texts unread; mechanisms are abstract-level. The BUAA RP-3 paper, the HEFA spray snippets, and the "Fuel S0016236122038170" lead remain unopened [unverified].
- McDonald "Emission Sensitivity" venue/year unknown; ask Tim before citing as published.
