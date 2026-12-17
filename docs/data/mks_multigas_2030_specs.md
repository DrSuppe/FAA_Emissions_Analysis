# MKS MultiGas 2030 FTIR: accuracy, precision, linearity, detection limit, drift (T173)

Read 2026-12-16 from the equipment folder. Note: `/Volumes/block` is an empty stale mountpoint; the live mount is `/Volumes/block-1`.
EQ = `/Volumes/block-1/Laboratory/Equipment/Emissions/FTIR/` (read-only; files copied to /tmp for text extraction, nothing written to /Volumes).
Page numbers are PDF page indices (printed page = PDF page - 2 for R4). All entries below were read in the source text: [Verified].

## 1. Per-gas accuracy: the documents DO give it, as a calibration-uncertainty statement (not a datasheet "accuracy")

Source: `EQ/Example recipes from manufacturer/Engines Vehicles Recipes R4 Information.pdf` (MKS, (c) 2016), Chapter 3 "Uncertainty Information", PDF pp. 30-33 (printed 28-31). Same file as `EQ/FTIR Manuals and Info/`.
Uncertainty is defined as the NIST expanded relative uncertainty at 95 % confidence, +/-U in % (p. 30). Combination is root-sum-square (eq. 1-3, pp. 30-31).

| Gas | Ucal (calibration, max) | Umeas (no span) | Umeas (with one-time/regular span) | Where |
|---|---|---|---|---|
| NO | 2 % | 3 % | 2 % | Table 8, PDF p. 33 ("NH3, NO, NO2, CH4, CO2%, CO, N2O ... gas calibrations from cylinders") |
| NO2 | 2 % | 3 % | 2 % | same row |
| CO | 2 % | 3 % | 2 % | same row |
| CO2 (%) | 2 % | 3 % | 2 % | same row |
| H2O % | 2 % | 2 % | 2 % | Table 8, PDF p. 33 |
| O2 | not an FTIR gas (see 3) | | | |

Caveats stated by the same document:
- 3 % "when measuring a 1 % cylinder of a gas whose Ucal is 2 %" (Ucyl = 1 %), "of the order of 3 % (or less) when measuring sample gas" with Ucyl = 0 % and Umatrix ~1.5 % (PDF p. 32).
- Terms in Umeas (eq. 3, p. 31): gas temperature, Baratron, optical alignment and its drift, noise, background, pressure broadening, cylinder, dilution, matrix, calibration. All but noise and background are systematic, which is why a span removes most of the bias (p. 32).
- Ucal = 2 % holds where "several independent gas cylinder standards and several instruments were available" (p. 32). This is a manufacturer-reported estimate, not a measurement on our unit.
- The "2 % accuracy specification" applies only inside the Calibration Range and "generally requires an initial span"; outside it the 2 % criteria "might not be met" because of absorbance-peak saturation (PDF p. 11). Ranges in the R4 recipes relevant here: NO (350,3000) with correction factor, NO2 (150) and NO2 (2000), CO (500) / CO% (1) / CO% (10), CO2% (20) and CO2 low% (4), H2O% (25) (R4 PDF pp. 22-24, recipe tables). Exhaust levels in the budget (NO 77-268, NO2 12-32, CO 26-431 ppm) sit inside the NO (350), NO2 (150) and CO (500) ranges, below the saturating end.
- Span rule: cylinder certified to 1 %, near the top of the range; a test cylinder at another level should then read within 2.3 % (2 % span uncertainty and 1 % cylinder, PDF p. 13, Table 1 and footnote ii). Spanning "by up to 5 % (0.95-1.05)" is called OK (`MultiGas User Training - FTIR Intro and Calibrations - Jan 2024.pdf`, PDF p. 92).
- Cylinder-match expectation (training slides, p. 92): "reading should typically match cylinder (1 % accuracy) within ~2-3 %"; best cylinders at 191 C are CO2 5-20 %, NO 100-1000 ppm (within 2 %); "NO2 cylinder has short shelf life"; NO2 is a "sticky, reactive" gas that can be lost in the sampling system, heated lines needed (same page and the one before).

## 2. Our own lab's verification record (different from the manufacturer statement)

Source: `EQ/Procedures/EmissionReport.pdf` (Purdue Zucrow emissions report, Table 1.1 "PLS calibration", PDF pp. 7-8). It describes an MKS 2030D FTIR (S/N 010639443) with the same 5.11 m cell, calibration at 191 C. Whether that is the very unit used in the FAA campaigns is not stated in the repo; treat as the lab's instrument family and recipe type, [Medium] that it is the same unit.

