# Abstract number check (writer B, 2026-12-08)

Data: `data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv` (262 cases, U3 run 0f94eda) joined on
`case` to `data/processed/cases.csv` for `t_fuel_avg_k`, `t3_k`, `p4_pa` (the U3 CSV has no `t_fuel_avg_k`
column; 5 Jet A cases, 5-8 and 641, have no fuel temperature and are dropped from T-based fits).
Level = nearest of 366/478/589 K within 30 K. EI on the carbon-balance basis (`ei_*_g_kg`), phi = `phi_metered`.

M0 (operating-point subset). P4 is 9.1-10.3 bar for almost every pilot-and-main case, but 16 pilot-and-main
cases sit at 4.8-20 bar and ALL 38 pilot-only cases sit at 4.8-5.7 bar (T3 600-732 K). The pilot-and-main
claims are therefore evaluated on the "1 MPa" subset P4 8.5-11 bar (n = 203, P4 9.06-10.27 bar, T3 758 +/- 7 K).
All-P4 values are given in brackets where they differ.

| # | Abstract says | Data say | Holds? | Method |
|---|---|---|---|---|
| 0 | "166 steady state points" | 262 cases reduced (21 days); 238 without drift flag; 153 without drift and short-window flags. 166 is the number of cases in the legacy PerTest reduction used for the machine-precision validation | No (166 is the legacy validation subset, not the data set) | counts of `emissions_cases.csv` rows and flag columns; README validation table (PerTest n = 166) |
| 1 | NOx EI "+ about 5 g/kg for each 0.1 step in phi" | pooled 5.54 +/- 0.21 g/kg per 0.1 (n = 146; all-P4 5.61 +/- 0.37, n = 162); per fuel Jet A 5.74 +/- 0.28, HEFA 6.14 +/- 0.29, GS190 4.63 +/- 0.53; per fuel x level 4.24-6.63 | Yes (about 5.5) | pilot-and-main, OLS EI_NOx ~ phi within each fuel x level; per-fuel and pooled: common slope with separate intercepts per (fuel, level); SE from the residual variance |
| 2 | "strongest indicator for NOx is the air temperature and equivalence ratio" | standardised coefficients in ln EI_NOx ~ phi + T3 + T_fuel + P4: 0.18, 0.06, 0.16, 0.01 (R2 0.80, n = 203); T3 std is only 7 K in this subset | Not supported for air temperature (barely varied); phi and fuel temperature are the strong levers | OLS on z-scored predictors, pilot-and-main 1 MPa subset |
| 3 | NOx EI "+0.02 g/kg per degree C at matched phi" | Jet A 0.040 +/- 0.002 g/kg/K (n = 90, 298-584 K); HEFA 0.024 +/- 0.006 (n = 20); GS190 0.016 +/- 0.005 (n = 3); pooled with fuel intercepts 0.036 +/- 0.002 (n = 113) [all-P4: Jet A 0.042, pooled 0.038] | Partly: holds for HEFA and GS190; Jet A is twice the stated value | pilot-and-main, abs(phi - 0.49) <= 0.02, OLS EI_NOx ~ T_fuel per fuel; adding phi as covariate changes Jet A to 0.0398 |
| 4 | CO EI "about 14 % per 100 C" (falling) | matched band: Jet A -19.6 %, HEFA -17.9 %, GS190 -15.3 % (n = 3), pooled -19.1 % per 100 K (SE 2.6 log-points); all pilot-and-main 1 MPa with phi + fuel covariates -16.4 %, adding T3 and P4 -14.9 % | Roughly (direction yes; 15-20 % depending on the control set) | OLS ln EI_CO ~ T_fuel (matched band, per fuel; pooled with fuel intercepts); multivariate OLS on all 203 cases; % = 100 (exp(100 b) - 1) |
| 5 | "combustion efficiency of 99.8 % and higher for all cases" | min 98.84 % (Jet A case 229, phi 0.37); share >= 99.8 %: 68 % of all 262 cases, 80 % of pilot-and-main 1 MPa, 0 % of pilot-only (median 99.54 %, min 99.36 %); 99.6 % of all cases >= 99.0 %, 88 % >= 99.5 %; every pilot-and-main case at phi <= 0.41 is below 99.8 % | No | `eta_b_pct` min and shares, by mode |
| 6 | "lower CO EI for the paraffinic fuels" | matched level and phi bin (0.04): GS190/Jet A median ratio 0.83, lower in 11 of 14 bins; HEFA/Jet A 1.30, lower in 1 of 12 bins; HEFA/GS190 1.77 | Partly: true for GS190, false for HEFA-SPK (HEFA carbon-closure residue F6 and H/C open D7 as caveats) | medians of EI_CO per (level, phi bin, fuel), pilot-and-main 1 MPa; ratio per bin, median over bins; regression with T3, P4 gives the same order (HEFA intercept highest) |
| 7 | "fuel temperature varied from approximately 290 K to 590 K"; "phi 0.26 to 0.61" | t_fuel_avg 291-596 K; phi_metered 0.265-0.613 (0.265 is pilot-only; pilot-and-main 0.33-0.61) | Yes | min/max |
| 8 | "operating at 1 MPa" | pilot-and-main median P4 9.8 bar; pilot-only 4.8-5.7 bar; 16 pilot-and-main cases at other pressures (to 20 bar) | Partly (pilot-only is at about 0.5 MPa) | P4 from cases.csv by mode |

