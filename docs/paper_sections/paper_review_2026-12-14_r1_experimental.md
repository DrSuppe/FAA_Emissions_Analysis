# Reviewer 1 (experimental combustion and emissions), GT2027-203162, draft of 2026-12-14

Items marked [unverified] come from my memory and need checking. Placeholders ([T42], [U6], [U7], TODO items, "will be checked against the drawings") are noted but not penalised.

## 1. Summary

The paper reports FTIR gaseous emissions (NOx, CO, UHC) from 262 steady cases in the Purdue COMRAD piloted swirl injector. Fuels are Jet A, HEFA-SPK and GS190. Fuel temperature runs 291-596 K, phi 0.26-0.61, mostly at 1 MPa with a 1-2 MPa set at 589 K. Emission indices use the ARP1533 carbon balance. A nitrogen-film-aware metered balance serves as a probe-representativeness check.
Claims: NOx rises 0.040 +/- 0.002 g/kg/K (Jet A) and 0.024 (HEFA) at matched phi; CO falls 15-20 % per 100 K; GS190 gives 0.83x and HEFA 1.30x the Jet A CO; the NOx pressure exponent is 0.57 (Jet A) and 0.43 (GS190).
A four-parameter Cantera reactor network with a cold N2 wall film reproduces the NOx level and CO trends within a factor of two on hold-out sets. It does not reproduce the NOx fuel-temperature or pressure response.
Evidence is one rig, three fuels, 21 days over six years, and a model that explicitly fails at the main claim (the fuel-temperature NOx rise).

## 2. Conference verdict

**Major revision.** The data set is valuable and rare. The draft reads as a data-reduction memo plus a model that fails at its main target, not yet as a paper with one argument. The headline experimental result is not yet established beyond day, campaign and fuel-property confounds, and the paper has unresolved placeholders in the central model section.

Strengths:
- Heated liquid fuel to ~590 K at 1-2 MPa in a staged swirl injector with independently metered, heated circuits is unusual. The 262-case set across six years is large for this field.
- Reducing the same data on both the carbon-balance and the metered basis, and plotting the ratio per day (Fig. closure), is good practice. Few papers let a reader see closure per campaign.
- Reproduction of the facility code to 2e-14 and agreement with the log sheet to 1.84 % (Sec. Validation) is thorough.
- The paper reports negative results honestly: the network captures 8 % of the NOx slope, the lean branch fails, pilot-only CO is off by 23x, and the pressure-exponent uncertainty is stated as a judgement. Replicate scatter (0.017 / 0.059 in ln) is quantified.
- The N2-film test (CO2 ratio 1.000, O2-as-air would give 0.56, no film would give 0.68) is a clean discriminating test of dilution.

Weaknesses, by severity:
1. **Fuel-temperature effect is not isolated from day, era and rig state** (details in Sec. 4). The "+/- 0.002" is a pointwise OLS error on strongly clustered setpoint data. It is not a day-level uncertainty.
2. **Fuel properties are "provisional" and legacy** (Table fuels). HEFA and GS190 carry a Jet A mechanism, and the HEFA CO ordering (1.30x) is declared tainted by a closure residue. The fuel comparison is therefore not yet a result.
3. **Film-dominated CO limits transferability.** A film flow of 0.47 x air is a very large fraction of the exhaust, and the model itself says exit CO is "a property of the cold nitrogen wall film". Then EI_CO and combustion efficiency are rig properties, not injector properties. The abstract and conclusion do not say so.
4. **The model contributes less than its space suggests.** It captures 8 % of the NOx slope, 0.33 vs 0.57 for the pressure exponent, and fails lean and pilot-only. NOx depends more on five unfitted flow-field inputs than on any fitted parameter. The calibrated values are [U6] throughout. The "hold-out" success is a factor-of-two criterion for a quantity whose whole measured range (phi 0.42-0.61) spans ~1.5x. At the 2-sigma replicate band the NOx pass rates are 11-42 %. That is not validation.
5. **Sampling-train claims lack evidence.** Sec. Sampling Train ends in [U7]. NO2/NOx is quoted at the analyzer only (0.08 and 0.35) and no line test was done, although same-condition cross-day cases are "kept as candidates".
6. **Structure and polish.** Two empty or duplicated headings ("Diagnostics" followed by a second "Combustor"), a duplicated sentence ("Each fuel enters at its own measured circuit temperature" twice), an abstract of ~370 words against the 200-word limit stated in the template, mixed SI/inch units ("8.61 in"), and results that need numbers the abstract does not yet have.