| Gas | Lower limit (ppm) | Upper limit | Verification conc. | Uncertainty % (verification) |
|---|---|---|---|---|
| CO2 | 0.2 % | 23 % | 6.03 % | 4.4 |
| CO | 1.2 ppm | 5000 ppm | 10.2 ppm | 5.3 |
| NO | 3.6 ppm | 2795 ppm | 24.9 ppm | 8.8 |
| NO2 | 0.4 (units given as %) | 488 | none | none |
| H2O | 2.03 % | 40 % | none | none |

The "uncertainty" is the difference between a known gas and the FTIR reading, from one low-level point each (24.9 ppm NO, 10.2 ppm CO), i.e. a low-concentration test that inflates the relative error compared with exhaust levels. This is the only per-gas verification number in the folder, and it is why a +/-5 % NO and CO bound is not conservative at low levels; at exhaust levels (NO 77-268 ppm) it has no reading on record. NO2 was never verified (no gas).

## 3. O2 (separate cell)

EmissionReport.pdf p. 7: O2 is measured by an external Electrovac SO-XX-250 sensor, not the FTIR; range 0.1-25.0 %, "accuracy of 1 % of measuring range" (i.e. 0.25 % O2 absolute, not of reading). The FTIR cannot see O2 (homonuclear, datasheet "except for N2, H2, and O2": `MKS_onlinemultigas2030ds.pdf`; hw manual p. 4763 area; `FTIR Manuals and Info/O2 sensor does not work - 7-26-2023.PNG` is also in the folder, see `docs/data/o2_sensor.md`).

## 4. Datasheet (MKS_onlinemultigas2030ds.pdf, identical to FTIR_Specs.docx content)

- Spectral resolution 0.5 to 128 cm-1 (datasheet reads "0.5 128cm-1"); scan 1 scan/s at 0.5 cm-1, scan time 1-300 s; typical LN2 2030 setting 0.5 cm-1 and 4 scans (hw manual, PDF p. 68).
- Path length: 5.11 m gas cell (with the 200 mL cell, per EmissionReport p. 5; datasheet detection-limit table, "5.11 meter gas cell"). MCT detector, SiC source 1200 C, HeNe reference laser 15798.2 cm-1. Sample temperature ambient to 200 C, pressure 0.01-4 atm. Ranges "10 ppb to 100 % full scale". "Patented, linearized detector response" (ds p. 1).
- Detection limits (5.11 m cell, MCT, 0.5 cm-1, no interferents): per `Lowest Detectable Limit with 20/20 Cell`:

| Gas | 5 min | 1 s |
|---|---|---|
| NO | 210 ppb | 3.6 ppm |
| NO2 | 24 ppb | 0.4 ppm |
| CO | 72 ppb | 1.2 ppm |
| CO2 | 12 ppb | 0.2 ppm |
| H2O | not listed | not listed |

 Our spectra are ~1 Hz, so the 1 s column applies (NO 3.6 ppm is ~4.7 % of the lowest NO level 77 ppm, ~1.3 % of 268; NO2 0.4 ppm is 3 % of 12 ppm; CO 1.2 ppm is 4.6 % of 26 ppm). These are noise-limited limits, in the absence of interferents; exhaust H2O and CO2 raise them (R4 p. 1227 area says SO2 DL is "few ppm" for that reason).

## 5. Linearity

No numeric linearity specification (no "+/- x % of full scale" figure) in any of the files read. What the documents give:
- Detector (MCT) non-linearity is corrected ("Linearization"), and Beer's-law non-linearity is handled by multi-point, non-linear dynamic calibrations (training slides, `Jan 2024.pdf`, PDF p. 27 and following).
- Each calibration meets 2 % (R4 p. 11) only inside its stated Calibration Range; NO (350,3000), NO2 (150)/(2000), CO (500)/(1)/(10) are the intrinsic ranges with 2 % criteria per range (R4 p. 12-13); the test statement "reading within 2.3 % of nominal at another level" (R4 p. 13, Table 1) is the closest thing to a linearity claim: NO spanned at 350 ppm reads a 3000 ppm cylinder within 2.3 %.
- Hardware check: Instrument Monitor "detector linearity": signal below detector cutoff must be 0 +/- 0.005 AU (`Procedures/MultiGas Daily Checks.docx`; hw manual Chapter 6, "Verifying Instrument Signal Level, Detector Linearity, Laser Voltage", PDF pp. 75ff). Re-linearize in Chapter 7 if out of spec.

## 6. Precision / repeatability

No precision or repeatability figure per gas in the documents. Only R4 p. 11 mentions "accuracy and reproducibility criteria" without a number. Our own replicate scatter (S1 in the budget) is the only precision evidence.

## 7. Span drift

