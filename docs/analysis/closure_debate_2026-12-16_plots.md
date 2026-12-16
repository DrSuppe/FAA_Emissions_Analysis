# Closure-step debate: figure set (T153 / D40), 2026-12-16

Script `docs/analysis/closure_debate_plots.py` (extends `scripts/plot_drift_timeseries.py`). Figures in `docs/figures/analysis/closure_debate/`. Inputs, all read-only: `emissions_cases.csv` (U3 run 2026-12-08_0f94eda), `data/processed/cases.csv`, Stage B `model_final.csv` (2026-12-13_stageb_e1_lowS). No TDMS read, no model run. This note is neutral: it says what each panel shows, not which explanation wins.

Conventions. x axis = one slot per test day (the record has multi-year gaps), black bar = per-day IQR with median tick, dots = cases (colour = fuel). m/p = measured over model-predicted at the sampling plane (CO2, O2 dry basis; H2O, CO, NOx wet; NOx = NO+NO2). Event lines: purple = injector config change (from `cases.csv` `config`; what each config number means is not defined in any file I read), brown = FTIR header 151 to 154 columns (2021-04-20, from ftir_report.md), olive = VN-VF venturi throat changes (0.240 to 0.250 in between 2021-09 and 2022-01, 0.250 to 0.242 in between 2022-07 and 2024-03, from `vn_vf_diameter_in`), red = 2025-09-30, orange = 2025-10-22 combustor HPW (cooling-water) venturi swapped 0.065 to 0.077 in (sheet note on that day), grey dotted = era boundaries 2022/2025/2026.

## The 2024 days (new in this view)
Four days, 2024-03-29, 04-04, 04-15, 04-19, all config 7, all test_type Ignition (sheet names `FAA_2024MMDD_PPIgnition`, LII-tagged), 97 cases. Fuel: 2024-03-29/04-04/04-15 are UNMAPPED (no fuel assigned in `cases.csv`), 2024-04-19 is HEFA. They carry NO FTIR emissions rows (`has_ftir`=0, no PRN linked, none in U3 or Stage B), so they appear in the metering panels only. ftir_report.md lists one PRN dated 2024-04-19 (header hash 93dfe1); it is not in the processed tables. 2025-09-18 is a single cold-flow case, also no FTIR. Days 2021-06-08 to 2022-04-25, 2022-08-29 and 2026-10-12 are likewise present with metering only.

## Figures and what each panel shows
**fig1_species_ratios.png** (per-species m/p over time with all event markers). A metering cause that moves the air-fuel ratio shifts all species coherently with the carbon-balance sign (CO2 down, O2 up, plus NOx and CO via the changed predicted state); an analyzer span cause moves CO2 (and O2) only, with H2O, CO and NOx following their own spans.
- (a) CO2 dry: 1.00-1.07 in 2020-22, 0.98 on 2025-09-30 and 10-07, 0.955-0.98 afterwards. The CO2 drop is already there on 2025-09-30, before the 10-29 date. Config 7 to 8 (2025-11-10) adds a further ~0.02.
- (b) O2 dry: 1.03-1.06 in 2020-22, 1.10-1.12 on 2025-09-30 to 10-22 and 2026-10 (Jet A), 1.04-1.09 on HEFA/2025-10-29/11-12 days. Large within-day spread on 2025-10-29, 11-12, 2026-10-19 reflects mixed setpoints, not noise (see fig3).
- (c) H2O wet: condensation-suspected points (x) sit on 2025-09-30, 10-07, 10-22 and some 2022-08-17; the 0.25 flag misses several of them (metering_report.md). Unflagged day medians range 0.66-1.10 with no clean step.
- (d) CO and (e) NOx (m/p of ppm against the Stage B model): CO ~0.4-1.1 in 2020-22 (model-limited), ~1.0 after; NOx 1.0-2.1 in 2020-22 and ~0.9-1.0 after (2025-10-29 and 2026-10-19 low days are non-nominal setpoints). NOx m/p moves from above 1 (2021-22) to at or below 1 (2025-26), CO does not step. These ratios depend on model skill, so only the step, not the level, is informative.

