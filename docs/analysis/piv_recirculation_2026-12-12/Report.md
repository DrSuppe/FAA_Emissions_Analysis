# Does recirculation change with fuel temperature? (PIV, FAA rig) — 2026-12-12

**Answer:** No clear change. Fuel temperature has no consistent effect on CRZ size or strength across test days. The best day (20210730) shows a modest *decrease*, about 10-13 % per 100 K, at about 2.8 sigma. That decrease is confounded with run order and does not repeat on 20220211. The one robust change is the shear-layer iso-contour moving downstream: +0.88 ± 0.09 mm per 100 K, as Philo reported.

## 1. Data map [Verified, listings]
- `Processed/PIV/Gap_Filling/<test>.mat` (MAT v5): `Vx_GPOD, Vy_GPOD, Vz_GPOD` (166×115×2000, stereo 3C, m/s); `x, y` (mm). These are Philo's MF-GPOD gap-filled fields, the input to his dissertation Ch. 4. Runs: 20210730 T004-015, 20210913 T002-005, 20220211 T004/7/9/11/13/15, 20220425 T002/4/6/8 (config 6). **All 26 runs were processed.**
- Axes: x is the distance downstream of the injector exit. y is measured from the combustor centreline. D_j = 1.22 in = 30.99 mm (`Scripts/Stagnation_Lines_combined.py`). Field of view: x = -2…55 mm (≤1.8 D_j), |y| ≤ 41 mm. V_x = 0 cells are masked.
- `MATLAB/*_Vectors_raw.mat`: the same runs, not gap-filled (`Vx…isValid`).
- `Python/Vectors/FAA_20210615_*.pkl`: keys `Vx,Vy,Vz,isValid,V` (2000×82×55, coarser grid, no GPOD). **Not processed** because of time (about 3 min per run over the network). It would provide an independent replicate day.
- 20210805 has only DaVis vectors.
- `Stagnation_Lines/Stagnation_Lines_combined.pkl`: Philo's `Xavg`/`Xmax` for the 16 runs of 0730 and 0913.

## 2. Method
- Time-mean of the 2000 frames per run (`extract_means.py`), then `analyze.py`.
- Uncertainty has two parts:
  - **Convergence:** the difference between the means of the first and second halves of the frames.
  - **Run-to-run scatter:** the residual SD of a per-day regression, metric = a + c·(T_f−470)/100 + b·(φ−0.4)/0.05, for 0730. Its single runs per (φ, T_f) cell make this residual the scatter estimate.
- **Reverse flux:** Q_rev(x) = π∫|y|·min(U,0)dy, with each half-plane treated as axisymmetric and the two halves averaged. It is normalised by the forward flux at x = 5 mm, Q_in, as an inflow proxy. The forward flux at x ≥ 30 mm leaves the field of view, so a same-station ratio is meaningless there.
- Density is taken as **uniform and the same across conditions**, so the volumetric ratio stands in for the mass ratio [Medium].
- A_rev = area with U<0 inside |y|<38 mm, x = 2-52 mm, divided by D_j².
- CRZ border = mean outermost |y| with U<0, for x = 25-50 mm.
- Philo's shear-layer metric `Xavg` = mean axial position of the V_x = 5 m/s iso-contour in his circled region (Diss. §4.3.3, Fig. 4.12-4.13, p. 84-85).

## 3. Results (`metrics.csv`, `trends.csv`)
Slope per +100 K T_fuel, ± standard error (t value):

| metric | 0730, 1 MPa, 367-579 K, n=12 | 0211, φ .38, 294-423 K, n=6 | 0425, cfg 6, 301-424 K, n=4 |
|---|---|---|---|
| Q_rev/Q_in, mean of x = 20,30,40 mm (mean value) | 0.049 | 0.080 | 0.053 |
| slope of the above | **−0.0063 ± 0.0022 (−2.8)**; resid SD 0.0066 | +0.002 ± 0.006 (0.4) | −0.026 ± 0.002 (−13)* |
| A_rev / D_j² | −0.081 ± 0.028 (−2.9) on 1.37 | +0.06 ± 0.08 on 1.13 | −0.13 ± 0.09 on 1.58 |
| CRZ border r/D_j | −0.074 ± 0.028 on 0.95 | −0.10 ± 0.10 | −0.016 ± 0.009 |
| peak reverse U [m/s] | −1.5 ± 0.6 (stronger) | −0.2 ± 1.1 | +2.9 ± 1.0 (weaker) |
| Q_in (inflow proxy) | **+7 %/100 K (4.3)** | −2.6 %/100 K (−1.6) | +2.5 %/100 K (1.2) |
| Philo Xavg [mm] | **+0.88 ± 0.09 (10.3)**; resid 0.25 mm | n/a | n/a |

