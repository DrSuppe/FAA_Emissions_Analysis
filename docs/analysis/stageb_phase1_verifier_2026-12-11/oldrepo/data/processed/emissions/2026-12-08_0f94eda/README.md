# Emissions reduction 2026-12-08_0f94eda

Code hash (git describe --always --dirty): 0f94eda.
262 cases reduced, 0 skipped (PRN not found).

Water rule: water.mode = legacy; 4 cases flagged water_condensing, 4 of them corrected by the legacy re-wetting (waterCorrection.m port), 0 left uncorrected. Reported EI basis: dry facility air (x_H2O,amb = 0); *_humid columns are a sensitivity.

Equivalence ratio: phi_metered = (m_fuel / m_air) / FAR_st(H/C) is the reported phi; the sheet phi_total is echoed as phi_total_sheet. beta_n2 uses all exhaust carbon (CO2 + CO + UHC); beta_n2_co2only is the CO2-only value.

## phi_total (sheet) over phi_metered, per era

                                 n  median_phi_sheet_over_metered  median_phi_metered
era                                                                                  
2020-21                         40                       1.025383            0.432082
2022 to 2025-10 (Jet A, GS190)  87                       0.999861            0.475473
HEFA days                       66                       0.939654            0.469651
Jet A 2026                      69                       0.963194            0.505846

## EI_metered / EI_cb (identical for every species by construction; shown for NOx)

       count      mean       std       min       10%       50%       90%       max
fuel                                                                              
GS190   30.0  1.007648  0.012234  0.986873  0.990126  1.005566  1.023464  1.037507
HEFA    66.0  0.957427  0.012026  0.941906  0.945838  0.953967  0.975326  1.000696
Jet A  165.0  0.980417  0.028952  0.876204  0.952353  0.972886  1.017120  1.070850

## Per day: median beta_n2, EI_metered/EI_cb, sheet carbon balance

                   n  median_beta_n2  median_ei_metered_over_cb  median_sheet_carbon_balance_pct
test_date  fuel                                                                                 
2020-11-13 Jet A   4        0.843313                   1.044772                       106.727390
2021-04-01 Jet A   8        0.881265                   1.031004                       105.993603
2021-04-21 Jet A  12        1.036312                   0.977382                       100.677260
2021-05-12 Jet A  10        1.052422                   0.972812                       100.126498
2021-05-13 Jet A   6        0.877333                   1.030226                       105.983989
2022-06-28 Jet A  11        0.945097                   1.008588                       101.867460
2022-07-01 Jet A   8        0.933318                   1.011775                       102.247531
2022-07-06 Jet A   5        0.946477                   1.007830                       101.792288
2022-08-05 GS190  12        0.950941                   1.005173                       101.431708
2022-08-12 GS190   5        0.930781                   1.014395                       102.089845
2022-08-16 GS190   8        0.973777                   0.999407                       100.247481
2022-08-17 GS190   5        0.937542                   1.010296                       101.843955
2025-09-30 Jet A   5        0.983821                   0.996661                       100.511660
2025-10-07 Jet A   5        1.045346                   0.977614                        98.617784
2025-10-22 Jet A  10        0.992299                   0.992460                       100.363919
2025-10-29 Jet A  13        1.097887                   0.960435                        97.028044
2025-11-10 HEFA   15        1.139485                   0.948812                        95.533027
2025-11-12 HEFA   24        1.073897                   0.966054                        97.526686
2026-10-15 Jet A  34        1.081005                   0.965771                        99.327951
2026-10-19 HEFA   27        1.119765                   0.950137                        96.120963
2026-10-22 Jet A  35        1.121343                   0.953950                        98.095347

## beta_n2 per fuel

       count      mean       std       min       10%       50%       90%       max
fuel                                                                              
GS190   30.0  0.947067  0.034268  0.863982  0.903972  0.949005  0.996490  1.004216
HEFA    66.0  1.101953  0.045195  0.950275  1.035949  1.105825  1.148815  1.159950
Jet A  165.0  1.033796  0.090495  0.773327  0.912795  1.055522  1.124902  1.374247

## Window check items (beta_n2 more than 0.2 from its day median)

 case  test_date  beta_n2      dev
457.0 2025-10-22 1.374247 0.381948

## Flags (counts)

water_condensing         4
drift_flag              24
snr_low                 14
bad_scans              101
short_window            87
carbon_closure_out      15
fuel_unmapped            0
line_test_candidate     39
sheet_has_ei           256
window_inverted          3

## Steadiness

steadiness.png shows the histograms of |relative trend| for CO2 and NOx against the drift thresholds; the table gives the same numbers.

       co2_trend_rel  nox_trend_rel  co_trend_rel
count     262.000000     262.000000    262.000000
mean        0.007129       0.012002      0.028687
std         0.009328       0.015825      0.043133
min         0.000034       0.000019      0.000008
25%         0.001985       0.002641      0.007721
50%         0.004696       0.006240      0.016211
75%         0.008683       0.013776      0.030458
max         0.082022       0.106014      0.299837

## Validation