**fig2_closure_beta.png** (facility carbon balance, film-N2 share beta, film fraction). Metering cause: phi_cb/phi_met and beta step together with the air or fuel change; film fraction (a metering input) unchanged. Analyzer cause: beta (derived from CO2 and O2) steps while the sheet carbon balance does not. Shows: phi_cb/phi_met ~1.02-1.05 (2020-22, one 0.98-0.99 pair on 2021-04-21/05-12), ~1.00 on 2025-09-30 to 10-22 (!), 0.97 on 2025-10-29, 0.955-0.977 from 2025-11-10. beta (U3): 0.84-1.05 (2020-21), 0.93-0.97 (2022), 0.98-1.05 (09-30 to 10-22), 1.07-1.14 (from 10-29). In these U3 columns the step in phi_cb/phi_met and beta is at 2025-10-29, while CO2 and O2 m/p (fig1) already differ on 09-30; the T51 metering report finds the film-free phi_ex/phi_met step at 09-30 (0.945). Different metrics date the step differently. Film mass fraction is flat (0.47-0.49 film/air, T51).

**fig3_metering_side.png** (nominal setpoint only: p4 9-10.5 bar, T3 740-780 K, phi_total 0.45-0.55; mixed setpoints were first tried and swamp the day IQRs). Metering cause: a step at 2025-09-30 in air/p4, a fuel flow, or K_vent at an unchanged setpoint. Analyzer cause: all flat at fixed setpoint.
- (a,b) air/p4 and air*sqrt(T3)/p4: day medians 0.58-0.634 (2020-22, 2024) and 0.59-0.606 (2025-26); no step at 09-30 or 10-29 (post median ~0.598 against ~0.60-0.61 before, about 1 % lower, inside the day-to-day spread of +-4 %). Includes a rig-geometry term, so it cannot detect a change that moves air flow and p4 together.
- (c) K_vent = mdot_air*sqrt(T_line_up)/p_venturi_up: `p_venturi_up_pa` exists only from 2025-09-30 (tdms-derived; empty for all earlier days and for 2026-10-12), so there is NO pre-step baseline. Within 2025-26 K_vent varies 1.59-2.64 (x1e3) by day, step-like: 1.65 (09-30), 2.64 (10-07), 2.30 (10-22), 2.08 (10-29), 1.59-1.70 (11-10/12), 2.0-2.2 (2026-10). Not constant, but I do not know whether `mdot_air` is computed from this pressure or from another transducer, nor its units/gauge reference (median stored value ~7.3 kPa), so this panel cannot be read as a closed check.
- (d,e) main and pilot fuel flow at nominal setpoint: 0.0132-0.0149 and 0.0054-0.0064 kg/s, no step at 09-30; day-to-day scatter (+-5 %) is of the order of the suspected fuel error (~5 %), so a 5 % scale error would not be visible against setpoint-to-setpoint scatter. (The ratio fuel/(air*sheet phi) is a sheet constant per era, 0.0575/0.0590/0.0612 for the configs and fuel tables used, i.e. a convention, not a measurement; not plotted.)
- (f) T3: 755-770 K at nominal, no step at 09-30 (2022-08 is ~10 K higher).
- fig3b_fixed_setpoints.png: air/p4, main and pilot fuel per day at the most-visited config 7/8 setpoints; same reading, no step at 09-30.

