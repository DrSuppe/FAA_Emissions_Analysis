# Paper plan: GT2027-203162 (architect, 2026-12-08; D23/D24 added 2026-12-09)

Ambition (D24): the paper is written to convert to a journal article directly after acceptance: claims from the data,
inputs reproducible from the paper and the public repositories, model failures reported as findings. Repositories
(D23): the text is authored here in `sections/`, assembled into `main.tex`, and synced by `scripts/sync_paper_repo.sh`
to the working paper repository FAA_emissions_paper; the Overleaf-linked 2027_TurboExpo_Kayser_Emissions is the
read-only baseline whose author block and affiliations are the ground truth.

The ideal text lives in `sections/*.tex`; `scripts/assemble_paper.py` inlines them into `main.tex`, which is the
Overleaf template (`papers/2027_TurboExpo_Kayser_Emissions/main.tex`) with the accepted abstract, the author
block and the section headings kept verbatim, so the paper-diff shows content hunks only. The user edits in
Overleaf; agents edit `sections/` and re-assemble. Nucleus inspired by McDonald et al.'s unpublished manuscript
(`references/McDonald_EmissionSensitivity_FuelTemperature.txt`, GS190 vs Jet A at 10 and 20 bar, fuel
temperature sweeps) but not a rehash: that paper asked "why does NOx rise with fuel temperature" and answered
"not thermal NO alone, modelling needed"; this one adds HEFA, the wider matrix, the nitrogen-film-aware reduction
with both EI bases, and the reactor network that answers the question it left open and quantifies the sampling
train. Tone: Murdock GT2026 (experiment first, concrete numbers, short sentences).

## Claims the draft must carry (each with its evidence pointer)

| # | Claim | Evidence now | Owner section |
|---|---|---|---|
| C1 | Gaseous EI over the full matrix (3 fuels, 290-610 K fuel, phi 0.26-0.61, two modes) on the carbon-balance basis, dilution-invariant, reproducing the facility reduction to machine precision | U3 run `data/processed/emissions/2026-12-08_0f94eda/`, F7 | Results 1-3, Reduction |
| C2 | NOx rises with fuel temperature at fixed phi and with phi; CO falls with fuel temperature; paraffinic fuels lower CO; pilot-only behaves differently | the abstract's numbers (5 g/kg per 0.1 phi; 0.02 g/kg per degree C; CO -14 % per 100 C; eta_b >= 99.8 %) MUST be re-derived from the U3 CSV by the writer and corrected if they do not hold | Results 1-3 |
| C3 | The film purge is nitrogen and fully mixed at the probe; the exhaust is N2-diluted by ~45 % of the air mass; air-only formulas misread O2 and phi | F1 (film balance), F6, reduction.md 2.4-2.5 | Reduction |
| C4 | Probe representativeness: metered-basis EI over carbon-balance EI = 0.95-1.01 per fuel, era-dependent, not fuel-dependent | F6, F7 | Reduction, Results 4 |
| C5 | A seven-element reactor network with four global parameters (unmixedness S0, S1; heat loss q; film entrainment length L_e), residence times and recirculation from geometry and literature, reproduces Jet A pilot-and-main NOx and CO within a factor 2 before calibration; the cold wall film is what lets CO survive | Stage A hand-back `data/processed/crn_stage_a/2026-12-07_51080ff/`, crn_stage_a.md 11-14, F4 | Model, Results 4 |
| C6 | Calibrated on Jet A pilot-and-main at 366 and 589 K, tested without refitting on 478 K, HEFA, GS190, pilot-only; bounds from profiles; parameters at a limit named | U6 (running); placeholders until it lands | Results 4, Conclusion |
| C7 | Sampling-train statement: homogeneous chemistry only; NO2 fraction model-consistent, not inferred (D4, D11); line delay ~13 s seen in the data (F2) | F2; U5 pending | Model, Results 4 |
| C8 | Pilot-only CO is a bound conditional on the quench representation (Stage B trigger) | crn 13.4, 14.4 | Results 4 |

## Section map (Overleaf headings kept; new subsections allowed)

1. Introduction (~600 words): aviation emissions and SAF; heated fuel as thermal management (Murdock GT2026,
   McDonald 2021 AIAA); what McDonald left open (thermal NO cannot explain the fuel-temperature NOx rise; asks for
   kinetics modelling); extractive sampling artefacts and why they are rarely quantified (ARP1256/1533, AIR5917);
   reactor networks for combustor emissions (citations doc B); this paper's three contributions.
2. Experiment Description: Combustor (COMRAD, injector staging: three fuelled sections, pilot/main, N2 film at
   two slot sets, geometry table from docs/hardware/combustor_geometry.md); Fuels and fuel heating (Jet A, HEFA,
   GS190: H/C, MW, LHV from configs/fuels.yaml with the "verify vs datasheet" caveat; 81 kW heater); Diagnostics
   (probe, heated vessel, 191 C line, venturi, PTFE, MKS MG2030 FTIR, 1 Hz, species; what is still to be
   confirmed is NOT written as fact); Test matrix (table: cases per fuel x mode x fuel-temperature level from the
   U3 CSV; figure placeholder: phi vs T_fuel).
3. Data Reduction (new section): windows (F2), carbon-balance EI (ARP1533 form, equations), dry air, N2 film in
   the balances, metered basis and the ratio, beta, phi from the fuel's H/C (F5), flags and uncertainty (replicate
   scatter), validation against the facility reduction.
4. Reactor-Network Model (new section): network figure placeholder and element table with citations; mechanism;
   parameters (hardware / flow-field / free); the two-stream film; calibration and hold-out design; sampling-train
   treatment and its stated limits.
5. Results and Discussion: Effect of fuel heating on the pilot-and-main flame; Effect of fuel heating on the pilot
   flame; Equivalence-ratio sweeps and fuel comparison; Model-consistent combustor-exit composition and the
   sampling train (placeholders for U6/U7 numbers, marked `[U6]`).
6. Conclusion: one paragraph per claim, same order as the abstract.

## Rules for writers
- No number without a source: every quantitative sentence carries a LaTeX comment `% src: <file or finding>`.
  Numbers that are not yet available get `[U6]`, `[U7]` or `[T42]` placeholders, never a plausible value.
- Cite only keys present in `references_overleaf.bib` or `references.bib`; otherwise write `% CITE-NEEDED: <what>`.
- Hardware numbers the user gave from memory are "nominal" until the drawings; sponsor Cd's never appear.
- Keep the abstract, title, authors and nomenclature as in Overleaf (the user owns them); add nomenclature
  entries only in `sections/nomenclature_add.tex`.
- The paper reads experiment first; the model is a tool; Bayesian machinery stays out (D5, paper split).
