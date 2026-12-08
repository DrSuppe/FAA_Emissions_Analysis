# Emissions reduction 2026-12-08_1de8862

256 cases reduced, 0 skipped (PRN not found).

Water rule: FLAG ONLY. water_condensing cases carry uncorrected values; the legacy re-wetting (waterCorrection.m) is not ported until the kaysert volume is readable. Reported EI basis: dry facility air (x_H2O,amb = 0); *_humid columns are a sensitivity. See docs/specs/reduction.md.

## beta_N2 and metered/cb ratios per fuel

fuel                               GS190       HEFA       Jet A
beta_n2                 count  28.000000  65.000000  163.000000
                        mean    0.957974   1.119563    1.044826
                        std     0.041233   0.036917    0.089841
                        min     0.865144   0.981464    0.774588
                        25%     0.941012   1.103862    0.982949
                        50%     0.963290   1.131705    1.071048
                        75%     0.976038   1.144851    1.113212
                        max     1.039306   1.164788    1.404155
ei_nox_ratio_metered_cb count  28.000000  65.000000  163.000000
                        mean    1.007412   0.957565    0.980520
                        std     0.012196   0.012066    0.029092
                        min     0.986873   0.941906    0.876204
                        25%     1.002269   0.948399    0.958322
                        50%     1.005566   0.954418    0.972886
                        75%     1.010872   0.962191    1.002181
                        max     1.037507   1.000696    1.070850
ei_co_ratio_metered_cb  count  28.000000  65.000000  163.000000
                        mean    1.007412   0.957565    0.980520
                        std     0.012196   0.012066    0.029092
                        min     0.986873   0.941906    0.876204
                        25%     1.002269   0.948399    0.958322
                        50%     1.005566   0.954418    0.972886
                        75%     1.010872   0.962191    1.002181
                        max     1.037507   1.000696    1.070850

## Flags

water_condensing         4
drift_flag              22
snr_low                 13
bad_scans              100
short_window            85
carbon_closure_out      20
fuel_unmapped            0
line_test_candidate     37

## Steadiness (trend over window, relative)

       co2_trend_rel  nox_trend_rel  co_trend_rel
count     256.000000     256.000000    256.000000
mean        0.007083       0.011775      0.027428
std         0.009377       0.015585      0.041301
min         0.000034       0.000019      0.000008
25%         0.001980       0.002628      0.007667
50%         0.004677       0.006135      0.016174
75%         0.008659       0.013706      0.029600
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
  PerTest             co2_pct_wet 163 4.052527e-16      495.0   0.000001
  PerTest         co2_pct_wet_std 163 3.129825e-16      230.0   0.000001
  PerTest              o2_pct_wet 163 5.201644e-16      484.0   0.000001
  PerTest          o2_pct_wet_std 163 3.978793e-16       17.0   0.000001
  PerTest             h2o_pct_wet 163 4.688690e-16       37.0   0.000001
  PerTest         h2o_pct_wet_std 163 3.428511e-16       50.0   0.000001
  PerTest              co_ppm_wet 163 4.964803e-16      427.0   0.000001
  PerTest          co_ppm_wet_std 163 3.435186e-16      509.0   0.000001
  PerTest              no_ppm_wet 163 4.161622e-16      480.0   0.000001
  PerTest          no_ppm_wet_std 163 3.398816e-16       34.0   0.000001
  PerTest             no2_ppm_wet 163 4.432525e-16      232.0   0.000001
  PerTest         no2_ppm_wet_std 163 3.641348e-16      430.0   0.000001
  PerTest             nox_ppm_wet 163 4.392193e-16      507.0   0.000001
  PerTest         nox_ppm_wet_std 163 3.934017e-16       19.0   0.000001
  PerTest             uhc_ppm_wet 163 2.622204e-15       37.0   0.000001
  PerTest         uhc_ppm_wet_std 163 2.671484e-16      466.0   0.000001
  PerTest            ch4_ppm_mean 163 4.971770e-16      491.0   0.000001
  PerTest           c2h6_ppm_mean 163 2.880362e-15       34.0   0.000001
  PerTest           c2h4_ppm_mean 163 4.863287e-16      275.0   0.000001
  PerTest           c2h2_ppm_mean 163 4.134247e-15      497.0   0.000001
  PerTest           c3h6_ppm_mean 163 9.320446e-15      499.0   0.000001
  PerTest         diesel_ppm_mean 163 9.574667e-16      514.0   0.000001
  PerTest           ch2o_ppm_mean 163 1.819677e-14      273.0   0.000001
  PerTest            n2o_ppm_mean 163 3.879793e-16      441.0   0.000001
  PerTest            nh3_ppm_mean 163 3.456537e-15      439.0   0.000001
  PerTest              ei_co_g_kg 163 9.384273e-16      230.0   0.000001
  PerTest          ei_co_g_kg_std 163 7.313392e-16      484.0   0.000001
  PerTest              ei_no_g_kg 163 6.549306e-16      480.0   0.000001
  PerTest          ei_no_g_kg_std 163 9.628045e-16      230.0   0.000001
  PerTest             ei_no2_g_kg 163 8.252886e-16      230.0   0.000001
  PerTest         ei_no2_g_kg_std 163 7.520565e-16      230.0   0.000001
  PerTest             ei_nox_g_kg 163 7.433070e-16      474.0   0.000001
  PerTest         ei_nox_g_kg_std 163 8.275624e-16      272.0   0.000001
  PerTest             ei_uhc_g_kg 163 2.651907e-15       37.0   0.000001
  PerTest         ei_uhc_g_kg_std 163 8.339696e-16      230.0   0.000001
  PerTest               eta_b_pct 163 0.000000e+00        5.0   0.000001
  PerTest                       z 163 5.122002e-16      440.0   0.000001
  PerTest                      p0 163 5.196686e-16      440.0   0.000001
  PerTest                     eif 163 6.862268e-16      230.0   0.000001
  PerTest           cell_t_c_mean 163 4.448768e-16      476.0   0.000001
  PerTest         cell_p_atm_mean 163 4.407610e-16       49.0   0.000001
  PerTest           snr_2500_mean 163 3.927269e-16       61.0   0.000001
  PerTest          bad_scans_mean 163 0.000000e+00        5.0   0.000001
  PerTest                n_window 163 0.000000e+00              0.000000
  PerTest                 n_valid 163 0.000000e+00              0.000000
  PerTest h2o_ratio_meas_expected 163 6.585470e-16      272.0   0.000001
  PerTest        water_condensing 163 0.000000e+00              0.000000
  PerTest                 hc_used 163 0.000000e+00        5.0   0.000001
  PerTest          lhv_used_mj_kg 163 0.000000e+00        5.0   0.000001
  PerTest                    fuel 163 0.000000e+00              0.000000
  PerTest            emissions_k1 163 0.000000e+00              0.000000
  PerTest            emissions_k2 163 0.000000e+00              0.000000