Must change for acceptance:
- State plainly in the abstract that EI_CO and efficiency are tied to a 0.47 x air N2 film and to this probe plane.
- Provide a day-blocked (or mixed-effects) uncertainty for the fuel-temperature slopes, and show same-day fuel-temperature steps if they exist.
- Fill all [U6]/[U7]/[T42] items or cut the claims that depend on them. Provide fuel lot certificates (H/C, density, aromatics, distillation).
- Either present the model as a diagnostic of the CO film mechanism only, or cut it to a short section. Move the NOx-attribution discussion out until the per-zone budget exists.
- Add an uncertainty budget (Sec. 4).

## 3. Journal verdict (JEGTP)

**Not as it stands.** Journal papers need a closed argument. This draft has two partly open results (fuel-temperature NOx mechanism, pressure scaling) and a model whose conclusion is "forthcoming" in three places (per-zone NOx budget, lean branch, re-parameterised fit).

Strengths at journal level: scale of the data set, the closure-aware reduction, the explicit negative results, the Cantera reproducibility, and the staging/fuel-temperature range, which has almost no archival peers.

Weaknesses at journal level: single injector and single rig geometry; confounded pressure data (three days); no independent emissions instrument; no mechanism for the NOx response; sampling bias untested; fuel characterisation absent.

Needed for a journal version:
1. Split into two papers (the data and reduction paper; the model paper), or deliver the per-zone NOx budget so the model explains the headline effect.
2. A designed fuel-temperature experiment: randomised order, repeated setpoints on at least two days, same phi/P/T3 within tolerance, fuel-temperature up-and-down sweep to test hysteresis and rig thermal soak.
3. Independent gaseous check: a second analyzer (chemiluminescence NOx/NO2 and NDIR CO/CO2 or a heated FID for UHC) on a subset, plus a sample-train line test with a span gas introduced at the probe.
4. Probe traverse or at least a second sampling location to demonstrate mixing, and a film on/off or film-rate variation at fixed phi.
5. A full uncertainty budget with correlated sources (air venturi, Coriolis, FTIR calibration, era factor) and a statement of the repeatability across campaigns.
6. Fuel certificates and distillation, composition (GCxGC) and temperature-dependent density, viscosity and surface tension. Pressure-exponent data at 366/478 K and for HEFA-SPK, ideally with air temperature held.
7. Settle the 2020-2021 vs 2025-2026 closure drift (re-calibrate or find the cause), then re-reduce.

## 4. Experimental scrutiny

**Test matrix and repeatability.** Fig. matrix and Table matrix show the Jet A pilot-and-main data dominate (150 of 262). GS190 has 30 cases and no pilot-only operation. The HEFA 589 K level has 6 cases. The "other" 65 cases are outside the levels. The text calls the three levels "nominal", but days differ by up to six years and two injector configurations (4 and 7). Same-day replicates give 0.017/0.059 in ln (23 groups), a decent repeatability statement. The cross-day groups (123 cases, 27 groups) are the number I want: why are they not reported as a cross-day scatter? That is the number that bounds a slope claim. 87 of 262 cases have fewer than 30 valid spectra. Report whether the slopes survive excluding flagged cases.

**Sampling and the nitrogen film.** The evidence is a mean-composition check: measured/predicted CO2 = 1.000 over 96 Jet A cases, O2 1.04, H2O 1.02. It shows the sample CO2 equals what full dilution by the film would give at the probe location. It does not show the stream is spatially uniform, because five holes in one plane sample one location, and a poorly mixed film could still give an average that matches. A traverse or a film-rate variation would settle this. Two things in the draft point the other way:
- The same paper says CO is set by a cold film that "freezes CO until the layer has warmed, close to the probe", with entrainment length L_e of order 0.35 m and the merge happening "at the probe". A layer that has only just merged at x = 506 mm cannot be both "fully mixed" and "the reason CO survives". The sampling plane is 287 mm after film set 2. I would need the probe-hole radial positions relative to the film layer.
- The O2 channel reads 4 % above prediction (9 % lower phi), which is "not yet explained". If O2 is wrong by that much, the claim "oxygen-free film" rests on a channel you also distrust. Is O2 from the FTIR or a separate analyzer? Moreover a median hides the era spread: per Fig. closure, beta spans 0.84-1.14, i.e. a +/-15 % swing of implied film flow, which is comparable to the film effect on CO2 you use to discriminate hypotheses (0.68 vs 1.0 is a 32 % lever, so a 15 % drift is not small against it).

