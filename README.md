# FAA_Emissions_Analysis

Physics-informed combustor-to-FTIR emissions analysis using Cantera.

## Scope (v1)
- Forward model from injector -> combustor zones -> probe -> sampling line -> venturi -> FTIR
- Inverse inference of probe-inlet composition from FTIR + test-article sensors
- Uncertainty quantification via sensitivity screening + Bayesian inference

## Repository layout
- `src/faa_emissions_analysis/`: package code
- `configs/`: model and run configurations
- `data/raw/`: source inputs (Excel, FTIR)
- `data/processed/`: harmonized intermediate datasets
- `notebooks/`: exploratory and validation notebooks
- `reports/`: generated figures/tables/summaries
- `tests/`: unit + integration tests

## Pipeline quick start
1. Install base dependencies:
   - `python -m pip install -e .`
2. Optional Bayesian stack:
   - `python -m pip install -e '.[inference]'`
3. Put source files in `data/raw/` and edit:
   - `configs/example_ingestion_config.yaml`
   - `configs/example_model_config.yaml`
4. Prepare harmonized inputs:
   - `python scripts/prepare_data.py --config configs/example_ingestion_config.yaml`
   - Smoke test with provided synthetic files in `data/raw/`.
5. Run forward model:
   - `python scripts/run_forward_model.py --inlet-csv data/processed/station_harmonized.csv --model-config configs/example_model_config.yaml`
6. Run Bayesian calibration:
   - `python scripts/run_inference.py --predicted-csv data/processed/forward_simulation.csv --observed-csv data/processed/ftir_harmonized.csv --predicted-location heated_ptfe_to_ftir --species CO2 CO NO NO2`
7. Generate evolution plots:
   - `python scripts/plot_evolution.py --input-csv data/processed/forward_simulation.csv --species CO2 CO NO NO2`

## Notes
- `scripts/run_forward_model.py` expects Cantera to be installed.
- `scripts/run_inference.py` expects JAX + NumPyro (the `inference` extra).
- The current model is a scientifically structured scaffold (3-zone + line chain) and is designed to be calibrated with your campaign data.
- For fast code navigation (human + AI), see `docs/module_map.md`.

## Data

`data/processed/cases.csv` is the one table every later step reads: one row per test case (657), the `Inputs` and `Results` tabs of `references/FAA_TestSummary.xlsx` joined on `Case #`, with SI twins of the US-unit columns, a `fuel` column from the kaysert `FAA_TestMetadata.xlsx` (days it does not list are `UNMAPPED`, never guessed), `has_ftir`, test-type flags and the WET-basis emissions as reduced in the sheet. The sheet and the CSV are local only (ignored by version control); `data/processed/cases_schema.md` (tracked) documents every column and carries the run log and the assumptions taken.

    python3 scripts/build_cases.py                      # seconds; --sheet PATH and --metadata PATH override the defaults
    python3 scripts/build_cases.py --tdms --tdms-days 20261015   # optional: sample-line mean/std from the LF TDMS (slow, read-only)
    python3 scripts/make_matrix_figure.py               # docs/figures/data/matrix_phi_vs_tfuel.png (shown on the Data tab)

The TDMS channel-to-meaning mapping is in `configs/tdms_channels.yaml` (an inference; correct it there). `/Volumes/crank/data/FAA-HFC` is raw campaign data and is only ever read. Spec: `docs/specs/ingestion.md`.

## Paper

Text in `docs/paper_ideal/sections/*.tex`, assembled by `scripts/assemble_paper.py`, figures by `scripts/paper_figures/make_all.py`; `scripts/sync_paper_repo.sh [-m "message"]` copies the assembled paper into the working paper repository `../FAA_emissions_paper` (D23) and commits there when a message is given. The Overleaf-linked `papers/2027_TurboExpo_Kayser_Emissions` clone is read-only.

## Dashboard

Quickest: `scripts/dashboard_ctl.sh start|stop|status|restart` (log in `logs/dashboard.log`). The server does not survive a reboot or a closed session; run `start` again.