No numeric span-drift specification per gas. Statements found:
- Modulator "thermally stable, < 0.2 % drift per F", "permanently aligned, permanently calibrated" (training slides `Software Hardware and Maintenance`/`FTIR Intro` PDF p. 36).
- Training slides name "Zero Drift" and "Calibration Drift" as effects of no baseline monitoring and signal/temperature variation (PDF p. ~5, listed at lines 48-49 of the text).
- R4 eq. 3 includes an optical-alignment-drift term UAD but gives no value (p. 31).
- Regular span is recommended and required by 40 CFR 1065; the daily-check list is zero/background plus instrument health (signal at least 60 % of original, laser voltage above 2.5 V, phase angle 90 +/- 10 deg, laser frequency 15798.25 +/- 0.04 (0.25 mm detector), FWHH 0.48 +/- 0.019), `Procedures/MultiGas Daily Checks.docx`.

## 8. Calibration-verification procedure stated

1. Background (N2 purge) then a verification gas (EmissionReport p. 5: 24.9 ppm NO, 10.2 ppm CO, 6.03 % CO2, 7.99 % O2).
2. MKS: span with a cylinder certified to 1 %, at 70-100 % of the calibration range (e.g. NO 245-350 ppm, R4 p. 13 Table 1); verify a second cylinder within 2.3 %; spanning factor 0.95-1.05 is acceptable (training slides p. 92). Measure cylinders through the sampling system. Poor match: check resolution, laser frequency, detector linearity, gas temperature at cell inlet and cold spots (p. 94).

## 9. What this means for the budget (vs `docs/analysis/reviewer_2026-12-16/t166_uncertainty_budget.md`, S4/S5)

- The working bounds (+/-5 % NO and CO, +/-10 % NO2, [Low], "by analogy") can now be replaced by a manufacturer figure. The figure is a 95 % expanded uncertainty, so it is not directly a 1-sigma and not a worst-case bound.
- No span on record: use Umeas without span = 3 % for NO, NO2, CO, CO2 (R4 p. 32-33), 2 % for H2O. This assumes the 191 C recipe is used at its calibration conditions (cell temperature, pressure, matrix) and that cylinder-free sample reading applies: R4 states ~3 % for sample gas with Umatrix ~1.5 %. [Medium] for our rig: the specification is for an ideally centred calibration, our unit was never spanned at exhaust levels, and our own verification had NO 8.8 %, CO 5.3 %, CO2 4.4 % at one low level (24.9 ppm NO).
- Recommended bounds: **NO +/-3 % and CO +/-3 % (manufacturer, 95 %) as the optimistic case, +/-5 % as the kept conservative case** until a span is done, since the lab's own low-level verification reached 5.3 % (CO) and 8.8 % (NO). The earlier +/-5 % thus stays defensible but is now tagged [Medium] (manufacturer 3 %, lab check 5-9 % at 10-25 ppm), not [Low]. **NO2: manufacturer says 3 % like NO**, but NO2 is sticky and its cylinders short-lived (training p. 92), no NO2 verification exists, and its share of NOx is ~8 %: keep +/-10 % as a conservative bound, justify it by loss/sampling risk and not by the spectrometer. In absolute EI_NOx the NO2 term enters through the 8 % share (budget row "Absolute EI_NOx": NO2 contribution under 1 %), so the NOx total is set by NO: 3 % to 5 %.
- Absolute EI_NOx: replace "+/-6 % [Low]" by RSS of NOx 3 % (to 5 %), CO2 3 % (manufacturer, was 2 % from our one-point span; keep 2 %-3 %), sampling 2 %, H/C 0.3 %, film 0.3 %: sqrt(3^2 + 3^2 + 2^2) = 4.7 % (lower case) to sqrt(5^2 + 3^2 + 2^2) = 6.2 % (conservative). So the existing +/-6 % is the conservative end and can stay as the upper bound; quote 5-6 % [Medium]. [Medium]: arithmetic shown; inputs are the cited numbers plus budget values not re-checked here.
- Linearity (S5): replace the [Guess] "2 % gain change" by the R4 statement that the calibrated range meets 2 % criteria, with 2.3 % across levels after a span (R4 p. 13). So 2 % remains a good number but is now sourced, [Medium] since it presumes the recipe's range and a span the unit does not have; without a span an offset of up to the 3 % Umeas applies.
- Detection limit: at 1 Hz, DL for NO 3.6 ppm, NO2 0.4 ppm, CO 1.2 ppm (datasheet); at the lowest exhaust levels this adds ~1-5 % in noise on a single spectrum, negligible after the averaging over a 60 s or longer dwell (not computed here).
- Still open, as the budget already states: a span check at ~100 and ~250 ppm NO, NO2 20-30 ppm, CO 50 and 400 ppm, through the heated line, would turn all of the above from manufacturer estimate into measured values.