**fig4_analyzer_side.png** (stored FTIR diagnostics: `snr_2500_mean`, `cell_t_c_mean`, `cell_p_atm_mean`, `bad_scans_mean`, `x_h2o_amb` in emissions_cases.csv). Single-beam (`sBeam @ 2500`) is NOT in the processed files; it exists only in the PRNs (values quoted in ftir_report.md: ~1.0 in 2021-04, 0.62-0.70 in 2021-05 to 2022, 0.48-0.49 on 2025-09-30 to 11-12, 0.37-0.42 in 2026-10). Analyzer cause: a diagnostic that steps at 09-30 (single-beam throughput, SNR, cell T/P). Metering cause: all flat across 09-30. Shows: cell T 191.4-192.0 C and cell P 0.99-1.01 atm flat through every era; SNR 550-580 (2020-21-04), ~390-440 (2021-05 to 2022), 330-337 (2025-09 to 11), 280-300 (2026-10): SNR declines in steps at 2021-05, at 2025-09-30 against 2022, and again by 2026-10, but its 2025-09-30 level equals 2025-11. Gradual single-beam loss (optics/source) is visible in the PRN numbers but does not map one-to-one onto the CO2 step (SNR changed more between 2021-04 and 2022 with no CO2 m/p step).

## Per-day table of key ratios (emission quantities from U3/Stage B; air/p4 over all points of the day, not only nominal)
| day | n cases | n with FTIR | test types | fuel | cfg | phi_cb/phi_met | beta | CO2 dry m/p | O2 dry m/p | H2O wet m/p | CO m/p | NOx m/p | air/p4 (all pts) | T3 K | SNR | cell T C |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2020-11-13 | 9 | 4 | Emissions/Ignition/Ramp | Jet A | 1 | 1.055 | 0.843 | 1.065 | 1.061 |  | 0.40 | 0.99 | 0.589 | 767 | 548 | 191.4 |
| 2021-04-01 | 14 | 8 | Emissions/Ignition/Ramp | Jet A | 2 | 1.042 | 0.881 | 1.056 | 1.030 | 1.023 | 0.61 | 1.06 | 0.611 | 742 | 569 | 191.6 |
| 2021-04-21 | 17 | 12 | Emissions/Ignition/Ramp | Jet A | 2 | 0.988 | 1.036 | 1.002 | 1.044 | 0.970 | 0.82 | 1.14 | 0.606 | 756 | 579 | 191.7 |
| 2021-05-12 | 15 | 10 | Emissions/Ignition/Ramp | Jet A | 2 | 0.983 | 1.052 | 0.998 | 1.037 | 0.931 | 0.94 | 1.36 | 0.628 | 756 | 434 | 191.7 |
| 2021-05-13 | 11 | 6 | Emissions/Ignition/Ramp | Jet A | 2 | 1.041 | 0.877 | 1.072 | 1.043 | 1.002 | 0.46 | 2.07 | 0.600 | 761 | 442 | 191.7 |
| 2021-06-08 | 11 | 0 | Cold-Flow/Ignition/PIV/Ramp | UNMAPPED | 2 |  |  |  |  |  |  |  | 0.752 | 664 |  |  |
| 2021-06-15 | 17 | 0 | Ignition/PIV/Ramp | UNMAPPED | 2 |  |  |  |  |  |  |  | 0.594 | 753 |  |  |
| 2021-07-30 | 20 | 0 | Ignition/PIV/Ramp | UNMAPPED | 2 |  |  |  |  |  |  |  | 0.586 | 753 |  |  |
| 2021-08-05 | 8 | 0 | Ignition/PIV/Ramp | UNMAPPED | 2 |  |  |  |  |  |  |  | 0.693 | 715 |  |  |
| 2021-08-26 | 15 | 0 | Ignition/PLIF/Ramp | UNMAPPED | 2 |  |  |  |  |  |  |  | 0.595 | 755 |  |  |
| 2021-09-13 | 10 | 0 | Ignition/PIV/Ramp | UNMAPPED | 2 |  |  |  |  |  |  |  | 0.600 | 759 |  |  |
| 2022-01-14 | 8 | 0 | Ignition/PLIF/Ramp | UNMAPPED | 2 |  |  |  |  |  |  |  | 0.703 | 691 |  |  |
| 2022-01-19 | 13 | 0 | Ignition/PLIF/Ramp | UNMAPPED | 2 |  |  |  |  |  |  |  | 0.617 | 743 |  |  |
| 2022-02-11 | 20 | 0 | Ignition/PIV/PLIF/Ramp | UNMAPPED | 2 |  |  |  |  |  |  |  | 0.592 | 754 |  |  |
| 2022-03-15 | 17 | 0 | Ignition/PIV/PLIF/Ramp | UNMAPPED | 6 |  |  |  |  |  |  |  | 0.583 | 747 |  |  |
| 2022-04-25 | 17 | 0 | Ignition/Mie/PIV/Ramp | UNMAPPED | 6 |  |  |  |  |  |  |  | 0.601 | 758 |  |  |
| 2022-06-28 | 16 | 11 | Emissions/Ignition/Ramp | Jet A | 3 | 1.019 | 0.945 | 1.024 | 1.045 | 0.807 | 1.07 | 1.12 | 0.598 | 757 | 389 | 191.8 |
| 2022-07-01 | 13 | 8 | Emissions/Ignition/Ramp | Jet A | 3 | 1.023 | 0.933 | 1.026 | 1.062 | 0.719 | 0.89 | 1.28 | 0.618 | 753 | 398 | 191.7 |
| 2022-07-06 | 10 | 5 | Emissions/Ignition/Ramp | Jet A | 4 | 1.018 | 0.946 | 1.020 | 1.052 | 0.711 | 0.68 | 1.46 | 0.646 | 783 | 402 | 191.7 |
| 2022-08-05 | 18 | 12 | Emissions/Ignition/Ramp | GS190 | 5 | 1.017 | 0.951 | 1.003 | 1.045 | 0.759 | 0.71 | 1.54 | 0.617 | 769 | 390 | 192.0 |
| 2022-08-12 | 11 | 5 | Emissions/Ignition/Ramp | GS190 | 5 | 1.024 | 0.931 | 1.012 | 1.044 | 0.907 | 0.49 | 1.24 | 0.623 | 760 | 401 | 191.9 |
| 2022-08-16 | 14 | 8 | Emissions/Ignition/Ramp | GS190 | 5 | 1.009 | 0.974 | 1.009 | 1.035 | 0.970 | 0.64 | 1.25 | 0.617 | 756 | 409 | 192.0 |
| 2022-08-17 | 11 | 5 | Emissions/Ignition/Ramp | GS190 | 5 | 1.021 | 0.938 | 1.004 | 1.036 | 0.838 | 0.63 | 1.49 | 0.636 | 762 | 381 | 191.8 |
| 2022-08-29 | 8 | 0 | Ignition/PLIF/Ramp | UNMAPPED | 5 |  |  |  |  |  |  |  | 0.709 | 699 |  |  |
| 2024-03-29 | 14 | 0 | Ignition/LII/Ramp | UNMAPPED | 7 |  |  |  |  |  |  |  | 0.710 | 619 |  |  |
| 2024-04-04 | 32 | 0 | Ignition/LII/Ramp | UNMAPPED | 7 |  |  |  |  |  |  |  | 0.603 | 719 |  |  |
| 2024-04-15 | 32 | 0 | Ignition/LII/Ramp | UNMAPPED | 7 |  |  |  |  |  |  |  | 0.581 | 760 |  |  |
| 2024-04-19 | 19 | 0 | Ignition/LII/Ramp | HEFA | 7 |  |  |  |  |  |  |  | 0.615 | 764 |  |  |
| 2025-09-18 | 1 | 0 | Cold-Flow | UNMAPPED | 7 |  |  |  |  |  |  |  | 0.102 | 299 |  |  |
| 2025-09-30 | 11 | 5 | Emissions/Ignition/Ramp | Jet A | 7 | 1.005 | 0.984 | 0.980 | 1.108 |  | 1.16 | 0.96 | 0.612 | 752 | 336 | 191.7 |
| 2025-10-07 | 10 | 5 | Emissions/Ignition/Ramp | Jet A | 7 | 0.986 | 1.045 | 0.977 | 1.124 | 0.662 | 0.94 | 1.07 | 0.593 | 756 | 329 | 191.7 |
| 2025-10-22 | 17 | 10 | Emissions/Ignition/Ramp | Jet A | 7 | 1.003 | 0.992 | 0.983 | 1.096 |  | 1.11 | 0.88 | 0.612 | 762 | 333 | 191.6 |
| 2025-10-29 | 22 | 13 | Emissions/Ignition/LII/Ramp | Jet A | 7 | 0.969 | 1.098 | 1.024 | 1.039 | 0.893 | 0.23 | 0.37 | 0.789 | 685 | 337 | 191.7 |
| 2025-11-10 | 22 | 15 | Emissions/Ignition/Ramp | HEFA | 8 | 0.956 | 1.139 | 0.955 | 1.088 | 1.099 | 0.98 | 0.94 | 0.603 | 759 | 337 | 191.8 |
| 2025-11-12 | 31 | 24 | Emissions/Ignition/Ramp | HEFA | 8 | 0.977 | 1.074 | 0.979 | 1.051 | 0.977 | 0.85 | 0.82 | 0.608 | 757 | 333 | 191.8 |
| 2026-10-12 | 5 | 0 | Ignition/Ramp | Jet A | 8 |  |  |  |  |  |  |  | 0.872 | 624 |  |  |
| 2026-10-15 | 44 | 34 | Emissions/Ignition/LII/Ramp | Jet A | 8 | 0.974 | 1.081 | 0.976 | 1.127 | 0.784 | 1.11 | 0.99 | 0.592 | 756 | 282 | 191.8 |
| 2026-10-19 | 33 | 27 | Emissions/Ignition/Ramp | HEFA | 8 | 0.963 | 1.120 | 0.955 | 1.080 | 0.926 | 0.88 | 0.72 | 0.596 | 736 | 301 | 191.7 |
| 2026-10-22 | 41 | 35 | Emissions/Ignition/Ramp | Jet A | 8 | 0.962 | 1.121 | 0.965 | 1.125 | 0.810 | 1.10 | 0.96 | 0.598 | 758 | 298 | 191.8 |

