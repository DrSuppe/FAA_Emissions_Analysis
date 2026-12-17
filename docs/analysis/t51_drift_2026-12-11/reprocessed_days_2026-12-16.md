# T131(b): reprocessed test days vs current rows (2026-12-16)

Script `reprocessed_days_2026-12-16.py` (reuses `load`/`compare`/`to_canon` of `recipe_comparison.py` and the project's `reduce_case` with `configs/reduction.yaml`). Tables: `reprocessed_ratio_20201113.csv` (per-species window ratios), `reprocessed_reduction_ratio_20201113.csv` (reduced quantities). PRNs were copied read-only from `/Volumes/crank` to `/tmp/t131b`; nothing was written to /Volumes.

## Where I looked and what exists

| day | file (all under `/Volumes/crank/data/FAA-HFC/<day>/Emissions/`) | size | mtime | what it is |
|---|---|---|---|---|
| 2020-11-13 | `20201113.prn` | 6.59 MB | 2020-11-13 | original; byte size equals the pipeline input `Emissions_PRNs/20201113_Test_001_FAA_HFC.prn` (kaysert-1) [Verified: size, and the `cases.csv` rows reproduce exactly] |
| 2020-11-13 | `20201113_Test_001_FAA-HFC.prn` | 6.94 MB | 2026-12-15 20:37 | reprocessed, FAA_HFC recipe (154 cols) |
| 2020-11-13 | `20201113_Test_001_DIESEL_EXTENDED_R4.prn` | 8.30 MB | 2026-12-16 09:51 | reprocessed, Diesel R4 extended recipe (187 cols) |
| 2025-10-22 | `20241022_TEST_001_FAA_HFC.prn` (original only), 13164 LAB spectra, `20251022.mat` | 20.8 MB | 2025-10-22/23 | **no reprocessed PRN present**, directory mtime 2025-10-23 [Verified: `ls` at 20:1x on 2026-12-16] |

Searched: `/Volumes/crank/data/FAA-HFC/{20201113,20251022,20261022}/` (full listing of non-LAB files), `/Volumes/kaysert-1/Projects/EMISSIONS/FAA/Emissions_PRNs` (originals only, newest 2026-12-08), `find -newermt 2026-12-10 -iname "*.prn"` under `kaysert-1/Projects` (nothing; the find may have hit my 90 s timeout, so treat as [Medium]). `/Volumes/kaysert` itself is permission-denied; the working copy is mounted as `/Volumes/kaysert-1`. So 2025-10-22 cannot be compared yet; the 2025 step question is untestable today. Only 2020-11-13 is analysed below.

Windows: the 4 cases with spectrum windows in `data/processed/cases.csv` (cases 5-8, 100 spectra each, CO2 3.5-5.2 % wet). Alignment on the NNNN in the LAB name; the reprocessed file clocks sit 6.8 s earlier (range -7.9 to -5.0 s), the same offset as 2026-10-22, not a misalignment [Verified]. Reprocessed O2 column is 0 in both files (as before), so O2 for the reductions was taken from the original PRN by NNNN. My reduction of the original reproduces the existing run (`2026-12-08_0f94eda`) for CO2 wet and phi_cb/phi_met to 4 digits [Verified].

## Per-species ratio reprocessed / original (window means, median over 4 cases; 16-84 % in brackets)

| species | FAA-HFC reproc / orig | Diesel_EXT_R4 / orig |
|---|---|---|
| CO2 | 1.0000 (0.9999-1.0000) | **0.9859** (0.9772-0.9869) |
| CO ppm | 0.9999 (0.9998-1.0001) | 0.9896 (0.9860-1.0023) |
| NO | 0.9999 (0.9999-1.0000) | **0.9704** (0.9684-0.9773) |
| NO2 (low range) | 1.0000 (0.9999-1.0002) | 0.9923 (0.9921-0.9935) |
| H2O | 0.9999 (0.9990-1.0001) | 1.0099 (1.0055-1.0123) |
| O2 | not available (0 in reprocessed) | not available |

Reading: the FAA-HFC reprocess is the same recipe as the original and returns the same numbers within 0.01-0.1 % (spectrum re-analysis noise) [Verified]. Diesel_EXT_R4 moves CO2 by -1.4 % and NO by -3 %, essentially the same as the 2026-10-22 pair (CO2 0.986, NO about 0.967) [Verified, vs `recipe_comparison.md`]. By dry CO2 per case: 0.9872, 0.9855, 0.9864, 0.9696 (the 5.2 % CO2 case moves most, n = 4 so no concentration trend can be claimed [Low]).

## Does the carbon closure move? (reduce_case, ratio new/orig; phi_cb/phi_met is the dry carbon ratio)

| case | CO2 wet | phi_cb | beta_n2 | phi_cb/phi_met orig | FAA-HFC reproc | Diesel_EXT_R4 |
|---|---|---|---|---|---|---|
| 5 | 0.9876 | 0.9878 | 1.039 | 1.0402 | 1.0401 | 1.0276 |
| 6 | 0.9861 | 0.9858 | 1.049 | 1.0611 | 1.0611 | 1.0461 |
| 7 | 0.9870 | 0.9867 | 1.048 | 1.0817 | 1.0816 | 1.0673 |
| 8 | 0.9710 | 0.9703 | 1.102 | 1.0490 | 1.0489 | 1.0179 |
| median | 0.9865 | 0.9862 | 1.049 | 1.0551 | 1.0551 | 1.0368 |

- FAA-HFC reprocess: closure unchanged (to 1e-4) [Verified]. It does not matter for the paper.
- Diesel_EXT_R4: phi_cb/phi_met falls by 1.2-3.1 percentage points (median 1.0551 to 1.0368), because phi_cb follows CO2. 2020-11-13 stays above 1, so the 2020-21 closure level stays about 1.04-1.07 (note: it was about 1.0 in `film_bias_era`; this day was already 4-8 % high) [Verified: computed; the per-day baseline claim from film_bias_era not rechecked].
- The 2025-26 level (phi_cb/phi_met about 0.97) is lower than 2020-21. A 1.4 % CO2 drop applied to the 2020 day moves it toward the 2025-26 level by about 1.4 points, i.e. recipe Diesel_R4 shrinks the 2020 to 2025 gap by roughly a third if 2025 stays unchanged. But the 2026-10-22 day, reprocessed with the same recipe, falls by the same 1.4 % (0.9615 to 0.9485), so a consistent R4 reprocess of both eras leaves the step about unchanged [Medium: logic from two days, not a measurement of the 2025 days].
- Cautions: (1) beta_n2 jumps by 4-10 % under R4. I suspect the Diesel C1 and extra-hydrocarbon columns of the R4 set are not like-for-like with the old UHC mapping (UHC ratio 0.25 to 1.1, negative for case 8); the UHC and beta_n2 columns of the R4 reduction should not be trusted until the mapping is fixed [Low-Medium]. CO2, CO, NO, NO2 mappings are same-quantity. (2) 4 cases only.

## Does the 2025 step (4.6 % in dry metrics) shrink on 2025-10-22?

Not testable: no reprocessed 2025-10-22 PRN exists on crank or kaysert-1 as of 2026-12-16 (see table). The 10 current rows for that day (cases 445-457, CO2 wet 2.4-5.0 %) are the baseline; once the PRN appears, run the script with the 2025 original `20241022_TEST_001_FAA_HFC.prn` as `o13` replacement (note the file is named 2024 but holds 2025-10-22 data) and the windows from `cases.csv` for 2025-10-22.

## Verdict

1. 2020-11-13 reprocessed with FAA_HFC is identical to the original (<0.1 %); with Diesel_EXT_R4 the CO2 reads 1.4 % lower (NO 3 % lower), the same as the 2026 recipe pair, and the carbon closure ratio falls from median 1.055 to 1.037 [Verified].
2. The recipe change is therefore consistent between 2020 and 2026 at the 3.5-5 % CO2 level (about -1.4 % each). It does not by itself create a 4.6 % step between eras [Medium]; the 4.1 % seen at 1 % CO2 on 2020-08-17 is not reproduced at combustor-level concentrations on this day [Medium].
3. 2025-10-22 reprocess: not available; ask the owner for the PRN location or wait for the run to finish [Verified: absent].
