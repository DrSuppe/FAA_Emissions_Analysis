# Decisions (open and path-critical)

Maintained by the architect session. Rendered on the dashboard decisions tab. One block per decision: status
`open`, `proposed` (recommendation stated, user to confirm) or `decided` (date and outcome). Order: path-critical
first. Context: GT2027 abstract accepted (user, 2026-11-17); draft paper due 2026-12-21. D1-D12 resolved 2026-12-07 (user); new items start at D13.

## D1 Model operating point: COMRAD, not the 1.85 bar lab rig of the June spec
status: decided 2026-12-07: COMRAD; probe at P4 downstream of the injector; the model runs per test case from logged conditions (user)
owner: user
blocks: every model number in the paper (T7)
options: (a) pilot-and-main 1.0 MPa, T3 ~760 K, air 0.59 kg/s, phi 0.49, pilot fuel split ~30 %; pilot-only 0.53 MPa, phi 0.28 (Murdock GT2026 Table 2); the June design spec's 1.85 bar / 0.18 kg/s point is void. (b) keep the June point.
recommendation: (a); confirm the sampling-plane pressure the probe sees and whether the model runs per test case from the logged P3, T3, flows (preferred) or at nominal points.

## D2 Combustor zoning and air split
status: decided 2026-12-07: three injector sections (primary, secondary, main) all carry fuel and all get air; zone equivalence ratios from the sheet; the air-split fractions derive from sponsor-IP discharge coefficients, so the paper reports zone equivalence ratios and fuel splits, not the air schedule; representation: one PSR bank per fuelled section feeding a shared recirculation PSR (architect proposal, to confirm in the model spec)
owner: user
blocks: T7
options: (a) pilot PSR (near-stoichiometric) + main PSR + mixing PFR to the exit, air split from injector effective areas; (b) single partially-premixed zone at overall phi (unphysical for NOx, the June diagnosis); (c) two-stream (pilot/main) with a stoichiometric interface as in the LNG topology B.
recommendation: (a) with the pilot/main air split from the injector's measured effective areas (hardware, not invented); needs the ACd or air-split numbers for the injector from the rig team.

## D3 Sampling-train geometry and temperatures
status: decided 2026-12-07: hardware recorded in docs/hardware/sampling_train.md from the user description; bores/volumes to confirm
owner: user
blocks: T7, sample-line NO2 fraction claim
options: hardware numbers needed: probe internal passage (length, ID, wall/coolant temperature), heated line length/ID/setpoint, PTFE section, venturi, sample flow rate, FTIR cell T and p.
recommendation: a one-page `coordination/notes/sampling_train.md` filled by the user from drawings; the model config is generated from it.

## D4 Sample-line NO2: homogeneous chemistry only, limitation stated
status: decided 2026-12-07: shelved; total NOx is the observable; the paper may discuss line NO-to-NO2 conversion qualitatively with the user prior work
owner: user
blocks: results wording
options: (a) gas-phase mechanism only; the paper states that wall-catalysed NO2 reduction on the metal probe and NO2 uptake in PTFE (SAE ARP1256) are not modelled, so the reported sample-line NO2 fraction is the homogeneous part; (b) add a wall/surface sub-model (not in scope by December).
recommendation: (a).

## D5 Uncertainty bounds in Paper 1: sensitivity-based, not Bayesian
status: decided 2026-12-08 (user: 'why not Bayesian; fine if it gives better accuracy'; architect answer: a Bayesian posterior is not more accurate than the bounds, it is a fuller description of the same information; NUTS needs gradients Cantera does not give, and a gradient-free sampler at ~11 s per case x 96 cases x thousands of evaluations is weeks on a laptop. December draft: Morris screening + profile bounds on the 4 global parameters; journal version: Bayesian posterior on a Gaussian-process surrogate trained from ~200-500 forward runs, which the cluster script of U6 produces anyway). Earlier: revised 2026-12-07 (user): Bayesian calibration is in scope with NUTS as the goal; architect note: NUTS needs gradients, which Cantera does not provide, so the December draft uses Morris screening plus a gradient-free sampler on the 4 global parameters (or a surrogate); NUTS on a surrogate is the Paper-2 path
owner: user
blocks: results figures
options: (a) Morris screening to rank parameters, then bounds from one-at-a-time sweeps of the top parameters over their plausible ranges; (b) full NUTS posteriors (Paper 2).
recommendation: (a), matching the abstract ("uncertainty bounds obtained from a sensitivity analysis").

