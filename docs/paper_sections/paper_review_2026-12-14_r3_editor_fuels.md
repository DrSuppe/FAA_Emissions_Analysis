# Review 3 (associate editor, alternative fuels): "Effect of Fuel Type and Temperature on Emissions in High-Pressure Swirl Stabilized Flames" (GT2027-203162 draft)

Read: all of main.tex plus ei_tfuel, ei_phi, model_meas, pressure_exponent. Placeholders ([U6], [U7], [T42], empty Acknowledgments, "CITE-NEEDED" comments) are noted, not penalised. Literature items from memory are marked [unverified].

## 1. Summary

1. Gaseous emissions (FTIR, ARP1256 probe) of Jet A, HEFA-SPK and Shell GS190 from a piloted, partially premixed liquid swirl injector (COMRAD): 262 cases, 291-596 K fuel, phi 0.26-0.61, mostly ~1 MPa.
2. A film-aware carbon-balance reduction is validated against the facility code, with a metered-to-carbon-balance ratio as a probe-representativeness check.
3. Findings at ~1 MPa: EI_NOx rises ~0.040 g/kg/K (Jet A) and ~0.024 (HEFA) with fuel temperature at fixed phi; CO falls 15-20 % per 100 K; GS190 CO is 0.83x and HEFA 1.30x Jet A.
4. A 1-2 MPa pressure exponent at 589 K only: n = 0.57 (Jet A), 0.43 (GS190).
5. A four-parameter Cantera reactor network gets NOx level and CO trends but captures only 8 % of the NOx fuel-temperature slope and misses lean and pilot-only CO.

Decision-letter contribution: "The paper adds a large, carefully reduced gaseous-emission data set for heated Jet A, HEFA-SPK and a GTL solvent in a staged swirl injector at engine-relevant pressure, shows that fuel heating raises NOx and lowers CO, and shows that a simple reactor network cannot yet explain why."

## 2. Conference verdict (Turbo Expo): MAJOR REVISION (accept after a restructure, not a new campaign)

The data are valuable and rare, so this is not a reject. But as written it is a data report and a model post-mortem bound into one paper, and the draft reads as two papers. (Your memory notes a two-paper split; the text does not yet honour it.)

Strengths, ranked:
1. Heated-liquid-fuel gaseous emissions to 590 K at 1-2 MPa are genuinely scarce. The matched-phi slopes (Sec. "Effect of Fuel Heating on the Pilot-and-Main Flame") are the headline and are well controlled for phi and T3.
2. Unusual honesty: caveats on closure era, n=3 GS190 slope, formal vs realistic exponent uncertainty, model failure on NOx slope. I would keep all of it.
3. Reduction rigour (film nitrogen test of three hypotheses, 2e-14 reproduction of facility code, replicate scatter 0.017/0.059 vs floors).
4. Clean figures for ei_phi and ei_tfuel (filled/hollow "in-band/off-band" convention is good).

Weaknesses, ranked:
1. **The paper's own thesis is unresolved.** Title and abstract promise "effect of fuel type and temperature"; the model section concludes "This paper does not attribute the fuel-temperature NOx rise with the model," and the per-zone NO budget is "forthcoming" (stated three times). A reader gets a phenomenon, no mechanism. For a conference paper that is acceptable only if the framing is changed (see below).
2. **Roughly half the text is reduction and model-diagnostics detail** (Morris screening, Gauss-Hermite bins, Huber loss, closure at 1e-8) while the fuel science gets a few paragraphs. Balance is wrong for the venue and for ASME length.
3. **Fuels are not characterised** (Sec. 4 below). "Provisional" H/C and LHV from "facility legacy values" in Table 2 underlie every between-fuel claim.
4. **HEFA-vs-GS190 CO ordering is the most interesting fuel result and the least secure**: "The HEFA-SPK points come from two campaign eras with a carbon-closure residue..." Era confounds fuel. 
5. **Several results are n=3 / one day / one configuration** (GS190 slope, GS190 exponent, all pressure data at one T_fuel).
6. Unfinished placeholders ([U6] in abstract-level claims, e.g. "Pilot-and-main exit CO is quantified within [U6]") make the model claims non-checkable.

