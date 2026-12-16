# T155: FTIR span check with the CO2/O2/N2 bottle, 2026-12-15

Script: `ftir_calibration_2026-12-15.py` (this folder; PRN copies in the job tmp dir). Tables: `ftir_calibration_2026-12-15.csv`; figure `ftir_calibration_2026-12-15.png`. Source PRNs: `/Volumes/crank/data/zscratch/FTIR_Calibration/20261215/20261215_CalGas_CO2_O2_N2{,_AFRL_LNGAP,_DIESEL_R4_EXTENDED}.prn`.

Bottle (user): July 2021, 2.00 % CO2, 22.1 % O2, balance N2, gravimetric, 2 % relative analytic uncertainty, 2000 psi. So the reference is CO2 2.00 +/- 0.04 %, O2 22.1 +/- 0.44 % [user statement; no certificate read].

## Recipes and timeline
- File without suffix = FAA_HFC: the LAB names read `..._FAA_HFC_NNNN.LAB` and the columns are the FAA_HFC set (`CO2% 191C`, `NO2 Low/High`) [Verified, PRN header and spectrum names]. `_DIESEL_R4_EXTENDED` has the R4 CO2 component `CO2% (20) 191C (1of2) R4` plus `CO2 low% (4)`. `_AFRL_LNGAP` has `CO2% 191C` and the `(500)/(250)` range components.
- Same spectra in all three: 855 LABs, identical timestamps, cell pressure and temperature [Verified].
- Timeline (16:11-16:26, ~1 spectrum/s): 1.09 atm zero/background (LAB 1-~300, CO2 0.002 +/- 0.027, O2 0.005 +/- 0.004), then bottle flow with the cell at 0.983 atm (LAB ~269-750; CO2 reaches 1.5 % by ~LAB 300), then back to 1.08 atm and a flush (O2 decays slowly, mean 0.55 % over the first 102 post-flow spectra). The pressure step marks the switch cleanly.
- Cell T 191.77 +/- 0.09 C, p 0.9835 atm, single beam at 2500 0.399, SNR 2500 273 +/- 28 (FAA_HFC PRN; the other two PRNs carry NaN for these) [Verified, csv].
- Only the FAA_HFC PRN has a live O2 column. The other two read O2 = 0.000 for the whole run (the O2 channel is not carried by those recipes, so the O2 test is one set of numbers).

## Plateau results (CO2 and O2; `ftir_calibration_2026-12-15.csv`)
Two windows: "plateau" = all flow spectra with CO2 > 1.5 (n = 470-471, includes the rise); "settled" = last 150 flow spectra (LAB 598-750), after the slow O2 cell has stopped rising (O2 slope there 0.008 %/100 spectra in FAA_HFC).

| recipe | CO2 plateau mean +/- sd (n) | ratio to 2.00 | CO2 settled mean +/- sd (n=150) | ratio | O2 settled (FAA_HFC only) |
|---|---|---|---|---|---|
| FAA_HFC | 1.992 +/- 0.062 (471) | 0.996 | 1.994 +/- 0.041 | **0.997** | 22.375 +/- 0.012, ratio **1.0125** |
| AFRL_LNGAP | 2.001 +/- 0.061 (470) | 1.0005 | 2.002 +/- 0.042 | **1.001** | not in recipe |
| Diesel_R4 (R4 CO2 comp.) | 1.970 +/- 0.065 (470) | 0.985 | 1.978 +/- 0.045 | **0.989** | not in recipe |

- Standard error of the settled means 0.003-0.004 % (0.2 %), far below the bottle uncertainty (2 %), so the comparison is limited by the bottle, not the FTIR scatter [High].
- O2 over the whole plateau averages 21.87 +/- 1.93 only because the sensor takes minutes to rise (12.6 % at LAB ~325, 20.7 at 350, 22.0 at 375, 22.2 at 400, 22.35 at 500, 22.38 by 700); the settled value is the number to use [Verified, trace].
- Cross-recipe on the same 467 spectra: R4/HFC = 0.989, LNGAP/HFC = 1.004; per-spectrum correlation HFC vs R4 only 0.69 (noise-dominated at this scatter). The R4 `CO2 low% (4)` component reads 2.02 +/- 0.94 (sd 0.94 %): unusable here, not scored.
- Zero offsets before flow: CO2 0.002 %, O2 0.005 %, so offset is not the issue; CO, NO, NO2, H2O sit at noise level during flow (H2O 0.004-0.009 %, CO 0.25-0.8 ppm, NO 0.5-0.8 ppm, NO2 0.01-0.07 ppm), i.e. a clean dry bottle gas and no cell contamination [Verified, csv]. The `NO (10000)` column in the LNGAP PRN is garbage (-26598 ppm mean) and was not used; the recipe's `NO (350,3000)` was not in my table for that file.

