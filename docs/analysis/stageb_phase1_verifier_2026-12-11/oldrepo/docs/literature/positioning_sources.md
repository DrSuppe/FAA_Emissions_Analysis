# Positioning sources for D26 (lit-review 2026-12-09; two web scouts plus local reads)

Tags: [Verified] = page/PDF read by the architect or scout; [High] = indexed listing read, content from the abstract;
[unverified] = recalled or snippet only, NOT citable. Where a sentence is used in the paper, the bib key is given.

## A. NOx pressure dependence
| Source | What it says (location) | Tag | Use |
|---|---|---|---|
| Correa, S.M. (1993) A review of NOx formation under gas-turbine combustion conditions, Combust. Sci. Technol. 87:329-362, doi:10.1080/00102209208947221 (local PDF, Zotero BQJXX4Y9) | Practical combustors and turbulent diffusion flames scale approximately as P^1/2 (text after Fig. 18, "m = 1/2"); in lean premixed flames the exponent m falls to 0 at low phi and grows richer (Fig. 18, perforated-plate burner with mass flow proportional to pressure so bulk residence time constant); conclusions 4-5: lean laminar and turbulent premixed NOx independent of pressure, N2O route; Aigner et al. 1990 partially premixed injector to 16 atm "scaled strongly with pressure", read as a symptom of near-stoichiometric NO production (p. 350-351) | [Verified] | mechanism frame for n rising with phi: the pressure-sensitive NO forms in the near-stoichiometric (pilot) gas |
| He, Z., Chang, C.T., Follen, C. (NASA Glenn) NOx emissions performance and correlation equations for a multipoint LDI injector, NTRS 20150006709 (DOI not confirmed; venue/year to confirm from the PDF header) | EINOx = K P3^N1 exp(T3/N2) phi^N3; flame tube P3 0.69-1.72 MPa, T3 590-830 K; N1 0.46-0.60 across the fits; P3^0.49 at 735 K, P3^0.48 at 828 K (p. 3) | [Verified by scout, full text] | comparison value for a lean staged liquid injector |
| Rizk, N.K., Mongia, H.C. (1993) Semianalytical correlations for NOx, CO, and UHC emissions, J. Eng. Gas Turbines Power 115(3):612-619, doi:10.1115/1.2906750 | residence-time form (tau - 0.5 tau_ev)^0.5 exp(-71100/T_st); pressure exponent NOT confirmed (snippets conflict) | [High] biblio, [unverified] content | cite only for the form, after reading |
| Leonard, G., Stegmaier, J. (1994) Development of an aeroderivative gas turbine dry low emissions combustion system, JEGTP 116(3):542-546, doi:10.1115/1.2906853 | 90 % NOx reduction claim (abstract); pressure-independence claim not seen in this paper | [High] biblio | do not cite for pressure independence without reading |
| McDonald et al. (2021) AIAA 2021-3480, doi:10.2514/6.2021-3480 (references/, key mcdonald2021aiaa) | this rig, GS190, 10 vs 20 bar at 584 K: pressure exponent between about 0.4 and 0.8 (text lines 334, 507 of the extraction) | [Verified] | prior value on this rig; U8 improves it |
| McDonald et al. journal draft (references/McDonald_EmissionSensitivity_FuelTemperature.txt) | about 0.5 Jet A, about 0.4 FT-SPK (docs/literature/mcdonald_prior_work.md line 31) | [Verified, draft] | prior value; cite only if published |
| Lefebvre 1984 / Lefebvre & Ballal 2010 NOx correlation exponent | not found in a primary text | [unverified] | do not cite until read |