**Carbon balance vs metered basis.** The ratio EI_met/EI_cb is within about 5 % (0.95-1.05 in Fig. closure) and drifts with era, not fuel. That is a fair result. But it proves less than "probe representativeness": it also depends on CO2 accuracy of the FTIR, fuel and air metering and film metering. A 5 % ratio is as large as many of the effects discussed (GS190 vs Jet A NOx slope, HEFA vs Jet A CO of 1.30x is outside it). The explanation ("metering or analyzer span between campaigns") is a hypothesis. It is testable: the old and new campaigns could be compared via a CO2 span gas, Coriolis calibration records, or the critical-flow venturi coefficient. Until then, the carbon-balance EI, being independent of the film metering, is the better basis, but it depends on FTIR CO2 calibration across a campaign.

**Closure drift.** beta of 0.84-0.88 (2020-21) vs 1.07-1.14 (2025+) is a step change, and the 2022 days sit at ~0.95. A 25 % difference in implied film nitrogen is large for a metering error. Also look at hardware changes (film slot geometry, new Coriolis meter, venturi swap, injector configuration). The facility carbon balance (99.5 % +/- 2.9 %) is a different quantity and does not cure this.

**Uncertainty statements.** There is no instrument uncertainty at all: FTIR calibration/linearity for CO2 (percent level) and for NO/NO2 (tens of ppm), cross-interference between H2O, CO2 and hydrocarbons, air venturi, Coriolis (hot fuel density affects nothing, but viscosity/cavitation can), thermocouple error in a heated line, phi. Only scatter is stated. Floors of 0.05/0.10 in ln are "adopted" from replicate scatter. FTIR NO at ~100 ppm is typically not as accurate as chemiluminescence [unverified for this MG2030]. Also an EI of CO of 2-5 g/kg is 150-400 ppm range, so the FTIR detection limit matters for UHC (EI_UHC reaches slightly negative values in Fig. ei_tfuel, which signals zero offset at the 0.05 g/kg level).

**Fuel property reporting.** H/C and M from "legacy facility values", LHV per case. No lot, density, aromatics, distillation, viscosity, surface tension. The reduction is not very sensitive (H/C 1.90 vs 2.16 changes the C-balance mass factor by ~2 %, my arithmetic from Eq. 3), but the physical interpretation is: spray and vaporisation depend on exactly these. A note: a Jet A of H/C 1.900 is a round number, not a measured one.

**Fuel-heating control: is T_fuel the only variable?** No, and the paper does not list what else moves:
- Fuel density, viscosity and surface tension change, so injector pressure drop, spray angle and droplet size change. At 589 K at 1-2 MPa chamber pressure the fuel may flash-boil at the orifice (Jet A boils over roughly 440-570 K at 1 atm [unverified]). That is a regime change, not a smooth linear lever, and Fig. ei_tfuel shows Jet A and HEFA points above 570 K falling below the fitted line, with hollow "off-band" markers. The linear slope from 298-584 K hides that.
- Injector and chamber wall temperatures rise during long hot runs, so film and wall heat loss change. CO falls with fuel temperature in a rig where a cold film sets CO: wall state is a candidate confounder for the CO trend. Inlet-air temperature near the injector body may also change.
- Heating the fuel raises the thermal enthalpy of the reactants. Adiabatic flame temperature rises ~5 K per 100 K (McDonald; also in your intro), so ~15 K over 285 K. With a Zeldovich-type sensitivity of d ln NOx/dT = Ea/(T^2) ~ 38000/1800^2 ~ 0.012 per K (my estimate, [Medium]), this gives ~18 % NOx, against the measured +11/16.3 = ~67 %. So the thermal route is excluded, as McDonald said. But this leaves open prompt NO, N2O, NNH, mixing and zone-location effects, none of which the data test.
- Pilot and main temperatures differ and the fuel split is set at 28.8-31.5 %. The mass-weighted T_fuel is a bad scalar if pilot and main respond differently. Report slopes per circuit where main-only temperature was varied.
- Dissolved gas, coking and heater-wall deposition alter the fuel at hot setpoints over six years. No deposit or heater-exit analysis is given.

**Is the NOx and CO fuel-temperature effect established beyond uncertainty?** The sign and the order of magnitude, probably yes: NOx rises, CO falls, consistently in McDonald's earlier data on the same rig. The quoted precision, no. The Jet A 0.040 +/- 0.002 is a 5 % error from a pointwise fit to 90 cases that sit in a few tight clusters from different days (Fig. ei_tfuel). Because the setpoints (366/478/589) were run on different days and in different eras (and the hot setpoints rely on the 2025-26 closure era where beta > 1), the slope is partly a between-day contrast. A day-clustered bootstrap or mixed model would plausibly widen it by several times (I would expect, not measured, [Guess]). The HEFA slope (0.024 +/- 0.006, 20 cases) and GS190 (3 cases, +/- 0.005) cannot support "paraffinic fuels respond with 0.3-0.6x". The HEFA/Jet A difference of 0.016 is 2.5 combined sigma at best before day clustering. The standardised regression ("as strong a lever as phi") compares ranges (T_fuel 300-590 K vs phi 0.4-0.6), not physical sensitivity, which is range-dependent.

