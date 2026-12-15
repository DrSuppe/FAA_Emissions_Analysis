# WP4: can combustion instability explain part of the fuel-temperature NOx trend? (reviewer r4, insight 4)

Verdict: **not testable with data on disk.** No channel in the stand or HF logs is fast enough to carry the 825 Hz mode. The only pressure signal is 100 Hz P4/P3, and its scatter is a flat noise floor that does not change with fuel temperature. Nothing here supports or rules out the instability confound. Files: `instability_covariate.py` (extraction, copies each LF file to /tmp, read-only on crank), `instability_regression.py`, `instability_proxy_table.csv`, `instability_proxy.png`.

## 1. What data exist
- Hodge et al. 2025, J. Propulsion and Power 41(1):53-63, doi:10.2514/1.B39592 (Hodge 2024 AIAA SciTech 2024-1241 is the conference version). Library entry `docs/literature/comrad_library.md` (row hodge2025jpp), source page ascent.aero [Verified as an abstract-level source, full paper not in references/]: "Self-excited 825 Hz longitudinal instability at ambient fuel temperature; low Tfuel gives unburnt fuel accumulation and strong heat-release response, higher Tfuel (faster evaporation) attenuates it." `docs/literature/comrad_flowfield_inputs.md` also records "825 Hz-unstable cases" at 1.0 MPa, 760 K. Dynamic pressure was a plenum Kulite [library row, details not on the page seen]. That high-rate record is Hodge's own and is not in this campaign's TDMS tree.
- cases.csv has `lf_file`, `hf_file`, `tdms_window`, `tdms_status`, `p_venturi_up_pa(_std)`, `p_ftir_pa(_std)`, `t_line_*`; `p4_psia` is a window mean. `hf_file` is filled for 35 cases only (2026-10-19: 1, 2026-10-22: 34).
- **LF TDMS** (`/Volumes/crank/data/FAA-HFC/<day>/LF/`): 174 channels at **100 Hz** (group name "Data (100.000000 Hz)"), Nyquist 50 Hz. P3 = pt-ta-001, P4 = pt-ta-002 (UNIK5000, 0-1000 psia = 0-10 V, 100 psi/V; findings F11).
- **HF TDMS** (`<day>/HF/`, 2025-10-22 and 2026-10-12/15/19/22): group "Data (2500000 Hz)", **8 digital channels only** (kl-cmd-01, hf-sync, v411-strobe, v411-ready, 2512-strobe/ready, 2512-north-strobe/ready), i.e. laser and camera triggers for PLIF. No pressure. Checked on the 2026-10-22 1704-30 file (case 633) [Verified: channel list read]. Other days' HF files were not opened (crank is slow); they use the same naming, so a pressure channel there is [Low] likely.
- The kHz-rate data that would carry the instability (Kulite or PCB in the plenum or chamber, the `OHCL`/`SCOPE` folders are camera and scope PLIF data) was not found. [Medium: I did not search every day's folders.]

## 2. What the 100 Hz channel shows
Cases: Jet A, pilot_and_main, phi_metered 0.47-0.51, T_fuel known, days 2026-10-15, 2026-10-22, 2025-10-29 (n = 67, 304-574 K). The 366/478 K levels are covered by 2026 days; **589 K is not**: the hottest 2026 case is 549 K, 2025-10-29 reaches 574 K, 2022 days have no TDMS. Per case: std of P4 about a linear trend over the whole file minus the first 5 s (F2: the file is the window), plus a 10-50 Hz Welch band RMS and the peak frequency.
- 10-50 Hz band RMS of P4: 0.354-0.375 psi on all 2026 cases, no trend with T_fuel. P3 (pt-ta-001) gives the same std to 0.01 psi (0.45-0.47 psi). Same value on two independent transducers and across a 245 K fuel-temperature range is the signature of acquisition noise (0.04 % of range), not combustor pressure [Medium: reasoned, no spec sheet for the DAQ].
- Median std: 0.46 psi on 2026-10-15 and 2026-10-22; 0.59 psi on 2025-10-29. A few cases are higher (case 557 0.74, 471 0.81): longer files or steps in the mean, not oscillation [Low].
- Welch peak frequency scatters between 5 and 49 Hz case by case, with no consistent line.
- 825 Hz aliases to 25 Hz at 100 Hz sampling if the channel has no anti-alias filter; there is no excess at 25 Hz in the peak table, but this is also uninformative because the transducer and conditioning bandwidth is unknown [Low].

## 3. Regression (EI_NOx g/kg, `ei_nox_g_kg`, A = std of P4)
| subset | model | n | slope on T (g/kg/K) | coefficient on A (g/kg per psi) | R2 |
|---|---|---|---|---|---|
| 2026 days | T only | 61 | 0.0461 +- 0.0011 | - | 0.965 |
| 2026 days | A only | 61 | - | -11.2 +- 11.2 | 0.016 |
| 2026 days | T + A | 61 | 0.0460 +- 0.0012 | -0.9 +- 2.2 | 0.965 |
| all 3 days | T only | 67 | 0.0425 +- 0.0016 | - | 0.915 |
| all 3 days | T + A | 67 | 0.0441 +- 0.0014 | -9.1 +- 1.8 | 0.940 |
Correlation of A with T_fuel: -0.12 (2026), +0.22 (all). So A is not collinear with fuel temperature, and the 2026 T slope does not move when A is added (0.0461 to 0.0460). The significant A term in the 3-day fit comes from the 2025-10-29 day (A about 0.59, and drifting cases) and has the wrong sign for an "unstable means more NOx" story; it is a day offset, not a signal [Medium]. Standard errors are OLS and treat the repeated cases at one setpoint as independent, so they are optimistic. No physical interpretation of A as p'rms is warranted.

## 4. What this means
- The data cannot test the confound: with a noise-floor A, the T coefficient being unchanged says only that this noise is unrelated to NOx. If cold cases did oscillate at 825 Hz, the 100 Hz record would not show it.
- Needed measurement: dynamic pressure at >= 5 kHz (ideally 20-50 kHz, 825 Hz plus harmonics), PCB or Kulite in the plenum or chamber wall, logged per case at the same setpoints (Jet A, 0.47-0.51, 304-589 K), time-aligned with the emissions window. Hodge's own records exist for his conditions; Hodge's group could supply p'rms vs T_fuel at 1.0 MPa, which would give the covariate without a new campaign, provided the same fuel temperatures and phi were run [Guess: depends on his run matrix].
- Indirect hints on this record: NOx is smooth and monotonic in T_fuel (R2 0.965, rmse 0.65 g/kg over 304-549 K) with no step. A switch-off of an instability would more likely appear as a step at some temperature [Low, reasoned: instability onset/offset is typically abrupt, but not a measurement].

## 5. One sentence for the paper
"We could not check whether the fuel-temperature trend is partly a combustion-dynamics effect, because the stand pressure channels are logged at 100 Hz and no high-rate pressure was recorded for these cases, so the 825 Hz instability reported for this injector by Hodge et al. (2025) at low fuel temperature cannot be excluded as a contributor." (Hodge citation: JPP 41(1):53-63, in the bib.)