reference                  column   n  max_rel_err worst_case  tolerance
    sheet             co2_pct_wet 256 6.508422e-03        8.0   0.050000
    sheet              o2_pct_wet 256 6.508422e-03        8.0   0.050000
    sheet             h2o_pct_wet 256 1.137010e-01        5.0   0.050000
    sheet              co_ppm_wet 256 6.508422e-03        8.0   0.050000
    sheet              no_ppm_wet 256 6.508422e-03        8.0   0.050000
    sheet             no2_ppm_wet 256 6.508422e-03        8.0   0.050000
    sheet             uhc_ppm_wet 256 6.508422e-03        8.0   0.050000
    sheet              ei_co_g_kg 256 1.842548e-02       39.0   0.050000
    sheet              ei_no_g_kg 215 1.835899e-02      655.0   0.050000
    sheet             ei_no2_g_kg 215 1.835899e-02      655.0   0.050000
    sheet             ei_nox_g_kg 256 6.537298e-02        7.0   0.050000
    sheet             ei_uhc_g_kg 256 1.842548e-02       39.0   0.050000
    sheet               eta_b_pct 256 2.946116e-04       45.0   0.050000
  PerTest             co2_pct_wet 166 4.052527e-16      495.0   0.000001
  PerTest         co2_pct_wet_std 166 3.129825e-16      230.0   0.000001
  PerTest              o2_pct_wet 166 5.201644e-16      484.0   0.000001
  PerTest          o2_pct_wet_std 166 3.978793e-16       17.0   0.000001
  PerTest             h2o_pct_wet 166 4.688690e-16       37.0   0.000001
  PerTest         h2o_pct_wet_std 166 3.428511e-16       50.0   0.000001
  PerTest              co_ppm_wet 166 4.964803e-16      427.0   0.000001
  PerTest          co_ppm_wet_std 166 3.435186e-16      509.0   0.000001
  PerTest              no_ppm_wet 166 4.161622e-16      480.0   0.000001
  PerTest          no_ppm_wet_std 166 3.398816e-16       34.0   0.000001
  PerTest             no2_ppm_wet 166 4.432525e-16      232.0   0.000001
  PerTest         no2_ppm_wet_std 166 3.641348e-16      430.0   0.000001
  PerTest             nox_ppm_wet 166 4.392193e-16      507.0   0.000001
  PerTest         nox_ppm_wet_std 166 3.934017e-16       19.0   0.000001
  PerTest             uhc_ppm_wet 166 2.622204e-15       37.0   0.000001
  PerTest         uhc_ppm_wet_std 166 3.661214e-16      449.0   0.000001
  PerTest            ch4_ppm_mean 166 4.971770e-16      491.0   0.000001
  PerTest           c2h6_ppm_mean 166 2.880362e-15       34.0   0.000001
  PerTest           c2h4_ppm_mean 166 4.863287e-16      275.0   0.000001
  PerTest           c2h2_ppm_mean 166 4.134247e-15      497.0   0.000001
  PerTest           c3h6_ppm_mean 166 9.320446e-15      499.0   0.000001
  PerTest         diesel_ppm_mean 166 9.574667e-16      514.0   0.000001
  PerTest           ch2o_ppm_mean 166 1.819677e-14      273.0   0.000001
  PerTest            n2o_ppm_mean 166 3.879793e-16      441.0   0.000001
  PerTest            nh3_ppm_mean 166 3.456537e-15      439.0   0.000001
  PerTest              ei_co_g_kg 166 9.384273e-16      230.0   0.000001
  PerTest          ei_co_g_kg_std 166 7.313392e-16      484.0   0.000001
  PerTest              ei_no_g_kg 166 6.549306e-16      480.0   0.000001
  PerTest          ei_no_g_kg_std 166 9.628045e-16      230.0   0.000001
  PerTest             ei_no2_g_kg 166 8.252886e-16      230.0   0.000001
  PerTest         ei_no2_g_kg_std 166 7.520565e-16      230.0   0.000001
  PerTest             ei_nox_g_kg 166 7.433070e-16      474.0   0.000001
  PerTest         ei_nox_g_kg_std 166 8.275624e-16      272.0   0.000001
  PerTest             ei_uhc_g_kg 166 2.651907e-15       37.0   0.000001
  PerTest         ei_uhc_g_kg_std 166 8.339696e-16      230.0   0.000001
  PerTest               eta_b_pct 166 0.000000e+00        5.0   0.000001
  PerTest                       z 166 5.122002e-16      440.0   0.000001
  PerTest                      p0 166 5.196686e-16      440.0   0.000001
  PerTest                     eif 166 6.862268e-16      230.0   0.000001
  PerTest           cell_t_c_mean 166 4.448768e-16      476.0   0.000001
  PerTest         cell_p_atm_mean 166 4.407610e-16       49.0   0.000001
  PerTest           snr_2500_mean 166 3.927269e-16       61.0   0.000001
  PerTest          bad_scans_mean 166 0.000000e+00        5.0   0.000001
  PerTest                n_window 166 0.000000e+00              0.000000
  PerTest                 n_valid 166 0.000000e+00              0.000000
  PerTest h2o_ratio_meas_expected 166 6.585470e-16      272.0   0.000001
  PerTest        water_condensing 166 0.000000e+00              0.000000
  PerTest                 hc_used 166 0.000000e+00        5.0   0.000001
  PerTest          lhv_used_mj_kg 166 0.000000e+00        5.0   0.000001
  PerTest                    fuel 166 0.000000e+00              0.000000
  PerTest            emissions_k1 166 0.000000e+00              0.000000
  PerTest            emissions_k2 166 0.000000e+00              0.000000