Must change for acceptance:
- Reframe the title/abstract around what is demonstrated (measured trends and a model that tests candidate mechanisms), or deliver the NO budget. Do not promise attribution.
- Fill Table 2 from lot certificates (H/C, aromatics, distillation, density, viscosity); remove "provisional".
- Resolve or quarantine the HEFA CO ordering (see 4).
- Move model screening/closure detail to a supplement or the second paper; cut to the ASME page limit (I could not verify the Turbo Expo limit; ASME conference papers have typically capped at ~10 pages in this template [unverified]; this draft is certainly longer in text mass than the template allows).
- Complete [U6]/[U7]/[T42]; delete the empty "Diagnostics" heading (it is followed by a second "Combustor" subsection that is really the sampling system).

## 3. Journal verdict (J. Eng. Gas Turbines Power)

As it stands I would not send it to review; I would desk-return with encouragement. Likely outcome after review as is: major revision leaning reject, on (a) no mechanism, (b) no fuel characterisation, (c) novelty claims resting on "to the authors' knowledge."

What separates the conference from the journal version here:
- Depth: journal needs the NOx fuel-temperature mechanism (what changes: spray/vaporisation, prevaporisation degree, local phi distribution, pilot/main flame position, recirculation preheat), not just its size.
- Novelty: conference can report a data set; journal needs a transferable result (e.g. a scaling of dEI/dT_fuel with something measurable).
- Validation breadth: the model is calibrated on one fuel, one rig, one mode; 11-42 % of NOx cases within the replicate band after "no refit". Journal reviewers will not accept a factor-of-two pass criterion for NOx whose total trend is only ~11 g/kg over 285 K (a factor of two is larger than the effect being modelled).
- Generality: pressure data (3 days, 1 T_fuel, 1 GS190 day, 0 HEFA) cannot support general conclusions.
- Literature: engagement is competent on NOx pressure exponents and heated fuel, thin on SAF/GTL fuel-property effects (Sec. 4).

Work list for a journal version, with my estimate of type:
| Item | Type |
|---|---|
| Per-zone NO budget (thermal / prompt / N2O / NNH) over T_fuel and P | new analysis (model exists) |
| Fuel characterisation table, surrogate for HEFA/GS190 mechanism | writing + small analysis (certificates, GCxGC if available) |
| Droplet/spray proxy: vaporisation and Sauter mean diameter change vs T_fuel (flash/superheat) from existing PDA/spray work on this injector | analysis of existing data or literature; possibly new experiment |
| Disentangle era from fuel for HEFA CO (replicate Jet A/HEFA back-to-back on one day, same config) | **new experiment** |
| Pressure scan at 366/478 K, HEFA at 2 MPa, more GS190 days | **new experiment** |
| T3 scan at fixed everything else | **new experiment** (T3 effect "not resolved") |
| Probe/line check (line-test candidates exist, 123 cases) NO2 wall loss | analysis + small experiment |
| Literature section on SAF/GTL NOx/CO | writing |
Rough split: ~35 % writing, ~35 % new analysis on existing data/model, ~30 % new experiments (the three experiments above are what a referee will insist on).

## 4. Fuels scrutiny

**Characterisation: inadequate.** Table 2 gives only H/C, M and LHV, labelled "provisional ... facility's legacy values." Missing for a fuel-effects paper: aromatic and naphthene content (Jet A is the only aromatic fuel; its aromatic fraction, typically 15-25 vol% [High], is never stated), iso/normal paraffin split (HEFA is mostly iso-paraffins; GS190 is a GTL solvent whose branching and carbon-number range differ [Medium]), distillation curve (T10/T50/T90/FBP), density, kinematic viscosity vs temperature, surface tension, and, most relevant here, vapour pressure/volatility at 366-589 K. Because the paper's second variable is fuel temperature, the temperature dependence of viscosity and surface tension and the fraction of the fuel above its boiling range at the injector (several fuels at 589 K at ~1-2 MPa are near or above the lower-boiling cut's saturation temperature; whether the fuel flashes in the injector is never discussed) are not optional. The statement "HEFA-SPK and Fischer-Tropsch solvents contain almost no aromatics" is true in general but is not measured here. Also: HEFA-SPK is listed with H/C 2.162 and GS190 2.153 versus Jet A 1.900; the introduction attributes fuel differences partly to H/C, but the Jet A H/C 1.900 is a nominal value, not a lot measurement. H/C moves FAR_st and therefore phi by a few percent, and phi is the strongest covariate for NOx, so provisional H/C leaks directly into the "matched phi" comparison.