## B. SAF vs Jet A gaseous emissions at pressure
| Griebel, P., Hampp, F., Lueckerath, R., Lammel, O., Grein, T., Sallinen, R., Vilja, ?, Sandberg, ? (2025) Evaluation of current and future aviation fuels at high-pressure RQL-type combustor conditions, JEGTP 147(4):041012, doi:10.1115/1.4066350 | Jet A-1, two HEFA blends, two neat HEFA-SPK in the optically accessible DLR HBK-S RQL rig; pressures up to 10 bar, air preheat to 773 K; "NOx and CO of the tested fuels differed only moderately"; HEFA 10-14 % lower NOx at 673-773 K preheat (results p. 7) | [Verified, author manuscript read by scout; author list to be checked against the publisher page] | closest independent SAF-vs-Jet A rig study; capped at 10 bar, ambient fuel |
| No sector-rig SAF NOx/CO study above 10 bar found (ASME GT 2018-2025, searched by scout) | gap | [Medium] | positioning sentence, hedged |

## C. Fuel temperature
| Wiest, H.K., Heister, S.D. (2014) Experimental study of gas turbine combustion with elevated fuel temperatures, JEGTP 136(12), doi:10.1115/1.4027907 (bib key wiestExperimentalStudyGas2014) | Rolls-Royce 501K combustor, modified injector, Jet A at ambient, 250, 450, 600 F (295-589 K); efficiency drops when combustor pressure is below the fuel vapour pressure ("flashing"); combustor pressure not seen | [High] (abstract snippet; read before quoting numbers) | independent precedent for fuel heating to 589 K |
| Wiest, Larson, Heister, Meyer (2013) AIAA 2013-3689, doi:10.2514/6.2013-3689 | predecessor | [High] biblio | |
| Marchionna, N.R. (1974) Effect of increased fuel temperature on emissions of oxides of nitrogen from a gas turbine combustor burning ASTM Jet-A fuel, NASA TM X-2931 | annular combustor, fuel ambient to 700 K: NOx EI +6 % per 100 K (abstract) | [Verified, NTRS abstract] | historical precedent; our +16-45 % per 112 K (McDonald) is far larger |
| Philo et al. (2023) Fuel 354:129142, doi:10.1016/j.fuel.2023.129142; Hodge et al. (2025) JPP 41(1):53-63, doi:10.2514/1.B39592 | this rig: structure and stability vs fuel temperature | [Verified, in bib] | same-injector optical companions |
| Leads not opened: AIAA 2006-4919 (Georgia Tech, thermal effects on injection), Fuel S0016236122038170 (high-temperature fuel, swirl combustor), "Combustion emission measurements with preheated jet fuel" | | [unverified] | read before citing |

## D. Optical access plus emissions at pressure
| DLR HBK-S (web page, scout): to 14.4 bar, preheated air, Jet A-1, RQL; PIV, OH-LIF, LII, Mie, chemiluminescence plus heated-probe gas analysis | [High] | the closest comparable facility; its published SAF emissions stop at 10 bar |
| Cardiff Optical Modular Staged Combustor, Giles et al. GT2025-152180 (DOI not confirmed): to 6 bara, 450 K, methane so far | [High] | not yet liquid fuel |
| Purdue COMRAD: 5-20 bar, T3 to 785 K, fuel to 596 K, three fuels; PIV (Philo), LII (Murdock), stability (Hodge), FTIR (this work) | [Verified, this project] | |

## Gaps (what the two scouts did not find; [Medium] unless noted)
1. No independent study of liquid Jet A or kerosene heated to 400-600 K at 5-20 bar with NOx and CO in a staged swirl injector (Wiest & Heister: pressure unknown, single circuit; Marchionna: 1974 annular, pressure unknown).
2. No SAF-vs-Jet A gaseous-emissions comparison above 10 bar, and none with fuel temperature varied (DLR capped at 10 bar, ambient fuel).
3. No stated measured n for a pilot/main staged liquid injector with reference velocity held; NASA LDI gives 0.46-0.60 in a flame tube. [Low: NASA PDFs partly unreadable]
Search limits: ASME, T&F, Scholar often blocked (403/429); the scouts read abstracts and two full texts.
