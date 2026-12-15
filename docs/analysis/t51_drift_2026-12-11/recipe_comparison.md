# T121 recipe comparison: reprocessed PRNs of 2026-10-22 and 2020-08-17 (2026-12-15)

Script `recipe_comparison.py` (this folder; PRN copies in the job tmp dir, crank read-only). Output tables: `recipe_ratio_20261022.csv`, `recipe_reduction_ratio_20261022.csv`, `recipe_ratio_20200817_{orig_to_HFC,orig_to_R4,HFC_to_R4}.csv`, figure `recipe_comparison.png`. Reduction numbers use the project's own `reduce_case` (`src/faa_emissions_analysis/reduction/pipeline.py`) with `configs/reduction.yaml`, fed a canonical table built from the R4 column names. Check: my FAA_HFC reconstruction gives phi_cb/phi_met median 0.9617, identical to the existing run `data/processed/emissions/2026-12-08_0f94eda` (0.9617, 34 cases) [Verified].

## 1. Files found (`/Volumes/crank/data/FAA-HFC/<day>/Emissions/`)

| day | file | size | mtime | header (line 1) | recipe |
|---|---|---|---|---|---|
| 20261022 | `20261022_Test_001_FAA-HFC.prn` (+ byte-identical `(2).prn`) | 20.9 MB | 2026-10-22 18:49 | 154 columns, `CO2% 191C`, `Diesel 191c` ... | FAA_HFC (original) |
| 20261022 | `20261022_Test_001_REPROCESSED_Diesel_R4.prn` | 24.5 MB | **2026-12-14 20:52** | 187 columns, `CO2% (20) 191C (1of2) R4`, `Diesel C1 (4500) 191C`, `NO (350,3000)` ... | Diesel_R4 (new) |
| 20200817 | `20200817.prn` | 1.43 MB | 2020-08-17 18:14 | 139 columns, `CO2% (20) 191C (1of2) R4`, `H2O% (25)`, `Oil as octane` | R4 raw-range set (original) |
| 20200817 | `20200817_Test_001_FAA-HFC.prn` | 2.02 MB | **2026-12-15 09:48** | 154 columns, identical to the 2026 FAA_HFC set | FAA_HFC |
| 20200817 | `20200817_Test_001_DIESEL_R4.prn` | 2.42 MB | **2026-12-15 10:02** | 187 columns, identical to the 2026 Diesel_R4 set | Diesel_R4 |

All PRN headers: no metadata, only column names (`ftir_report.md`). The kaysert Emissions_PRNs folder is not mounted this session (`/Volumes/kaysert/Projects/EMISSIONS/FAA/` missing); nothing else searched. The 20200817 LABs are unchanged (2020 mtimes), so the three 2020 PRNs derive from the same spectra [Verified].

Alignment: NNNN in the LAB name (the index the case windows use). Cross-check on the CO2 series, shift -8..+8 spectra: smallest mean absolute difference at shift 0 [Verified]. The reprocessed 2026 timestamps sit 6.5 s earlier (median, range -7.2 to -5.3 s; spectrum clock vs file clock, not a misalignment); the 2020 ones differ by under 1 s. Background spectra (`NNNNBKG.LAB`) dropped. The reprocessed 2026 file has 12456 unique spectra vs 13315 original (12166 in common) [Verified]; all 35 test windows lie inside its range.

**Reprocessed files carry no O2: the `O2 (%)` column is 0.0 everywhere in all reprocessed PRNs (2026 and 2020).** The O2 analog value is not in the LAB spectrum, so anything using O2 (O2 balance, the dry O2 column in film_bias_era) must come from the original PRN [Verified, min = max = 0].

## 2. 2026-10-22: FAA_HFC (old) -> Diesel_R4 (new), 35 windows (cases.csv emissions_k1/k2)

Ratio new/old of the window mean per case; median and 16th-84th percentile over cases. Same-physical-quantity pairs (the column names differ by recipe component). [Verified: computed]

| quantity | median | p16-p84 | note |
|---|---|---|---|
| CO2 % | **0.9864** | 0.984-0.989 | mean 4.54 %; per-spectrum median 0.9870 |
| H2O % | 1.0023 | 1.0016-1.0032 | |
| CO ppm | 0.9879 | 0.982-0.989 | mean 62 ppm |
| NO ppm | 0.9675 | 0.9666-0.9697 | mean 204 ppm |
| NO2 low range | 0.9917 | 0.989-0.993 | 17.6 ppm |
| NO2 high range | 0.920 | 0.89-0.95 | 19 ppm, outside this range's design |
| N2O | 1.072 | 1.057-1.088 | 0.65 ppm |
| CO% (1) range | 1.017 | 1.011-1.024 | 0.006 % |
| CH4, ethane, ethylene, acetylene, propylene, Diesel, CH2O, NH3, HNCO | scattered, sign changes | wide | all means near zero or noise (CH4 0.13 ppm, others under 1.5 ppm); ratios meaningless. Diesel is renamed `Diesel C1 (4500)`, not the same unit scale necessarily [Low] |
| O2 % | 0 | | reprocessed column zeroed, see above |
| Temp, Pressure | 1.0000, 1.0000 | | |
| FIDeq/FTIR NMHC ppmC | ratio 0.003-0.004 | | not like-for-like, see caveat below |