## D6 Emission-index basis
status: decided 2026-12-07: compute both bases (carbon balance and metered) and compare
owner: user
blocks: data reduction spec
options: (a) EI from the carbon balance of the sampled gas (SAE ARP1533 convention, dilution-invariant), metered flows as model inputs, metered/carbon-balance fuel-air ratio reported per case as a probe-representativeness check; (b) EI from metered fuel and air.
recommendation: (a), same ruling as the LNG project (EI-D1).

## D7 GS190 fuel properties
status: decided 2026-12-07 as proposed; datasheet pending (user)
owner: user
blocks: H/C, stoichiometric air, surrogate choice for the GTL fuel
options: Shell GTL solvent GS190 datasheet (density, distillation, aromatics, H/C) and the lot certificates for Jet A and HEFA; mechanism surrogate: HyChem A2 for Jet A; for HEFA and GS190 a paraffinic surrogate (HyChem C1 or n-dodecane) to be decided once properties are in hand.
recommendation: user supplies the datasheets; architect proposes the surrogates in a note.

## D8 GT2027 paper number, author list, affiliations
status: decided 2026-12-07: user fills in Overleaf
owner: user
blocks: header of main.tex, dashboard header
options: user fills `\author{}` in Overleaf and posts the GT number here.
recommendation: none needed.

## D9 Reactor-network topology for the paper (Stage A)
status: decided 2026-12-07: proposal accepted on condition that every network element carries a literature citation (docs/literature/crn_architecture_citations.md)
owner: user
blocks: T9 model rebuild
options: (a) pilot zone as a 3-bin equivalence-ratio bank of PSRs + main PSR + merged inner/central recirculation PSR with recycle + mixer + burnout PFR + film-air PFR, then the sampling-train chain: 7 combustor reactors, 4 global free parameters (pilot unmixedness S0, S1 linear in fuel temperature; heat-loss scale q; film mixing rate k_f); residence times and recycle from geometry and PIV; film share beta from the carbon balance. (b) same without the pilot bank: 5 reactors, 3 free, likely repeats the June NOx underprediction. (c) the fuller Stage B network now: 11 reactors, 6 free, underdetermined by emissions.
recommendation: (a) [Medium]; see docs/paper_sections/04_crn_swirl_injector_proposal.md sections 2-3.

## D10 Calibration design: global parameters, held-out cases
status: decided 2026-12-07: (a) plus cross-calibration: leave-one-fuel-out and leave-one-temperature-out folds across the matrix
owner: user
blocks: results section, abstract wording
options: (a) calibrate the 4 global parameters on Jet A pilot-and-main at 366 and 589 K only; predict 478 K, HEFA, GS190 and pilot-only without refitting; (b) calibrate on everything and hold out NO only; (c) per-case fits (not identifiable: ~4 informative observables vs 6 unknowns per case).
recommendation: (a). Consequence: the paper says residence times and air split are fixed from hardware and PIV, and only effective mixing and heat-loss parameters are calibrated; the abstract's "calibrated so that the model reproduces the FTIR measurements" is reworded accordingly in the draft.

## D11 Model-independent sample-line test and the word "inferred"
status: decided 2026-12-07: (b) model-consistent wording; no dedicated rig test. Note: existing cases at equal combustor condition but different sample venturi pressure are a free residence-time test; ingestion flags them
owner: user
blocks: the sample-line NO2 claim (most exposed claim per the skeptic)
options: (a) run one fixed operating point with sample-line temperature or venturi flow varied, plus NO and NO2 span gas through the full train; read the NO2/NOx intercept at zero line residence time; keep "inferred in-chamber composition"; (b) no test; the paper says "model-consistent" in-chamber composition and reports bounds.
recommendation: (a) if rig time exists before camera-ready (March 22); use (b) wording in the December draft regardless [High].

