# GT2027 draft as submitted, 2026-12-22

This bundle freezes the sources of the Turbo Expo 2027 draft paper (COMRAD emissions analysis) as submitted on 2026-12-22. It holds sources, figures and records, not the PDF and not raw data.

Identifiers
- Paper text: Overleaf-linked repo 2027_TurboExpo_Kayser_Emissions, commit a170a38 ("final version for draft submission"), tag submitted-2026-12-22.
- Code and records: this repository, tag gt2027-submitted-2026-12-22, commit a3fc0ab (D52 consolidation round). Note: when this bundle was built the tag did not resolve locally (git tag lists no gt2027 tag), but commit a3fc0ab exists. Check the tag before relying on it.
- The submitted text builds to 13 pages with 0 undefined references (checked 2026-12-28, see MANIFEST.md).

## Layout
- paper_sources/: submitted main.tex, bib, class and style, the corrected ideal, the correction diff.
- figures/: the seven figure files the submitted main.tex includes.
- snapshots/: copies of the tracking files, specs, figure scripts and an index of docs/analysis, as of 2026-12-28.
- MANIFEST.md: every file, purpose, short md5, source path.

## The correction diff (not in the submitted text)
The submitted text lacks a set of record-checked corrections. They are collected as 15 hunks against a170a38 in paper_sources/diff_for_overleaf_2026-12-22e.diff, explained in paper_sources/CHANGES_for_overleaf_2026-12-22e.md. The corrected full text is paper_sources/main_corrected_ideal.tex (docs/paper_ideal/main.tex). Treat the diff as the camera-ready starting point: apply it to main.tex from a170a38 (for example `patch -p1 < diff_for_overleaf_2026-12-22e.diff` from a checkout of the paper repo; check the path prefixes in the diff header first), or take the corrected ideal and compare. CHANGES e reports 13 pages and 0 undefined references after the diff.

## Rebuild the paper
Put main.tex (paper_sources/main_submitted_a170a38.tex renamed), asmeconf.cls, asmeconf.bst and references.bib (renamed from references_submitted.bib) in one folder with a Figures/ subfolder holding the files from figures/. Then run `latexmk -pdf -interaction=nonstopmode main.tex`. This was done on 2026-12-28 and gave 13 pages. The full figure set (including figures the paper does not use) is in the paper repo's Figures/ folder.

## Regenerate the figures
Scripts are in snapshots/paper_figures/ (live copy: scripts/paper_figures/). `make_all.py` runs the figure scripts in order and writes the figure-to-source map SOURCES.md; its header gives the usage `python3 scripts/paper_figures/make_all.py [--emissions <run dir>] [--out <Figures dir>] [--numbers <dir>]`. The compact figures (t164c_knee, ei_phi, pressure_exponent, zone_mainonly) come from fig_compact.py, the Jet A knee figure from fig_t115_knee.py, the CRN figure from fig_crn.py. Run them with the project venv (`.venv/bin/python`, as fig_t115_knee.py states). Spec: docs/specs/figures.md (in snapshots/specs/). I did not find where COMRAD_schematic.pdf is generated; it appears to be a drawn figure.

## Rebuild the case table and rerun the analyses
Commands below are quoted from README.md at the repo root and scripts/*.sh.
1. Install: `python -m pip install -e .`, optionally `python -m pip install -e '.[inference]'`.
2. Case table: `python3 scripts/build_cases.py` (writes data/processed/cases.csv, 657 rows; needs references/FAA_TestSummary.xlsx and the kaysert FAA_TestMetadata.xlsx, both local only). Optional: `--tdms --tdms-days 20261015`. Column documentation: data/processed/cases_schema.md. Spec: docs/specs/ingestion.md.
3. Matrix figure: `python3 scripts/make_matrix_figure.py`.
4. Emissions reduction: scripts/reduce_emissions.py (spec docs/specs/reduction.md). The repo README does not give its command line; read the script header.
5. Screening: `python scripts/run_morris.py --out data/processed/calibration/<run>`.
6. Calibration (Stage B, the one used for the paper fits): `scripts/run_calibration_chain.sh <run> configs/calibration_stageb.yaml 12`. The chain runs identify, then the 4-start least-squares fit, then final and readme only if fit.json says converged, starts agree and no cliff flag. Use OMP_NUM_THREADS=1. Spec: docs/specs/calibration.md, docs/specs/crn_stage_b.md.
7. Profiles after an accepted fit, by hand: `nohup .venv/bin/python scripts/run_calibration.py --config configs/calibration_stageb.yaml --out <run> --stage profiles &`; per-point jobs with scripts/run_profiles.py. Hold-out folds: scripts/run_folds.py, scripts/loo_chain.sh, scripts/loo_one_fold.sh.
8. Pressure exponent: scripts/run_pressure_exponent.py (spec docs/specs/pressure_exponent.md). Command line not in the README.
Compute rule for queued runs: scripts/compute_control.sh status|pause|resume|auto.
Not documented as one ordered recipe: which calibration run folder backs each number in the submitted paper. The paper's numbers trace through docs/findings.md and docs/paper_tracking/decisions.md (in snapshots/).

## Environment
pyproject.toml requires Python >= 3.11 and cantera >= 3.1, numpy >= 1.26, pandas >= 2.2, scipy >= 1.12, matplotlib >= 3.8, seaborn, pydantic, pyyaml, openpyxl; extras: inference (numpyro, jax, arviz), dev (pytest, ruff, mypy). There is no lock file and no requirements.txt. The venv in use on 2026-12-28 (.venv) reports Python 3.11.1, Cantera 3.2.0, numpy 2.4.6, scipy 1.17.1, pandas 3.1.2. These are measured from that venv, not pinned by the repo. The LaTeX build used latexmk with the class asmeconf.cls (TeX distribution version not recorded).

## Where results live
data/processed/analysis (pressure exponent runs) and data/processed/calibration (one folder per fit run, named date_label), plus data/processed/emissions, crn_stage_a, film_balance. These folders are local and large; they are not in the bundle. Analysis notes are in docs/analysis (index: snapshots/analysis_notes_index.txt).

## Data rule
The raw campaign volume (/Volumes/crank/data/FAA-HFC) is read-only; code only reads it. Data inventories are in docs/data. Raw data is not in this bundle.

## Board and decisions
The coordination board is the dashboard (`scripts/dashboard_ctl.sh start`, http://127.0.0.1:8771) over docs/paper_tracking: todo.md (status is one controlled word, history in todo_log.md), decisions.md (decisions D-numbers), handoff_2026-12-19.md. Findings are in docs/findings.md, curated change cards in docs/dashboard/changes.yaml, the 2026-12-22 reviewer quorum in snapshots/quorum_2026-12-22.md. Snapshots here are copies dated 2026-12-28; the live files move on.

## Not in this bundle
- The submitted PDF: held back until the public-repo question is answered (row T276: the repo is public; may the PDF go into a bundle and release, or only the sources be tagged).
- Raw data and the processed data folders.
- Supplement sources and earlier paper versions (see docs/paper_ideal and the paper repo's Archive/).