**Controlled comparison: partly.** Matched phi, matched T_fuel bins (+-30 K), matched P4 (0.91-1.03 MPa) and T3 (758 +-7 K) are good. Gaps:
- Matched on *metered phi*, not on adiabatic flame temperature. With H/C 14 % higher, at equal phi the paraffinic fuels have slightly different T_ad (typically a few K lower to similar for same phi [Medium]); the paper should state T_ad at each matched condition, because NOx differences of 5-10 % are of that order.
- Fuel and campaign are confounded (HEFA across two eras; GS190 only in P+M and mostly at 589 K, 13 of 30 cases). Table 1 shows GS190 has 7 cases at 366 K and 7 at 478 K.
- Atomiser state differs across fuels at the same T_fuel because viscosity/surface tension differ; "same T_fuel" is therefore not "same spray." The paper cannot separate fuel-property effects on spray from chemistry effects.
- Injector configuration changes across days (configs 4 and 7) and the fuel comparison is not demonstrated to be within one configuration.

**Fuel vs fuel-temperature effect: separated only in structure, not in mechanism.** The slope analysis does isolate T_fuel *within* each fuel at fixed phi, which is good. But the fuel difference in slope (HEFA 0.57x, GS190 0.34x of Jet A) is a statement about interaction, and the paper offers no explanation. It also contradicts nothing it says about chemistry: since the model runs HEFA and GS190 "with the Jet A mechanism," any chemistry-driven fuel difference is excluded by construction, so the model cannot comment on fuel effects at all. The "hold-out" labelled HEFA/GS190 is therefore a test of fuel-temperature and flow inputs, not of fuel. I would not call it "fuel transfer."

**Literature on SAF/GTL at matched conditions, and engagement.** The paper cites Griebel et al. 2025 (RQL rig), He et al. 2015 (LDI exponents), Correa 1993, Marchionna 1974, Wiest 2014, McDonald 2021. Missing or thin, from my own knowledge (all [unverified] unless you confirm):
- Moore et al., "Characterization of emissions from aircraft burning alternative fuels / Alternative Aviation Fuel Experiment (AAFEX), Nature 2017 (soot)" and AAFEX/ACCESS campaigns for HEFA/FT NOx, CO nearly unchanged vs Jet A in engine tests [unverified]; Lobo et al., ACCESS/AAFEX papers on gas-phase emissions of CFM56 with FT and HEFA blends [unverified].
- Corporan et al., "Chemical, thermal stability, seal swell, and emissions studies of alternative jet fuels," Energy & Fuels 2011 [unverified].
- Colket et al., "Identification of Jet Fuel Property Effects on Combustor Performance" / Jet Fuel Property Effects (Colket, Heyne, Rumizen et al., J. Propulsion Power 2017, "Overview of the National Jet Fuel Combustion Program") [unverified]. Directly relevant: they relate lean blowout and emissions to derived cetane number and H/C, not just aromatics.
- Edwards, "Reference jet fuels for combustion testing," AIAA 2017-0146 [unverified]; Dooley et al. on surrogates for FT/HEFA fuels (Combust. Flame 2012) [unverified].
- Heated-fuel / fuel temperature effects: Lefebvre and Ballal, Gas Turbine Combustion (textbook, ch. on atomisation and NOx) for T_fuel effects on SMD and evaporation [High that it exists]; Ballal and Lefebvre as already cited.
- Hydrogen-content and flame-temperature view of NOx at fixed phi: Lefebvre-type correlations (Rizk-Mongia is cited).
The paper acknowledges "moderate differences" from Griebel and otherwise treats the fuel question as under-documented. I would not accept "remains poorly documented" (Introduction) without these engine-test sources; the claim is overstated. The consensus I recall: at matched thermodynamic conditions HEFA/FT fuels change NOx by small amounts (order of a few to ~10 %) with CO and UHC differences more sensitive to volatility, spray and ignition chemistry than to H/C [Medium]. That framing is where your HEFA CO +30 % and GS190 CO -17 % would be interesting, and it is not discussed: two paraffinic fuels with near-identical H/C have opposite CO sign. The only explanations that fit are not H/C: distillation range / volatility / viscosity (spray, film/fuel-wall interaction in the pilot), or an artefact (era). Say so.