## D12 Provenance and authorship relative to McDonald 2021 / ASCENT reports
status: decided 2026-12-07: same team as McDonald; the dataset includes some of that data and expands it (more fuels, pilot-only, phi sweeps); novelty = fuels, speciation with the sampling train, mechanism depth. Paper cites McDonald 2021 and ASCENT reports
owner: user
blocks: novelty statement in the Introduction
options: the library found McDonald, AIAA 2021-3480 (NOx, CO, UHC for heated Jet A on this injector at 1-2 MPa) and ASCENT Project 67 reports with a planned journal paper. Are the Jet A and GS190 emissions from that campaign? Is the planned journal paper still planned, and how is authorship split?
recommendation: answer before the Introduction is drafted; the paper cites McDonald 2021 and differentiates on fuels, pilot-only, phi sweeps, speciated NO2/H2O and the sampling-train model.

## D13 Paper split: this paper vs the emissions-plus-optical paper
status: decided 2026-12-07 (user): split as proposed; the goal is physical and reaction-mechanism insight
owner: user
blocks: which insights go in the December draft
options: (a) GT2027 = emissions over fuel temperature, fuels and phi, plus the reactor-network inference; insight 1 (emissions knee aligned with the published LII/OH* transitions) included as discussion against Murdock GT2026; insights needing unpublished PIV/PLIF/OH* fields (insight 3, pilot-only OH-limited burnout) go to a second paper "emissions and laser diagnostics combined"; the Bayesian inverse method is a third. (b) everything in one paper.
recommendation: (a) [High]: it matches the accepted abstract, fits two weeks, and leaves a journal-grade second paper.

## D14 Soot survival from the carbon balance
status: decided 2026-12-07 (user): shelved; soot from the carbon balance and LII correlations are later work needing rigorous uncertainty tracking
owner: user
blocks: nothing; a wording decision
options: the user asked whether the carbon balance can give a surviving-soot mass fraction. Estimate [High, shown]: nvPM emission indices for lean aviation combustors are of order 0.01-0.1 g/kg fuel against ~3160 g/kg of CO2 carbon-equivalent, i.e. a carbon fraction of 1e-5 to 1e-4; the FTIR CO2 uncertainty of ~2 % is 100-1000 times larger. The balance cannot resolve soot. (a) state in the paper that gaseous carbon closes within FTIR uncertainty and soot is below the closure's resolution, citing the companion LII paper for soot presence; (b) do not mention.
recommendation: (a).

## D15 Citing the unpublished McDonald journal manuscript
status: decided 2026-12-07 (user): (a)
owner: user
blocks: Introduction
options: the manuscript (references/FAA_HFC_JEGTP_2022_Revision_0.pdf) was never published; the user is picking the work up. (a) cite only McDonald AIAA 2021-3480 and the ASCENT presentations as "FAA ASCENT Project 67 reports"; reuse the manuscript's analysis and data in this paper as the team's own prior work with McDonald as co-author; (b) cite the manuscript as unpublished.
recommendation: (a) [High]; reviewers cannot check an unpublished manuscript, and the same team re-reporting its data with new fuels and analysis is not double publication.

## D16 Data provenance and the processing chain
status: decided 2026-12-07 (user delegated): (a), Python ingestion here, MATLAB on kaysert as the cross-check; full rewrite after the draft
owner: user
blocks: U1, U3
options: raw data is read-only on /Volumes/crank/data/FAA-HFC; working copies and all outputs go to /Volumes/kaysert/Projects/EMISSIONS/FAA (existing MATLAB pipeline there). (a) new Python ingestion in this repo reads the sheet plus the FTIR/stand exports it needs, writes only under data/processed here and a mirror under kaysert; the MATLAB pipeline stays the reference for a cross-check on a few cases; (b) port the MATLAB pipeline to Python first.
recommendation: (a) for December (the cross-check is the validation); (b) is the longer-term "faster and easier" rewrite the user asked for, after the draft.

