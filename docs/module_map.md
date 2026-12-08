# Module Map (AI-Optimized)

Use this file as the first stop before opening code files.

## Top-level package
- `src/faa_emissions_analysis/__init__.py`  
  Re-export surface. Import from here when you want stable APIs.

## Forward model
- `src/faa_emissions_analysis/model/types.py`  
  Dataclasses for stage/restriction/model configs.
- `src/faa_emissions_analysis/model/config.py`  
  YAML -> dataclass parsing.
- `src/faa_emissions_analysis/model/physics_utils.py`  
  Choked-flow and composition helper math.
- `src/faa_emissions_analysis/model/stages.py`  
  Cantera reactor path simulation logic.
- `src/faa_emissions_analysis/model/network_types.py`
  Frozen dataclasses for the Stage A combustor network (sections, film streams, PFR segments, defaults, CaseInputs, results). Spec: `docs/specs/crn_stage_a.md`.
- `src/faa_emissions_analysis/model/network_config.py`
  `configs/crn_stage_a.yaml` <-> `CombustorNetworkConfig` (round trip, `tags` map for every [Guess]).
- `src/faa_emissions_analysis/model/case_inputs.py`
  cases.csv row -> `CaseInputs`: section phis (mechanism stoichiometry), mode, Magnus humidity, a_pilot check against the sheet.
- `src/faa_emissions_analysis/model/network.py`
  Closed-form flows (`solve_mass_flows`), Cantera banks + recirculation PSR + PFR cascade with N2 film (`build_network`, `march_chain`, `run_case`), emission indices.
- `scripts/run_crn_cases.py`
  Runs the network over cases.csv (one process per case), writes `data/processed/crn_stage_a/<date>_<hash>/` (model_cases.csv, run.json, README.md, model_vs_measured.png).
- `tests/test_network.py`
  Spec 6.2/6.3 invariant and acceptance tests (synthetic case, A2NOx_skeletal.yaml).

## Ingestion
- `src/faa_emissions_analysis/ingestion/types.py`  
  Source config dataclass and standard column constants.
- `src/faa_emissions_analysis/ingestion/loaders.py`  
  CSV/Excel readers and source table normalization.
- `src/faa_emissions_analysis/ingestion/align.py`  
  Time alignment between station and FTIR streams.
- `src/faa_emissions_analysis/ingestion/config.py`  
  YAML-driven pipeline assembly.

## Inference
- `src/faa_emissions_analysis/inference/types.py`  
  MCMC settings dataclass.
- `src/faa_emissions_analysis/inference/alignment.py`  
  Predicted-vs-observed alignment.
- `src/faa_emissions_analysis/inference/nuts.py`  
  NumPyro NUTS run function.
- `src/faa_emissions_analysis/inference/summary.py`  
  Posterior summary tables.

## Plotting
- `src/faa_emissions_analysis/plotting/heatmaps.py`  
  Spatiotemporal heatmaps.
- `src/faa_emissions_analysis/plotting/species_profiles.py`  
  Time traces and distance snapshots.
- `src/faa_emissions_analysis/plotting/pack.py`  
  Bundle generation for report figures.
- `src/faa_emissions_analysis/plotting/utils.py`  
  Plot helper checks and filesystem helpers.

## CLI scripts
- `scripts/prepare_data.py`  
  Raw -> harmonized/aligned CSV.
- `scripts/run_forward_model.py`  
  Run staged Cantera model over time series.
- `scripts/run_inference.py`  
  Run Bayesian calibration from predicted vs FTIR.
- `scripts/plot_evolution.py`  
  Generate figure pack from simulation output.

## Editing guideline
- Keep each file focused on one concern.
- Prefer adding a module over growing an existing module beyond ~150 lines.
- Keep `__init__.py` files as thin re-export layers only.

## Emissions reduction (U3, spec docs/specs/reduction.md)
- `src/faa_emissions_analysis/reduction/prn.py` PRN parser (canonical channels, first-NNNN-wins, NNNN=0 dropped) and per-day pickle cache.
- `src/faa_emissions_analysis/reduction/windows.py` window means/stds by spectrum number [k1, k2], steadiness.
- `src/faa_emissions_analysis/reduction/emission_index.py` carbon-balance EI (port of +faa/emissionIndexFactor.m, legacy and humid modes), UHC FID-equivalent, metered-basis EI.
- `src/faa_emissions_analysis/reduction/balances.py` beta_N2 (as scripts/film_balance_check.py), FAR_cb, O2-balance phi with/without film, dry basis.
- `src/faa_emissions_analysis/reduction/water.py` condensed-water rule, flag only (re-wetting not ported).
- `src/faa_emissions_analysis/reduction/flags.py`, `groups.py`, `fuel_props.py` quality flags, line-test groups (D11), fuel properties.
- `src/faa_emissions_analysis/reduction/pipeline.py` per-case driver used by `scripts/reduce_emissions.py`.
- `configs/reduction.yaml`, `configs/fuels.yaml`, `tests/test_reduction.py`.
