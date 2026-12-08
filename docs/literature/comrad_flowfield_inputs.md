# COMRAD flow-field inputs for the Stage A reactor network

Scout note, 2026-12-08. Read-only literature pass over the Zotero storage and `references/`. Spec consumers: `docs/specs/crn_stage_a.md` sections 3.2, 3.3, 5. Tags: [Read] = number/statement read in the extracted PDF text; [Not found] = searched, absent; [Derived] = arithmetic from read numbers; [Guess] = no source.

## 1. PDFs actually read (text extracted with pdftotext; keyword-searched, then the relevant sections read)

- Philo et al. 2023, Fuel 354:129142 (Zotero 6KI73UUQ) - main source; read sections 2, 4.1, 4.2, 4.5, Table 1.
- McDonald et al. 2021, AIAA 2021-3480 (Zotero M2SC3VUE) - OH* section B (flame length) and intro.
- Hodge et al. 2025, JPP 41(1) (Zotero G532XB3Z) - Sec. B flow description, Fig. 4 text.
- Murdock GT2026 LII (`references/2026_TurboExpo_Murdock_LII.txt`) - injector/flow-feature description, pilot-only text.
- Zhang 2019 PhD dissertation "Analysis Techniques for Characterizing High Power Turbulent Swirl Flames" (Zotero NN6QEWUF / S6SR98UV) - ch. 2 only (older ACE-rig configuration, 700 K).
- Slabaugh et al. 2015, Exp. Fluids (5 kHz OH-PLIF/PIV; Zotero 4WCTXZVK) - burner description, Table 1.
- Slabaugh et al. 2014, RSI (Zotero UT95H4WE) - keyword search only: no flow-field numbers (rig paper). Not read in full.
- Not in Zotero (or not found by file name): Philo et al. 2021 Proc. Combust. Inst. 38 (100 kHz PIV); Philo PhD thesis 2023; Shahin PhD COMRAD part (the Shahin PDF in Zotero is the micromix H2/NH3 work, different injector, not read); Murdock JEGTP 2026 (only GT2026 text); McDonald ASCENT reports (not searched in Zotero; library note lists them as web-read); Zhang et al. 2017/2019 papers (only the dissertation).

## 2. Table

Common Philo 2023 conditions (Table 1, p.5-6 [Read]): P3 1.01-1.07 MPa (case D-1: 2.02 MPa), mdot_air 0.585-0.601 kg/s (D-1: 1.186), T3 752-762 K, phi 0.362-0.436, pilot fuel 29.5-30.3 % of total, fuel temperature 294-589 K, fuel Shell GTL GS190. Reference case A-1: 1.054 MPa, 0.595 kg/s, phi 0.364, 30.3 % pilot, Tfuel 367 K. Injector is the single piloted liquid-fueled swirl injector in COMRAD.