## Nominal-setpoint metering table (p4 9-10.5 bar, T3 740-780 K, phi_total 0.45-0.55; all days with such points, incl. 2024)
| day | n | cfg | air kg/s | air/p4 | air*sqrtT3/p4 | K_vent x1e3 | main fuel kg/s | pilot fuel kg/s | T3 K | p4 bar |
|---|---|---|---|---|---|---|---|---|---|---|
| 2020-11-13 | 1 | 1 | 0.585 | 0.572 | 15.83 |  | 0.0149 | 0.0064 | 767 | 10.24 |
| 2021-04-01 | 4 | 2 | 0.587 | 0.594 | 16.30 |  | 0.0135 | 0.0060 | 754 | 9.88 |
| 2021-04-21 | 4 | 2 | 0.586 | 0.602 | 16.62 |  | 0.0132 | 0.0057 | 760 | 9.74 |
| 2021-05-12 | 3 | 2 | 0.587 | 0.633 | 17.41 |  | 0.0133 | 0.0056 | 755 | 9.27 |
| 2021-06-15 | 2 | 2 | 0.582 | 0.584 | 16.06 |  | 0.0128 | 0.0054 | 755 | 9.97 |
| 2021-07-30 | 2 | 2 | 0.584 | 0.597 | 16.41 |  | 0.0127 | 0.0055 | 757 | 9.79 |
| 2021-08-26 | 4 | 2 | 0.586 | 0.602 | 16.56 |  | 0.0131 | 0.0055 | 756 | 9.73 |
| 2022-06-28 | 3 | 3 | 0.586 | 0.598 | 16.43 |  | 0.0141 | 0.0062 | 756 | 9.79 |
| 2022-07-01 | 3 | 3 | 0.586 | 0.618 | 17.03 |  | 0.0132 | 0.0057 | 755 | 9.51 |
| 2022-08-05 | 4 | 5 | 0.586 | 0.616 | 17.09 |  | 0.0136 | 0.0059 | 769 | 9.51 |
| 2022-08-12 | 5 | 5 | 0.587 | 0.619 | 17.17 |  | 0.0144 | 0.0061 | 767 | 9.47 |
| 2022-08-16 | 2 | 5 | 0.587 | 0.616 | 17.06 |  | 0.0136 | 0.0059 | 768 | 9.53 |
| 2022-08-29 | 2 | 5 | 0.585 | 0.622 | 17.13 |  | 0.0143 | 0.0062 | 758 | 9.41 |
| 2024-04-04 | 3 | 7 | 0.590 | 0.593 | 16.31 |  | 0.0144 | 0.0062 | 756 | 9.94 |
| 2024-04-15 | 4 | 7 | 0.587 | 0.581 | 16.01 |  | 0.0136 | 0.0059 | 759 | 10.10 |
| 2024-04-19 | 3 | 7 | 0.587 | 0.609 | 16.83 |  | 0.0139 | 0.0060 | 765 | 9.65 |
| 2025-09-30 | 5 | 7 | 0.603 | 0.598 | 16.49 | 1.65 | 0.0142 | 0.0060 | 756 | 10.02 |
| 2025-10-07 | 5 | 7 | 0.577 | 0.590 | 16.25 | 2.64 | 0.0140 | 0.0063 | 757 | 9.77 |
| 2025-10-22 | 8 | 7 | 0.603 | 0.606 | 16.73 | 2.30 | 0.0144 | 0.0060 | 764 | 9.93 |
| 2025-10-29 | 6 | 7 | 0.591 | 0.600 | 16.56 | 2.08 | 0.0142 | 0.0060 | 763 | 9.85 |
| 2025-11-10 | 13 | 8 | 0.590 | 0.601 | 16.56 | 1.59 | 0.0143 | 0.0060 | 759 | 9.80 |
| 2025-11-12 | 3 | 8 | 0.588 | 0.600 | 16.53 | 1.70 | 0.0137 | 0.0060 | 757 | 9.85 |
| 2026-10-15 | 27 | 8 | 0.588 | 0.592 | 16.30 | 2.04 | 0.0142 | 0.0059 | 759 | 9.97 |
| 2026-10-19 | 12 | 8 | 0.592 | 0.593 | 16.27 | 2.20 | 0.0138 | 0.0061 | 757 | 10.00 |
| 2026-10-22 | 34 | 8 | 0.589 | 0.598 | 16.46 | 2.05 | 0.0142 | 0.0061 | 758 | 9.85 |

