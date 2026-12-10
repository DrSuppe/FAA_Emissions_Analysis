# LF TDMS pressure calibration (T42)

Status 2026-12-10. Machine-readable table: `configs/tdms_pressure_calibration.csv` (one row per channel per day, 40 rows, 9 days 2025-09-30 to 2026-10-22). Scripts: `scripts/tdms_pressure_calibration.py` (extraction), `scripts/tdms_pressure_validate.py` (conversion, comparison), `scripts/tdms_pressure_table.py` (CSV), `scripts/tdms_pressure_timeseries.py` (diagnostic). Read-only on the TDMS share.

## Formula

    p_psia = gain * (raw_V - zero_raw_V) + p_ambient_psia          p_pa = p_psia * 6894.757293168

- `raw_V`: window mean of the TDMS channel (the TDMS pass stores it, multiplied by the psia-to-Pa scale, in `p_venturi_up_pa` / `p_ftir_pa`; recover volts as column / 6894.757).
- `zero_raw_V`: mean over the whole zero file named in the sheet column `LF ZeroData`, per day (about 3.9 MB, 1e5-1e6 samples; std 0.002-0.004 V, so the zero is good to about 0.2-0.4 psi at 100 psi/V).
- `p_ambient_psia`: sheet `patm_inhg` of the day times 0.4911541 psi/inHg. The zero file is no-flow atmosphere, so `zero_raw` is atmospheric pressure, not 0 psia. [Verified, see below] this is the convention of the sheet's own P3/P4. The logger's own `Zeroing Target` property is the constant 14.7 psia; using it instead shifts every value by +0.2 to +0.4 psi (0.35 psi on 2025-11-12).
- Gain: the `Slope` channel property in the TDMS files (psi per V; `Minimum`/`Maximum` = 0/10 V). It is constant across all nine days. For the three channels in the instrumentation list it equals 1000 psia / 10 V = 100 psi/V.

## Gain and range per channel

| channel | gain [psi/V] | range | source | note |
|---|---|---|---|---|
| pt-ma-cd-001 | 100 | 0-1000 psia | instrumentation list, Analog Inputs row 5 (PT-MA-CD-001, main air pressure 1, GE UNIK5000); logger Slope 100 | main air upstream of the main-air venturi |
| pt-ta-001 (P3) | 100 | 0-1000 psia | list row 20 (PT-TA-001); Slope 100 | check channel |
| pt-ta-002 (P4) | 100 | 0-1000 psia | list row 22 (PT-TA-002); Slope 100 | check channel |
| pt-em-cd-001 | 50 | 0-500 psi (inferred) | logger Slope 50 only; NOT in the list | sample venturi upstream; unconfirmed range |
| pt-ftir-104 | 20 | 0-200 psi (inferred) | logger Slope 20 only; NOT in the list | label `v` (2025-11-12), `psi` (2026); gauge/absolute unconfirmed |

The instrumentation list contains 25 PT rows (all 0-10 V; 1000 psia except the three 1500 psia fuel/back-pressure ones), none for the emissions line (searched: EM-, FTIR, emission, sample). Gain sanity check without any pressure reference: `gain * zero_raw` should equal ambient if the transducer is absolute with a near-zero electrical offset. Difference to the day's ambient (psi, 9 days): pt-em-cd-001 -0.77 to -0.15 (mean -0.38), pt-ftir-104 +0.07 to +0.75 (+0.45), pt-ma-cd-001 -0.13 to +1.16, pt-ta-001 +0.98 to +1.49, pt-ta-002 -0.95 to -0.46. So the em and ftir gains are consistent with absolute transducers at the stated slopes (a 10 % gain error would show as 1.4 psi; the errors seen are the same size as the 1 psi electrical zero offsets of the known 100 psi/V channels). This does not prove the range: it excludes a different gain only if the transducer is absolute and zero-offset small. [Medium]

## Validation against the sheet (24 cases, 4 days: 2025-10-22, 2025-11-12, 2026-10-15, 2026-10-22; six cases per day spread over the P3 range; crop window where CropIntervals is valid, else whole file as in the TDMS pass)

Eras: the stand TDMS exists on the share only from 2025-09-30 (`min_date` in `configs/tdms_channels.yaml`), so 2021 and 2022 cannot be validated (no LF TDMS for those days). The two eras present are 2025 and 2026.

| comparison | era | n | bias [psi] | rms [psi] | max abs [psi] |
|---|---|---|---|---|---|
| pt-ta-001 vs sheet P3 | 2025 | 12 | -0.000 | 0.001 | 0.002 |
| pt-ta-001 vs sheet P3 | 2026 | 12 | +0.000 | 0.002 | 0.005 |
| pt-ta-002 vs sheet P4 | 2025 | 12 | -0.000 | 0.001 | 0.003 |
| pt-ta-002 vs sheet P4 | 2026 | 12 | -0.001 | 0.002 | 0.004 |

Pooled fit (sheet = x, calibrated = y): P3 slope 1.0000, offset +0.002 psi; P4 slope 1.0000, offset -0.002 psi. With the logger constant 14.7 psia instead of `patm_inhg`: slope 0.9994, offset +0.35 psi, rms 0.29 psi, so the sheet used the day's barometric pressure.

Caveat: this agreement is a consistency check of formula, gain and ambient convention, not an independent measurement: the sheet's P3/P4 are evidently produced from these same two channels by the same formula (agreement to 0.001 psi cannot be a coincidence). It proves the conversion is the facility's own, including zero file per day and `patm_inhg`.

