# T149 verifier: lean-end cells and H-LEAN skill split by pressure

Script: t149_lean_pressure.py (read-only; manifest + emissions_cases.csv + rmfix and Stage B model_final.csv). Output below is the script's stdout.

Verdict: Codex weakness 3 is confirmed. The 589 K lean cell mixes 4 cases at 0.95-1.0 MPa with 4 at 1.9-2.0 MPa; the 366 K cell is 1 MPa only. The measured "rise 7.9" is about 45 % pressure/day effect. At 1 MPa only the rise is 4.4 g/kg, and the baseline rise is negative.

Note: t140_lean_end_rmfix.csv two-mode = 7.11 -> 8.87 (rise 1.76), not 6.33 -> 8.13. The latter are the lowS numbers in t140_lean_end.md. The rmfix numbers are the current ones.

```
p4 classes {'1MPa': 132, '2MPa': 11}
pc
1MPa    14
2MPa     4
dtype: int64
     case   test_date     p4  phi_metered  t_fuel_avg_k      mn    base     two
0    14.0  2021-04-01  0.950        0.390       358.501   7.923   9.018   9.083
38  229.0  2022-06-28  0.978        0.366       364.164   7.557   5.783   5.826
40  231.0  2022-06-28  0.978        0.393       364.350   7.849   7.888   7.923
21   46.0  2021-05-12  0.995        0.384       377.596   9.203   6.234   6.409
20   45.0  2021-05-12  0.985        0.372       378.800   8.580   6.116   6.306
15   35.0  2021-04-21  0.971        0.369       468.716  10.380   6.137   6.878
14   34.0  2021-04-21  0.964        0.388       469.092  11.835   7.712   8.540
19   39.0  2021-04-21  0.977        0.388       471.322  11.561   7.412   8.157
45  236.0  2022-06-28  0.970        0.372       475.575  10.075   5.836   6.495
43  234.0  2022-06-28  0.992        0.389       479.087  11.350   6.810   7.533
29   54.0  2021-05-12  0.951        0.364       565.473  11.592   5.186   6.814
28   53.0  2021-05-12  0.957        0.385       567.990  13.162   7.377   9.008
54  250.0  2022-07-01  0.995        0.372       585.365  12.600   4.505   6.033
31   61.0  2021-05-13  1.981        0.395       585.680  21.898  11.196  13.117
30   60.0  2021-05-13  1.962        0.376       585.729  18.698   7.623   9.510
58  259.0  2022-07-06  1.929        0.389       586.790  20.188   9.662  11.215
59  260.0  2022-07-06  1.912        0.371       587.715  17.755   5.746   7.371
53  249.0  2022-07-01  0.951        0.391       587.997  13.105   6.385   7.878
ALL 366 n=5 T=369 meas=8.22 base=7.01 two=7.11 days=3
ALL 589 n=8 T=582 meas=16.12 base=7.21 two=8.87 days=4
ALL rise meas 7.90 base 0.20 two 1.76
1MPa 366 n=5 T=369 meas=8.22 base=7.01 two=7.11 days=3
1MPa 589 n=4 T=577 meas=12.61 base=5.86 two=7.43 days=2
1MPa rise meas 4.39 base -1.14 two 0.32
2MPa 366 n=0 T=nan meas=nan base=nan two=nan days=0
2MPa 589 n=4 T=586 meas=19.63 base=8.56 two=10.30 days=2
H-LEAN n 43 {'Jet A': 28, 'GS190': 9, 'HEFA': 6} {'pilot_and_main': 43} {'1MPa': 35, '2MPa': 8}
all NOx n=43 mean ln=-0.39 median ratio=0.68 median ln=-0.38 f2=0.86
all NOx (baseline) n=43 mean ln=-0.53 median ratio=0.60 median ln=-0.51 f2=0.72
all CO n=43 median ratio=1.27 f2=0.77
1MPa NOx n=35 mean ln=-0.32 median ratio=0.71 median ln=-0.34 f2=0.94
1MPa NOx (baseline) n=35 mean ln=-0.42 median ratio=0.68 median ln=-0.39 f2=0.83
1MPa CO n=35 median ratio=1.21 f2=0.91
2MPa NOx n=8 mean ln=-0.72 median ratio=0.49 median ln=-0.71 f2=0.50
2MPa NOx (baseline) n=8 mean ln=-1.00 median ratio=0.39 median ln=-0.95 f2=0.25
2MPa CO n=8 median ratio=3.29 f2=0.12
slope_set p4 range 0.905798313712186 1.8865439064870595 n>1.5MPa 1 phi range 0.4708053132826358 0.5562314077892306
2MPa in slope_set:      case   test_date         p4_pa  phi_metered
59  256.0  2022-07-06  1.886544e+06     0.500038
2MPa cases total 16 {'H-LEAN': 8, 'H-P20': 5, 'H-GS190': 3}
```