**Fuel-heating relevance to real engines.** Weakly argued. The introduction cites Huang et al. 2004 (fuel-cooled thermal management) and Widegren 2008 (decomposition kinetics) in one sentence. Fuel temperatures of 366-589 K at the injector are at the upper end: thermal-oxidation (coking) limits for jet fuel are commonly quoted around 420-450 K bulk for oxidative deposition and ~ 650 K for pyrolysis [Medium, from memory; Hazlett/Edwards literature, [unverified]], so 589 K is a supercritical-adjacent, advanced-engine case. The paper should (a) give the T_fuel range that actual or projected engine architectures reach at the injector with source, (b) state that at 589 K and 1-2 MPa the fuel is below T_crit (~ 640-690 K for jet fuels [Medium]) but possibly above bubble point for lighter cuts, so flashing is possible, and (c) say whether the dissolved-oxygen/residence-time control (nitrogen sparge, short heater-to-injector time) is quantified. Nothing is shown to demonstrate no decomposition at 589 K: no measurement of fuel composition after heating, so a fuel-property change (cracked light ends) could contribute to the NOx slope and the CO decline. This is a confound I would ask the authors to rule out, at least with residence time and a literature kinetic estimate.

## 5. Structure, writing and figures

Readability for outsiders:
- Undefined or internal: "line-test candidates," "P4" (never defined; nomenclature has P3), "era," "sampling train," "closure," "film set 1/2," "[U6]," "volumeless mixer," "return split b," "PSR bank," "Morris mu*." "Era" and "campaign" are used for the same thing; define once.
- Nomenclature lists many symbols never used in the main text (beta, h) and omits P4, S, r_p, r_m, L_e, q, mu*.
- Stray "[U6]" appear in results prose and in the conclusion; "Eq. (3)" is hard-coded in the nomenclature rather than \ref.
- Duplicate sentence: "Each fuel enters at its own measured circuit temperature." appears twice in Network Structure. Second subsection in "Diagnostics" is titled "Combustor." The abstract has an empty-looking "Diagnostics" heading above it.

Abstract vs body: the abstract is ~400 words against the template's stated 200-word limit (the template comment itself says "200 words or less"). It contains model internals (four parameters, 89-95 %) that belong in the body. Consistency: abstract GS190 CO ratio 0.83, HEFA 1.30 matches; abstract "CO falls ~15-20 %" matches. Abstract states 5.5 +-0.2 g/kg per 0.1 phi pooled; Results sec. phi quotes 5.7/6.1/4.6 per fuel; fine, but Fig. ei_phi legends give 5.3/5.8/4.2 at 366 K and different values at other levels, with no statement on which regression the legend shows. A 4.2 vs 6.6 spread among levels exceeds the quoted +-0.3 errors, i.e. the "formal" uncertainty understates the real spread.

Conclusions vs evidence:
- "Fuel heating is the main lever" is supported at 1 MPa and ~0.49 phi for Jet A; the standardised-coefficient comparison (0.16 vs 0.18) is built on T3 that varies 7 K, so "T3 is weak" is an artefact of its range, which the text half-acknowledges. Do not put "as strong a lever as phi" in the conclusion without that qualifier.
- "Every bound stated here is parametric and not structural" (last sentence) contradicts the body, which says the pilot-only excess "is structural and not parametric" and the NOx slope failure is "structural." Fix.
- Conclusion on the film: "the measured CO is a property of the cold nitrogen wall film" is a model-conditional inference presented as a finding; the evidence is that the model cannot reproduce CO without it. An alternative (CO quench in recirculation or in the probe/line, flame-wall interaction, incomplete burnout of the pilot) is not tested. Also, the nitrogen film is a rig artefact absent in an engine; that limits how much of the CO level transfers, and this is not said.
- The conclusion section is ~1.5 pages, repeating numbers from the results. Cut to a third.