F3 check (2025-11-12): raw pt-ma-cd-001 1.451 V (case 507, P3 73.9 psia) and 2.285 V (case 518, P3 148.4) give 144.1 and 227.4 psia at 100 psi/V (zero 0.154 V). These are the main-air pressure upstream of the main-air venturi, not P3. The F3 comparison was against P3 (73.5 and 148.4); the right comparison is with pt-ta-001, which reproduces P3 to 0.002 psi. Ratio main-air/P3: 1.49-2.09 (2025), 1.49-2.21 (2026), 12 cases each. The gain is not tuned; 100 psi/V is the list value. No pressure-drop explanation is needed, but I did not check the main-air line against its venturi throat pressure (pt-ma-cd-003), so the choked-venturi reading of F3b is not independently verified here.

## Sample-line channels, calibrated (psia; sheet patm of the day)

Window means, `W` crop or whole file. `p3` is the sheet value.

| day | case | W | p3 | pt-em-cd-001 raw V | em psia | pt-ftir-104 raw V | ftir psia | patm |
|---|---|---|---|---|---|---|---|---|
| 2025-10-22 | 443 | crop | 64.6 | 2.023 | 101.5 | n/a | n/a | 14.34 |
| 2025-10-22 | 444 | crop | 76.6 | 0.410 | 20.8 | n/a | n/a | 14.34 |
| 2025-10-22 | 446 | crop | 93.0 | 0.621 | 31.4 | n/a | n/a | 14.34 |
| 2025-10-22 | 449 | whole | 149.6 | 0.874 | 44.0 | n/a | n/a | 14.34 |
| 2025-11-12 | 504 | crop | 70.6 | 1.931 | 96.8 | 0.749 | 14.91 | 14.36 |
| 2025-11-12 | 505 | crop | 75.8 | 1.931 | 96.8 | 0.737 | 14.67 | 14.36 |
| 2025-11-12 | 507 | whole | 73.9 | 1.022 | 51.4 | 0.924 | 18.42 | 14.36 |
| 2025-11-12 | 518 | whole | 148.4 | 1.231 | 61.8 | 0.765 | 15.23 | 14.36 |
| 2025-11-12 | 531 | whole | 145.9 | 1.129 | 56.7 | 0.762 | 15.18 | 14.36 |
| 2026-10-15 | 540 | crop | 64.4 | 2.147 | 107.7 | 0.831 | 15.86 | 14.46 |
| 2026-10-15 | 555 | whole | 150.2 | 0.918 | 46.3 | 0.751 | 14.26 | 14.46 |
| 2026-10-15 | 577 | whole | 84.0 | 0.561 | 28.4 | 0.732 | 13.89 | 14.46 |
| 2026-10-22 | 617 | crop | 72.1 | 1.710 | 85.8 | 0.816 | 15.69 | 14.55 |
| 2026-10-22 | 623 | whole | 147.5 | 0.880 | 44.3 | 0.758 | 14.52 | 14.55 |
| 2026-10-22 | 651 | whole | 146.7 | 0.850 | 42.8 | 0.757 | 14.51 | 14.55 |

(All 24 cases in the validation extraction; the rest follow the same pattern.)

Plausibility:
- pt-ftir-104 reads 13.9-18.4 psia, i.e. ambient plus 0 to +1.5 psi (typically +0.1 to +1.5; case 507 +4.1). A sample cell at about ambient is plausible. [Medium]
- pt-em-cd-001 does NOT match the expectation "a little above the FTIR cell pressure": it reads 20-108 psia, far above the FTIR cell and above sheet P4 (60-145 psia) for the low-P3 cases (case 504: 96.8 vs P4 66.8). It is steady within a file (time series of 2025-11-12 case 504: 1.94-2.01 V over 260 s, so not a window artefact) and varies between cases independently of P3 (1.93 V at 70.6 psia P3, 1.02 V at 73.9 psia P3). It is highest at low P3 and about 0.9 V (about 44 psia) at P3 about 148, and its zero at ambient is consistent with a 50 psi/V absolute transducer (-0.4 psi mean). Either the sample venturi upstream side is pressurised (back-pressured or pumped; unknown to me) or the physical range or meaning of the channel differs from the inferred 0-500 psi / sample venturi upstream. [Open]
- Whole-file windows (no CropIntervals) include no-flow and transient periods, so their means are not steady values; the sample-line pressures from whole-file windows should be treated with care.

## Applying it to cases.csv (for T43)

The existing `p_venturi_up_pa` and `p_ftir_pa` equal raw_V * 6894.757 (verified: 2025-11-12 mean 8687 Pa corresponds to 1.26 V). Recompute with the rows of `configs/tdms_pressure_calibration.csv`; `p_venturi_up_pa`/`p_ftir_pa` should be rebuilt from raw volts, not scaled from the stored Pa.

## Open points

1. pt-em-cd-001: range (50 psi/V is logger-only) and the 20-108 psia values; question to the rig owner: is the sample-venturi upstream pressure expected to be 40-110 psia, and what is the transducer's range?
2. pt-ftir-104: range (20 psi/V logger-only), gauge or absolute, and why the unit label is `v` on 2025-11-12.
3. Validation covers 4 of 9 days with six cases each; 2020-2024 sheet tests have no LF TDMS here. Days 2025-09-30, 10-07, 10-29, 11-10 and 2026-10-19 have zero rows but were not window-validated (calibration zeros and gains are the same per channel; check the day's zero file if used).
4. `p_ambient`: sheet patm_inhg (adopted; matches the sheet's P3/P4 to 0.002 psi) versus logger 14.7.