Caveat on the THC-type and "autorange" columns: the ratios (autorange CO2 0.85-0.89, NH3 autorange etc.) are not like-for-like. The autorange blocks are built from the component list of each recipe, so the column positions carry different content (in the old file `NH3 autorange` has the CO2 values, `N2O autorange` the CO% values). Do not use them for ratios; use the named components above [Medium: read from the means, not from the recipe file]. The `FIDeq THC` column was also renamed `(new)`/`(old)` in the old file and I did not map it [Low].

Through the reduction (35 cases, ratio Diesel_R4/FAA_HFC of the case values):

| output | mean | sd | min-max |
|---|---|---|---|
| co2_pct_wet and dry | 0.9867 | 0.0028 | 0.981-0.995 |
| phi_cb | 0.9865 | 0.0029 | |
| beta_n2 | 1.0385 | 0.0084 | 1.015-1.056 |
| ei_nox_g_kg | 0.983 | 0.003 | |
| ei_co_g_kg | 0.9993 | 0.0045 | |
| phi_cb / phi_metered | HFC 0.9615, R4 0.9485 | | |

(`ei_uhc` is not comparable: the R4 file has no diluted-HC components under the same names, UHC from the weighted sum is noise-dominated near zero.)

Recipe token: FAA_HFC (old) vs Diesel_R4 (new) differ [Verified, file names and column sets]. The CO2 ratio is flat with concentration within the 3-5 % range (bins 0.985-0.987 of 3.5-5 % CO2) [Verified].

## 3. 2020-08-17

**This day is not in `cases.csv` or `FAA_TestSummary.xlsx`** (earliest cases: 2020-11-13; searched `2020-08`, `8/17/2020`, `20200817` in both sheets, 0 hits). No windows, no flows, no fuel, so the project carbon closure (phi_cb vs phi_metered) cannot be computed for it [Verified]. The PRN itself is 1098 spectra (17:41:00-18:14:25, ~33 min); CO2 is at 0 except one plateau at spectra 769-896 (~1 % CO2; mean 0.97 % in the original), CO2 maximum 1.29 %. O2 in the original is 0-0.6 % (analyser off). This is a bench/gas step, not a combustor test at 4.5 % [Medium: inferred from the trace; I do not know what was sampled].

CO2 on the one plateau (n = 128 spectra; a single window, so no spread over cases; per-spectrum medians over the plateau in brackets):

| from -> to | CO2 ratio |
|---|---|
| original R4-raw -> Diesel_R4 | 1.0014 (1.004) |
| original R4-raw -> FAA_HFC | 1.041 (1.036) |
| FAA_HFC -> Diesel_R4 | 0.962 (0.965) |

Other columns on this plateau are at noise level (NO -0.1 ppm, CO -0.2 ppm), so no useful ratios. The three-way consistency holds (1.041 x 0.962 = 1.0014 [Verified]).

So the original 2020-08-17 recipe has the same CO2 component as Diesel_R4 (ratio 1.001) and differs from FAA_HFC by +4.1 % at 1 % CO2 (FAA_HFC reads higher), whereas on 2026-10-22 at 4.5 % CO2 FAA_HFC reads +1.4 % higher than Diesel_R4. The ratio therefore depends on concentration (4.1 % at 1 %, 1.4 % at 4.5 %) or on the day; on the data I have I cannot separate these [Low-Medium: one 1 % plateau, ~128 spectra, no uncertainty estimate].

## 4. Answers

1. **Does a recipe change move CO2 by about 4.6 %?** At the combustor level (4.5 % CO2, 35 windows) FAA_HFC -> Diesel_R4 moves CO2 by -1.4 % (0.9864, spread +-0.3 %), phi_cb by -1.3 %, NO by -3.3 %, NOx EI by -1.7 %. That is about a third of the 4.6 % step [Verified: computed on the files above]. At 1 % CO2 (2020-08-17) the same recipe pair differs by 3.8-4.1 %, close to 4.6 %, but only at that low concentration [Low-Medium]. A recipe change alone does not reproduce the 2025 step at the 4.5 % level.
2. **Does 2020 move toward or away from 2025-26 when reprocessed with the newer recipe?** Not testable as asked: 2020-08-17 has no closure data. On CO2 alone: relative to its original recipe, FAA_HFC raises 2020 CO2 by 4.1 % and Diesel_R4 leaves it unchanged (1.001). Because the 2025-26 values are low (phi_cb/phi_met 0.97 vs about 1.0 in 2020-21 per film_bias_era), a +4.1 % move is **away** from them, and a reprocess with Diesel_R4 neither moves it nor helps. Applying Diesel_R4 to 2026 pushes 2026 further below 1 (0.9615 -> 0.9485), also away from the 2020-21 level. In both directions a recipe swap goes the wrong way to explain the step, or is too small [Medium].

Suggested next steps (for the owner): the 2020-21 and 2022 days carry no recipe token, so a reprocess of 2020-11-13 and one 2025 day with both recipes would give a same-day, same-concentration test; those days have cases.csv windows and flows, so phi_cb/phi_met could then be computed with the same script (swap the PRN names). Also ask which gas was on 2020-08-17 plateau; if it was a CO2 bottle with known concentration, it directly scores each recipe.