## D17 Use of transient emissions data between steady conditions
status: decided 2026-12-08 (user): use the transients, as a later unit (U3b), not in the December draft. User's reading: the transients are a 'walk onto condition', many small steps in air, fuel and pressure, recorded in the ramp TDMS files; classifying the system response is important and could add many independent points. Architect position: (a) line residence-time distribution from steps stays first (F2 already shows a ~13 s FTIR lag; needs the T42 pressure calibration for the venturi flow); (b) ramp plateaus count as extra points only when they last longer than ~3 line time constants (~40-60 s) with fuel and air steady within the metering uncertainty; U3b detects plateaus in the TDMS, aligns the FTIR by the measured lag, and reports how many candidate points exist before anyone uses them. Points on a walk-on are not independent of the following steady point in air and pressure, only in phi and T_fuel.
owner: user
blocks: nothing yet; a debate item
options: the FTIR records continuously, including condition changes. (a) use step changes as a model-independent measurement of the sampling train: the FTIR response to a combustor step is the line's residence-time distribution (mean delay = residence time, spread = dispersion), per species, for every day with steady-to-steady transitions; compares directly with the modelled line residence time and with the venturi-pressure variation; (b) use ramps as continuous phi sweeps (more points on the EI-vs-phi curves, at the cost of unknown steadiness); (c) ignore transients.
recommendation: debate (a) first: it is the cheapest route to a measured line residence time (skeptic objection 1) and needs no new test. (b) only if steady-window statistics show the ramps are quasi-steady.

## D18 Film cooling is nitrogen
status: decided 2026-12-08 (user): pure N2 at the film-cooling manifold temperature. Confirmed by the data 2026-12-07 (finding F1, scripts/film_balance_check.py): with the two metered film streams as fully mixed N2, measured/predicted CO2 = 1.000 and O2 = 1.04 (Jet A medians); as air, O2 would be 0.56 of measured; with no film at the probe, CO2 would be 0.68. Awaiting the user's yes.
owner: user
blocks: U4 model, U3 carbon balance
options: the purge through both film-slot sets is N2 (user, 2026-12-07). (a) model both slot sets as N2 streams, each at its metered flow (sheet: combustor film ~33 % and downstream film ~15 % of main air, metered separately) and its manifold temperature (505-649 K, 482-633 K); the carbon-balance dilution fraction then measures N2 addition and the measured O2 is diluted accordingly, which the reduction must account for; (b) treat as air (wrong, excluded by O2).
recommendation: (a) [High, data-backed]; slot temperature = manifold temperature unless the user has a better number. Spec: docs/specs/crn_stage_a.md sections 2.4-2.5, 3.4.

## D19 Pilot primary : secondary air split
status: decided 2026-12-08 (user): (a), pilot air in proportion to the pilot fuel flows
owner: user
blocks: U4 section phis (default runs without it)
options: the sheet gives one pilot phi (pilot air = 13.62 % of main air, both pilot circuits together) and no air split between the primary and secondary pilot sections. (a) split pilot air in proportion to the pilot fuel flows, so both pilot sections sit at phi_pilot and differ only in fuel temperature; (b) a hardware split from the injector drawings or the rig team, giving two pilot phis with the sheet's phi_pilot as the fuel-weighted check.
recommendation: (a) for the December draft, (b) when the number arrives [Medium]; docs/specs/crn_stage_a.md section 3.1 and 8.