Figures:
- ei_tfuel: good, but UHC panel has negative values (reduction noise at FTIR detection limit) with no comment; pilot-only HEFA CO shows a tight steep cluster near 300-380 K that dominates the quoted slope (-2.6 +-1.3). The three panels share the legend only in the top panel; marker/colour coding for Jet A vs HEFA in PO dashed/triangle is unclear in print. The GS190 slope fit is drawn through few points.
- ei_phi: at 589 K many filled points are not at phi range of other levels, the HEFA 589 K line is drawn through ~3-4 points; open "p4 outside" points are numerous at 589 K, i.e. 589 K sweeps largely rest on the pressure-varied data, so the 589 K slopes are weakest. CO panels lack fit lines; "n=104/31/27" legend contradicts text counts (146 cases pooled) unless explained.
- model_meas: the CO panel shows a cloud at 10^2-10^3 g/kg (pilot-only and lean), which is visually damning and correctly shown, but the caption does not tell the reader what grey "other" is. The NOx panel looks acceptable on log axes precisely because log hides that the fuel-temperature effect is smaller than the scatter. Add a panel of model vs measured *slope* instead.
- pressure_exponent: left panel is a ln-ln plot with no legend explaining marker shapes by configuration; right panel band "quoted unc." is the formal one the text says is not realistic. Show the realistic 0.05-0.10 band.
- Table 3 (geometry) says "will be checked against the drawings," a draft remark that must go. Tables 4 and 5 are fine. closure.pdf and COMRAD_schematic.pdf are in Figures/ but I judge the schematic not referenced in text (I saw only crn.pdf, matrix.pdf, ei_tfuel.pdf, ei_phi.pdf, pressure_exponent.pdf, model_meas.pdf, closure.pdf included). Add the rig schematic to the experimental section; outsiders cannot picture the injector from prose.

Length: roughly 12-14 two-column pages by text mass [Guess; I did not compile]. Cut the screening, numerical closure and calibration-design paragraphs by half.

## 6. What this makes me think of, and next paths

Insights I see in the data:
- GS190 and Jet A share almost the same NOx at matched phi and T_fuel (Fig. ei_tfuel, solid orange on top of blue), while the slope with T_fuel differs. So the "fuel effect" on NOx at 366-478 K is within scatter; the T_fuel slope difference is driven by the 589 K points where HEFA sits low (14-17 g/kg off the Jet A trend). Check whether 589 K HEFA points are a different era/pressure subset before interpreting a chemical difference.
- NOx rising ~linearly in T_fuel but with ~5 K adiabatic temperature change (McDonald's argument) points to a *vaporisation/mixing* mechanism (more premixed main fuel, leaner or richer pilot bins, shifted main flame) rather than T_ad. CO falling with T_fuel while NOx rises is consistent with better vaporisation raising local temperature and burnout. The pilot-only data, where fuel heating barely changes NOx (0.006 g/kg/K) but T3 co-varies, are a useful contrast: the main circuit carries the effect. A main-only fuel temperature step (heat only the main circuit, hold the pilot) is the decisive experiment; the three sections have independent heaters already.
- The era/closure drift (beta 0.84-0.88 vs 1.07-1.14) is itself a publishable measurement-quality finding for extractive FTIR with film cooling; a short note on it could stand alone.
- The sign difference in CO between two near-identical-H/C paraffinic fuels is the most interesting fuel-science question.

Follow-up, experimental: main-only heating; back-to-back Jet A / HEFA / GS190 on a single day and configuration; T3 scan; fuel post-heater sampling for decomposition; PDA or shadowgraph droplet size vs T_fuel and fuel; GCxGC or at least ASTM D86 and viscosity for each lot; speciated hydrocarbon (C2H2, CH2O) trends since FTIR already records them and they are indicators of incomplete pilot burnout; NO2/NOx line test.
Modelling: per-zone NO budget and a finite-length quench; add a prevaporisation fraction as the T_fuel lever (instead of S1 acting only on main bins); a paraffinic (iso-paraffin) surrogate mechanism for HEFA/GS190 so that fuel-chemistry effects are not excluded by construction; spray-resolved CFD or LES of the main passage for flashing/vaporisation as a check on the network's unmixedness assumption; use the cited 100 kHz PIV and LII data to constrain r_m and b rather than screening them.

Bottom line for the associate editor: the measurements deserve publication; the manuscript currently over-invests in the model, under-characterises the fuels, and does not explain its own headline effect.
