# ToDo (rendered on the dashboard at /todo; one row per item; status open | doing | done; owner user | CEO)

| id | owner | status | item | since | source |
|---|---|---|---|---|---|
| T1 | user | done | FTIR 1 Hz files and the test-stand station data for the emissions matrix: path on disk or server, plus the run log that maps case numbers to conditions (the plot of 2026-10-11) | 2026-11-17 | abstract claims 1 |
| T2 | user | done | GT2027 paper number and author list into Overleaf `\author{}`; post the number in D8 | 2026-11-17 | D8 |
| T3 | CEO | done 2026-12-07 (LNG holds placeholders only; cell T/p and venturi p come from the FTIR files and TDMS; probe hole, venturi throat, vessel setpoint still with the user; see docs/hardware/sampling_train.md T3 outcome) | Sampling-train remaining numbers are the same hardware as the LNG paper (user): pull bores, FTIR cell data and line setpoints from the LNG repo (docs/specs/sampling_line.md and the paper) into docs/hardware/sampling_train.md. Was: inner bores of the 1/8 in and 1/4 in tubes and the PTFE line; heated-vessel setpoint; venturi throat diameter (or the flow-vs-pressure calibration); FTIR cell volume, temperature and pressure; probe hole diameter and internal passage length. A drawing is fine (probe passage, heated line, PTFE, venturi, sample flow, FTIR cell) into `coordination/notes/sampling_train.md` | 2026-11-17 | D3 |
| T4 | user | open | Injector pilot/main air split or effective areas; liner/film cooling fraction if any reaches the sampling plane | 2026-11-17 | D2 |
| T5 | user | done | GS190 datasheet; Jet A and HEFA lot certificates (H/C, aromatics, distillation) | 2026-11-17 | D7 |
| T6 | user | done | Confirm D1, D4, D5, D6 (proposed) or say what to change | 2026-11-17 | decisions |
| T7 | CEO | done | Port the dashboard (spec `docs/specs/dashboard.md`), bring it up on 8771 | 2026-11-17 | spec |
| T8 | CEO | done | Paper skeleton in `docs/paper_ideal/main.tex`: ASME class, section outline mapped to the abstract's claims, figure list | 2026-11-17 | abstract |
| T9 | CEO | superseded by U4 (docs/specs/crn_stage_a.md, 2026-12-07) | Rebuild the model config at COMRAD conditions (after D1-D3), re-enable Jet-A combustion, first forward run | 2026-11-17 | D1-D3 |
| T10 | CEO | done | Data ingestion spec for the FTIR + station files (after T1) | 2026-11-17 | T1 |
| T11 | CEO | open | Literature for the Introduction: SAF gaseous emissions at pressure, heated-fuel combustion, sample-line NO/NO2 conversion; verify the recalled sources before citing | 2026-11-17 | abstract |
| T12 | user | done | Answer the seven questions in docs/paper_sections/03_science_insights_synthesis.md section 7 (provenance vs McDonald 2021; line test; matching to optical cases; replicates; pilot-only T3; N2O/HC speciation; GS190 curves) | 2026-11-23 | quorum |
| T13 | user | done | Decisions D9-D12 | 2026-11-23 | CRN proposal |
| T14 | CEO | open | Model spec docs/specs/crn_stage_a.md from the proposal, after D9/D10; then coder units 1-5 | 2026-11-23 | D9 |
| T15 | CEO | open | Obtain and read McDonald AIAA 2021-3480 and the ASCENT Project 67 reports; add to references/ and the library | 2026-11-23 | library |
| T16 | user | done | ASCENT Project 67 report(s): not found anywhere; drop into FAA_Emissions_Analysis/references/. (McDonald AIAA 2021 and the journal manuscript were found in Zotero and copied there 2026-12-07.) | 2026-12-07 | D12 |
| T17 | user | done | The COMRAD test summary sheet is not on this machine under EMISSIONS/, Downloads, Desktop or Documents (VIPER_M3 is a different rig). Give its path or drop it in data/raw/ | 2026-12-07 | data |
| T18 | user | done | Film-cooling data: mass flow or ratio per case, injection location, slot geometry (height, velocity ratio) for the mix-out estimate | 2026-12-07 | D2 |
| T19 | user | done | Injector staging: primary / secondary / main sections: which carry fuel, their air-split fractions (not the Cd), and the zone equivalence ratios per case or as a rule | 2026-12-07 | D2 |
| T20 | CEO | done | Inventory the VIPER_M3 prior model and sheet (scout), decide reuse | 2026-12-07 | D2, D3 |
| T21 | CEO | done | Citations for film mix-out and every reactor element (scout) | 2026-12-07 | D9 |
| T22 | CEO | done | Dashboard Data tab: test days -> cases, conditions, which diagnostics were recorded (spec after the sheet inventory) | 2026-12-07 | user |
| T23 | CEO | done | Two-week plan (docs/plan_two_weeks.md) with run-time budget; cluster-ready scripts for anything over an hour | 2026-12-07 | user |
| T24 | user | done | McDonald journal manuscript "Emission Sensitivity of a Gas Turbine Combustor to Fuel Temperature": venue, year, DOI or submission status (the PDF has placeholders; needed to cite it) | 2026-12-07 | Introduction |
| T25 | CEO | done | Inventory the data volumes, the kaysert MATLAB pipeline, the sheet columns; answer whether line T/p need re-reduction from TDMS (scout) | 2026-12-07 | user Q2 |
| T26 | user | done | Film slots: confirm four slots of 4 in x 1/16 in on the windows, and the slot locations relative to the injector face and the probe | 2026-12-07 | mix-out |
| T27 | user | done | D15, D16 | 2026-12-07 | decisions |
| T28 | user | open | Fuel for 2026-10-15, 10-19, 10-22 (sheet has no fuel column; metadata stops 2025-11-12); 10-12 maps to Jet A | 2026-12-07 | U1 |
| T29 | user | proposed answer 2026-12-07 (F2: the dedicated 54-143 s LF file per case IS the steady window; FTIR window lags it by ~13 s; whole_file is right). Confirm or correct | 164 of 256 FTIR cases have empty CropIntervals: is the FTIR EmissionsIntervals window the steady window to use for the TDMS channels too, or is there another marker? | 2026-12-07 | U1b |
| T30 | user | open | Copy the LF TDMS folders of the FTIR days from crank to /Volumes/kaysert/Projects/EMISSIONS/FAA/raw_lf_tdms/<day>/ (or let me do it with cp, read-only on crank); the raw mount reads at 3 MB/s | 2026-12-07 | U1b |
| T31 | CEO | open | Unit test for the --tdms pass on a synthetic TDMS file; per-file progress line | 2026-12-07 | verifier |
| T32 | user | open | Fill docs/../data/processed/ftir_cases_to_fill.xlsx (also on kaysert: case_diagnostics_to_fill.xlsx): which FTIR cases had LII / OH* / PLIF / PIV recorded simultaneously, same-condition-other-day, and notes | 2026-12-07 | user |
| T33 | user | open | Decide D17 (transients) after a short debate; D18 (film is N2) yes/no; N2 slot temperature | 2026-12-07 | decisions |
| T34 | user | open | History rewrite of both private repos to strip the co-author trailers and the reference files: yes or no | 2026-12-07 | git |
| T35 | CEO | open | Emissions-panel PT and TC exist for every test (user); re-check the 2020-2022 days for any stand log that carries them (the scout found no TDMS there) | 2026-12-07 | U1b |
| T35 | user | open | Flow-field inputs for U4: do quantitative PIV fields exist at the pilot-and-main and pilot-only nominal points (zero-axial-velocity surface, reverse mass flux -> r; jet extents -> flame-zone volumes)? Who holds them? Else the [Guess] defaults stand and Morris reports their rank | 2026-12-07 | U4 spec 3.2-3.3 |
| T36 | CEO | open | Project venv with cantera>=3.1 (`pip install -e .`), mechanism import check per mechanisms/MECHANISM_PROVENANCE.md; no interpreter on the machine has Cantera today | 2026-12-07 | U4 |
| T37 | user | open | Optical-access check: Murdock GT2026 says 380 x 180 mm on four sides; the geometry note has a 4.17 in window section. Which is the liner window? | 2026-12-07 | U4 spec 2.1 |
| T38 | CEO | open | Copy the three crank-only PRNs (2026-10-15/19/22) to kaysert Emissions_PRNs/ (read-only on crank) so U3 can run on all 256 cases | 2026-12-07 | U3 |
| T39 | CEO | done 2026-12-07 (F2; no case has both CropIntervals and TDMS, so the check used PRN timestamps vs LF file-name start times) | T29 clock check: on the 92 cases with both CropIntervals and [k1,k2], compare the PRN wall-clock window with the TDMS crop window to get the per-day clock offset and line delay; proposes the stand-log steady window for the other 164 | 2026-12-07 | U3 spec 9 |
| T40 | CEO | open | U4 merge: branch `worktree-agent-a0fdec02dd2912d4b` @ fd53760 (pushed) holds the Stage A network (68 tests, Jet A hand-back run NOx 1.24 / CO 1.13 median vs measured). Verifier (Opus) was running at session pause on 2026-12-07; re-run it if its report never arrived, then merge into codex/init and create the project venv with Cantera in the main checkout | 2026-12-07 | U4 |
| T41 | CEO | open | After the TDMS pass finishes (logs/build_cases_tdms.log ends with `exit 0`): check fill counts of p_venturi_up_pa, p_ftir_pa, t_ftir_k in data/processed/cases.csv, regenerate the schema, restart the board. If the pass died with the kaysert mount, re-run `scripts/build_cases.py --tdms --tdms-root /Volumes/kaysert/Projects/EMISSIONS/FAA/raw_lf_tdms` (about 1.5 h) | 2026-12-07 | U1b |
| T42 | user | open | LF TDMS pressure calibration (F3): the pt-* channels are raw signals labelled psia (main air reads 1.4-2.3 where P3 is 74-148 psia). Needed: gain and zero per channel for pt-em-cd-001 (sample venturi upstream) and pt-ftir-104, or the facility's LF reduction script that converts them (the HF/LF "COMRAD_Data_Wiring" config?) | 2026-12-07 | U1b, U5, D17 |
| T43 | CEO | open | build_cases --tdms: write the pressure channels as raw columns (`p_venturi_up_raw`, `p_ftir_raw`) with the day's zero-file offset subtracted and leave `_pa` empty until T42; keep the temperature channels; then re-run the pass (1.75 h from kaysert) | 2026-12-07 | U1b |