**Pressure exponent.** Honestly hedged, but the data have 9 Jet A pairs on 2 days, 3 GS190 pairs on 1 day, one fuel temperature, T3 co-varying (+10-20 K, worth 0.05-0.10 in n by your own estimate), different configs in one pair. The 0.57 vs 0.43 difference is not significant. The abstract should say "0.4-0.6 within day-to-day and T3 confounds". The statement in Fig. pressure_exponent's right panel that exponent rises with phi is not visible in the pairs (slope 0.29 +/- 0.68), and the abstract still says "The exponent increases with equivalence ratio". Remove it from the abstract.

## 5. Related work, alternative readings, follow-ups

**Related work to engage** (all from memory, verify):
- NOx pressure scaling and staged injectors: Lefebvre and Ballal, *Gas Turbine Combustion* (NOx and film cooling chapters) [unverified edition]; NASA LDI work by Tacina, Lee, Hicks et al. (multipoint LDI; He et al. is cited, but the NASA reports are the primary) [unverified]; Rutar and Malte on NOx in high-pressure jet-stirred reactors and PSR-PFR models (J. Eng. Gas Turbines Power, early 2000s) [unverified].
- SAF emissions at engine conditions: DLR/NASA ND-MAX and ACCESS-2 campaigns (Moore et al., Nature 2017 [unverified]); Durdina et al. (EMPA/SAF nvPM at ICAO test) [unverified]; Schripp, Grein et al. at DLR (SAF ground tests) [unverified]. These are mainly particle-focused, but show NOx/CO barely change on SAF in engines, which supports your GS190 finding and contradicts HEFA +30 % CO. The HEFA CO difference should be argued against them.
- Fuel preheat and fuel temperature effects on spray and combustion: work on flash boiling sprays (e.g. work from the Purdue and Sandia/ECN communities [unverified]); heated-fuel combustors in NASA/AFRL thermal-management programs [unverified, uncertain who]. Add whatever exists on Jet A thermal stability (e.g. Spadaccini/Huang, which you cite).
- Sampling artefacts: NO2 loss in heated lines and probe wall reactions; Lobo et al. and the SAE/ARP1256 round-robin literature [unverified specific papers]; probe-quench reaction studies (CO oxidation in probes) from Wey/NASA Glenn gas-sampling probe work [unverified].
- Mechanisms/networks: HyChem (Wang, Xu et al.) is cited; Fichet cited. Also Novosselov and Malte 2008-era reactor-network NOx modeling [unverified year] and the Fletcher and Heywood reference, which is flagged CITE-NEEDED in the table comment.
- GT2027 audience will expect ICAO Annex 16 Vol. II and the LTO-cycle context: where do these phi/P/T3 map on the cycle and is CO/NOx at "idle" or "approach" relevant?

**Other readings of the data.**
- The CO fall with fuel temperature, together with efficiency falling only near the lean limit, may be a wall and film heat-state story, not a fuel one, as your model itself hints. A test is a fixed-fuel-temperature run with the film flow or wall temperature varied.
- NOx rising ~+67 % at constant phi and nearly constant T_ad suggests a spatial redistribution (fuel moves from main to hotter near-pilot zones) rather than a kinetics change. This matches the PIV/LII flame-shift reports you cite (Philo, Hodge). Check: pilot-only NOx slope (0.006 g/kg/K) is ~7x smaller than pilot-and-main, so the effect is a main-circuit effect.
- GS190 vs HEFA behave differently despite near-identical H/C (2.153 vs 2.162). If the CO difference survives corrected fuel data, composition (iso- vs n-paraffin, distillation) is the explanation, not H/C, which would be a nice point.
- The cross-era beta drift could be used as a free experiment: if CO EI differs by era at the same conditions, quantify it. It would give a repeatability number you currently lack.

**Where this could lead.**
- A fuel-temperature x film-rate design to separate wall/film effects from injector aerodynamics.
- Heated-fuel spray characterisation (PDA/Mie/shadowgraph or PLIF) at these conditions, to show the atomisation route directly.
- NO and OH-PLIF or CH2O PLIF in the same rig, to test the zone attribution the reactor network cannot reach.
- A model with a finite-length quench mixer and main-zone NO chemistry (flagged by you), or a CFD-informed network with per-zone flows taken from the 100 kHz PIV.
- Extending to fuel pressure/fuel-temperature mapping at 2-4 MPa, where the rig is rated, and for HEFA-SPK, which currently has no pressure data.