## D20 Abstract statements that the reduced data do not support
status: open
owner: user
blocks: U8 text (Results and Conclusion wording), the final abstract
options: writer B's check (docs/paper_ideal/abstract_number_check.md, script scripts/abstract_number_check.py, U3 run 2026-12-08_0f94eda) finds: (1) "166 steady state points" is the legacy validation subset; the data set is 262 windows (256 with facility EI); (2) "combustion efficiency 99.8 % and higher for all cases" fails: minimum 98.84 %, 68 % of cases at or above 99.8 % (80 % of pilot-and-main at 1 MPa, 0 % of pilot-only, median 99.54 %); every pilot-and-main case at phi <= 0.41 is below it; (3) "+0.02 g/kg NOx per degree C at matched phi" holds for HEFA (0.024 +/- 0.006) and GS190 (0.016 +/- 0.005, n = 3) but Jet A is 0.040 +/- 0.002 g/kg/K (n = 90); (4) "about 5 g/kg per 0.1 phi" holds (5.5 +/- 0.2 pooled, 4.2-6.6 per fuel and level); (5) "CO falls about 14 % per 100 C" is 15-20 % depending on the control set; (6) "lower CO for the paraffinic fuels" holds for GS190 (0.83 x Jet A) and fails for HEFA-SPK (1.30 x Jet A; caveats F6 carbon-closure residue and D7 H/C); (7) "air temperature the strongest indicator" is not testable (T3 varies by 7 K in the 1 MPa subset; phi and fuel temperature carry the signal); (8) "operating at 1 MPa": pilot-only runs at 0.48-0.57 MPa and 16 pilot-and-main cases at 0.5-2 MPa. (a) correct the abstract in the final paper to the measured statements; (b) keep the accepted wording and qualify in the text.
recommendation: (a) for the final; the December draft text already states the measured values with their methods [High: computed from the data; the HEFA CO ordering needs the D7 certificate before it is called a fuel effect].

## D21 Fit weights, parameter ranges and the lean-CO branch for the re-fit
status: open
owner: user
blocks: U6 re-fit (T58 follow-up), Results 4 wording, Stage B scope (T44)
evidence: first fit `data/processed/calibration/2026-12-08_c1fc4e6` (unconverged, 4 h cap, 51 evaluations at about 280 s each): J 12.23 -> 8.34; theta* S0 0.353, S1 -2.0e-3 per K (at the lower range limit), q 2.29, L_e 0.524 m. With the replicate-scatter floors as weights (sigma_ln 0.05 NOx, 0.10 CO) the clip at |r| = 4 sits at a factor 1.22 (NOx) and 1.49 (CO), so 54 of 154 CAL residuals and 249 of 504 residuals of the final 20-cell run are clipped: the fit is steered by the third of the cases that happen to lie inside those factors, and the objective is flat for the rest. Morris ranks q 8th-9th of 10 for both emission indices, so q slides along a flat valley (2.29 is not a value). Hold-out medians model/measured, final run: NOx CAL 1.06, H-T 0.90, H-HEFA 1.06, H-GS190 0.76, H-PO 0.49; CO 1.00, 1.46, 1.16, 2.2, 22 (bound). Fraction inside the 2 sigma_ln band: NOx 38 % (CAL), 41 % (H-T), 59 % (HEFA), 7 % (GS190); CO 45 %, 4 %, 27 %, 7 %. `model_vs_measured_calibrated.png` shows a second CO branch: lean pilot-and-main cases measured at 10-30 g/kg CO are modelled at 50-100 g/kg (the same phi <= 0.41 cases that fall below 99.8 % efficiency in D20 item 2), i.e. the model's lean CO is structurally 3-5x high, in addition to the known pilot-only CO (crn 13.4).
options: (a) keep the spec's objective as written and report the first fit; (b) fit weights sigma_fit^2 = sigma_rep^2 + sigma_model^2 with a stated model-form allowance sigma_model = 0.2 in ln (factor 1.22) so the clip at 4 sigma_fit is a factor 2.3 and almost no case is clipped; the hold-out pass fraction is still reported on the 2 sigma_rep band (the measurement's own scatter) and additionally on a factor-2 band; (c) widen the S1 range to [-5e-3, +2e-3] per K (the -2e-3 limit was a [Guess] magnitude; the data pull past it) and keep S0, q, L_e ranges; (d) fix q at 1 (D9's four parameters become three fitted plus one reported as insensitive) or keep q free and let the profile band say "flat"; (e) re-fit only after T61 (per-case cost 21 s -> target 6-10 s) with a 12 h cap, warm start from theta*; (f) Stage B scope: the lean pilot-and-main CO branch joins the pilot-only CO as the quench-representation question (T44), and Results 4 states the lean branch as a model limit with the numbers above.
recommendation: (b) + (c) + keep q free (d second half) + (e) + (f) [High: the clipping count and the Morris rank are measured; the sigma_model value 0.2 is a convention to state, not a measurement]. The first fit stays in the run README as "unconverged, S1 at the limit" and is not quoted as a result.

