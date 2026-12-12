# PIV / OH* scout, 2026-12-11 (read-only; nothing written under /Volumes)

## Key findings
1. **Raw PIV is not on the HF folders** (HF holds tdms/MAT only). **Processed PIV exists**: /Volumes/projects/FAA-HFC/Testing/DataReduction/Processed/PIV (161 GB; DaVis vectors, Python pkl, DMD, gap-filled, stagnation lines, velocity profiles). The folder you named holds only code, movies and the pptx.
2. The pptx text is slide titles only (FAA_20210615_Test001-012); content is images.
3. **PIV days are not emissions-FTIR days.** All PIV days appear in cases.csv but fuel UNMAPPED, has_ftir False.

| PIV day | Runs | P | phi | T_fuel |
|---|---|---|---|---|
| 20210615 | T002,004-012 | ~10 bar | 0.37-0.46 | 200/400/575 F |
| 20210730 | T004-015 | 10 bar | 0.37-0.46 | 200/420/600 F |
| 20210805, 20210913 | 2 + 4 | 20 bar | 0.37-0.46 | 600 F |
| 20220211 | 6 | 10 bar | 0.38 | 64-298 F |
| 20220425 | 4 | 10 bar | 0.37 | 75-497 F |

(cases.csv p4 ~140 psia ~ 10 bar; T_fuel in F; 366/478/589 K = 200/400/600 F.) Same-day overlap with FTIR emissions: none. Condition overlap: yes at 10 bar, 200/400/600 F, but phi 0.37-0.46 vs your 0.42-0.55 (partial).

## OH*
- CL cine: 20220119/CL (8 cine, no emissions folder), 20251022/OHCL (1), 20261012/OHCL (5). Processed CL pkl: 2022-02-11, 03-15, 04-25 (Processed/CL).
- OH PLIF (not CL): 20261015, 20261019 (N/S), 20261022.
- 2025-10-22 and 2026-10-12 CL cine are on emissions days (Jet A, phi ~0.5): directly usable.
- Crank depth-3 find timed out; checked by ls of known folders.

## Publications
Philo, Fuel 354:129142 and Philo dissertation (Ch.4-5) give SPIV mean fields, CRZ/IRZ shift and OH* max location vs T_fuel 367/486/577(589) K, 1 and 2 MPa, phi 0.36-0.44. Citable qualitatively now. No McDonald dissertation. Details: publications.md.

## Judgement: tape retrieval of PIV
**Not worth asking yet.** Processed 2021-2022 vectors for all matching conditions are on /Volumes/projects. Raw 2025-2026 PIV appears absent from crank, so tape would only matter for old raw data, which you do not need. Ask only if a 2025-26 day should have PIV (check DaVis folder on crank first). Better first step: get Philo's pkl mean fields for 20210730 and cite Philo 2023. Confidence [Medium]; folder inspection only, no vector content opened.

Files: piv_inventory.csv, ohstar_hits.csv, publications.md
