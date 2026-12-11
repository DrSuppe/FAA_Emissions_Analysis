# Two-week plan to the GT2027 draft (architect, 2026-12-07; draft due 2026-12-21)

Principle: nothing runs longer than an hour on the laptop; anything above goes into a standalone script with a
job file the user can run on a cluster or a second machine. Every unit has an acceptance check and a card.

| # | Unit | Owner | Needs | Days | Run time | Acceptance |
|---|---|---|---|---|---|---|
| U1 | DONE 2026-12-07. Ingest the test summary sheet: cases table | coder | - | - | 0.5 s | `data/processed/cases.csv` with one row per case; counts per day/fuel/type match the sheet |
| U2 | DONE 2026-12-07. Dashboard Data tab | coder | - | - | - | tab renders every day with its cases and flags; matrix figure regenerated from cases.csv |
| U3 | DONE 2026-12-08 (merged 963fdcc; PerTest to 2e-14; spec `docs/specs/reduction.md`). Reduction: EI on both bases (D6), carbon balance, wet/dry, per-case steady-state statistics from the 1 Hz FTIR; flag same-condition cases with different venturi pressure (D11) | coder | U1, FTIR files | 2 | minutes | EI tables and uncertainty per case; carbon-balance closure plot; test on a synthetic day |
| U4 | DONE 2026-12-08 (merged 53ceed3; U4b recirculation-return split merged 67ca573; spec `docs/specs/crn_stage_a.md`, 4 free parameters S0, S1, q, L_e). Combustor network Stage A (D9) in Cantera from the staged injector description (T19), film share from carbon balance (T18); per-case forward run | coder | T18, T19, citations doc | 3 | ~1-5 s per case | forward run on all cases in < 10 min; NOx within a factor 2 of measured before calibration; figure: measured vs model |
| U5 | Sampling-train chain from docs/hardware/sampling_train.md (bores to confirm) attached to U4 | coder | T3 remainder | 1 | seconds | predicted T and p at the line sensor vs measured; NO2 fraction per case |
| U6 | RUNNING 2026-12-08 (coder on a worktree branch; spec `docs/specs/calibration.md`). Morris screening on the 4 global parameters + calibration with cross-validation folds (D10); gradient-free sampler as a cluster script (D5) | coder | U4, U5 | 2 | Morris: minutes; sampler: tens of hours -> cluster job | screening table; fold table; posterior bounds on the 4 parameters |
| U7 | Figures (matrix, EI vs T_fuel per fuel, EI vs phi at three T_fuel, measured vs model, line NO2 fraction, carbon closure) into the paper repo's figures/ via FIGDIR | coder | U3, U6 | 1 | minutes | every figure listed in SOURCEMAP.md with script and commit |
| U8 | Text: Introduction (McDonald positioning), Methods, Model, Results in docs/paper_ideal/main.tex; user pulls into Overleaf | architect | all | continuous | - | paper-diff hunks reviewed by the user |

U1b (sample-line channels from TDMS): run from a local copy on kaysert (T30); 32 min per day from the raw mount is not acceptable.

Critical path: sheet -> U1 -> U3/U4 -> U6 -> U7. Without the sheet nothing starts; without FTIR raw files U3 falls
back to the sheet's reduced emissions. Days 1-2 (U1, U2, U4 start), days 3-6 (U3, U4, U5), days 7-9 (U6, cluster job
submitted by day 8), days 10-12 (U7, U8), days 13-14 buffer and user review.

Decision gates still open (2026-12-07 evening): D18 (film N2, data-confirmed), D19 (pilot air split), T28 (2026 fuel), T29 (steady window), T35 (PIV inputs).
