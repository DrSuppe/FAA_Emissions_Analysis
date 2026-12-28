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
status: decided 2026-12-09 (user): (a), the abstract and every claim are rewritten from the data; unsupported claims are dropped, not qualified. Action T68: a data-based abstract is drafted as sections/abstract_proposed.tex for the user's approval; the Overleaf abstract is not touched until then.
owner: user
blocks: U8 text (Results and Conclusion wording), the final abstract
options: writer B's check (docs/paper_ideal/abstract_number_check.md, script scripts/abstract_number_check.py, U3 run 2026-12-08_0f94eda) finds: (1) "166 steady state points" is the legacy validation subset; the data set is 262 windows (256 with facility EI); (2) "combustion efficiency 99.8 % and higher for all cases" fails: minimum 98.84 %, 68 % of cases at or above 99.8 % (80 % of pilot-and-main at 1 MPa, 0 % of pilot-only, median 99.54 %); every pilot-and-main case at phi <= 0.41 is below it; (3) "+0.02 g/kg NOx per degree C at matched phi" holds for HEFA (0.024 +/- 0.006) and GS190 (0.016 +/- 0.005, n = 3) but Jet A is 0.040 +/- 0.002 g/kg/K (n = 90); (4) "about 5 g/kg per 0.1 phi" holds (5.5 +/- 0.2 pooled, 4.2-6.6 per fuel and level); (5) "CO falls about 14 % per 100 C" is 15-20 % depending on the control set; (6) "lower CO for the paraffinic fuels" holds for GS190 (0.83 x Jet A) and fails for HEFA-SPK (1.30 x Jet A; caveats F6 carbon-closure residue and D7 H/C); (7) "air temperature the strongest indicator" is not testable (T3 varies by 7 K in the 1 MPa subset; phi and fuel temperature carry the signal); (8) "operating at 1 MPa": pilot-only runs at 0.48-0.57 MPa and 16 pilot-and-main cases at 0.5-2 MPa. (a) correct the abstract in the final paper to the measured statements; (b) keep the accepted wording and qualify in the text.
recommendation: (a) for the final; the December draft text already states the measured values with their methods [High: computed from the data; the HEFA CO ordering needs the D7 certificate before it is called a fuel effect].

## D21 Fit weights, the lean-CO branch, and whether the misfit is mechanism or network
status: decided 2026-12-09: **(B)** model-form term sigma_model 0.2 plus Huber loss (delta 2 sigma_fit), lean cases stay in the calibration set, T65 runs in parallel, (D) is the fallback if T65 shows a structural network limit. Code: T70 (spec calibration.md 2c, merged); re-fit: T64. **T65 outcome 2026-12-09 (crn_stage_a.md 16.1-16.2): mechanism excluded; the film entrainment length is the lever for lean CO but one value cannot serve lean and nominal together; rule branch (c), fallback (D) triggered. Decided 2026-12-09 (second ruling): (D) + Huber: the calibration set excludes pilot-and-main cases with phi_metered < 0.42 (20 of 77 CAL cases, all Jet A; the option text said 0.45, the data put the break at 0.42, spec calibration.md 3b), which become the hold-out group H-LEAN reported as a prediction and a stated model limit with T65 as the cause; sigma_model 0.2 and the Huber loss stay. Code: T72 (spec calibration.md 3b); re-fit: T64.**
owner: user

**Situation.** The first calibration fit ran under a 4 h cap and did not converge (51 evaluations, J 12.2 -> 8.34, best point S0 0.353, S1 -2e-3 per K at its range limit, q 2.29, L_e 0.524 m). Terms: the residual of a case is r = ln(model / measured) / sigma, so r = 1 means the model misses by one standard deviation of the replicate scatter; J is the mean of r squared over the 77 calibration cases; "clipping" means that any |r| above 4 is counted as 4, so a single case the model cannot represent at all does not steer the whole fit. With sigma taken from the replicate scatter floors (5 % NOx, 10 % CO), the clip starts at a factor 1.22 (NOx) and 1.49 (CO): 54 of the 154 calibration residuals (35 %) were clipped, and 249 of 504 over all cases. The profiles confirm the picture: S0 and L_e have bands (0.22-0.45; 0.47-0.65 m), q runs to its upper limit, S1 is unidentified over its range, and a profile point found J 8.12, below the fit's 8.34.

**Complication.** Two regimes are structurally wrong, not parametrically: (1) lean pilot-and-main cases (phi <= 0.41; the same cases that fall below 99.8 % efficiency in D20) measure 10-30 g/kg CO and the model gives 50-100 g/kg; (2) pilot-only is 22x high in CO and 0.5x in NOx. Morris shows why four parameters cannot fix this: CO responds almost only to L_e (film entrainment), NOx mostly to recirculation inputs we do not fit (r_m, flame-zone share, r_back_main). So "NOx and CO do not converge together" is not a tug of war between two observables; it is that neither observable's error at lean conditions is reachable by the fitted parameters. The user's wish that no case be clipped collides with this: without any bound, the lean cases (r up to 7) contribute r^2 of about 50 each against 1-4 for the rest and would dominate J, so the fit would bend S0, S1, q, L_e to chase an error they cannot remove and degrade the mid-phi cases the model does represent.

**Is it the mechanism or the network, and how to tell.** Where the model matches (pilot-and-main at phi 0.45-0.6, CO median 1.00, NOx 1.06), CO burnout at 1800-2000 K is handled correctly, so the skeletal mechanism is not broken in general. The lean failure sits where the temperature is low and CO oxidation (CO + OH -> CO2) slows: a skeletal mechanism reduced for high-temperature targets can distort that, and so can the network's quench structure (the cold N2 film freezes entrained CO by construction). Expected answer [Medium]: network, because the measured lean efficiency shortfall is a near-blow-off effect of local extinction and strain that no homogeneous reactor chain produces without a quench element; but it must be measured, not asserted. Test plan T65, about 17 cases (10 lean, 4 nominal, 3 pilot-only), each variant one run: (i) mechanism swap: the full HyChem A2 + Glarborg mechanism (Stanford download, hundreds of species, slow but 17 cases are affordable) in the same network; if lean CO moves by less than 20 %, the mechanism is excluded; (ii) network structure: single-stream (film mixed at once), adiabatic duct, and 2x film entrainment; the lean-CO response shows whether the quench representation is the lever; (iii) a temperature check against any measured combustor-exit or probe-inlet temperature (user: does an exit thermocouple exist for these cases?). The outcome decides the Results 4 wording and the Stage B scope (T44).

**Options for the re-fit weights.**
(A) Keep the current objective (replicate floors, clip at 4). Effect: reproducible, but a third of the cases sit beyond the clip and the fit is steered by the rest; the bands stay wide. Repercussion: hard to defend in review.
(B) Model-form term plus a robust loss: sigma_fit = sqrt(sigma_rep^2 + sigma_model^2) with sigma_model 0.2 in ln (a stated allowance for what a four-parameter network cannot represent, about a factor 1.22), and a Huber loss instead of a hard clip (quadratic up to 2 sigma_fit, linear beyond: every case counts, none is cut off, but no case can dominate). Effect: no clipped case; lean cases pull with bounded weight; the hold-out pass fraction is still reported on the measurement's own 2 sigma_rep band and on a factor-2 band. Repercussion: sigma_model 0.2 is a convention and must be stated as such; results shift modestly toward the lean cases.
(C) No bound at all with sigma_model 0.2. Effect: the lean cases dominate J; the fit sacrifices the mid-phi accuracy for an error it cannot remove. Repercussion: worse model where it matters, misleading parameter values.
(D) Exclude phi <= 0.41 from the calibration set and report the lean branch as a prediction and a model limit. Effect: clean fit on the representable regime; the calibration claim shrinks to phi >= 0.45. Repercussion: honest only if stated plainly; it is the fallback if T65 shows a structural network limit.
Also in the re-fit regardless: S1 range widened to [-5e-3, +2e-3] per K (the limit was a guessed magnitude and the data pull past it); q stays free and the profile says "flat" if it is; re-fit after the T61 speed-up with a 12 h cap, warm start from theta*.

**Recommendation.** (B), lean cases kept in the calibration set, T65 run first or in parallel (it changes the wording, not the fit), (D) as the fallback. The first fit stays in its run README as "unconverged, S1 at the limit" and is not quoted as a result. Decision requested: B (recommended), D, or A.

## D22 Injector air split without the sponsor's effective areas (T4)
status: decided 2026-12-09: **(B)** no sponsor Cd's; a_p stays at the sheet-implied 0.1362 and enters the Morris re-screen with +/- 20 % (T71); T4 closes; (C) PIV-derived split is a journal-version item (T69).
owner: user