CSV: `docs/analysis/closure_debate_2026-12-16_tables.csv`, `..._nominal_setpoint.csv`.

## Neutral summary
- Config changes: 1>2 (2021-04), 2>6 (2022-03), 6>3 (2022-06), 3>4, 4>5 (2022-07/08), 5>7 (2024-03), 7>8 (2025-11-10). The 2025-09-30 step onset in CO2/O2 and phi_ex has NO config change; config 7 spans 2024-03 to 2025-10-29. The config 7>8 change on 2025-11-10 coincides with a second, smaller shift in CO2, beta, phi_cb/phi_met.
- On the metering side, stored quantities at the nominal setpoint (air/p4, fuel flows, T3) show no step at 2025-09-30. They are limited: they sit downstream of the same transducers, and setpoint-to-setpoint scatter (+-4-5 %) is comparable to the effect size. The one hardware change in the record on the metering side is the HPW cooling-water venturi (2025-10-22), which is not a gas-path flow and does not coincide with the step. The air-venturi pressure column has no pre-09-30 baseline.
- On the analyzer side, cell T/P are flat; SNR and single-beam fall in steps over the campaign, with no PRN header change after 2021-04-20. Nothing stored identifies a probe or span-gas event; the 2024 days have no emission data, so the 2024 to 2025 transition cannot be seen on the analyzer side, and the 2022 to 2025 gap has no emissions days at all.
- Discriminating data are missing from the processed record: raw air-venturi transducer and scaling history, coriolis zero checks, calibration-gas log, single-beam per scan. Items that would discriminate are those listed in metering_report.md section 5 (gravimetric fuel, probe-tip span gas).