| Quantity | Value | Units | Condition | Source (page/figure) | Tag |
|---|---|---|---|---|---|
| Reverse-flow mass flux or recirculation ratio (IRZ or CRZ) | none reported | - | - | Philo 2023, Hodge 2025, Zhang diss., Slabaugh 2015 searched | [Not found] |
| Pilot exit diameter Dj (numeric) | not stated; all lengths given as x/Dj, y/Dj | - | - | Philo 2023 Fig. 2 and p.3 "All subsequent images are shown with dimensions normalized by the pilot injector exit diameter, Dj" | [Not found] |
| Heat-release extent, axial | "the majority of the heat release occurs within one pilot injector diameter of the burner face" | x/Dj < ~1 | A-1 (1.05 MPa, 367 K, phi 0.364) | Philo 2023 Sec. 4.1, Fig. 9(a), p.6 | [Read] |
| Pilot flame radial position | pilot flame near y/Dj = 0.5 | y/Dj | A-1 | Philo 2023 Sec. 4.1 "pilot flame located near y/Dj = 0.5 and the main flame stabilized around y/Dj = 1.0", Fig. 9(b) | [Read] |
| Main flame radial position | around y/Dj = 1.0; main-flame wings y/Dj 0.9-1.3 | y/Dj | A-1; wings in Fig. 11(b) | Philo 2023 Sec. 4.1, 4.2 | [Read] |
| Pilot flame anchoring | "anchored upstream of the injector exit"; main flame ignites ~x/Dj = 0.25 downstream | x/Dj | A-1 | Philo 2023 Sec. 4.1 (before Fig. 10) | [Read] |
| Pilot/main impingement point | x/Dj ~ 0.75 | x/Dj | Jet A and GS190 ambient/heated, 1.0 MPa, 760 K, 825 Hz-unstable cases | Hodge 2025 Sec. B, Fig. 4c: "impinges with the higher velocity outer main flow (1) at around x/Dj ~ 0.75" | [Read] |
| IRZ location | between pilot and main flows, downstream of bluff body, spanning y/Dj ~0.5-1.0 (shear layers either side); size insensitive to fuel temperature | y/Dj | A-1, B-1, C-1 | Philo 2023 Sec. 4.1 (Fig. 7, 10), Fig. 13(b) | [Read] |
| IRZ axial extent | not given as a number; closes where pilot and main flows impinge (~0.75 Dj, Hodge) | - | - | Hodge 2025 Fig. 4c | [Read] (qualitative) |
| CRZ extent | not quantified; Zhang: "the CRZ ... greatly extends downstream" (beyond the PIV window); Philo: CRZ not axisymmetric (rectangular chamber), no extent given | - | 1.0 MPa, 700 K, 500/360/390 kW (Zhang) | Zhang diss. Sec. 2.2, p.10-11 | [Read] (qualitative) |
| Flame length vs fuel T and P | flame lengthens strongly 373 -> 473 K, weakly 473 -> 568 K; longer at 2.0 than 1.0 MPa; no mm values in text | - | 1.0 and 2.0 MPa, T3 755 K, phi 0.33-0.51, Tfuel 373-584 K | McDonald 2021 Sec. B, Figs. 9-10, p.8 | [Read] (qualitative) |
| Flame length (mm or x/Dj) | not stated numerically | - | - | Philo 2023 notes OH* decay slows with Tfuel but attributes it to higher equilibrium OH*, not necessarily longer flame (Sec. 4.2) | [Not found] |
| Axial velocity: CRZ/IRZ boundary | iso-contour Vx = 5 m/s used to follow shear layers; Vx = 0 stagnation line not used | m/s | all cases | Philo 2023 Sec. 4.4, Fig. 13 | [Read] |
| Pilot and main exit velocities | not given; vector validity limits 100 m/s radial, 150 m/s axial/out-of-plane; Slabaugh 2015 cites high velocities >80 m/s and mean ~40 m/s in a probe region; Zhang: Re (unburned, inlet) 140,000 pilot / 105,000 main | m/s, - | Zhang: 1.0 MPa, 700 K | Philo 2023 Sec. 3.1; Slabaugh 2015 Figs. 12, 14; Zhang diss. p.10 | [Read] (not exit velocities) |
| Swirl numbers | not stated; only "high swirl numbers (S > 0.6)" cause a CRZ (general statement) | - | - | Philo 2023 intro; McDonald 2021 intro | [Not found] for this injector |
| Pilot-main interaction | "In the IRZ, combustion products from the pilot flame mix with the reactants for the main flame, which pre-heats the main reactants and helps ignite and stabilize the main flame." | - | A-1 | Philo 2023 Sec. 4.1 (Fig. 10 discussion), p.7 | [Read] |
| CRZ role | "The CRZ ... supplies high-temperature combustion products to the base of the pilot flame, enabling stabilization of the pilot flame upstream of the injector exit." | - | A-1 | Philo 2023 Sec. 4.1, p.7 | [Read] |
| Main flame is leaner than pilot | "The main flame is operated more fuel lean compared to the pilot flame, so the main reactants require combustion products from the pilot to ignite and stabilize" | - | A-1 | Philo 2023 Sec. 4.1, p.7 | [Read] |
| Pilot flame sits in IRZ shear layer; main flame in the pilot/main impingement shear layer | stated | - | A-1 | Philo 2023 Sec. 4.5 (Fig. 18a) | [Read] |
| Chamber geometry | 4 windows 380 x 180 mm optical access per side; rectangular chamber, height/width ~1.4; 2D contraction to aspect ratio 0.75 after the primary zone; windows film-cooled with N2 at constant fraction of main flow | - | - | Philo 2023 Sec. 2.1 | [Read] |
| Older ACE-rig geometry (different chamber) | 105 mm square, 230 mm long, 2:1 contraction; pilot/main separated by bluff-body ring with ~10 mm gap between nozzle exits | mm | 0.6-1.8 MPa, 700 K, phi 0.55 | Slabaugh 2015 Sec. 2.1 | [Read] (not the FAA hardware) |

## 3. What this gives the model

Window section: 5.57 x 3.91 in = 141.5 x 99.3 mm cross-section, 4.17 in = 105.9 mm long, V = 1.488 L (spec). Philo's PIV/OH* field of view starts at the injector face; the window section is 106 mm long.