**Situation.** The network needs how the air divides between the pilot and main passages (it sets the zone equivalence ratios, which drive NOx). Today it uses the test summary's implied pilot share a_p = 0.1362 of the air [Verified: back-calculated from the sheet], the same for every case and configuration. The sponsor's effective discharge coefficients (Cd) would give a split that follows the pressure drop and differs per configuration.

**Complication.** The Cd's are confidential: they could live only in a git-ignored private file, and the paper could not state them, so a reader could not reproduce the zone phis; a journal reviewer would ask. The Morris screening also did not include a_p, so we do not yet know how much NOx depends on it.

**Options.** (A) Obtain the Cd's privately and use them. Effect: a per-case split, possibly better NOx at off-design pressure; repercussion: a non-reproducible input in a paper aimed at journal conversion, and handling obligations for the sponsor data. (B) Do without: keep the sheet-implied a_p, add a_p with a +/- 20 % range to the Morris inputs of the re-fit's screening, and name it as an input the result depends on if it ranks above the free parameters. Effect: fully publishable and reproducible; repercussion: if NOx is sensitive to a_p, the paper carries that sensitivity as a stated band instead of a sharper value. (C) Derive the split from the PIV fields on crank (T35). Effect: an independent measurement; repercussion: weeks of work, outside the December scope.

**Recommendation.** (B); T4 closes without the Cd's; (C) stays as a journal-version item. Decision requested: B or A.

## D23 Paper repositories and their roles
status: decided 2026-12-09 (user)
owner: user
The Overleaf-linked repository 2027_TurboExpo_Kayser_Emissions is the read-only baseline: its author block and affiliations are the ground truth (the user checks them before submission), and the dashboard paper-diff compares against it. FAA_emissions_paper (github.com/DrSuppe/FAA_emissions_paper) is the working paper repository that agents modify: the assembled ASME paper from FAA_Emissions_Analysis/docs/paper_ideal is copied there by scripts/sync_paper_repo.sh (first sync d4b15ec, 11 pages); the earlier AIAA abstract files are kept there in legacy_aiaa_abstract/. The text is still authored in docs/paper_ideal/sections and re-synced.

## D24 Paper ambition
status: decided 2026-12-09 (user)
owner: user
The paper is written to be converted to a journal article directly after acceptance: every claim rests on the data or a stated model limit, every input is reproducible from the paper and the public repositories, and the model's failures are reported as findings, not hidden. This governs D20 (claims from the data), D21 (no unexplained clipping; the mechanism-vs-network question answered by measurement), and D22 (no confidential inputs).

## D25 NOx pressure exponent: how far the data carry it, and what the model adds (T75, U8)
status: decided 2026-12-09: **(B)** measured n at 589 K plus the calibrated network's prediction of n(phi, T_fuel, fuel) at 5/10/20 bar, validated at 589 K and labelled a prediction elsewhere; (C) is decided with D26 after the literature survey. Spec: docs/specs/pressure_exponent.md (U8).
owner: user

**Situation.** You asked for the pressure exponent n of NOx (EI_NOx ~ P^n) across as many conditions as possible. A read-only scout measured it (F10, docs/analysis/pressure_exponent_scout_2026-12-09.md): pressure varies only between 10 and 19-20 bar, on three days (2021-05-13 Jet A config 2, 2022-07-06 Jet A config 4, 2022-08-17 GS190 config 5), all at fuel temperature 589 K; the air flow scales with pressure (mdot_air/P4 constant within 5 %, so the reference velocity and residence time are held), while T3 is 10-20 K higher at 20 bar. Matched 10-vs-20 bar pairs (|dphi| <= 0.015, |dT_fuel| <= 20 K, |dT3| <= 40 K): Jet A n = 0.54 +/- 0.03 (9 pairs, scatter 0.05), GS190 0.43 +/- 0.06 (3 pairs). A pooled regression on the 36 cases at 589 K gives 0.48 +/- 0.09, or 0.61 +/- 0.08 at phi 0.45 with an interaction term that makes n rise with phi (3.1 +/- 0.8 per unit phi, 3.8 sigma). CO is not a power law (negative, phi-dependent).

**Complication.** The data cannot give n versus fuel temperature (no pressure variation at 366 or 478 K), nothing for HEFA at 20 bar, and nothing in pilot-only mode (5 bar only). With three day pairs, day-to-day offsets are confounded with pressure, and T3 moves with it. The rise of n with phi rests on 36 cases and one fuel-temperature level. The calibrated network (D21 re-fit running) can predict n(phi, T_fuel, fuel) at any pressure, and the 20 bar cases with phi >= 0.42 sit in its calibration set, so a model-based extension is checkable at 589 K; at the other levels it is a prediction and must be labelled one.

**Options.** (A) Measured only: a Results paragraph with the per-fuel n at 589 K, the pair table, the phi trend as observed, and the limits. Repercussion: narrow but fully grounded; no new compute. (B) Measured plus model: (A), then run the calibrated network at 5, 10 and 20 bar over phi 0.42-0.60 and the three fuel-temperature levels for Jet A and GS190 (and HEFA with the same mechanism, flagged), report n_model(phi, T_fuel), show it reproduces the measured pairs at 589 K, and read the pathway split (thermal, N2O, prompt) at each pressure from the network. Repercussion: about one coder day plus roughly 2 h of compute after the fit; one figure and a subsection in the GT2027 draft; model claims at 366/478 K labelled as predictions. (C) (B) and make the pressure exponent a headline of the paper (title already says high pressure), together with the uniqueness positioning (D26). Repercussion: reframes the draft two weeks before the deadline; defensible only after the literature survey shows where this data set stands.

**Recommendation.** (B) for the GT2027 draft now; (C) is decided with D26 after the literature review, as the journal-version framing if the survey supports it. Decision requested: B (recommended), A, or C.