## Findings
1. Lean cells (Jet A, pilot_and_main, phi 0.35-0.40; 18 cases, 14 at 1 MPa, 4 at 2 MPa). All 2 MPa cases are on 2021-05-13 and 2022-07-06 at ~586 K, none at 366 K.
2. Restricted to 1 MPa (p4 0.85-1.1 MPa):
   - Measured 8.22 (n=5, 369 K) -> 12.61 (n=4, 577 K), rise 4.4, not 7.9.
   - Baseline 7.01 -> 5.86 (rise -1.1). Two-mode (rmfix) 7.11 -> 7.43 (rise 0.3).
   - At 589 K the 1 MPa model/measured ratio: baseline 0.46, two-mode 0.59 (vs 0.45/0.55 pooled). So the model deficit at the hot end is unchanged; the measured rise shrinks.
   - 2 MPa at 586 K: measured 19.6, baseline 8.6, two-mode 10.3 (ratios 0.44, 0.52). Not separable from a pressure effect, since no 2 MPa cold cell exists.
   - Caveat: the 1 MPa hot cell is n=4 on 2 days (2021-05-12, 2022-07-01), cold n=5 on 3 days. Day mix still differs between levels (the original day-confound remains, smaller).
3. H-LEAN skill (n=43, all Jet A/HEFA/GS190 pilot_and_main; 35 at 1 MPa, 8 at 2 MPa). Pooled reproduces the paper: median ln ratio -0.38 (mean -0.39), within x2 0.86, CO median ratio 1.27.
   - 1 MPa only (n=35): NOx median ln -0.34 (mean -0.32), within x2 0.94; CO median 1.21, within x2 0.91.
   - 2 MPa only (n=8): NOx median ln -0.71, within x2 0.50; CO median 3.29, within x2 0.12.
   - So the lean hold-out is the best case at 1 MPa; the 2 MPa cases (the P20 extrapolation) drag the pooled figures. The paper's lean-branch numbers are inflated in badness by pressure, not by the lean branch alone.
4. Slope selection. phi_slope.py filters p4_psia < 200 (docs say "20-bar days excluded"): confirmed in code, line `x = x[(x.p4_psia < 200) ...]`. The T139 slope_set (92 Jet A cases) has p4 0.91-1.89 MPa and phi 0.47-0.56; exactly one case is at 2 MPa (256, 2022-07-06, phi 0.500, p4 1.89 MPa), already known. All 16 cases with p4 > 1.5 MPa: 8 H-LEAN, 5 H-P20, 3 H-GS190, plus case 256 in the slope set (case 256 also carries a holdout label; the counts are by holdout_set).

## Does "missing hot-fuel NOx sits where the pilot is lean" survive at 1 MPa?
Yes, weakened in size. At 1 MPa the measured lean-end rise is 4.4 g/kg (hot/cold 1.53), vs the baseline -1.1 and two-mode +0.3, so the model still has none or little of the rise at the lean end, and the hot-cell model/measured ratio (0.46-0.59) is unchanged. [Medium] Statement is limited by n=4 hot cases on 2 days. The claim "lean end carries ~a quarter of the rise" must be re-derived: at 1 MPa, the two-mode captures 0.3/4.4 = 7 % (baseline: none), and at 0.47-0.51 the rise is 6.6 measured vs 5.0 two-mode (pooled csv, not split here; the 0.47-0.51 cells were not re-split except that case 256 is the one 2 MPa case, not checked here).

## Corrected sentences (paper)
- "At phi_metered 0.35-0.40, 1 MPa only, the measured EI_NOx rises from 8.2 g/kg (five cases, 369 K) to 12.6 g/kg (four cases, 577 K), a factor 1.5; the baseline falls from 7.0 to 5.9 and the two-mode network rises from 7.1 to 7.4. The four 2 MPa cases at 586 K (19.6 g/kg measured) are left out because there is no 2 MPa cold counterpart."
- "The lean hold-out set is 35 cases at 1 MPa and 8 at 2 MPa. At 1 MPa the two-mode median bias is -0.34 with 94 % inside a factor of two (CO median ratio 1.21); the pooled values (-0.38, 0.86, 1.27) include the eight 2 MPa cases, where NOx bias is -0.71 and only half sit inside x2, CO ratio is 3.3."
- Replace "rise 7.9" everywhere by "rise 4.4 (1 MPa)".