## Table B: pilot-and-main medians per fuel and level (1 MPa subset)

| fuel | level K | n | EI NOx g/kg | EI CO g/kg | EI UHC g/kg | median phi |
|---|---|---|---|---|---|---|
| GS190 | 366 | 7 | 14.38 | 5.85 | 0.04 | 0.45 |
| GS190 | 478 | 7 | 17.31 | 4.33 | 0.03 | 0.45 |
| GS190 | 589 | 8 | 18.46 | 3.30 | 0.03 | 0.46 |
| HEFA | 366 | 13 | 14.98 | 3.15 | 0.05 | 0.51 |
| HEFA | 478 | 12 | 18.80 | 2.82 | 0.05 | 0.50 |
| HEFA | 589 | 6 | 12.46 | 8.55 | 0.07 | 0.45 |
| Jet A | 366 | 52 | 14.44 | 3.03 | 0.08 | 0.50 |
| Jet A | 478 | 27 | 19.43 | 2.47 | 0.03 | 0.50 |
| Jet A | 589 | 14 | 17.20 | 5.38 | 0.05 | 0.44 |

Level medians mix phi (the 589 K level is leaner for HEFA and Jet A), so the trends in the text come from the
matched band and the fits, not from this table.

## Table C: pilot-only (all cases; P4 4.8-5.7 bar, T3 600-732 K, phi 0.26-0.31, configs 7 and 8)

| fuel | n | median EI NOx | NOx slope per 100 K | median EI CO | CO slope per 100 K | median EI UHC |
|---|---|---|---|---|---|---|
| Jet A | 16 | 5.54 | +0.61 +/- 0.26 | 14.60 | -0.90 +/- 2.56 | 0.08 |
| HEFA | 22 | 4.27 | +0.44 +/- 0.14 | 21.16 | -2.57 +/- 1.26 | 0.15 |

Measured NO2/NOx (ppm, wet, median): pilot-and-main 0.083 (0.084 in the 1 MPa subset), pilot-only 0.347.
T3 co-varies within the pilot-only set; the slopes are not separated from T3.

## Script (run with `python3 script.py one` for the 1 MPa subset, without argument for all P4)

The analysis script was `/tmp/wb/an.py` (not committed; writer B may not write outside `docs/paper_ideal/`).
Its core: join as above; `lev` as above; OLS slopes with SE = sqrt(s^2 (X'X)^-1); common-slope fits via
one-hot intercepts per group; standardised regression on z-scores; CO ordering by medians in (level,
round(phi/0.04)*0.04, fuel) cells.
