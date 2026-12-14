# FTIR O2 sensor: what the documentation says

Scope: MKS MultiGas 2030 O2 column in the emissions PRNs. Sources read 2026-12-14 (read-only) under `/Volumes/block/Laboratory/Equipment/Emissions/FTIR/` (EQ below). Tags: [Verified] = quoted from a file, [Medium]/[Low] = general knowledge, not from the folder.

## 1. Sensor type and model

- Model, [Verified]: `Procedures/EmissionReport.pdf` (an earlier lab report, LaTeX in the same folder), PDF p.5: "The FTIR also has an external sensor to measure O2 (Electrovac model SO-XX-250)." This is the only place a make or model is named. The "XX" is in the source text; the full part number is not given.
- Technology (zirconia, galvanic cell, paramagnetic): NOT stated in any file read. MKS datasheet `MKS_onlinemultigas2030ds.pdf` and the 2019 hardware manual list O2 only as not measurable by IR ("Most molecules except for N2, H2, and O2"). Neither mentions an O2 option. The MG2000 Software Manual 10.4 has no O2 or oxygen text at all (140 pp, pdftotext, grep).
- So "automotive-type" is unconfirmed. Do not infer the technology from the vendor name [Low].
- Optional hardware, [Verified]: MG2000 Software Manual rev B (`Procedures/`), Ch. 11 p.121: "The Oxygen Sensor Calibration Utility is only used in certain instruments." Section "Calibrate Pressure Sensor": "On instruments equipped with the optional oxygen sensor, an additional screen to calibrate the sensor is available under the 'O2 calibration' tab."

## 2. Specs

| Item | Statement | Source |
|---|---|---|
| Range | "measuring range of 0.1 to 25.0%" | EmissionReport.pdf p.7 |
| Accuracy | "an accuracty of 1% of measuring range" (so +/-0.25 % O2 absolute, if read as full scale of 25 %) | EmissionReport.pdf p.7 |
| Acceptance after calibration | "specification is better than 2% assuming 1% accuracy bottles. The reading on the 10% bottle should be within 9.8% and 10.2%." Zero: N2 gives "less than 0.1%". Drift test: 2 h on 20 % bottle, "relative drift of the O2 reading is <0.1% of reading" | Software Manual rev B, p.122 steps 7-9 |
| Calibration | 1 to 2 point table, 20 % O2 bottle, cell 191 C, 2 L/min, 1 atm; optional second certified bottle (e.g. 10 %). No span interval is stated | rev B p.122 steps 1-6 |
| Response time, repeatability, lifetime, drift rate | NOT stated in any file read | n/a |

Lab-report verification gas: "24.9 ppm NO, 10.2 ppm CO, 6.03 % CO2 and 7.99 % O2" (EmissionReport.pdf p.6), i.e. a check at one point near our operating O2, in an earlier campaign. No record of the O2 check in the current data folders.

## 3. Where O2 enters the MultiGas output

- It is a pass-through column, not a spectral result. Report p.7: "O2 is not included ... because it is not measured by the FTIR directly but by an additional sensor installed in the FTIR unit." The AK interface manual lists `AOXY` = "Last oxygen reading", unit %, next to `ATEM` and `APRS` (`MG2030 User's Manual external devices AK interface.pdf` pp.1 and "AOXY" entry).
- No file read describes any use of O2 to correct the other gases (dry/wet or dilution). The wet-to-dry conversion in the project is done from the H2O column (see `docs/analysis/t51_drift_2026-12-11/ftir_report.md`, line 19). Whether MG2000 applies an internal O2 correction is not documented in what was read [Low, absence of evidence; the Software Manual 10.4 has no O2 text].
- Old lab report uses the sensor for NOx referenced to 15 % O2 (`NOx_ref = 5.9*NOx/(20.9 - O2)`, Eq. 3.16, wet/dry per that report), computed in the user's script, not in the FTIR.

## 4. Maintenance, replacement, MKS email (2023-07-26)

File: `FTIR Manuals and Info/O2 sensor does not work - 7-26-2023.PNG` (screenshot, read as image). Exact text:

> RE: MKS MG2030 FTIR Inquiry. From Martin, Timothy (MKS Instruments, Senior Service Support Engineer), Wed 7/26/2023 10:38 AM. To Chapla, John Conner; Cc Mehra, Naman; Kelly, Mike. "Hello John, The PN of this FTIR does indicate it was originally built with an O2 sensor. However, it is likely the O2 sensor is non-functional. The FTIR design incorporating an O2 sensor was discontinued due to poor reliability from the O2 sensor. Best Regards, Tim Martin"

The header shows "You replied to this message on 7/26/2023 10:42 AM"; the reply text is not in the file.

After that: no record found. No replacement, recalibration, O2 bottle check or service note exists in the FTIR folder (EQ/Procedures last modified 2019; `MultiGas Daily Checks.docx` has no O2 step; no O2 mention in FTIR_Specs.docx beyond "except for N2, H2, and O2"). Data from 2025-26 still carries an O2 column with plausible values (7.3-9.0 %, ftir_report.md line 32), so either the sensor works, or the column is something else. That the column is a live sensor reading is not proven.

## 5. General knowledge, not from the folder

- Electrochemical (galvanic) O2 cells: accuracy about 1-2 % of reading, life about 1-3 years, span drift of a few % per year, can die suddenly [Medium, manufacturer datasheets of such cells, no specific source in hand].
- Zirconia (lambda-type) sensors: accuracy a few % of reading, sensitive to combustibles and sample pressure, heater/element aging [Medium].
- Verify by: asking MKS (Tim Martin) for the part-number build sheet; photo of the sensor label; a certified O2 bottle test via the rev B procedure.

## 6. Assessment: can +4.8 % (2022 to 2025) be sensor drift?

Yes, plausibly, [Medium]. The change is 7.57 to 7.96 % O2 dry (o2_signature.md), about +0.39 % absolute. The documented accuracy of 1 % of a 25 % range is +/-0.25 % absolute, and the acceptance band in the manual is within 2 %-ish of reading on a bottle test, so a 0.39 % absolute shift is about 1.6 times the stated accuracy and well inside what an aged cell can drift over 3 years without a recalibration. Conversely, MKS says the design was dropped for poor reliability and no recalibration record exists, so the sensor is not a trustworthy reference at the 5 % level. Drift alone is not demonstrated either: the same era step shows up in carbon closure (F19/F26), which an O2 sensor cannot cause. A sensor drift of +4.8 % would also need to coincide with the CO2 step. The only decisive test is a certified O2 bottle (20 % and ~8 %) on the sample line, which costs minutes.
