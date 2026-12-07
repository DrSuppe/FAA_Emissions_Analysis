# ToDo (rendered on the dashboard at /todo; one row per item; status open | doing | done; owner user | CEO)

| id | owner | status | item | since | source |
|---|---|---|---|---|---|
| T1 | user | open | FTIR 1 Hz files and the test-stand station data for the emissions matrix: path on disk or server, plus the run log that maps case numbers to conditions (the plot of 2026-10-11) | 2026-11-17 | abstract claims 1 |
| T2 | user | open | GT2027 paper number and author list into Overleaf `\author{}`; post the number in D8 | 2026-11-17 | D8 |
| T3 | user | doing | Sampling-train hardware numbers (description recorded 2026-12-07 in docs/hardware/sampling_train.md; remaining: tube bores, vessel setpoint, venturi throat, FTIR cell) (probe passage, heated line, PTFE, venturi, sample flow, FTIR cell) into `coordination/notes/sampling_train.md` | 2026-11-17 | D3 |
| T4 | user | open | Injector pilot/main air split or effective areas; liner/film cooling fraction if any reaches the sampling plane | 2026-11-17 | D2 |
| T5 | user | open | GS190 datasheet; Jet A and HEFA lot certificates (H/C, aromatics, distillation) | 2026-11-17 | D7 |
| T6 | user | done | Confirm D1, D4, D5, D6 (proposed) or say what to change | 2026-11-17 | decisions |
| T7 | CEO | done | Port the dashboard (spec `docs/specs/dashboard.md`), bring it up on 8771 | 2026-11-17 | spec |
| T8 | CEO | done | Paper skeleton in `docs/paper_ideal/main.tex`: ASME class, section outline mapped to the abstract's claims, figure list | 2026-11-17 | abstract |
| T9 | CEO | open | Rebuild the model config at COMRAD conditions (after D1-D3), re-enable Jet-A combustion, first forward run | 2026-11-17 | D1-D3 |
| T10 | CEO | open | Data ingestion spec for the FTIR + station files (after T1) | 2026-11-17 | T1 |
| T11 | CEO | open | Literature for the Introduction: SAF gaseous emissions at pressure, heated-fuel combustion, sample-line NO/NO2 conversion; verify the recalled sources before citing | 2026-11-17 | abstract |
| T12 | user | doing | Answer the seven questions in docs/paper_sections/03_science_insights_synthesis.md section 7 (provenance vs McDonald 2021; line test; matching to optical cases; replicates; pilot-only T3; N2O/HC speciation; GS190 curves) | 2026-11-23 | quorum |
| T13 | user | done | Decisions D9-D12 | 2026-11-23 | CRN proposal |
| T14 | CEO | open | Model spec docs/specs/crn_stage_a.md from the proposal, after D9/D10; then coder units 1-5 | 2026-11-23 | D9 |
| T15 | CEO | open | Obtain and read McDonald AIAA 2021-3480 and the ASCENT Project 67 reports; add to references/ and the library | 2026-11-23 | library |
| T16 | user | open | ASCENT Project 67 report(s): not found anywhere; drop into FAA_Emissions_Analysis/references/. (McDonald AIAA 2021 and the journal manuscript were found in Zotero and copied there 2026-12-07.) | 2026-12-07 | D12 |
| T17 | user | open | The COMRAD test summary sheet is not on this machine under EMISSIONS/, Downloads, Desktop or Documents (VIPER_M3 is a different rig). Give its path or drop it in data/raw/ | 2026-12-07 | data |
| T18 | user | open | Film-cooling data: mass flow or ratio per case, injection location, slot geometry (height, velocity ratio) for the mix-out estimate | 2026-12-07 | D2 |
| T19 | user | open | Injector staging: primary / secondary / main sections: which carry fuel, their air-split fractions (not the Cd), and the zone equivalence ratios per case or as a rule | 2026-12-07 | D2 |
| T20 | CEO | done | Inventory the VIPER_M3 prior model and sheet (scout), decide reuse | 2026-12-07 | D2, D3 |
| T21 | CEO | done | Citations for film mix-out and every reactor element (scout) | 2026-12-07 | D9 |
| T22 | CEO | open | Dashboard Data tab: test days -> cases, conditions, which diagnostics were recorded (spec after the sheet inventory) | 2026-12-07 | user |
| T23 | CEO | done | Two-week plan (docs/plan_two_weeks.md) with run-time budget; cluster-ready scripts for anything over an hour | 2026-12-07 | user |
| T24 | user | open | McDonald journal manuscript "Emission Sensitivity of a Gas Turbine Combustor to Fuel Temperature": venue, year, DOI or submission status (the PDF has placeholders; needed to cite it) | 2026-12-07 | Introduction |