Local project dashboard (spec: `docs/specs/dashboard.md`; ported from the LNG project dashboard). Stdlib + PyYAML only.

    python3 scripts/fit_dashboard.py --port 8771      # then open http://127.0.0.1:8771/  (binds 127.0.0.1 only)

| Tab | Route | Reads |
|---|---|---|
| What changed | `/` | `docs/dashboard/changes.yaml` (curated cards) and `docs/findings.md` (auto card per row without a card) |
| Paper | `/paper` | `docs/paper_sections/*.md` |
| Paper diff | `/paper-diff` | `papers/2027_TurboExpo_Kayser_Emissions` (git-ignored clone of the Overleaf-linked repo, `origin/main`, fetched and read only) vs `docs/paper_ideal/main.tex`; ticks stored in `docs/paper_ideal/checks.json` |
| Decisions | `/decisions` | `docs/paper_tracking/decisions.md` |
| ToDo | `/todo` | `docs/paper_tracking/todo.md` |
| Data | `/data` | `data/processed/cases.csv` (one card per test day; filters `?fuel=`, `?type=`) and `docs/figures/data/matrix_phi_vs_tfuel.png` |

Every page is rebuilt from the files on each load, so editing a file and reloading is enough; no restart is needed for content changes. `/file?path=` and `/img?path=` serve repo files only (allowed suffixes; paths outside the repo are refused).

Restart (needed only after editing `scripts/*.py`): find the process with `lsof -nP -iTCP:8771 -sTCP:LISTEN`, `kill <PID>`, then start it again from the main checkout with the command above. Tests: `python3 -m pytest tests/test_dashboard.py`.

Compute tab: `/compute` lists the running compute jobs (`scripts/compute_control.sh status|pause|resume|auto`), the newest logs and result folders. Pause before closing the laptop only if no job reads from a network volume.

## Screening, calibration and hold-out (U6, spec `docs/specs/calibration.md`)

Code in `src/faa_emissions_analysis/calibration/`, settings in `configs/calibration.yaml`. Run with `OMP_NUM_THREADS=1` so the 8 worker processes do not oversubscribe the cores.

1. `python scripts/run_morris.py --out data/processed/calibration/<run>`: Morris elementary effects (10 trajectories, 4 levels, 10 inputs, 20-case subset, 10 cells). Inputs are screened in the unit box, so `mu*` is the mean absolute change of the observable per full input range.
2. `python scripts/run_calibration.py --out <run> --stage fit|profiles|final|readme`: Nelder-Mead on CAL (Jet A, pilot and main, 366 and 589 K), restart check, conditional profiles (band `J <= J_min + 1`), final 20-cell run on all FTIR cases with `holdout.csv`.
3. Cluster jobs: `python scripts/run_profiles.py --out <run> --write-jobs jobs/profiles.sh` (28 lines), `python scripts/run_folds.py --out <run> --write-jobs jobs/folds.sh` (6 lines); `--dry-run` prints a job's arguments; merge with `scripts/merge_profiles.py` and `run_folds.py --merge`.

The optional config key `sigma_model: {nox, co}` (default 0.0) adds a model-form term to the fit weights, `sigma_fit = sqrt(sigma_ln^2 + sigma_model^2)` (spec 2b); `configs/calibration_d21.yaml` is the D21 re-fit configuration (sigma_model 0.2, wider S1 range, start at the first fit's theta*), used only after the user decides D21.

Measured EI come from the U3 run folder named in the config (carbon-balance basis), never from the sheet's EI columns.

**Stage B calibration chain** (`configs/calibration_stageb.yaml`, spec `docs/specs/crn_stage_b.md`): `scripts/run_calibration_chain.sh <run> configs/calibration_stageb.yaml 12` runs identify (stops if the Jacobian condition number is >= 100 or the collinearity index >= 15), the 4-start least-squares fit, then final and readme only if `fit.json` has `converged: true`, `starts_agree: true` and no cliff flag. Profiles are a separate stage, started by hand after the fit is accepted (the stage refuses on a missing or unconverged `fit.json`): `nohup .venv/bin/python scripts/run_calibration.py --config configs/calibration_stageb.yaml --out <run> --stage profiles &`. Per-point jobs: `scripts/run_profiles.py --config ... --out <run> --param <name> --point <k>`.