## D26 What makes this data set unique, and how the paper should say it (T76)
status: decided 2026-12-09: **(B)** hedged 'what this data set adds' paragraph plus the phi dependence of the pressure exponent as the interpretive thread (measured n(phi), the network's zone and pathway split, fuel heating read in the same frame); (C) reserved for the journal version. Spec: pressure_exponent.md sections 4-5 (part 2 gains the per-zone NO budget); writer task T77.
owner: user

**Situation.** You asked that the paper, and the analyses we run, emphasise what is unique and relevant about this experiment. The survey (docs/literature/positioning_sources.md; two scouts plus local reads) finds: (1) no independent study of liquid Jet A heated to 400-600 K at 5-20 bar with NOx and CO in a staged swirl injector; the precedents are Marchionna 1974 (annular combustor, +6 % NOx per 100 K, pressure unknown) and Wiest & Heister 2014 (501K combustor, Jet A to 589 K, flashing at low pressure), plus this group's McDonald papers; (2) the closest SAF-vs-Jet A rig study (DLR HBK-S, Griebel et al. 2025, optically accessible RQL) stops at 10 bar with ambient fuel and finds NOx/CO "differ only moderately" (HEFA 10-14 % lower at high preheat); (3) measured NOx pressure exponents for lean staged liquid injectors exist from NASA's LDI flame tube (0.46-0.60) and Correa's review puts practical combustors near P^0.5 with the exponent falling to zero in lean premixed gas and rising toward stoichiometric gas [Verified from the local PDF]. Our scout value (Jet A 0.54-0.60 depending on pairing, GS190 0.43, n rising with phi at 3.8 sigma) sits inside that frame. [Medium] on the gaps: the scouts were blocked by several publishers and read abstracts, not full texts, for most entries.

**Complication.** The accepted abstract and title fix the frame "fuel type and temperature at high pressure" (D20: claims only from the data). A uniqueness claim must be hedged to what the survey covered ("to the authors' knowledge, no ... has been reported") and must survive a reviewer who knows Wiest & Heister and the DLR work. The strongest genuinely new analysis the data support is the phi dependence of the pressure exponent, because Correa's picture ties it to where NO forms (near-stoichiometric pilot gas vs lean main gas), and the calibrated network can test that by zone and pathway; but that depends on U8 part 2 (after the fit) and on the T3 confound being stated.

**Options.** (A) Keep the frame; add one introduction paragraph "what this data set adds" with the three hedged gap statements and the U8 pressure-scaling subsection as planned (n per fuel, limits). Repercussion: safe, modest; the pressure result reads as a check against NASA/Correa. (B) (A), and make the n(phi) result the interpretive thread of the Results: measured n rising with phi, the network's zone/pathway split showing whether the pressure-sensitive NO is the pilot's, and the fuel-temperature effect read in the same frame (does heating move NO formation toward or away from the pilot?). Repercussion: one more model analysis (part 2 of U8 plus a per-zone NO budget, about a coder day), a sharper story that uses the unique combination (fuel heat, pressure, fuels, staged injector) rather than listing it; still inside the accepted title. (C) Reframe the paper around pressure scaling and uniqueness in the title and abstract. Repercussion: contradicts D20's data-only abstract rule and the accepted title two weeks before the draft; journal-version material.

**Recommendation.** (B) for GT2027, (C) considered for the journal version after U8 part 2 shows whether the zone attribution holds. Also: the four verified new sources go into the knowledge base and the bibliography (Correa, He/Chang/Follen, Griebel 2025, Marchionna 1974; Wiest & Heister is already in the bib) and the unverified ones are not cited until read. Decision requested: B (recommended), A, or C.

## D27 Parameters at their range limits in the D21 re-fit (q, S1) and how the paper states them
status: decided 2026-12-10: **(B)** widen q to [0, 8] and S1 to [-0.008, 0.002] and re-fit (configs/calibration_d27.yaml, warm start from the D21 theta*, 9 profile points), because the paper must identify its parameters or say exactly why it cannot (user: journal quality). The user also asked whether the four-parameter layout is sufficient; architect assessment and the reparameterised-fit proposal are D28.
owner: user

**Situation.** The D21 re-fit converged (J 1.580 on 57 cases, 193 evaluations, restart check agreed) at S0 0.40, S1 -0.0017 per K, q 3.0, L_e 0.52 m. q, the wall heat-loss multiplier (h = q h_ref, h_ref 100 W/m2K), sits at its upper limit 3.0; the conditional profile falls monotonically toward it (J 1.97, 1.87, 1.78, 1.70, 1.65, 1.61, 1.58 for q 0 to 3 in steps of 0.5, a quadratic extrapolation puts the minimum near 3.6 [Medium]), but the total change over the whole range is 0.39, below the one-unit band, so q is unidentified at the band level: the fit prefers more heat loss and barely cares. q reached 3.0 at evaluation 59 and the remaining 134 evaluations lowered J by 0.008. S1 (fuel-temperature slope of the unmixedness S) is weakly identified: the profile is not monotone (J 1.85, 1.76, 1.67 at -0.005 to -0.0033 per K, then 2.26, 2.50, 1.94, 3.12 toward +0.002), the optimum is not beyond the lower limit, and the spline band edge at -0.00137 is an artifact of a 7-point grid (three grid points above it have J below J_min + 1). The J surface is rough: changes of 1e-5 in theta move J from 1.58 to 1.8-1.9 in the restart evaluations, so a 7-point profile cannot resolve bands finely. Hold-outs: CAL NOx 100 % inside a factor 2 (median ratio 1.08), CO 89 % (0.92); the 589 K level underpredicts both (NOx 0.88, CO 0.70) and config 2 overpredicts CO (1.56); H-LEAN CO median 3.5x (model limit, T65); GS190 NOx 0.7-0.8 and CO 1.9-2.5; H-PO CO 23x. 27 cases (21 HEFA pilot-only, 6 off-level Jet A) belong to no set and are reported nowhere.

**Complication.** A parameter at a range limit cannot be quoted as a fitted value (D5). Widening q and re-fitting costs a night and, by the profile, buys at most 0.03 in J; the physical reading of q >= 3 (wall heat transfer at least three times the reference film coefficient) is itself a result about the network: the PFR chain wants to lose more heat than the wall model allows, which is the same quench story as T65 from the other side. S1's weak identification means the paper cannot claim a fuel-temperature slope of the unmixedness from the fit alone.

**Options.** (A) Keep the fit; report q as a bound ("q >= 3, J insensitive: 0.39 over the full range") and S1 as weakly identified with a band quoted at grid resolution (after T78 fixes the band reading); state both as what the data constrain. Repercussion: no new compute; the paper has two fitted parameters (S0, L_e) with bands and two bounded ones, said plainly. (B) Widen q to [0, 8] and S1 to [-0.008, +0.002] and re-fit overnight (4 h plus profiles), warm start from theta*. Repercussion: one more night; likely q near 3.6 and a slightly lower J; the band statement is cleaner, the physics unchanged. (C) Fix q = 3 and S1 = 0 and re-fit S0, L_e only. Repercussion: a two-parameter model with sharper bands; loses the fuel-temperature slope entirely, which the paper's fuel-temperature claim may want.

**Recommendation.** (A) now for the GT2027 draft, with (B) queued as an overnight run if a night is free before 12-21 (it costs nothing in attention and can only sharpen the statement). Independent of the choice: T78 (bands at grid resolution, not spline), T79 (report the 27 unassigned cases: H-PO for all fuels per fuel, plus an off_level row), and the README regenerated. Decision requested: A (recommended), B, or C.

## D28 Is the four-parameter layout sufficient, and should the free parameters be re-chosen (journal quality)
status: decided 2026-12-10: **(B)** re-parameterised fit U9 (free S0, L_e, r_m, flame-zone fraction; q and S1 fixed at their D27 values) as the next run after the D27 chain; (C) is the journal path, pursued with intent (user: 'quickly and proactively'; the user also notes that a direct path to scientific insight is still missing: see the insight discussion, docs/analysis/insight/). Spec: calibration.md 4b.
owner: user

**Situation.** The D21 fit identifies S0 (band 0.13-0.44) and L_e (0.47-0.65 m) and leaves q at its bound (J changes 0.39 over its range) and S1 weakly identified (D27, verifier 2026-12-10). The 11-input Morris (F12) shows why: for NOx every free parameter (S0 0.21, S1 0.09, q 0.07, L_e 0.03) ranks below all five flow-field and split inputs (r_m 1.01, a_pilot 0.79, r_back_main 0.51, r_p 0.49, flame-zone fraction 0.42), which are fixed [Guess] values; q acts on the sample temperature, not on the observables. For CO the film entrainment length dominates (4.25) and the lean branch is a structural limit (T65). Inside its regime (P+M, phi >= 0.42, 10-20 bar) the model holds NOx within a factor 2 everywhere and CO on 89-95 % of cases.

**Complication.** A journal reviewer will ask why the fitted parameters are the least sensitive inputs and the sensitive ones are guesses. Re-choosing the free set changes nothing in the physics and is one overnight run, but it moves the "model" claim of the GT2027 draft (due 12-21) if the draft is to report the identified set; two fits in one paper need a clear hierarchy.

**Options.** (A) Keep the four parameters; report q and S1 as bounds/weak with the Morris explanation; the re-choice is journal work. Repercussion: honest but exposes the weakness without acting on it. (B) Re-parameterised fit as the next overnight (U9): free S0, L_e, r_m, flame-zone fraction (the two top NOx levers that the network can carry without new physics), q fixed at its D27 value, S1 fixed at its D27 value or dropped, a_pilot and r_back_main, r_p kept as [Guess] with their Morris bands stated; same CAL, loss and floor; profiles on all four. The GT2027 draft reports whichever set is identified and the other as the comparison. Repercussion: one night, a coder day for the config (the free-parameter mechanism already exists: `kind: override` inputs become fit parameters), a verifier; the paper's model section gets an identifiability paragraph. (C) (B) plus measured recirculation inputs from PIV (T69) and the condition-dependent entrainment (T44): the journal version.

**Recommendation.** (B) after the D27 run reports, (C) for the journal. Decision requested: B (recommended), A, or C.

## D29 What the GT2027 paper claims about the model, and the insight program (T83 synthesis)
status: decided 2026-12-10: **(B) and (C)**: the GT2027 draft headlines the measurements and explains why the network misses the NOx responses (zone NO budget, T84); the per-fuel-temperature-level fit of the zone inputs (U9 set, spec calibration.md 4c, T86) is started now; the user wants the mechanism supported by the rig's LII and PLIF data, correlated with the emissions (T87, plan docs/analysis/insight/D_optical_correlation_plan.md).
owner: user

**Situation.** The insight discussion (docs/analysis/insight/README.md) converges: the measured results are strong (fuel-temperature NOx lever 0.042 g/kg/K for Jet A, about half for the paraffinic fuels; pressure exponent 0.57/0.43; lean branch = frozen CO with rising NO2/NOx), while the network reproduces the NOx level and the CO trends but not the NOx responses: 8 % of the fuel-temperature slope (F13), a pressure exponent of 0.33 against 0.57 (arch.), lean CO trend reversed. One structure explains all three: NO forms only in the near-equilibrium pilot and recirculation gas, and the fitted parameters do not reach it. The hypothesis that follows (NO forms in near-stoichiometric gas whose amount shifts with fuel temperature and pressure) is testable with a 20-case zone NO budget today and with U9 overnight.

**Complication.** The drafted results and conclusion attribute the fuel-temperature effect to the network; that is withdrawn (F13, T82). Eleven days to the draft; the measured paper is ready in substance, the model story is not. A reviewer will accept "the model misses X and here is why" and reject "the model explains X".

**Options.** (A) GT2027 as the measurement paper (headline: the fuel-temperature NOx lever and its fuel dependence; pressure scaling; lean branch), the network as a check with stated limits and F13 as a result; the insight program is journal work. (B) (A) plus the zone NO budget (T84, 10 min compute, one figure) as the explanation of why the network misses the responses, and the U9 identifiability result if it lands in time. (C) (B) plus a per-fuel-temperature-level fit of the zone inputs to show the mechanism quantitatively in the GT2027 draft. Repercussions: A is safe and honest but leaves the "why" to the journal; B adds the one analysis every agent ranked first and keeps the timeline; C risks the deadline on an untested fit.

**Recommendation.** (B) for GT2027; (C) opens the journal paper (with PIV from T69 as the measurement of the zone split). Decision requested: B (recommended), A, or C.

## D30 Which optical correlations support the mechanism (T87 plan)
status: decided 2026-12-10 (evening): **(B)** for the GT2027 draft and **(C) started now** as the full analysis for the follow-up paper and the graduation document (user). Corrections from the user: the simultaneous_OHstar flag is informative, not an error: OH* chemiluminescence was recorded on every test, so OH* is the one optical observable available on all 256 FTIR cases. Folder meanings: HF = high-frequency data (Kulite pressure transducers), LF = all thermocouples and pressure transducers (low frequency), SHEET = laser-sheet correction images for PLIF, DSLR = DSLR photographs, SCOPE = oscilloscope files for temporal laser alignment. The earlier reading that HF/LF hold PIV video (T69 inventory) was wrong.
owner: user

**Situation.** The hypothesis (D29, insight README section 3) is that the fuel-temperature NOx rise comes from fuel moving between the pilot's near-stoichiometric zone and the main. The rig's optical data can test it indirectly (docs/analysis/insight/D_optical_correlation_plan.md): 109 FTIR cases carry simultaneous OH-PLIF (2022 GS190 at 10 kHz; 2026 Jet A and HEFA at 100 kHz), 66 carry LII (2025 days), 172 carry OH* chemiluminescence per the notes column; no case has both LII and OH-PLIF; Jet A above 520 K has only 2 LII and 5 PLIF cases. Published on this rig and citable now: Murdock GT2026 (soot pockets weaken, move downstream and inward, vanish above about 450 K by rapid boiling of the spray) and Philo 2023 (main-flame wings move downstream and inward with fuel temperature, second-hand via Murdock). Supporting sign: OH moving inward and the pilot/main OH ratio falling as NOx rises; falsifying sign: OH geometry unchanged where NOx still rises.

**Complication.** None of the diagnostics locates NO; they are "consistent with" evidence. Raw data are Photron .cine streams on a slow read-only volume with folder names (HF, LF, LFV, SHEET, DSLR, SCOPE) whose meaning is unconfirmed; processed images or statistics may exist on a workstation. The sheet's simultaneous_OHstar flag is True for all 256 cases and is therefore uninformative; the notes column was used instead. Ten days to the draft.

**Options.** (A) Cite only: Murdock and Philo as consistent-with evidence in the discussion, no new processing. (B) One correlation: OH* (or OH-PLIF) axial/radial position and pilot/main OH ratio vs fuel temperature on the 2026 Jet A/HEFA days, correlated with the NOx fuel-temperature slope; 2-4 days of agent work from raw files once the folders are identified, faster with processed statistics. (C) (B) plus LII peak position vs fuel temperature (1-2 days citing Murdock, 3 reprocessing) and the fuel-PLIF penetration (one day of data). 

**Recommendation.** (A) in the GT2027 draft now; (B) started as soon as T88 is answered, aimed at the draft if it lands by 12-18 and at the journal otherwise; (C) journal. Decision requested after T88: B (recommended), A, or C.

## D31 Fix the calibration before any further fit (T90 diagnosis, F14)
status: decided 2026-12-10: **(C)**: fix the model and the fit (B: smooth ignition, finer quadrature, reparameterised flat direction, parameter-tolerance multi-start), then replace what q absorbs with new physics (a fuel-temperature-dependent zone split or recirculation element). The GT2027 draft reports honestly (A) until the new model lands. Design by a modelling specialist first (spec docs/specs/crn_stage_b.md, T91), then coder and verifier. LNG session notified at the user's request.
owner: user

**Situation.** The optimum keeps moving because of two things acting together (F14). First, a near-flat valley: q, S0 and S1 trade against each other along one direction that the data barely constrain. Second, deterministic jumps: a lean main bin can either burn or extinguish (case 62 flips at a unit-box step of 0.002 and moves J by 0.22), so the objective is a staircase. Nelder-Mead stops when it is boxed in by a step and calls that convergence; a restart then slides along the valley. Tighter solver tolerances do not change it. The q drift itself is driven by NOx at 366 K, i.e. q is compensating the missing fuel-temperature NOx response (F13). The paper quotes no fitted values yet ([U6] placeholders), so nothing published is affected.

**Complication.** Every option that yields quotable parameters needs a model change (the bistable 3-bin ignition) and a different fit procedure; LNG needed the same kind of change. Eleven days to the GT2027 draft; the model is a check in that paper (D29), not its headline.

**Options.**
(A) Report only: no new fit; the paper states the network with its profile likelihoods and says which parameters are unidentified and why (F14), using the D21 run as the reference. Repercussion: honest and fast; no identified parameter set; the zone budget and U9 would run on a point we know is not an optimum.
(B) Fix and re-fit: make main-bin ignition continuous (more quadrature bins with smoothing of the ignition switch and of the max(S, 0) clip), reparameterise the flat direction (S at 366 K and S at 589 K fitted directly; q fixed or given a prior), stop on a parameter tolerance with multi-start and flag stops at a jump; then re-run U9 with that model. Repercussion: about one to two days of coder and verifier work plus overnight runs; a model change that must be documented and checked against the T65 results; the zone budget and the per-level fits (D29 C) run on a defensible point.
(C) (B) and put the missing physics in place of q: a fuel-temperature-dependent zone split or recirculation as a model element (the hypothesis of F13 and D29), instead of letting q absorb it. Repercussion: the scientific step the follow-up paper needs; more than the GT2027 window allows.

**Recommendation.** (B) now, with (A)'s honest reporting in the GT2027 draft until (B) lands; (C) as the core of the follow-up paper. The LNG project should get the same note (same outcome, different mechanism); the user decides whether to pass it to the LNG session. Decision requested: B (recommended), A, or C.

## D32 Stage B forks (spec docs/specs/crn_stage_b.md)
status: decided 2026-12-11: **F1 = E1** (two-mode main bank: a fraction f = kappa softplus(T_fuel - 366 K) of the main fuel burns in one near-stoichiometric bin); **F2 = hold out** the 20-bar cases, so the pressure exponent is a prediction; **F3 = linear** f(T_fuel); **F4** = smoothing and the new fitter before the draft, E1 in the GT2027 draft only if the verifier passes it by 2026-12-18, else follow-up paper.
owner: user

**Situation.** The Stage B spec (modelling specialist, 2026-12-10) proposes an extinction-split quadrature for a continuous objective, E1 for the fuel-temperature NOx response, a five-parameter set (S_366, S_589, L_e, r_m, kappa) with q fixed at 2.0 (heat-transfer estimate), and a trust-region least-squares fit with four starts and a 0.1 sigma stop. E1 leaves the pressure exponent unchanged (0.40 to 0.37); reaching 0.57 needs the finite-rate quench mixer (T44).

**Options and choices.** Recorded in the status line; recommendations were adopted on all four forks.

## D33 Adopt E1 for the GT2027 draft, and how to settle the 589 K unmixedness
status: decided 2026-12-12: **(A)** fix S_589 at the Stage B value 0.092 and refit S_366, L_e, r_m, kappa_d (4 starts, warm from the E1 end points), verifier next day; ParamSet extended so one S level can be fixed (T96).
owner: user

**Situation.** The E1 fit (F21) reproduces the measured fuel-temperature NOx slope out of sample: Jet A 64 % (acceptance 60 %), and on the two hold-out fuels HEFA 108 % and GS190 94 %, where Stage B reached 31 / 57 / 44 %. It does so with a small near-stoichiometric fraction (f(589 K) about 0.13, falsification limit 0.6) and keeps the calibration cases unchanged (NOx 1.00, CO 0.90). Together with F20 (the PIV shows no change in recirculation with fuel temperature) this is the first quantitative mechanism for the paper's headline effect: heating the fuel puts more of the main fuel into near-stoichiometric gas.

**Complication.** (1) The fit is formally not converged: the four starts agree in J (to 4e-4) and in four parameters but not in S_589 (0.021-0.027), which sits near its 0.02 bound: the 589 K unmixedness is not identified once E1 is present (only 8 CAL cases at 589 K). (2) E1 costs accuracy elsewhere: pilot-only NOx 1.54 -> 2.35x, GS190 CO within x2 84 -> 68 %, lean-branch CO 1.03 -> 1.32x. (3) The pressure exponent stays under-predicted (0.27 vs 0.57), as expected (needs the quench mixer, T44). (4) The verifier has not checked the run; D32 requires E1 verified by 2026-12-18 for the draft.

**Options.** (A) Adopt E1 for the draft with S_589 fixed at the Stage B value (0.092) and refit the other four plus kappa (one overnight run, 4 starts); report S_589's non-identifiability and the costs. Repercussion: a converged, quotable fit; tests whether kappa survives a fixed S_589. (B) Adopt E1 with S_589 profiled (the band, open at the bound) and the best start as the point; no refit. Repercussion: fastest, but 'not converged' must be stated and S_589 cannot be quoted. (C) Keep Stage B for the draft and present E1 as the mechanism result in the discussion (a figure: slope per fuel, Stage B vs E1). Repercussion: safest for the 12-21 draft; the strongest result goes to the discussion rather than the model section.

**Recommendation.** (A): it gives a converged fit by the 12-18 verifier deadline and makes the E1 result quotable; run it tonight, verifier tomorrow. Decision requested: A (recommended), B, or C.

## D34 Let S_589 go below its 0.02 bound (the optimum sits there), or report the bounded result
status: decided 2026-12-13: **(A)** S_589 lower bound and the softplus floor to 0.002 (configs/calibration_stageb_e1_lowS.yaml, network configs/crn_stage_b_lowfloor.yaml), refit with S_589 free (two F21 end points plus two LHS starts), verifier next.
owner: user

**Situation.** With S_589 fixed at 0.092 (D33 = A) the E1 fit converges cleanly but chooses almost no E1 and reproduces only 35 % of the Jet A fuel-temperature NOx slope (F22). With S_589 free (F21) the fit is better by delta J 0.055 (about 2.4 sigma for one parameter) and reproduces 64 % (Jet A), 108 % (HEFA) and 94 % (GS190) out of sample, but S_589 sits at its 0.02 lower bound (0.021-0.027 across starts), so the optimum is truncated. Physically, S_589 near zero means the main bank burns nearly premixed when the fuel is hot, which fits the spray's rapid boiling above about 450 K (Murdock) and the main flame moving upstream (Philo).

**Complication.** The 0.02 bound came from the softplus floor of the S law (s_floor), not from physics; below it the effective S saturates at the floor, so lowering the box alone may just move the pile-up to the new bound unless s_floor is lowered too. Each refit costs about 5 h of compute (overnight); the draft is due 12-21, and D32 needs E1 verified by 12-18.

**Options.** (A) Lower the S_589 bound to 0.002 and the softplus floor to match (s_floor 0.002), refit with S_589 free (4 starts incl. the F21 end points), verifier on 12-13/14. Repercussion: either an interior optimum (quotable S_589 and kappa) or S_589 at the new bound, which is itself a result ("main bank effectively premixed at 589 K"); still inside the deadline. (B) Report the F21 fit as is, with S_589 stated as "at or below 0.027 (lower bound)", no refit. Repercussion: fastest; a bounded parameter in the paper. (C) Take E1 out of the draft (the fixed-S_589 fit shows E1 alone does not carry the slope) and present the combined S_589 + E1 result as a discussion item for the journal version. Repercussion: safest, loses the strongest model result from the draft.

**Recommendation.** (A): one more overnight run settles whether the optimum is interior, and both outcomes are reportable; then the verifier and the paper update. Decision requested: A (recommended), B, or C.


## D35 Profile band rule: J <= J_min + 1 is a sensitivity band, not a confidence interval
status: decided 2026-12-13: **(A)** the paper and T93 quote profile bands at delta chi2 = 1, i.e. J <= J_min + 1/(2 N_cal) (about 0.0096 for N_cal = 52), inflated for test-day clustering in T93; the old delta J = 1 band stays available as `sensitivity` but is not quoted as an uncertainty.
owner: user

**Situation.** `calibration.md` 7 defines the band as the set of parameter values with J <= J_min + 1 (`profiles.band: 1.0`). J (`objective.py`) is the *mean* over the N_cal cases of (r_NOx^2 + r_CO^2)/2, so J = chi2 / (2 N_cal) when the residuals are scaled to unit variance (J about 1 at the optimum says they are). The profile-likelihood rule that gives a 1 sigma (68 %) interval is delta chi2 = 1, which in J units is delta J = 1/(2 N_cal) = 0.0096, not 1.

**Complication.** On the kappa_d profile of run 2026-12-13_stageb_e1_lowS (points 0 to 5 in `profile_kappa.log`) the delta J = 1 rule gives a band from 0 to about 1.6e-3 per K, which would read as "kappa_d not identified", whereas the delta chi2 = 1 rule gives +/- 1.8e-4 per K (parabola through the three central points, J'' about 5.9e5 K^2), matching the Hessian sigma 1.7e-4 of F23b. The two readings differ by a factor of about 10 and lead to opposite conclusions. Earlier band statements (F14 to F18) were read with delta J = 1 and need re-reading. Caveats: (1) delta chi2 = 1 assumes independent residuals; F23b shows day-level correlation, so T93 inflates the band with the day-clustered covariance; (2) Huber-clipped residuals (8 of 104) make the mapping approximate; (3) the band stays a profile (other parameters re-optimised), so it is correct for correlated parameters.

**Options.** (A) delta chi2 = 1 band (delta J = 1/(2 N_cal)), day-clustered inflation in T93; config gains a rule switch and the old bands are re-read. Repercussion: statistically meaningful bands the paper can state as 1 sigma; a code change and re-reading of F14 to F18. (B) Keep delta J = 1. Repercussion: consistent with the earlier runs, but the band means "how far the parameter moves before the typical case misfit grows by one sigma", a ~10 sigma interval that overstates the uncertainty and cannot be quoted as a confidence interval.

**Recommendation.** (A). Adopted by the user 2026-12-13 ("a statistically meaningful band is valuable").

## D36 Which model the GT2027 draft quotes
status: decided 2026-12-14: **(A)** Stage B is the paper's quoted model (levels, CO, lean branch); E1 is presented as the mechanism result with its day-level paired CI (F25) and its cost (r_m, pilot-only 2.4x) stated plainly.
owner: user

**Situation.** Stage B (2026-12-11_stageb) is the verified baseline: levels and CO reproduced in every regime incl. the lean branch (F18, F18b), but only 31 % of the Jet A fuel-temperature NOx slope. E1 (2026-12-13_stageb_e1_lowS, F23/F23b) is converged, kappa_d is identified ((5.7 +/- 1.7)e-4 per K), and it reproduces the fuel-temperature NOx slope out of sample (Jet A 64 %, HEFA 109 %, GS190 115 %, linear EI), but its gain over Stage B is not significant when grouped by test day (t 1.5 to 1.75, one day gives 56 % of the gain) and the slope agreement is era-dependent.

**Complication.** The draft is due 2026-12-21 and D32 admits E1 only if verified by 12-18. Quoting E1 as *the* model would rest the headline on a day-level non-significant gain; quoting Stage B alone drops the only quantitative mechanism for the headline effect.

**Options.** (A) Quote Stage B as the paper's model; present E1 as the mechanism result with the day-level caveat stated plainly and the per-era slopes. Repercussion: defensible, keeps the mechanism, two parameter tables. (B) Quote E1 as the model. Repercussion: stronger story, but the significance caveat sits under the headline. (C) Stage B only, E1 to the journal version. Repercussion: safest, weakest paper.

**Evidence added 2026-12-13 (F25, verified).** Paired day bootstrap on the 89 common Jet A cases: E1 reproduces 34.7 points more of the fuel-temperature NOx slope than Stage B (95 % CI 26-48, no draw at or below zero; within-day 59 vs 27 %), with the limits that the models are held fixed, 52 cases are in-sample and 60 of 89 cases sit on two 2026 days. kappa_d = (5.7 +/- 1.8)e-4 per K, kappa_d = 0 costs delta chi2 7.6. The J-gain t-test by day (F23b) stays at 1.5-1.75 because it measures total misfit, dominated by one day, not the slope. The pilot-only over-prediction (2.4x) is r_m, not E1, and it is E1's real cost together with GS190 CO. So: on the headline slope E1's gain is robust to day sampling; on total misfit it is not; on levels and CO Stage B is the better model.

**Recommendation.** (A), with the slope result and its day-level CI stated as E1's; confirm or switch to (B) once the verifier passes F25. Decision requested: A (recommended) or B.

## D37 Next overnight compute: E1 refit with r_m fixed at the Stage B value
status: decided 2026-12-15 (user): **(A) verified PASS WITH FINDINGS** (F39: kappa_d (4.9 +/- 1.9)e-4, f(589 K) 0.11, pilot-only 1.54x = baseline, Jet A slope 57 % vs 31 %, paired +27 points; profile vertex confirmed (F40): the r_m-held fit IS the primary two-mode result from 2026-12-15 on; T141 applies it to the text) **and (B) queued** right after (H-PO cases added to the calibration set, all five parameters free; config by the model-variants coder, T127)
owner: user

**Situation.** F25 (4) shows that E1's only real cost, the 2.4x pilot-only NOx over-prediction, is the shared parameter r_m, which E1's fit moved from 0.082 to 0.095 to buy the fuel-temperature slope; kappa_d itself plays no part in pilot-only. The user wants the machine computing whenever it can.

**Complication.** Whether E1's slope gain survives without that r_m shift is unknown: if a refit with r_m held at 0.082 keeps most of the 35-point gain, E1 has no pilot-only cost and D36 could be revisited for the final paper; if the gain collapses, the slope and the pilot-only level are in genuine tension and the paper must say so.

**Options.** (A) Refit E1 with r_m fixed at 0.082 (S_366, S_589, L_e, kappa_d free, 4 starts warm from theta*, ~5 h). Repercussion: a clean attribution test; one overnight. (B) Add the 16 H-PO cases to CAL and refit all five parameters. Repercussion: pilot-only enters the calibration, so it stops being a hold-out test; the levels compete with the slope inside the fit. (C) No further E1 compute before the draft. Repercussion: cheapest; the tension stays undiagnosed.

**Recommendation.** (A), queued behind the S_589 profile; (B) for the journal version if (A) collapses the gain.

## D38 Heat loss through the windows and walls in the network
status: scoped 2026-12-15 (docs/specs/heat_loss_proposal.md): **(A) next batch.** Today one convective wall with q = 2 (8.2 kW, ~1 % of the 814 kW input; pilot 0.73 kW); window radiation would add 1.5-3 kW from the pilot zone (gas emissivity 0.1-0.2 [Medium]), lowering it 2.5-7 K and exit NOx 2-9 % before a refit absorbs most of it; not a fuel-temperature effect (< 0.5 K across the range). Code is half a day (Cantera Wall has an emissivity attribute); the refit, restart check, verifier and the drawing check of the window area and wall temperatures are what exceed the draft budget. Draft gets one sentence (q lumps flame-zone radiation; q = 1 and 4 bracket it). Flag to check now: the model's flame-zone wall area 0.0201 m2 vs the geometric ~0.065 m2 (T133). Decided 2026-12-16 (user): (A), next batch, with the F34 area correction
owner: user

**Situation.** The network carries wall heat loss as one global multiplier q on an estimated heat-transfer rate, fixed at 2.0 (spec calibration.md 4b), with assumed wall temperatures; the window section (0-106 mm) and the water-cooled walls lose heat differently, and the user judges this important for NOx (thermal NO is exponential in the flame-zone temperature; the per-zone budget F28 shows 85 % of NOx forms in the pilot zone next to the windows).

**Complication.** A per-segment loss needs wall and window temperatures or heat fluxes (the water-cooling data exist in cases.csv: inlet and exit water temperatures per circuit, which give the total heat removed), a radiation term through quartz, and a re-calibration (q interacts with S and r_m); the draft is due 12-21.

**Options.** (A) Scoping now, implementation in the next batch: a specialist reads the network's heat-loss treatment, estimates the window radiation and wall convection per segment from the geometry and the water-circuit enthalpy rise, and states the expected effect on flame-zone temperature and NOx; the implementation is a config-driven per-segment loss with q per segment, re-fitted. (B) Implement now before the draft. Repercussion: a model change plus a refit (5 h) plus verification inside six days, competing with the reviewer response. (C) Not for this paper.

**Recommendation.** (A); the scoping decides whether (B) is a one-day change.

## D39 Next compute batch toward the journal version (decided by default under the user's 2026-12-15 instruction to compute without waiting)
status: decided 2026-12-15: queue, in order, after the D37 final stage: (1) D37 (B); (2) the two-mode network with a saturating share f(T) = f_max (1 - exp(-(T - 366 K)/tau)) (one extra parameter tau; motivated by the measured knee near 450 K, F29); (3) the two-mode network with the pilot unmixedness decoupled from the main (S_pilot free; the reviewer's point that half of the modelled rise rides on the shared law narrowing the pilot); (4) leave-one-day-out validation of the baseline and the two-mode network (11 refits each, one warm start, reduced cost); each run is read only after the restart check and the verifier.
owner: user

## D40 Cause of the 2025 closure step: structured debate (user request 2026-12-16)
status: ruled 2026-12-16 (F46): metering error most likely (~55 %, Medium; air side or a DAQ-wide constant slightly ahead of the fuel coriolis), probe-body in-leak second (~20 %), film bias / fuel lot / recipe / condensation excluded; not yet confirmed by any instrument record. Deciding test: a span bottle near exhaust composition through probe mount + line + analyzer and a pressure-decay test of the probe body (T162); cheapest: PT/DAQ constants 2022 vs 2025 (T113). Paper carries the two-sentence wording of the ruling with a +/-5 % cross-campaign systematic
owner: user

**Situation.** The carbon-closure step at 2025-09-30 (F19) is a jump between campaigns (F26). Fuel lot (F24) and FTIR recipe (F33) are excluded; the O2 sensor is unreliable (F27); the user excludes a sample-line leak (the line is above ambient, a leak removes mass, not composition) and notes the air venturi runs with Cd 0.9999, no correction for venturi heating (1-2 % of mass flow, but not a two-day jump), and suspects a pressure-transducer change between campaigns.

**Options.** (A) metered air flow: a transducer or scaling change at the 2025 start; (B) metered fuel: coriolis zero/scale; (C) FTIR CO2 span; (D) probe sampling bias. The 2026-12-15 calibration-gas run (2 % CO2, 22.1 % O2) tests (C) and the O2 sensor directly.

**Recommendation.** Let the debate run on the per-species closure-over-time plots and the calibration-gas result, then decide which record to pull.

## D41 Follow-up journal paper: emissions plus optical diagnostics
status: proposed 2026-12-16 (user question)
owner: user

**Situation.** The chemiluminescence, PIV and PLIF data of the same campaigns sit compressed in a remote repository and cannot be retrieved and processed before the 2026-12-21 draft. Every reviewer round names the same gap for the journal: the mechanism (where and how the main flame changes with fuel temperature) is not demonstrated.

**Recommendation.** Yes: the journal paper should be the mechanism paper, combining this emissions analysis (the knee, the circuit-isolation series, the two-mode network with separate pilot unmixedness) with the optical data (main-flame position and anchoring vs fuel temperature from OH*/OH-PLIF, recirculation from PIV, fuel-PLIF for the near-stoichiometric pockets). It answers the flame-anchoring and spray alternatives without a new rig day, and the GT2027 paper becomes the data-and-model paper it already is. Plan it after the draft (T88 optical map, the retrieval, the processing budget).

## D42 (2026-12-16, decided 2026-12-16: 12 pages, owner user): length pass
Situation: the proposal is 25 pages (24 of body and appendices plus the spill of one table). Every reviewer in rounds 7-9 names length as an
issue; Codex calls the manuscript diffuse; Reviewer 4 gives a concrete cut list (paper_review_2026-12-16_round9_r4_insight.md).
Complication: moving text to an appendix does not reduce the page count, so the list is real cuts: split Sec. 5.5 and keep the pilot
arithmetic once; lean-end and lean-CO paragraphs to the appendix; drop the model-vs-measurement figure that duplicates the hold-out table;
contribution 4 to three sentences, the pressure-gap paragraph to two; halve the Conclusion; Sec. 3.1 duplicate O2 sentences out, the
cross-era ratio arithmetic to Appendix B; Sec. 4.4-4.5 set bookkeeping, wall-area slip and fit-grid numbers to Appendix C; one row of the
knee figure; compress App. C.3, App. E and the fuel-table caption. Estimated 4.5-5 pages.
Options: (A) apply the whole list (about 20 pages; the paper reads as one argument; some reviewer-driven detail leaves the main text).
(B) apply only the duplicate removals and the Sec. 5.5 split (about 22-23 pages; least risk of losing a point a reviewer asked for).
(C) leave the length until the page limit is known (T119) and cut once.
Recommendation: (B) now, since it removes only repetition; (A) once the page limit is known. Needs the user's sign-off before any cut
that removes a paragraph (the user owns the text).
Decision (user, 2026-12-16): the page limit is 12; make the paper compact now, with reviewer input on what to compact; the 25-page version
is saved as docs/paper_ideal/main_long_2026-12-16.tex (tag paper-long-25pp-2026-12-16). Title stays.

## D38 update (2026-12-16): decided (A) -> implement in the next batch, confirmed by the user ("agreed with recommendation").
## D40 update (2026-12-16): the user's reading: a combination of venturi heating (more air through than metered), PT calibration errors and
uneven probe sampling; the probe does not leak (tested). Round-2 debate (T175); the FTIR-through-probe test in January, review cycle.
## D41 update (2026-12-16): agreed, deferred after the Turbo Expo paper (large data retrieval). Instead a plenum of specialists describes how the
mechanism can be determined with the data in hand (T176).
## D40 update (2026-12-16, round 2 ruled): the step is a common ~3.3 % plus ~1.6 % at 1 MPa only; no single gain error fits; the pilot-only argument of round 1 is withdrawn (collinear with pressure); posterior air chain 25 / fuel metering 20 / sampling 15 / analyzer 8 / venturi 2 / in-leak 3 / unknown 27 (F58). Paper: observed, cause not established, one-sided up to 5 % stands. January tests: span through the probe at both CO2 levels; 1 MPa pilot-only and 0.5 MPa main+pilot points; PT dead-weight; hole-by-hole sampling.

## D43 (2026-12-16, decided 2026-12-17 by delegation to a reviewer board): what comes back from the supplement into the 12-page paper
Situation: the paper is at 12 pages with references and no slack. Three in-family reviewers say it stands alone with pointers. Codex wants
six items back: a four-row slope-robustness table, two sweep-day panels (or their numbers), the sensible-heat equation and heat-capacity
range, the fitted-parameter table (r2 wants the S pair too), a three-sentence window summary, the pressure pairing tolerances.
Complication: every item back costs the same number of words elsewhere; the page limit is 12.
Options: (A) pointers only, no restore (0 words; Codex stays at major on this point; in-family accept). (B) restore the parameter table
(4 rows, ~60 words) and the S pair sentence, nothing else (the r2 ask; ~1/6 page, traded from the pressure subsection). (C) Codex's full list
(~350 words, a third of a page: needs the pressure subsection cut to a paragraph and the pilot-only paragraph dropped).
Recommendation: (B); the pressure result stays as one sentence with the figure.
Decision (user, 2026-12-17): a board of reviewers decides which items come back, by impact on paper quality and coherence; applied within 12 pages.

## D44 (2026-12-17, decided, owner user): journal mechanism programme
Situation: the Turbo Expo paper is at 12 pages with the mechanism "consistent with, not demonstrated". The user wants the journal version to
show mechanistic insight and scientific progress, using what exists now (data, networks, compute), with theorist agents allowed to think long
and to attempt rigorous ("lean") proofs of what can be inferred.
Decision: run quorums of researcher and reviewer agents (T189); the output is a programme spec docs/specs/journal_mechanism_program.md with
ranked work items, each with its expected insight, cost and decisiveness; compute items enter the queue by return for the paper (T182 rule).
Review outcome (2026-12-17, r2 modelling + r4 insight; T197): the "today" statement is rewritten in three labelled layers (entailed / kinetics / hypothesis), with four over-claims fixed and earlier vaporisation demoted to a hypothesis with pre-stated falsifiers.
Programme revised: E6 and S_main(T) added, tests tagged accommodated/predicted, one primary decision rule DR (programme 4f), N2O dropped, T5 unavailable (F68), LODO for every data-only premise, E3 screen only, E4/E5/tier 2 deferred, R1 first rig ask; F1 base (c) vs (b) reopened for the user.

## T182 rule (user, 2026-12-17): compute is prioritised by return for the paper; lower-return runs may continue on the back burner with fewer cores.
Board ruling (2026-12-17, r1/r2/r4 votes in docs/paper_sections/paper_review_2026-12-17_d43_board_r{1,2,4}.md): items scoring >= 2 with at
least two members come back AS SENTENCES, no tables or figures: (1) the sensible-heat basis (cp 2.0-2.6 kJ/kg/K, flame-temperature rise 12-16 K
against 16-26 K without dissociation); (2) slope robustness (without the two 2026 days 0.036 +/- 0.008; 60 of 89 cases from those days);
(3) the lean-end measured and predicted levels at 1 MPa (12.6 measured, 5.9 baseline, 7.4 two-mode at 589 K; the 16.1 figure included a 2 MPa
case, F52) ; (4) pressure pairing tolerances and the T3 sensitivity (0.05-0.10 in n); (5) the film-geometry clause (3.4 hydraulic diameters);
(6) the fitted parameters as one sentence with 1-sigma values and the objectives (J 1.121 vs 1.053, delta chi2 7.1), explicitly NOT as a table
(r4: provisional values before the wall-area recalibration). Out: the sweep-day panels, the sensible-heat equation, the window summary and
the cross-era ratios (already in). Paid by duplicates: limits-table rows that repeat Sec. 4.3/5.6 text, the duplicated wall-area clause,
the O2 vendor history (to the supplement), the pressure literature bracket compressed, the pilot-only paragraph folded into Sec. 5.3, the
"combustion dynamics could not be tested" sentence (already a table row). Page count stays 12.

## D45 (2026-12-17 23:15, decided, owner user): final round at about 15 pages by Sunday morning
Situation: the page limit is now about 15, not 12; the machine is offline over the weekend; Friday and Friday night are the working window.
Decision (user): one final review round, the paper as good as it can be with what exists by Sunday morning (2026-12-20); keep a backup of the
12-page version (docs/paper_ideal/main_12pp_2026-12-18.tex, tag paper-12pp-final-2026-12-18); then a handover for the next chat.
Plan: (1) a three-reviewer board ranks what comes back from the supplement and what new results enter for 15 pages; (2) an editor restores
by rank; (3) the separate-pilot fit is verified and, if it passes, adopted (the attribution sentence); the wall-area-corrected refits run first
in the queue (only compute that can change a sentence by Sunday); (4) full quorum (r1, r2, r4, Codex); (5) fix pass; (6) handover.
Board ruling (2026-12-17 23:50, votes r1/r2/r4 in paper_review_2026-12-17_d45_board_r{1,2,4}.md), target about 14 pages now, one page
kept for the refit and the fix pass: (0) the sensible-heat statement corrected everywhere to a ratio of rises (a third to two fifths by the
stoichiometric sensitivity, about a quarter from the frozen forward run; the lean sensitivity is not a bound); (1) a "what the data alone
show" paragraph in the results (NO not NO2 rises along a concave curve; the main circuit is the lever on one day with four points; an
isolated pilot responds at most a quarter as strongly; CO falls 0.8 % per 1 % NOx; lean CO falls 42 %, 45 % phi-adjusted, 35 % in same-day
pairs on one day; a diverted share f can remove at most f of the CO, about 0.11, so pockets alone cannot give the lean fall: conditional on
the network's f); (2) the slope-robustness table (five rows) with the day mixed model (0.038 +/- 0.008; day spread 44 % of the slope; the
headline stays the pooled 0.041 with the spread shown); (3) the sweep-day figure restored; (4) the sensible-heat calculation restored (heat
capacity range, flame-temperature rise, Zeldovich sensitivity in two sentences); (5) the CO/NOx coupling as run (-0.79 measured, -1.84
two-mode, -3.0 baseline; never -0.81 alone); (6) the saturating share: tried, not identified (no fitted values); (7) the screened
alternatives ONLY as limits-table rows marked "forward screen, not fitted" with the base named, plus one sentence in r2's wording, after
the common-footing table (T209); (8) the fitted-parameter table only if the wall-area refit passes its restart check. Out even with space:
the layer-3 hypothesis, spray numbers, M3 / K6, the truth table, N2O chemistry, any phi x T sign, the liner-dP proxy, unverified refit
numbers. Editor order: 0, 6, 5, then 2, 3, 1, 4; consistency pass; the refit and the separate-pilot result in one later pass; abstract and
conclusion last; then the quorum.

## D46 (2026-12-18 09:45, decided, owner user): the GT2027 draft goes to 12 pages, not 15
Situation: D45 set the target at about 15 pages; the 15-page version (tag paper-15pp-final-2026-12-18, 709 lines, 9280 words, 7 figures, 6 tables) exists. The Overleaf copy is just over 12 pages.
Complication: about 20 % of the paper (about 1850 words or the equivalent in floats) has to go without losing the claims that carry the paper.
Decision (user): target 12 pages including references. A quorum of four reviewers (experimental, modelling, statistics, structure) proposes ranked cut lists on the 15-page text; the architect synthesises one cut plan for the user to sign off; one editor applies it; one verifier checks page count and number consistency. Figures 4-7 (knee_days, ei_phi, pressure_exponent, zone_mainonly) get a compact layout from a separate agent (T213). Material cut from the paper moves to the supplement where it carries information.

## D47 (2026-12-20 afternoon, decided, owner user): final-stretch decisions 2026-12-20
Situation: the 13-page version is on Overleaf (base d6576d5); the user answered the open forks T215-T231 and wants every text decision in a diff he weaves into the paper himself.
Decisions (user):
- T229: aim for the shorter abstract (about 199 words, ASME limit 200); Editor to check it fits.
- T230: verify and fix all data-consistency flags now (data agent).
- T231: user adjusts in the latest Overleaf push; not yet on GitHub (d6576d5 still latest).
- T220: item 2 agreed, state it right (0.883 carried over from the 11-case comparison, delete the 'about 0.7 f' clause); item 3 (57 % vs 58 %) Editor picks what is best for the journal; item 4 HEFA CO, restore 'about 1.5 standard errors, not statistically resolved' if lost; item 5 follows the recommendation; items 6 and 7 agreed with recommendation; item 8 agreed. All go into the diff.
- T223: recommendation (questions version with the so-what folded in).
- T224: all six claim-precision edits (a-f), added to the ideal-state diff.
- T225: recommendation (one clause in Sec. 5.7).
- T226: recommendation (keep Table 5; Fig. 4 moves only if pages overflow); closed.
- T227: run the fuel-ranking sensitivity table immediately (compute agent).
- T215: relabel Fig. 4 (443 K vs 444 K) consistently.
- T219: add qualifiers to all listed points.
- T218: add the citations in the diff (Ballal and Lefebvre 1973). The McDonald draft 'Emission Sensitivity of a Gas Turbine Combustor to Fuel Temperature' was never published (internal, closed): it is not cited, its calculations are trusted as the user's own (user takes over from McDonald). Acknowledging McDonald and Philo in the Acknowledgments: user asked for a view; CEO recommends yes (credit the internal work the calculations rest on), wording and consent to be confirmed by the user.
- New: figures made black-and-white compatible (T232); diff and plain-language change list for Overleaf (T233); an agent keeps the diff and the decision board current.
Open: the remaining T221 forks and rows not answered ("I will answer the rest later").
Work: WP44 (Editor) applies T220, T223, T224, T225, T219, T218, T229, T215 text; data agent T230; compute agent T227; figures agent T232/T215; T233 after WP44.
Applied 2026-12-20 as WP44/WP45, tag paper-13pp-wp45-2026-12-20; open: T218c confirmation, T231, T234, T235.

**D47 addendum (2026-12-21 12:30):** the user approves a paper longer than 13 pages (14 after Fig. 4 was restored); priority is that no float lands in the bibliography (FloatBarrier before the acknowledgments, verified page by page).

## D48 (2026-12-21 evening, decided, owner user): Hamburg half-read round
Situation: the user re-read the first half on Overleaf (25e8618) and posted questions on Secs. 4 and 5; the agent diff (WP46-48) was not yet merged there.
Decisions (user):
- The ideal is rebased on 25e8618; the user's wording in the first half (Secs. 1 to 4) stays unless a sentence is factually wrong or one of the listed items (T242 to T246).
- Target 13 pages again, reached by trimming the reference list slightly (T243), not by cutting text.
- Sec. 5.7 is compacted with a table for the dense numbers (T248); Table 5 cells are sparsened (T247).
- Two sources are added where the text says "assumption": the film growth law (T242) and the pre-vaporised fuel (T245), both verified before citing.
Work: sources agent (T242, T245) and Codex in parallel; coder (T244, T246, T247, T248, then T243); verifier and Codex read (T249); then the diff against 25e8618.

## D49 (2026-12-21 night, decided 23:20, owner user): drop the supplement and make the paper self-contained
Situation: main.tex points 39 times to a 15-page supplement.tex that was never on Overleaf; the user wants one cohesive paper. ASME Turbo Expo conference papers have no supplemental-material channel [Medium, check the submission site].
Complication: about 25 pointers go to full versions of tables the paper already condenses, about 10 to procedure and bookkeeping (replaceable by a citation or one clause), 3 to 4 to derivations (sensible-heat bound S5, pressure-exponent derivation S6, uncertainty-budget construction S2) that a reviewer might ask for.
Options: (1) drop the supplement, convert every pointer (delete where the paper states the result, cite ARP1533 for the reduction, one clause for procedure, "analysis repository" or "from the authors" for full tables and derivations), page-neutral; (2) as (1) plus a half-column appendix with the sensible-heat derivation, costs about a third of a page; (3) keep the supplement as an unofficial attachment.
Recommendation (CEO): option 1, with a Zenodo DOI of the code repository if the user makes it public at submission, otherwise "available from the authors on request". Work: conversion table by the architect, one coder pass, verifier (no claim loses its support, 13 pages), fresh diff. The supplement stays in the repo as internal documentation.
Decision (user, 23:20): option 1, "drop everything and try to get this done with as little changes as possible"; full material "available from the authors" (no repository DOI for now, one edit to add later). Applied as WP51.

## D50 (2026-12-22 01:30, decided, owner user): external review of the merged PDF incorporated
Situation: the user forwarded a six-point review of the 13-page PDF plus proofreading; asked to incorporate it and to run a quorum of at least two Codex reads against the records so that unsupported readings (the "two injector configurations" case) are caught.
Checks and decisions (applied in WP54a, 581bd71):
1. ln EI_NOx slope "0.21-0.29 % per 100 K": the % was wrong (ln units; 23-34 %); removed.
2. Wall areas: the effective multiplier 0.79 on the geometric areas is now stated in Sec. 4.3 next to q = 2; the Table 5 disclosure and the 10 % / 4 % refit sensitivity stay.
3. 58 % (89 common cases) replaces 57 % (92 cases) in the abstract, Sec. 5.7 and the conclusion; Table 6 still names 57 on the 92-case set once. Reverses T220 item 3 (user's earlier pick of the 57 headline) on the reviewer's consistency argument.
4. Sensible heat: "attributes one third to two fifths" -> "the estimated thermal-NO response ... corresponds to about 30 to 40 % of the increase" in the abstract, Sec. 5.2 and the conclusion (the estimate is a rate sensitivity, not an integrated attribution).
5. CO transferability "20 to 45 % would transfer to another day" withdrawn in Sec. 5.3 and the conclusion; replaced by the plain statement that only one day holds both levels; the margin sentence kept as a conditional ("were the fall only 20 %").
6. "apparent" pressure exponent in the abstract, Sec. 5.5 (uncorrected for the T3 difference) and the conclusion.
Proofreading: conference dates June 21-25, 2027 (ASME event page, checked 2026-12-22); "HEFA-SKP"; "range o heating values"; "ten below" -> "a factor of ten below" (the user's wording, reading confirmed as the intended meaning [Medium]); "consistent with the measurements"; items the reviewer saw in an older PDF ("The later", "the the", "can therefore cannot") were already gone.
Not changed: 44.064 MJ/kg for HEFA-SPK in Sec. 2.2 (the user's number; the data check T230 found 44.02 for 2025 and 44.108 for 2026) -> T262.
Page count: 14 pages with the last reference (3 lines) on p. 14 after these additions; dropping CFR 14 Part 34 did not change it, so it stays cited; see T257.

## D51 (2026-12-22, decided, owner user): draft submitted, review wait
Situation: the GT2027 draft was submitted on 2026-12-22 from the user's Overleaf (base a170a38 plus whatever of diff e was merged; the user did not report the final merge state). Watchers closed; no compute running.
Decision (user): nothing is required until the reviews arrive. Open question: prework on likely reviewer items, or a slow start on the follow-up paper.
CEO recommendation (see T271): (1) settle T265 (2021 fuel identity) and T266 (hardware facts) now, they are author knowledge and affect the camera-ready regardless of reviews; (2) run the two cheap compute items that answer the most likely reviewer questions, the corrected-area multistart (the external reviewer's first concern) and the dry-air forward sensitivity (T268), both behind the T222 gate; (3) kickoff for the follow-up paper only after (1), since its data basis depends on the 2021 answer.

## D52 (2026-12-28, decided, owner user): consolidation round after submission
Decision (user, 2026-12-28): consolidate: audit what exists, was done and is open; bring the dashboard files up to date; file everything noteworthy into the KB; run a quorum that anticipates the Turbo Expo reviews; keep the main goals current; prepare the cut to the follow-up paper; tie a documented bundle of the submitted state into the repository. Spec: docs/specs/consolidation_2026-12-28.md. Submitted text = Overleaf a170a38 (tag submitted-2026-12-22), without diff e.

## D53 (2026-12-28, proposed, owner user): review prework order
Situation: four anticipated reviews of the submitted a170a38 (docs/paper_sections/anticipated_reviews_2026-12-28/, synthesis.md) all say major revision, converging on the provisional network (wall areas, unidentified S589, non-isolated mechanism gain), headline claims stated above their support (sensible heat, lean CO, pressure exponent), and presentation (garbled text, disagreeing numbers, "from the authors").
Recommendation (CEO): order of prework before the reviews arrive: (1) user: T265 2021 fuel identity, T279 stopped compute, T276-T278 decisions, T266/T289/T290 knowledge items; (2) compute: T281 geometric-area calibration with full multistart, then T287 and T282 on that network, T268 dry-air; (3) analyst: T284, T285, T286, T283, T267; (4) editor: camera-ready = diff e + T291, then T288 and T290 text once the user decides; (5) the follow-up paper takes whatever the review does not require (migration plan). Ten anticipated comments can be rebutted from the submitted text (synthesis Sec. 3).