## Interpretation (F26 / F27)
1. FTIR CO2 span at 2 %: all three recipes within 1.1 % of 2.00 (HFC -0.3 %, LNGAP +0.1 %, R4 -1.1 %), inside the bottle's +/- 2 % [High]. The span is fine at this level. This says nothing about 3-5 % CO2 where the exhaust runs; saturation/nonlinearity above 2 % is not tested (the R4 recipe has a 20 % CO2 range, the bottle is one point) [High on the gap, Guess on whether nonlinearity exists].
2. O2 sensor at 22.1 %: reads 22.375 +/- 0.012, +1.2 % (+0.28 % absolute) [Verified]. That is inside the bottle's +/- 0.44 % and just outside the sensor's stated +/- 0.25 % absolute (F27, Electrovac SO-XX-250, 1 % of 25 % range) [Medium: both uncertainties overlap]. The sensor is alive, responsive, zero 0.005 %, and not 5 % off at 22 %. A gain error as large as the F26 shift (+4.6-4.8 %) would show as ~23.1 % here; it does not (the bottle limits the gain check to about +/-2 %) [Medium: assumes the sensor is linear between 8 % and 22 % and that today's state equals 2025's]. The sensor's 2022 to 2025 history cannot be reconstructed from today's one point. The slow rise (minutes to settle) means short exhaust steps could be under-read in O2: not relevant to steady plateaus but worth a check against the window lengths [Low].
3. Closest recipe: AFRL_LNGAP (1.001), then FAA_HFC (0.997), then Diesel_R4 (0.989). The spread (1.2 %) is smaller than the bottle uncertainty, so no recipe is excluded by today's data; ranking is [Medium-Low].

## 2020-08-17 plateau (span bottle 1.01 % CO2 in N2, user; certificate not on record)
Plateau means (n = 128 spectra, one window; from `recipe_ratio_20200817_*.csv`, column `mean_old`, and `recipe_comparison.md` section on 2020-08-17):

| recipe | CO2 plateau (%) | ratio to 1.01 | source |
|---|---|---|---|
| original R4-raw PRN | 0.970 | 0.960 | recipe_ratio_20200817_orig_to_HFC.csv (0.9699) |
| FAA_HFC reprocessed | 1.010 | 1.000 | recipe_ratio_20200817_HFC_to_R4.csv (1.0101) |
| Diesel_R4 reprocessed | 0.971 | 0.962 | 0.9699 x 1.0014 (orig_to_R4.csv); consistent with 1.0101 x 0.9619 = 0.9716 |

FAA_HFC hits the 2020 bottle at 1.000, the two R4-based readings are 3.8-4.0 % low. Caveats: single 128-spectrum window with no sd stored, the 2020 certificate is not on record and its uncertainty is unknown (if comparable to 2 %, the R4 deficit is ~2 sigma and HFC is within bottle error) [Medium-Low]. Today the same HFC vs R4 gap is 1.1 % at 2 %, so across the data the R4/HFC CO2 ratio runs 0.962 (1.01 %), 0.989 (2.0 %), ~0.986 (4.5 %, 2026-10-22, `recipe_comparison.md`): the R4 CO2 component appears to read low mostly below ~1.5 %, an effect that vanishes at exhaust levels [Low-Medium; three points]. The HFC recipe, the one the project's EIs and F26 use, is the closer one at both bottle levels (1.000 and 0.997).

## Reading for the drift question (two sentences for the reduction section)
The FTIR CO2 span checked on 2026-12-15 against a 2.00 % bottle (2 % uncertainty) reads 0.997 for the recipe used in the reduction, and the O2 cell reads 22.4 % on a 22.1 % bottle (+1.2 %) with a zero offset of 0.005 %, so neither channel shows an error near the 4.6-4.8 % that F26 needs to attribute to the instrument. This leaves the metered fuel/air ratio as the leading explanation for the 2025 shift, with the caveats that the bottle checks one point per gas today (the exhaust CO2 of 3-5 % and O2 of 8-15 % are not bracketed) and cannot speak for the instrument state in 2022 or 2025 [Medium; F26 stays [Medium], F27's "sensor unreliable" is weakened for the 22 % point, not for the 8 % range].

Next, if the user wants the stronger test: a second CO2 level near 4-5 % and an O2 point near 8-10 % (the F26 range), and the same bottle read in the 2022-vintage recipe (T98 follow-up).