**Flame-zone volumes (V_PP + V_PS + V_M).** The one hard number is that most OH* heat release lies within x/Dj ~ 1, between y/Dj ~0.3-1.3 (pilot at 0.5, main wings 0.9-1.3). Approximate that region as a cylinder of radius 1.3 Dj and length 1.0-1.5 Dj: V ~ pi (1.3 Dj)^2 (1.5 Dj) = 8.0 Dj^3 [Derived]. Because Dj is not stated in any text read, the fraction of 1.488 L is a function of Dj. Sensitivity, [Guess] values of Dj used only to show scaling: Dj 20 mm gives 64 cm3 (4.3 %); 25 mm gives 124 cm3 (8.4 %); 30 mm gives 215 cm3 (14 %). So the combined flame-zone fraction of the model's window volume is plausibly 0.04-0.15, versus the spec default 0.10 + 0.10 + 0.40 split of 0.2 for pilot+main flames (0.1 each): the default is at or above the upper end of this bracket unless Dj is near 30 mm. Pilot flame is anchored inside the injector exit and is smaller than the main flame wing region at larger radius (y/Dj 0.9-1.3 has more volume per unit length), which supports V_PP <= V_M. This reasoning is geometric only; OH* is line-of-sight and "does not provide quantifiable certainty in the spatial location of maximum heat release" (Philo 2023 Sec. 4.1).

**Recirculation volume (R = IRZ + CRZ).** The IRZ is a thin annular region y/Dj 0.5-1.0 closing near x/Dj ~ 0.75: V_IRZ ~ pi (1.0^2 - 0.5^2) Dj^2 (0.75 Dj) = 1.8 Dj^3 [Derived]: 14 cm3 (1.0 %) at Dj 20 mm, 49 cm3 (3.3 %) at Dj 30 mm [Dj Guess]. The CRZ extends beyond the PIV window (Zhang) and the chamber is non-axisymmetric, so its volume inside the 106 mm window is bounded by a cylinder of radius 0.5 Dj to 1.0 Dj over the full 106 mm: Dj 20 mm gives 33 cm3 (2.2 %) to 133 cm3 (8.9 %); Dj 25 mm gives 52 cm3 (3.5 %) to 208 cm3 (14 %) [Derived, Dj Guess]. Thus R of roughly 0.03-0.17 of the window is the data-consistent bracket, versus the spec default 0.40 (which is the largest default and appears high; it also counts the "volume where the recirculated gas is" and not just the reverse-velocity region, so the default is not excluded by a strict reading, but nothing read supports it). Recommend scanning R in 0.1-0.4.

**Bounds on r_p and r_m.** No mass-flux number was found, so only qualitative bounds are supported:
- r_p > 0: the CRZ "supplies high-temperature combustion products to the base of the pilot flame" and the pilot flame is anchored inside the injector exit, so pilot reactants meet hot recirculated product. A value of 0 would contradict this. No upper bound beyond 1 from data.
- r_m small but not 0: the main flame "requires combustion products from the pilot to ignite and stabilize" via the IRZ, and the main flame sits in the pilot/main shear layer. The IRZ is thin (about 1.8 Dj^3 versus main-air jet volume flux through y/Dj 1.0-1.3), so a small fraction of main flow is entrained. Keeping r_m << r_p (default 0.05 vs 0.5) is consistent in order of magnitude; the data supports r_m in (0, r_p), not the value.
- The R PSR also receives main-flow entrainment only via the IRZ shear layer; pilot products reaching the main flame are IN the model if r_p products leave R toward the mixer - check that the R outflow reaches the main bank (spec section 3.2 topology), since Philo's statement is about products moving from pilot to main.
- Quantitatively closing r_p/r_m needs the mean 3-component velocity fields of Philo 2023 (2000 vector fields per case, cases A-1..E-2 at the FAA-like 1.0 MPa, 752 K, 0.595 kg/s, 30 % pilot). Integrating negative Vx over y at fixed x with density from an equilibrium estimate gives the reverse mass flux; ask Slabaugh group for these fields (axisymmetry is imperfect: the CRZ is asymmetric).

## 4. Still unknown

1. Numeric pilot exit diameter Dj (needed to turn every x/Dj, y/Dj into mm; probably in drawings or Philo PhD thesis, not in text read).
2. Reverse-flow mass flux or recirculation ratio for IRZ and CRZ; velocity-field integrals not published in any paper read.
3. IRZ and CRZ axial/radial extents in numbers (only qualitative; CRZ goes beyond the PIV field of view).
4. Flame length in mm or x/Dj (McDonald 2021 gives trends only; Fig. 10 may have axial profiles, not digitized).
5. Swirl numbers for pilot and main swirlers; pilot and main exit velocities and the air split between pilot and main.
6. PIV at the FAA emissions conditions (spec says it does not exist); Philo's cases are 1.0 MPa, 752 K, phi 0.36-0.44, 30 % pilot, GS190, close to but not the same as phi 0.49 of Murdock.
7. Philo et al. 2021 PCI, Philo PhD thesis 2023, Shahin PhD (COMRAD part) and Zhang et al. 2017/2019 papers are not in the Zotero storage by file name; they may hold the Dj and swirl numbers.
8. Zhang dissertation data are for an older burner/chamber (ACE, 105 mm square), not necessarily the FAA hardware; use only qualitatively.
