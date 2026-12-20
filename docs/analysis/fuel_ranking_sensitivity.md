# T227: fuel-ranking sensitivity (sponsor review)

2026-12-20. Script: `scripts/fuel_ranking_sensitivity.py` (read-only, pandas only; run `.venv/bin/python scripts/fuel_ranking_sensitivity.py`).
Data: `docs/analysis/reviewer_2026-12-15/case_manifest.csv` joined to `data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv` (flags).
Line tags `l.N` refer to the script as committed with this note. Not committed (brief: no commit).

## Method (as in Supplement S2 / `docs/analysis/reviewer_2026-12-16/t166_uncertainty_budget.py` sec. 3)

- Ratios: pilot-and-main, p4 < 1.3 MPa. Each alternative-fuel case is matched to every Jet A case with |dphi_metered| <= 0.02 and |dT_fuel| <= 15 K; ln ratio corrected for residual dphi with dlnNOx/dphi = 4.9, dlnCO/dphi = -21.8; mean over partners per case; ratio = exp(median over cases).
- Standard error, days as the unit: day medians of the per-case ln ratios, SE = sd(day medians)/sqrt(n_days). SE is in ln units (about a relative error). z = ln ratio / SE.
- Slopes: manifest `slope_set` (92 Jet A / 20 HEFA / 9 GS190; GS190 at phi 0.51-0.56, others 0.47-0.51), pooled OLS of EI_NOx on t_fuel_avg_k, SE = sd of a test-day bootstrap (B = 2000, seed 0).
- Flags (Supplement S1): drift, n_valid < 30 (short window), beta_n2 outside 0.85-1.15, low SNR, condensed water. 131 of 262 cases carry at least one [Verified, l.150]. Two narrower sets are also reported: drift + short window (the set behind the paper's "62 cases on eight days give 0.038", reproduced as 0.0382 +- 0.0076 on 62 cases / 8 days [Verified, l.186]) and all flags except the short window.
- H/C: from Supplement Eq. (EIf), EI_i = ppm_i M_i EI_f with EI_f proportional to 1/(M_C + (H/C) M_H) times (1 + x_CO2,a P0). The second factor moves by about 1e-4 per unit H/C (x_CO2,a = 412 ppm, dP0/d(H/C) = -1/4), so EI scales with the fuel carbon mass fraction: **EI_new/EI_used = (M_C + HC_used M_H)/(M_C + HC_new M_H)**, d ln EI/d(H/C) = -0.072 [Verified, l.146-148]. H/C also sets the stoichiometric fuel-air ratio and hence phi_metered, d ln phi/d(H/C) = +0.097 [Verified, l.146-148]; both are applied and the matching re-run (l.71-78). The phi side dominates, because CO is steep in phi.
- H/C values: reduction used 1.8995 / 2.1624 / 2.1528 (configs/fuels.yaml); certificate 1.89 (Jet A, D3343 estimate) / 2.1624 / 2.1524 (HEFA, GS190 from 15.36 and 15.3 wt% H). EI factor certificate/used: Jet A 1.0007, HEFA 1.0000, GS190 1.00003 [Verified, l.146]. Bound low = alternative fuel at certificate +0.02 and Jet A at certificate -0.02 (minimises the ratio); bound high the reverse (l.153-155).

## Baseline reproduction

| Paper number | Reproduced | Status |
|---|---|---|
| HEFA/Jet A same era NOx 0.98, CO 1.16 | 0.978, 1.158 (32 cases, 3 days) [Verified, l.159] | reproduced |
| GS190/Jet A same era NOx 1.00, CO 0.92 | 0.999, 0.919 (20 cases, 3 days) [Verified, l.159] | reproduced |
| HEFA CO excess "about 1.5 SE" | ln 0.147 / SE 0.098 = 1.50; day medians +0.083 / -0.143 / +0.189 [Verified, l.159] | reproduced |
| Slopes HEFA 0.024 (20), GS190 0.026 (9), Jet A 0.041 (92) | 0.0237 +- 0.0157, 0.0257 +- 0.0206, 0.0414 +- 0.0052 [Verified, l.184] | reproduced |

## Results

Ratio cells: ratio +- SE (ln units) [z = ln ratio / SE]; n cases / days. Slope-difference cells: alternative minus Jet A slope, g/kg/K, +- root-sum-square of the day-bootstrap SEs. "Same era" is the paper's baseline. "All" = all cases against Jet A of both eras. n/a = not estimable (reason in notes).

| Comparison | All (both eras) | Flagged removed (5 flags) | Flags except short window | Same era (baseline) | Same day | H/C bound low | H/C bound high |
|---|---|---|---|---|---|---|---|
| HEFA/Jet A NOx | 0.963 +- 0.020 [-1.9]; 44/3 | 0.985 +- 0.018 [-0.8]; 21/3 | 0.982 +- 0.018 [-1.0]; 22/3 | 0.978 +- 0.010 [-2.3]; 32/3 | n/a (a) | 0.965 +- 0.010 [-3.6] | 0.989 +- 0.010 [-1.2] |
| HEFA/Jet A CO | 1.240 +- 0.043 [5.0] | 1.122 +- 0.086 [1.35] | 1.130 +- 0.093 [1.3] | 1.158 +- 0.098 [1.50] | n/a (a) | 1.215 +- 0.098 [2.0] | 1.125 +- 0.099 [1.2] |
| GS190/Jet A NOx | 1.021 +- 0.043 [0.5]; 23/3 | n/a (b) | 1.019 +- 0.052 [0.4]; 20/3 | 0.999 +- 0.052 [0.0]; 20/3 | n/a (a) | 1.011 +- 0.054 [0.2] | 1.008 +- 0.052 [0.2] |
| GS190/Jet A CO | 0.826 +- 0.175 [-1.1] | n/a (b) | 0.910 +- 0.082 [-1.1] | 0.919 +- 0.082 [-1.0] | n/a (a) | 0.993 +- 0.150 [-0.05] | 0.894 +- 0.081 [-1.4] |
| HEFA - Jet A NOx slope | -0.018 +- 0.017 | +0.010 (c) | +0.010 (c) | -0.020 +- 0.016 | n/a (a) | -0.018 (d) | -0.018 (d) |
| GS190 - Jet A NOx slope | -0.016 +- 0.021 | n/a (b) | -0.015 (e) | -0.006 +- 0.024 | n/a (a) | -0.016 (d) | -0.016 (d) |

Sources: ratio rows l.159-167 (All l.160, flagged l.161, except-short l.163, same era l.159, same day l.164, bounds l.166-167); drift+short-window variant (l.162): HEFA NOx 0.990, CO 1.137 [1.41]; GS190 n/a (b). Slope rows: l.184-203 (All = Jet A pooled 0.0414; same era = Jet A 2025-26 0.0437 +- 0.0045 for HEFA, Jet A 2020-22 0.0320 +- 0.0119 on 13 cases / 7 days for GS190 [Verified, l.188, l.203]).

Notes.
(a) No Jet A case was run on any HEFA-SPK day (2025-11-10, 2025-11-12, 2026-10-19) or GS190 day (2022-08-05/12/16/17), in any mode or pressure, so same-day pairs do not exist [Verified, l.164 returns no pairs; checked over all modes].
(b) All 25 GS190 pilot-and-main cases have 18-21 valid spectra and carry the short-window flag; removing it removes the fuel. The GS190 comparison rests entirely on short-window cases.
(c) Only 2 HEFA days remain (2025-11-12 with 2 cases, 2026-10-19 with 10): HEFA 0.050 (5 flags; 0.048 drift+short; 0.051 except short) against Jet A 0.039 / 0.038 / 0.041; no day-bootstrap SE with 2 days [Verified, l.186].
(d) H/C rescales a fuel's EI and so its slope by 0.9986-1.0021 (l.194-196); the slope set is held fixed; the difference changes by less than 0.0002 g/kg/K.
(e) GS190 0.0261 +- 0.0207 (8 cases, 3 days) minus Jet A 0.0410 +- 0.0060 (72 cases, 11 days) [Verified, l.186].

Per-day HEFA slopes (l.204-208): 2025-11-12 -0.002 (4 cases), 2026-10-19 +0.050 (15 cases), 2025-11-10 one case. The pooled HEFA 0.024 is the 2026 day pulled down by the 2025-11-12 cases and the between-day offset. GS190 per day: 0.032 (2 cases), 0.030 (5), 0.143 (2).

## Reading

1. NOx levels: every variant keeps both fuels within 0.96-1.02 of Jet A [Verified, table]. The baseline HEFA NOx deficit of 2.2 % is 2.3 SE on the day-median SE (three day medians 0.003, -0.019, -0.029 are unusually tight), but 0.8-1.2 SE once flagged cases are removed. "Same-era NOx levels agree within 2 %" holds for HEFA only to 1.1-3.7 % across variants (0.963-0.989) [Verified].
2. CO ordering survives in sign in every estimable variant (HEFA > Jet A > GS190), and never becomes resolved in the same era: HEFA CO 1.12-1.22 at 1.2-2.0 SE, GS190 CO 0.89-0.99 at 0.05-1.4 SE. Only pooling across eras makes HEFA CO 1.24 at 5.0 SE, and that is the metering step (S2), not a fuel effect. The "about 1.5 standard errors" statement is reproduced and stays in 1.2-2.0 under the H/C bound and 1.3-1.4 under flag removal [Verified].
3. The largest shift is in the slope ordering: with flagged cases removed, HEFA goes from 0.024 to 0.048-0.051 g/kg/K on two days, above Jet A (0.038-0.041). The paper's "HEFA-SPK 0.024 against Jet A 0.041" ordering therefore does not survive data-quality filtering; it is a point estimate that hinges on four cases of 2025-11-12. GS190's slope is unaffected except that it rests on 2-5 cases per day [Verified, l.186, l.204-208].
4. H/C: the carbon-fraction effect on EI is at most 0.2 % for +-0.02 (certificate vs used: 0.07 % for Jet A, nil for the paraffinic fuels). The phi-side effect through matching is larger: +-0.02 on both fuels moves the HEFA CO ratio by -3 % / +5 % and the GS190 CO ratio by -3 % / +8 % [Verified, l.166-167]. For Jet A's stated +-0.04 the shift would roughly double [Medium, linear in dphi; not run].

## LaTeX table for the supplement

```latex
\begin{table*}[t]
\centering
\small
\caption{Sensitivity of the fuel comparisons. Ratio of alternative fuel to Jet~A at matched metered $\phi$ ($|\Delta\phi| \le 0.02$) and fuel temperature ($|\Delta T| \le 15$~K), pilot-and-main at about 1~MPa, residual $\Delta\phi$ corrected with $\mathrm{d}\ln \mathrm{EI}/\mathrm{d}\phi$ = 4.9 (NO\textsubscript{x}) and $-21.8$ (CO), median over cases. $\pm$ is the standard error in $\ln$ units from the scatter of the day medians (days as the unit), with the ratio $\ln r/\mathrm{SE}$ in brackets. Slope rows: alternative-fuel minus Jet~A slope of EI\textsubscript{NOx} against fuel temperature (g\,kg$^{-1}$\,K$^{-1}$, pooled fit, day-bootstrap standard errors). Flags: drift, fewer than 30 valid spectra, $\beta$ outside 0.85--1.15, low signal-to-noise, condensed water (Sec.~S1). Same era: HEFA-SPK against Jet~A 2025--2026 and GS190 against Jet~A 2020--2022 (the values of Sec.~S2). $H/C$ bounds: certificate value $\pm 0.02$ in the direction that lowers (low) or raises (high) the ratio, applied to the emission index through the carbon mass fraction and to $\phi$ through the stoichiometric fuel-air ratio. No Jet~A case shares a test day with either alternative fuel. n/a: not estimable.}
\label{tab:fuel_sensitivity}
\begin{tabular}{lcccccc}
\hline
Comparison & All, both eras & Flags removed & Flags except short window & Same era & $H/C$ low & $H/C$ high \\
\hline
HEFA-SPK NO\textsubscript{x} & 0.963 $\pm$ 0.020 [$-1.9$] & 0.985 $\pm$ 0.018 [$-0.8$] & 0.982 $\pm$ 0.018 [$-1.0$] & 0.978 $\pm$ 0.010 [$-2.3$] & 0.965 $\pm$ 0.010 [$-3.6$] & 0.989 $\pm$ 0.010 [$-1.2$] \\
HEFA-SPK CO & 1.24 $\pm$ 0.04 [5.0] & 1.12 $\pm$ 0.09 [1.3] & 1.13 $\pm$ 0.09 [1.3] & 1.16 $\pm$ 0.10 [1.5] & 1.22 $\pm$ 0.10 [2.0] & 1.12 $\pm$ 0.10 [1.2] \\
GS190 NO\textsubscript{x} & 1.02 $\pm$ 0.04 [0.5] & n/a$^{a}$ & 1.02 $\pm$ 0.05 [0.4] & 1.00 $\pm$ 0.05 [0.0] & 1.01 $\pm$ 0.05 [0.2] & 1.01 $\pm$ 0.05 [0.2] \\
GS190 CO & 0.83 $\pm$ 0.17 [$-1.1$] & n/a$^{a}$ & 0.91 $\pm$ 0.08 [$-1.1$] & 0.92 $\pm$ 0.08 [$-1.0$] & 0.99 $\pm$ 0.15 [$-0.05$] & 0.89 $\pm$ 0.08 [$-1.4$] \\
HEFA-SPK slope $-$ Jet~A & $-0.018 \pm 0.017$ & $+0.010^{b}$ & $+0.010^{b}$ & $-0.020 \pm 0.016$ & $-0.018$ & $-0.018$ \\
GS190 slope $-$ Jet~A & $-0.016 \pm 0.021$ & n/a$^{a}$ & $-0.015 \pm 0.022$ & $-0.006 \pm 0.024$ & $-0.016$ & $-0.016$ \\
\hline
\end{tabular}
\\[2pt]
{\footnotesize $^{a}$All GS190 cases hold 18--21 valid spectra. $^{b}$Two HEFA-SPK days remain (0.048--0.051 against Jet~A 0.038--0.041~g\,kg$^{-1}$\,K$^{-1}$), no standard error.}
\end{table*}
```

(GS190 except-short slope SE: hypot(0.0207, 0.0060) = 0.022, from the l.186 values.)

## Main-text sentences (proposed, for the paper editor)

The fuel ordering of the levels survives campaign selection, flag removal and an $H/C$ change of $\pm 0.02$: same-era NO\textsubscript{x} stays within 0.96--0.99 of Jet~A for HEFA-SPK and 1.00--1.02 for GS190, and the CO ratios stay at 1.12--1.22 and 0.89--0.99, never beyond 2 standard errors (Supplement Table~S?, label tab:fuel_sensitivity). The slope ordering does not survive: without the flagged cases HEFA-SPK keeps two days and gives 0.048--0.051~g\,kg$^{-1}$\,K$^{-1}$, above Jet~A, so the lower paraffinic slope is not established.