*n = 4, driven mainly by the T008 run.

- **[Verified, computed]** On 0730 the reverse-flux fraction falls by about 13 % per 100 K. The fit is 2.8 sigma, but the residual scatter (0.0066) is the same size as the whole 210 K change (0.013).
- On 0211, the cleanest single-φ sweep, the fraction does not change.
- The signs at single stations disagree between days. For example, Q_rev/Q_in at x = 20 mm is +0.017 on 0211 and −0.007 on 0425.
- **Confound [Verified, cases.csv]:** on every day T_fuel rises monotonically with test number. Rig warm-up and drift cannot be separated from fuel temperature.
- Pressure, 2 MPa (0913) vs 1 MPa (0730), both at about 580 K: Q_rev/Q_in is 0.026 ± 0.006 vs 0.043 ± 0.002, A_rev is 0.99 vs 1.28, and peak reverse U is −10 vs −16 m/s. Philo's Xavg does not change (27.4 vs 27.1 mm), matching his Fig. 4.13(b). Pressure therefore weakens the measured recirculation more than fuel temperature does [Verified, computed; Medium on its physical meaning, because the 2 MPa runs are a different day and have twice the air flow].
- CRZ length and maximum width **cannot be measured**: the mean reverse region reaches the edges of the field of view (the saturated width metric was dropped).
- Centreline U = 5 m/s crossing (`cl_U5`) and jet-spreading angle are unreliable. Centreline velocity is about 5 m/s, and the peak-finding switches between the pilot and main peaks; the 21° vs 41° at 2 MPa is an artifact [Low]. Both were dropped.

## 4. Comparison with Philo
- **Agree.** Philo: the IRZ and CRZ iso-contours show "no clear trend with fuel temperature". Only the shear layer between the pilot/main flow and the CRZ moves downstream, which he attributes to higher axial velocity from lower product density (Diss. p. 84-86, §4.4).
- Here: Xavg slope is t = 10, and the 0730 inflow proxy rises by 7 %/100 K, consistent with his explanation.
- Philo cites McDonald et al. 2021 (AIAA 2021-3480) for the measured NOx rise with T_fuel.

## 5. Implications for the model
- **r_m (recirculation ratio):** the PIV supports keeping it **independent of T_fuel**. The bound is |Δ| ≲ 15 % per 100 K. Where there is any trend (0730), it is a *decrease*: less, weaker reverse flow and an inward CRZ border [Medium].
  - Less recirculated hot product means less preheat and a shorter hot residence time. That would push NOx **down**, the wrong sign to explain F13.
  - Recirculation is therefore not the missing mechanism [Medium].
- **Flame-zone fraction (Morris rank 1 for NOx, F12):** the PIV supports a T_fuel dependence only indirectly. Philo's OH* data show the main flame moving upstream with T_fuel (Diss. Fig. 4.10a), which lengthens post-flame residence time at fixed geometry. That is a residence-time lever that can be parameterised and should be tested [Medium].
- **E1 (near-stoichiometric fraction rising with T_fuel):** this remains the leading candidate by elimination. The flow skeleton is invariant, so the change must be on the fuel side: atomisation, evaporation and mixing [Medium]. **The PIV cannot test it directly.**

## 6. What the PIV cannot tell
- Where the fuel goes, the mixture-fraction or φ distribution, unmixedness, and droplet or vapour location.
- Temperature and density, so mass flux is not measured: ρ was assumed uniform.
- Anything outside one plane in a rectangular combustor with an asymmetric CRZ.
- The CRZ beyond x = 1.8 D_j or |y| = 1.3 D_j.
- Separating fuel temperature from time drift.

## Files (in /Users/timkayser/.claude/jobs/c4ca384d/tmp/piv/)
- Scripts: `extract_means.py`, `analyze.py`, `extract_0615.py` (unfinished; it needs the key fix `Vx`/`isValid`).
- Results: `means/*.npz`, `metrics.csv`, `trends.csv`.
- Figures: `fig_metrics_vs_Tfuel.png`, `fig_metrics_vs_phi.png`, `fig_contours_0730_phi037.png`.
