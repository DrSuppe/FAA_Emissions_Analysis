# WP1: model section, rewritten for the model that exists (2026-12-15)

Replacement and insertion passages for docs/paper_ideal/main.tex (anchors checked against the version of 2026-12-15 00:26, after the mechanical pass). Each block: ANCHOR (exact existing text; line breaks in
main.tex are whitespace, so the anchor is given on one line), ACTION, TEXT (LaTeX-ready), then `% src:` lines that the
integrator keeps as comments. Naming used in the paper text: "baseline network" = the quoted model (run 2026-12-11_stageb);
"two-mode network" = the baseline plus a near-stoichiometric share of the main fuel (run 2026-12-13_stageb_e1_lowS).

Notes for the integrator (not paper text):
- Quoted model = baseline (D36 = A). The two-mode network is the mechanism result, with its caveats and cost stated.
- Baseline parameter sigmas are conditional Gauss-Newton values (F18b); profiles and the day-clustered covariance were run for
  the two-mode fit only (F25). The table says so. If a baseline day-cluster run appears before 12-21, replace the column.
- The S_589 profile (profile_s589.log, 2026-12-14) was still running when this was written: S_589 = 0.002 gives J 1.0523,
  0.102 gives J 1.1279 (delta chi2 about 7.9). If it completes, it may tighten "S_589 <= 0.10" considerably. Not quoted.
- Two source conflicts found: (1) findings F21/F23 say Philo 2023 shows the main flame moving "upstream"; the library entry
  (docs/literature/comrad_library.md, philo2023fuel) says the main-flame wings move "downstream and inward". The text below uses
  "inward toward the inner recirculation zone" and avoids the axial direction. Check the paper before WP9. (2) The q = 1 and 4
  sensitivity runs promised in docs/specs/crn_stage_b.md sec. 3 are not in any run folder I found; the text says q is fixed and
  why, and does not claim a sensitivity result.
- To add (not computable from the run folders): a regression baseline (ln EI ~ phi + T_fuel per fuel) scored on the same sets
  with the same bias / RMS metrics, as r2 asks.

---

## Block 1 (section opening)
ANCHOR: `Residence times and recirculation are fixed from the geometry and the literature. Four global parameters are calibrated on a Jet~A subset and tested without refitting on the remaining fuel temperatures, fuels and the pilot-only mode.`
ACTION: replace
TEXT:
```latex
It also asks a third question: what in the flame could carry the rise of NO\textsubscript{x} with fuel temperature.
Residence times are fixed from the geometry, and all but one of the recirculation inputs from the literature. Four
parameters are calibrated on Jet~A pilot-and-main cases at two fuel temperatures and tested without refitting on the
remaining fuel temperatures, fuels, the pilot-only mode, the lean branch and the 2~MPa cases. A fifth parameter, a
near-stoichiometric share of the main fuel, is added in a second fit to test one hypothesis for the fuel-temperature
effect (Sec.~\ref{sec:model_twomode}).
% src: docs/specs/crn_stage_b.md sec. 0 (free set S_366, S_589, L_e, r_m; q fixed 2.0; E1 adds kappa_d); decisions.md D32 (F2: 20-bar cases held out), D36 (baseline quoted, E1 as mechanism result)
```

## Block 2 (unmixedness discretisation; stale three-point rule and S law)
ANCHOR: `A three-point Gauss-Hermite rule discretises it into bins at $\phi_\mathrm{sec}(1+\sqrt{3}S)$, $\phi_\mathrm{sec}$ and $\phi_\mathrm{sec}(1-\sqrt{3}S)$ with weights 1/6, 2/3 and 1/6 on the air mass.` through `the injector does not know which fuel it carries.` (the three sentences, including "The rule conserves ..." and "The unmixedness depends on fuel temperature through ...")
ACTION: replace
TEXT:
```latex
The Gaussian is discretised so that the result moves smoothly with the parameters. A lean bin below the extinction
limit of its reactor has two steady states, burning and extinguished, and a fixed set of quadrature points lets a bin
jump between them when a parameter changes slightly, which makes the fit objective step. The distribution is
therefore cut at the extinction limit $\phi_\mathrm{ext}$ of the section, the leanest bin equivalence ratio at which an
isolated reactor with the bank's residence time and recycle still burns. Above the cut, three Gauss-Legendre points in
probability space sit on the burning branch; below it, one point at the conditional mean of the lean tail sits on the
extinguished branch and stands for the extinguished pockets~\cite{swithenbankCombustionDesignFundamentals1973}. The
weights are Gaussian probabilities and go on the air mass, so the section air is conserved exactly and the fuel is
rescaled to the section total.
The unmixedness is set at the two calibration fuel temperatures, $S_{366}$ and $S_{589}$, and interpolated linearly in
$T_\mathrm{fuel}$ between them, with one pair for all sections and all fuels: the injector does not know which fuel it
carries. A smooth floor keeps $S$ positive.
% src: docs/specs/crn_stage_b.md sec. 1.3 (extinction-split quadrature, N_b 3 burning nodes in the run, one extinguished node, weights on air, fuel rescaled to 1e-12), 1.4 (softplus floor), 3 (S_366, S_589; mapping S0 = S_366, S1 = (S_589 - S_366)/223 K); data/processed/calibration/2026-12-11_stageb/README.md; findings F18 (N_b 3 with continuation)
% [High] that the S-curve/extinction framing is standard (Swithenbank 1973); the panel construction is ours (crn_stage_b.md 1.3)
```

## Block 3 (the structural point and the two-mode main bank; new subsection)
ANCHOR: `With the cold film, CO entrained near the wall freezes until the layer has warmed, which happens only close to the probe.`
ACTION: insert after
TEXT:
```latex
\subsection{A Near-Stoichiometric Share of the Main Fuel}
\label{sec:model_twomode}

The baseline network cannot place main fuel near stoichiometric. Over the calibration cases the main-zone mean
equivalence ratio is 0.36--0.46 (median 0.40) and the calibrated relative width is about 0.16, so stoichiometric lies
7 to 10 standard deviations above the mean; the richest burning bin reaches about 0.55 at most. NO\textsubscript{x}
therefore forms in the pilot, which runs near stoichiometric (pilot-zone mean 0.97--1.31), and in the recirculation
zone, and the main flame contributes almost nothing. Heating the fuel can then change NO\textsubscript{x} only through
the width $S$, which moves lean bins and cannot create hot main gas. This is a limit of the structure, not of the
parameter values.

The smallest change that removes this limit is a second mode in the main bank. A fraction
\begin{equation}
f = \kappa_d \,(T_{fm} - 366~\mathrm{K})
\label{eq:fd}
\end{equation}
of the main fuel, with $T_{fm}$ the main-circuit fuel temperature, burns in one bin at $\phi = 1$ with its own
stoichiometric share of the main air; the rest stays in the lean Gaussian bank. The bin has the residence time of the
main bank and recycles to the recirculation zone like any main bin. The form adds one parameter, is zero below
366~K (smoothed over 5~K) and is zero in pilot-only operation, where no main fuel flows. It is the network form of
the reading by McDonald et al.\ that heating changes the spray and raises thermal NO in the hottest regions.
The choice $\phi = 1$ for the bin is an assumption.
% src: data/processed/cases.csv phi_main, phi_pilot over the 52 CAL cases of run 2026-12-11_stageb (computed 2026-12-15: phi_main 0.355-0.464, median 0.396; phi_pilot 0.973-1.309, median 1.067); S_366 0.155 (fit.json, findings F18): z to phi = 1 is 9.8 at the median and 7.4 at the max phi_main; richest burning Gauss-Legendre node (z = 1.21) 0.55 at phi_main 0.464 [Medium: assumes the burning panel covers nearly the whole Gaussian, true when z_ext << -1]
% src: NO location: docs/specs/crn_stage_a.md sec. 13 (pilot banks and R 1530-2580 ppm, main bins 0-23 ppm) [Stage A; a per-zone budget for the baseline is WP7, docs/analysis/reviewer_2026-12-15/zone_no_budget.md, pending]
% src: E1 definition: docs/specs/crn_stage_b.md sec. 2.2 table row E1 and sec. 2.4 (phi_D = 1.0 [Guess], T_ref 366 K, softplus 5 K, main-bank residence time, recycle as a main bin, f = 0 in pilot-only); McDonald reading: crn_stage_b.md sec. 2.2 and references/McDonald_EmissionSensitivity_FuelTemperature.txt
% CITE-NEEDED: McDonald et al. manuscript citability (same flag as Sec. results_pm)
```

## Block 4 (table of elements: add the row)
ANCHOR: `Nitrogen wall film, entrainment $e_C(x)$ & Ballal and Lefebvre 1973 (film physics), with network use ours`
ACTION: insert after (as a new table row, after the row's `\\`)
TEXT:
```latex
Near-stoichiometric main-fuel bin, $f(T_{fm})$ & Network form of the spray-change reading of McDonald et al.; ours \\
% src: docs/specs/crn_stage_b.md sec. 2.2 ("E1 is the network form of McDonald's conclusion")
```

## Block 5 (fuel hold-outs and the Jet A mechanism)
ANCHOR: `HEFA-SPK and GS190 are run with the Jet~A mechanism until a paraffinic surrogate is selected.` through `Their hold-out results are labelled accordingly.`
ACTION: replace
TEXT:
```latex
HEFA-SPK and GS190 are run with the Jet~A mechanism, entering at their own metered flows and equivalence ratios.
Their hold-outs therefore test the injector and the stoichiometry, not the fuel chemistry, and the model cannot
test the CO ordering of the fuels.
% src: docs/specs/calibration.md sec. 3 (H-HEFA, H-GS190 caveat); r2 review sec. 4 "Chemistry and fuel surrogate"
% TO CHECK (integrator): whether the model fuel is metered at equal mass flow or equal phi (r2 asks); the text says equal phi only if the network takes phi_metered, confirm in model/network.py before keeping "and equivalence ratios"
```

## Block 6 (free parameters and heat loss)
ANCHOR: `Four global parameters are free: $S_0$ and $S_1$ (unmixedness and its fuel-temperature dependence), $q$ (heat loss) and $L_e$ (film entrainment length). Their ranges are $S_0$ 0--0.5, $S_1$ $\pm 2\times10^{-3}$~K$^{-1}$, $q$ 0--3 and $L_e$ 0.1--2~m. No parameter is set per case.`
ACTION: replace
TEXT:
```latex
Four global parameters are free in the baseline network: the unmixedness at the two calibration fuel temperatures,
$S_{366}$ and $S_{589}$ (0.002--0.6), the film entrainment length $L_e$ (0.1--2~m) and the main recirculation
fraction $r_m$ (0--0.3). The screening below ranked $r_m$ first for NO\textsubscript{x}, so it is fitted instead of
assumed. Each parameter has its own signature in the data: $r_m$ sets the NO\textsubscript{x} level, $S_{366}$ and
$S_{589}$ the response to $\phi$ and the ignition of the main bins, and $L_e$ the CO level. The two-mode network adds
$\kappa_d$ (0--$3\times10^{-3}$~K$^{-1}$). No parameter is set per case.
% src: docs/specs/crn_stage_b.md sec. 3 (free set, ranges, signatures; S lower bound lowered to the softplus scale in the low-floor run: configs/calibration_stageb_e1_lowS.yaml, findings F23 "softplus eps 0.002"); findings F12 (Morris: r_m top NOx input)
% TO CHECK (integrator): the baseline run used the [0.02, 0.6] box for S; the 0.002 lower bound is the two-mode run's. If the table quotes both, give both boxes.
```

ANCHOR: `The wall temperatures are assumed (window 700--1100~K, metal 450--800~K) and varied in the screening.` through `$q = 0$ is adiabatic.`
ACTION: replace
TEXT:
```latex
The wall temperatures are assumed (window 700--1100~K, metal 450--800~K). The multiplier is fixed at $q = 2$, not
fitted: it moves the sample temperature strongly but the emission indices hardly at all, so the data cannot identify
it. The value follows from a pipe-flow estimate of the window duct ($h \approx 166$~W\,m$^{-2}$\,K$^{-1}$, i.e.
$q \approx 1.7$) plus a smaller radiative share. The coolant heat fraction shows no trend with fuel temperature within
a day, so a fixed $q$ does not hide a fuel-temperature effect.
% src: docs/specs/crn_stage_b.md sec. 3 "Fixed: q = 2.0" (Dittus-Boelter h ~166 W/m2K, q ~1.7 [Medium: recalled properties]; radiation ~85 W/m2K [Low]; coolant heat fraction dq/d100 K +0.0006, +0.0014, -0.0019 on three Jet A days, median 0.089); findings F12 (q mu* 10.1 on T_sample vs 0.07 on NOx), F14 (q not bounded by coolant load)
```

## Block 7 (calibration set and hold-outs: what each tests)
ANCHOR: `The calibration set consists of 57 Jet~A pilot-and-main cases at 366 and 589~K with $\phi \ge 0.42$.` through `These are Jet~A at 478~K (temperature interpolation, 19 cases), HEFA-SPK (38) and GS190 (19) (fuel transfer), Jet~A pilot-only (mode transfer, 16 cases), and Jet~A of 2026 against 2025 (campaign era, 71 matched cases, which overlap the calibration set by construction).` (five sentences)
ACTION: replace
TEXT:
```latex
The calibration set is 52 Jet~A pilot-and-main cases at about 1~MPa, 366 and 589~K and $\phi \ge 0.42$, from 11 test
days; only 8 of them are at 589~K. The other sets are predicted without refitting, and each tests something
different. The 478~K Jet~A set (19 cases) is an interpolation between the two calibration levels on largely the same
days and hardware: it tests the shape of the fuel-temperature dependence, not transfer. The HEFA-SPK (38) and GS190
(19) sets run on the Jet~A mechanism, so they test the injector and stoichiometry under a different fuel, not fuel
chemistry. The campaign-era set (71 matched Jet~A cases, 2026 against 2025) overlaps the calibration set by
construction and is a consistency check only. Three sets lie outside the calibrated range and are true
extrapolations: the lean branch, $\phi < 0.42$ of all fuels (43), the 2~MPa cases (5) and pilot-only operation (16).
The $\phi$ floor of 0.42 was set on an earlier version of the network where the lean cases failed; it is kept so that
the lean branch stays an out-of-range prediction, and results are reported for every set. A leave-one-day-out
test, which is the stronger out-of-sample check for data grouped in days, was not run.
% src: data/processed/calibration/2026-12-11_stageb/README.md (CAL n 52, cal_phi_min 0.42, H-LEAN 43; "H-ERA ... overlaps CAL by construction"); holdout.csv (H-T 19, H-HEFA 38, H-GS190 19, H-ERA 71, H-P20 5, H-PO 16); findings F18 (20-bar cases held out), F18b (8 CAL cases at 589 K), F25 (11 CAL test days); decisions D21 second ruling (floor set on Stage A); spec reviewer_response "Not attempted tonight" (leave-one-day-out)
```

## Block 8 (residual definitions: one error model for the fit, one for reporting)
ANCHOR: `The pass band for a hold-out case is $2\sigma_{\ln}$, with $\sigma_{\ln}$ = 0.05 for NO\textsubscript{x} and 0.10 for CO. These are floors set above the pooled replicate scatter of 0.017 and 0.059 (Sec.~\ref{sec:reduction}).`
ACTION: replace
TEXT:
```latex
The fit and the report use the residual differently, on purpose. The fit weight $\sigma_\mathrm{fit}$ includes the
allowance for what the network cannot represent. The report asks how close the model comes to the measurement's own
repeatability: for each set we give the mean $\ln$ ratio (bias), the root-mean-square $\ln$ ratio (RMS error), the
share of cases within $2\sigma_{\ln}$, with $\sigma_{\ln}$ = 0.05 for NO\textsubscript{x} and 0.10 for CO (floors
set above the pooled replicate scatter of 0.017 and 0.059, Sec.~\ref{sec:reduction}), and the share within a factor of
two. The factor of two ($\ln 2 = 0.69$) is a coarse test, about 40 times the NO\textsubscript{x} replicate scatter,
and is listed last.
% src: data/processed/calibration/2026-12-11_stageb/README.md lines 7, 11, 48 (sigma_ln floors and pooled values, sigma_fit 0.206 / 0.224, band = |ln ratio| <= 2 sigma_ln); r2 review sec. 4 "Hold-out honesty"; 0.69/0.017 = 40
```

## Block 9 (screening, fitter, profile band)
ANCHOR: `The four free parameters are then fitted by Nelder-Mead on the calibration set (57 cases, number of evaluations to be inserted).` through `Leave-one-fuel-out and leave-one-level-out folds repeat the fit.` (rest of the paragraph)
ACTION: replace
TEXT:
```latex
The screening was run on an earlier version of the network with $S_0$, $S_1$, $q$ and $L_e$ free; it is used here
only to choose which inputs to free. The parameters are fitted by bounded trust-region least squares on the Huber
residuals, from four starts. All four starts reach the same minimum (objective 1.124, condition number 4.1, no
parameter at a bound, no step in the objective at a step of $2\times10^{-3}$ in any parameter), in 176 network
evaluations per start. The uncertainty of a parameter is its profile band: the parameter is stepped with the others
re-optimised, and the band is where the summed squared residual stays within one unit of its minimum
($\Delta\chi^2 = 1$). Because the objective is the mean over the $N$ calibration cases and two species, this is a rise of
$1/(2N)$ in the objective, about 0.01, not of 1. The band assumes independent cases. Cases from one test day share
errors, so we also compute a covariance clustered by test day and quote the larger of the two; with 11 days, 95~\%
intervals use Student's $t$ with 10 degrees of freedom (2.23).
% src: data/processed/calibration/2026-12-11_stageb/README.md line 19 (theta*, J 1.1244, 176 evaluations, converged, starts agree); findings F18 (4/4 starts, condition 4.1, max |dJ| 6e-4 per 2e-3 step, no bound), F18b (verified); docs/specs/crn_stage_b.md sec. 0 (trust-region least squares, Huber, 4 starts); decisions D35 (delta chi2 = 1 = delta J 1/(2 N_cal) = 0.0096 for N_cal 52); docs/analysis/t93_2026-12-13/README.md sec. 2 (CR1 day-clustered, larger of iid and clustered, t(10) 2.23)
% note: profiles and the day-clustered covariance exist for the two-mode fit only (F25); baseline sigmas are conditional Gauss-Newton (F18b)
```

## Block 10 (identifiability paragraph with [U6]; parameter table)
ANCHOR: `Not every free parameter is identified by the data, and the screening shows why.` through `The next step is a re-parameterised fit in which $r_m$ and the flame-zone share are free alongside $S_0$ and $L_e$, with $q$ and $S_1$ fixed.` (the whole paragraph)
ACTION: replace
TEXT:
```latex
The screening explains the choice of free parameters. For CO the entrainment length dominates ($\mu^* = 4.25$ in
$\ln$-ratio units over its range, against 0.65 for the next input). For NO\textsubscript{x}, every parameter of the
earlier version ranked below five flow-field and air-split inputs: $\mu^*$ is 1.01 for $r_m$, 0.79 for the pilot air
share, 0.51 for the return split $b$, 0.49 for $r_p$ and 0.42 for the flame-zone share, against 0.21 or less for
$S_0$, $S_1$, $q$ and $L_e$. The heat-loss multiplier acts on the sample temperature ($\mu^* = 10.1$) and hardly on
the emission indices. Hence $r_m$ is freed and $q$ fixed. The other four flow-field inputs stay assumed, so the
NO\textsubscript{x} level still rests partly on assumed recirculation; they are reported with their ranges.

Table~\ref{tab:params} gives the fitted values. In the baseline network all four parameters are identified, with
correlations of at most about 0.45. In the two-mode network $S_{366}$, $L_e$, $r_m$ and $\kappa_d$ are identified,
and setting $\kappa_d = 0$ raises $\chi^2$ by 7.6. The unmixedness at 589~K is not identified there: the eight
calibration cases at 589~K hardly respond to it once the near-stoichiometric bin is present, and only an upper bound
is given. Clustering by test day widens the uncertainty of $S_{366}$ and $L_e$ by about 45~\%.

\begin{table}[t]
\caption{Fitted parameters. Baseline: conditional 1$\sigma$ from the curvature of the fit. Two-mode: 1$\sigma$, the
larger of the independent-case and the test-day-clustered value; for $\kappa_d$ the profile band
($\Delta\chi^2 = 1$).}
\label{tab:params}
\centering\small
\begin{tabular}{lcc}
\hline
Parameter & Baseline & Two-mode \\
\hline
$S_{366}$ & 0.155 $\pm$ 0.007 & 0.160 $\pm$ 0.012 \\
$S_{589}$ & 0.092 $\pm$ 0.012 & $\le$ 0.10, not identified \\
$L_e$ [m] & 0.714 $\pm$ 0.037 & 0.72 $\pm$ 0.06 \\
$r_m$ & 0.082 $\pm$ 0.009 & 0.095 $\pm$ 0.010 \\
$\kappa_d$ [$10^{-4}$~K$^{-1}$] & 0 (not in model) & 5.7 $\pm$ 1.8 \\
$f$(589~K) & -- & 0.13 $\pm$ 0.04 \\
$q$ (fixed) & 2.0 & 2.0 \\
\hline
\end{tabular}
\end{table}
% src: Morris: data/processed/calibration/2026-12-09_d21/morris.csv config all and README Morris table (co: L_e 4.254, r_p 0.6452; nox: r_m 1.008, a_pilot 0.7863, r_back_main 0.5113, r_p 0.4863, flame zone 0.4227, S0 0.2101, S1 0.0931, q 0.0729, L_e 0.025; T_sample: q 10.09); findings F12
% src: baseline theta and conditional GN sigmas: findings F18b (S_366 0.155 +/- 0.007, S_589 0.092 +/- 0.012, L_e 0.714 +/- 0.037 m, r_m 0.082 +/- 0.009; correlations about +/-0.45); run 2026-12-11_stageb fit.json. Not day-clustered, no profiles (F18b (2), (5)).
% src: two-mode: docs/analysis/t93_2026-12-13/README.md sec. 1 (kappa_d profile band 3.15-6.74e-4, quote (5.7 +/- 1.8)e-4, f = kappa_d x 223 K = 0.13 +/- 0.04, kappa_d = 0 costs delta chi2 7.6) and sec. 2 table (S_366 0.0122, L_e 0.0626, r_m 0.0099 iid, S_589 0.014 + 0.085 -> <= 0.10; cluster/iid ratio S_366 1.44, L_e 1.47); findings F23b (1) (S_589 not identified, case-49 slice 0.4 %), F25
```

## Block 11 (results: fuel-heating subsection, the "does not explain it either" sentence)
ANCHOR: `McDonald et al.\ found that thermal NO alone cannot explain this rise.` through `The reactor network does not explain it either (Sec.~\ref{sec:results_model}).`
ACTION: replace
TEXT:
```latex
McDonald et al.\ found that the added sensible heat of the fuel cannot explain this rise through thermal NO. The
reactor network locates a mechanism that can: a small share of the main fuel burning near stoichiometric that grows
with fuel temperature (Sec.~\ref{sec:results_model}).
% src: docs/literature/mcdonald_prior_work.md section 1a (AIAA 2021-3480: "the thermal NOX mechanism alone cannot be responsible"; ~5 K per 100 K fuel T); findings F23, F25
% CITE-NEEDED: McDonald et al. (unpublished manuscript) -- confirm citability (existing flag)
```

## Block 12 (pressure: model exponent)
ANCHOR: `The calibrated network gives $n = 0.33$ for both fuels on the same matched pairs.` through `Its pressure response is a limit of the model, and no model exponent is reported elsewhere.`
ACTION: replace
TEXT:
```latex
On the same matched pairs the baseline network gives $n = 0.29$ for Jet~A and 0.28 for GS190, half the measured
0.57 and two thirds of 0.43. The two-mode network gives 0.27 and 0.22, so the near-stoichiometric bin does not raise
the exponent; it lowers it slightly.
% src: findings F18 (Stage B 0.29 Jet A, 0.28 GS190), F18b (3) (0.300 on the measured sigma_n weighting, plain mean 0.29), F21 (E1 0.272, 0.219; F23 run not re-reported, the lowS run left the exponent as F21 [TO CHECK: confirm from 2026-12-13_stageb_e1_lowS if the integrator needs the lowS value])
```

ANCHOR: `In the network, NO forms only in the near-stoichiometric pilot banks and the recirculation zone, close to equilibrium, and not in the main bins (Sec.~\ref{sec:results_model}).` through `That analysis is forthcoming and is not a result of this paper.`
ACTION: replace
TEXT:
```latex
The low model exponent has a clear cause. In the network, NO forms in well-stirred reactors near stoichiometric,
in the pilot banks, the recirculation zone and, in the two-mode network, the near-stoichiometric main bin. An isolated
stoichiometric reactor at these conditions has an exponent of only 0.14--0.17, and one at $\phi = 0.9$ of 0.26--0.30.
An exponent near 0.5--0.6 needs thermal NO formed after the flame, in hot, moderately lean gas that stays hot for a
finite time before it is diluted, which is Correa's argument~\cite{correaReviewNOxFormation1993}. The network has no
such residence time: its mixer brings pilot and main products together instantly and without volume. The same
element is the reason the network over-predicts pilot-only CO (Sec.~\ref{sec:results_model}), so both errors point
to one missing piece, a mixing zone of finite length. This also qualifies the fuel-temperature mechanism. If the
extra NO of heated fuel formed in near-stoichiometric pockets alone, the exponent would fall with fuel heating; if it
forms as post-flame NO behind those pockets, it would rise. Measuring $n$ at 366~K separates the two.
% src: isolated PSR exponents: docs/specs/crn_stage_b.md sec. 2.3 table (skeletal mechanism, T3 757 K, n_NO 10 -> 20 bar: phi 1.0 0.14-0.17, phi 0.9 0.26-0.30; undiluted post-flame phi 0.9 0.41 at 1 ms) [Medium: one design check, scratch scripts]; "So n belongs to element E5, a finite-rate quench mixer" (same section); Correa 1993 Fig. 18 and conclusions 4-5 [Verified] via positioning_sources.md section A
% src: pilot-only CO and the volumeless mixer: crn_stage_a.md ruling 13.4; [Medium] the falsification test (n at 366 K) is r2 review sec. 5 and an inference, not a result
```

## Block 13 (model results: pre-calibration paragraph)
ANCHOR: `Prior to calibration, the network reproduces the Jet~A pilot-and-main data to within a factor of two at the median.` through `$L_e$ shifts the median CO ratio from 0.15 to 6 between 0.1 and 1~m, while NO\textsubscript{x} stays within 2~\%.` (the whole paragraph)
ACTION: replace
TEXT:
```latex
Two features of the network set its output. NO\textsubscript{x} is made where the gas is near stoichiometric,
in the pilot and the recirculation zone, and its level is set mainly by the recirculation: lean main products returned
to the pilot root lower it. CO is set by the film: in the earlier version of the network, moving $L_e$ from 0.1 to
1~m changed the median CO ratio from 0.15 to 6 while NO\textsubscript{x} stayed within 2~\%.
% src: docs/specs/crn_stage_a.md sec. 13 (NO in pilot banks and R; main bins 0-23 ppm) and sec. 12.1 (L_e scan: CO 0.145 -> 6.1, NOx 1.17 -> 1.19); Morris r_m top NOx input (F12). Per-zone budget for the baseline: WP7 (pending); replace "earlier version" numbers if WP7 gives baseline values.
```

## Block 14 (calibrated parameters with [U6])
ANCHOR: `When calibrated on Jet~A at 366 and 589~K, the parameters $S_0$, $S_1$, $q$ and $L_e$ take values still to be inserted, with profile bounds to be inserted.` through `Parameters at a range limit are to be stated.`
ACTION: replace
TEXT:
```latex
The calibrated parameters are in Table~\ref{tab:params}; none sits at a range limit.
% src: findings F18 ("no parameter at a bound"), F23 (two-mode: no parameter at a bound)
```
(Keep the following sentences from "The NO\textsubscript{x} result depends on inputs that are not fitted." to "$q$ is weak for both observables.", but change "These are $r_m$, the pilot air share" to "These are the pilot air share" and "They all rank above the four free parameters" to "They all ranked above the free parameters of the earlier version", since $r_m$ is now fitted and $q$ fixed; replace "$q$ is weak for both observables." by "$q$ is fixed (Sec.~\ref{sec:model}).")

## Block 15 (hold-out results: replace the factor-of-two paragraph)
ANCHOR: `Without refitting, the model keeps NO\textsubscript{x} within a factor of two for every pilot-and-main case at $\phi \ge 0.42$.` through `Pilot-only NO\textsubscript{x} is within a factor of two on 38~\% of the cases.`
ACTION: replace
TEXT:
```latex
Table~\ref{tab:holdout} lists the result for every set. On the calibration set the NO\textsubscript{x} bias is
zero and the RMS error 0.13 in $\ln$, i.e. about 13~\%, which is several times the replicate scatter of 0.017; 63~\%
of the cases fall within the replicate band. HEFA-SPK and the era check have as small a bias as the calibration set. The 478~K
interpolation is under-predicted by 15~\% with almost no case inside the band, and GS190 by 30~\%. CO is reproduced
with a bias of at most about 0.15 in $\ln$ on the calibration, 478~K, HEFA-SPK and era sets, and is over-predicted
by about 0.5 in $\ln$ (a factor of 1.6) for GS190, the weakest of the in-range sets. In the lean branch the network
gets the CO level right (bias 0.06) but under-predicts NO\textsubscript{x} by 40~\% (median ratio 0.60). At 2~MPa
NO\textsubscript{x} is 37~\% low, consistent with the low model exponent (Sec.~\ref{sec:results_pressure}).
Every pilot-and-main set except the lean branch lies within a factor of two for NO\textsubscript{x} on all cases.

\begin{table*}[t]
\caption{Baseline network against measurement per set: bias = mean $\ln(\mathrm{EI}_\mathrm{model}/\mathrm{EI}_\mathrm{meas})$,
RMS = root-mean-square of the same, band = share within $2\sigma_{\ln}$ (0.10 NO\textsubscript{x}, 0.20 CO), $\times 2$ = share within a factor of
two. Last column: NO\textsubscript{x} bias / RMS of the two-mode network.}
\label{tab:holdout}
\centering\small
\begin{tabular}{llr cccc cccc c}
\hline
Set & What it tests & $n$ & \multicolumn{4}{c}{NO\textsubscript{x}: bias, RMS, band, $\times 2$} & \multicolumn{4}{c}{CO: bias, RMS, band, $\times 2$} & Two-mode NO\textsubscript{x} \\
\hline
Calibration & fitted & 52 & +0.00 & 0.13 & 63\,\% & 100\,\% & +0.02 & 0.34 & 67\,\% & 94\,\% & +0.00 / 0.10 \\
Jet~A 478~K & interpolation & 19 & $-$0.15 & 0.16 & 16\,\% & 100\,\% & $-$0.09 & 0.16 & 79\,\% & 100\,\% & $-$0.08 / 0.09 \\
HEFA-SPK & fuel, Jet~A chemistry & 38 & +0.05 & 0.16 & 61\,\% & 100\,\% & $-$0.10 & 0.21 & 92\,\% & 95\,\% & +0.07 / 0.16 \\
GS190 & fuel, Jet~A chemistry & 19 & $-$0.30 & 0.32 & 5\,\% & 100\,\% & +0.50 & 0.56 & 11\,\% & 84\,\% & $-$0.24 / 0.27 \\
Era 2026/2025 & consistency, overlaps cal. & 71 & +0.01 & 0.16 & 38\,\% & 100\,\% & $-$0.14 & 0.16 & 87\,\% & 100\,\% & +0.03 / 0.12 \\
2~MPa & pressure extrapolation & 5 & $-$0.44 & 0.44 & 0\,\% & 100\,\% & +0.40 & 0.54 & 40\,\% & 80\,\% & $-$0.32 / 0.32 \\
Lean, $\phi < 0.42$ & extrapolation & 43 & $-$0.53 & 0.65 & 9\,\% & 72\,\% & +0.06 & 0.47 & 40\,\% & 86\,\% & $-$0.48 / 0.55 \\
Pilot-only & mode extrapolation & 16 & +0.48 & 0.59 & 0\,\% & 56\,\% & +1.93 & 1.96 & 0\,\% & 0\,\% & +0.87 / 0.88 \\
\hline
\end{tabular}
\end{table*}
% src: computed 2026-12-15 from data/processed/calibration/2026-12-11_stageb/residuals_final.csv (set membership by the ';'-separated set column; ln(EI_model/EI_meas); band |ln| <= 2 sigma_ln with sigma_ln 0.05/0.10 per README line 7); medians and factor-2 shares match holdout.csv config all (e.g. CAL NOx 1.0006 / 1.0, H-GS190 NOx 0.751, H-LEAN NOx 0.600 / 0.721, H-PO CO 6.65 / 0.0)
% src: two-mode column: same computation on data/processed/calibration/2026-12-13_stageb_e1_lowS/residuals_final.csv (261-case data set: GS190 n 21, era 72, lean 44; other n equal)
% TO ADD: regression baseline (ln EI ~ phi + T_fuel per fuel, fitted on the calibration set) scored with the same bias / RMS per set (r2 required item); not in any run folder
```

## Block 16 (the fuel-temperature slope and the mechanism; replaces the "structural" paragraph)
ANCHOR: `The network reproduces the NO\textsubscript{x} level and the CO trends.` through `This paper does not attribute the fuel-temperature NO\textsubscript{x} rise with the model.` (end of the paragraph)
ACTION: replace
TEXT:
```latex
The baseline network reproduces the levels but not the response to fuel heating. At matched $\phi$ it gives
0.013~g\,kg$^{-1}$\,K$^{-1}$ for Jet~A against the measured 0.042, i.e. 31~\% of the slope (95~\% interval over
resampled test days 23--46~\%), and 57~\% and 44~\% for HEFA-SPK and GS190. The calibration medians show the same
drift: the model-to-measured NO\textsubscript{x} ratio is 1.05 at 366~K and 0.82 at 589~K. This is the structural
limit of Sec.~\ref{sec:model_twomode}: the network has no hot main gas for heating to act on.

We therefore state a hypothesis and test it in the network: heating the fuel makes a growing share of the main fuel
burn near stoichiometric. The two-mode network adds this one element and refits. The data choose
$\kappa_d = (5.7 \pm 1.8)\times10^{-4}$~K$^{-1}$, so about 13~\% ($\pm 4$~\%) of the main fuel burns near
stoichiometric at 589~K, well below the 60~\% we had set in advance as the share at which the picture would become
implausible. Removing the element ($\kappa_d = 0$) raises $\chi^2$ by 7.6. The evidence for the hypothesis is the
slope, which is not a fit target:
\begin{itemize}
\item For Jet~A the network now gives 64~\% of the measured slope (95~\% interval 50--89~\%). Resampling the test days
jointly for both networks, the gain over the baseline is 35 percentage points (95~\% interval 26--48), and no resample
gives a gain at or below zero. Within single test days the shares are 59 and 27~\%, so the gain is not an artefact of
pooling days.
\item For the two fuels that were not in the calibration it gives 109~\% (HEFA-SPK) and 115~\% (GS190) of the
measured slope, against 57 and 44~\% in the baseline. The element is the same for every fuel, so this is a genuine
transfer, but each fuel rests on three test days and these are point values.
\item The 478~K set, which tests the linear form of Eq.~\eqref{eq:fd} against an effect that saturates, moves from a
bias of $-0.15$ to $-0.08$ in $\ln$ NO\textsubscript{x}, and the share inside the replicate band from 16 to 58~\%.
\end{itemize}
The hypothesis also has limits that the reader should weigh. Of the 92 Jet~A cases in the slope, 52 are calibration
cases, and 60 of the 89 used in the paired comparison come from two 2026 test days. The Jet~A share depends on the
campaign era (57, 90, 64 and 165~\% for 2026, 2025, 2022 and 2021, each on two or three days). On the total misfit,
rather than on the slope, the gain over the baseline is not significant when cases are grouped by test day, and one
day carries more than half of it. Finally, the gain needs freedom in the unmixedness at 589~K: with $S_{589}$ held at
the baseline value, the fit chooses $f(589~\mathrm{K})$ of only 0.03 and recovers 35~\% of the slope. The data thus
favour a hot main fuel that is both partly near stoichiometric and otherwise well mixed, but they cannot fix how well
mixed.

The element has a cost. To carry the slope the fit raises the main recirculation fraction from 0.082 to 0.095, and
pilot-only NO\textsubscript{x}, which is very sensitive to it, rises from 1.5 to 2.4 times the measurement. The
near-stoichiometric bin itself plays no part there, since no main fuel flows in pilot-only operation. GS190 CO within
a factor of two falls from 84 to 71~\% of the cases, and the lean-branch CO median from 1.03 to 1.19 times the
measurement. For these reasons the baseline network stays the quoted model for levels and CO, and the two-mode
network is the mechanism result.

The network shows that a near-stoichiometric share of the main fuel is sufficient to carry the fuel-temperature rise
across three fuels. It does not show that this is what happens in the flame, and four alternatives remain open.
First, the spray may change near the fuel's boiling range: the heated Jet~A at 589~K is above its atmospheric final
boiling point of 562~K~\cite{murdockFuelTemperatureSoot2026}, though at 1~MPa the boiling range is higher and whether
the spray flashes is not established; a vaporisation effect would track each fuel's distillation curve. Second, the
flame may move: with fuel heating the main-flame reaction zone moves inward toward the inner recirculation zone while
the recirculation zone keeps its size~\cite{philoEffectFuelTemperature2023}, which changes how main gas meets hot
pilot products without changing the recirculation the network uses. Third, the effect may belong partly to the pilot:
$T_\mathrm{fuel}$ is a flow-weighted mean, the circuits are heated independently, and the network places the effect in
the main circuit by construction; heating only the main or only the pilot circuit at fixed $\phi$ would separate the
two. Fourth, heating may change the unmixedness of the whole main spray rather than create a separate mode; the
589~K unmixedness is not identified by these data, so they cannot distinguish a broader distribution from a second
mode. Local fuel-air measurements, for example fuel PLIF at 366 and 589~K, would.
% src: baseline slope: findings F18 (0.013 vs 0.042 g/kg/K, 31 %; HEFA 57 %, GS190 44 %; CAL NOx 1.05 at 366 K vs 0.82 at 589 K), F18b (1); docs/analysis/t93_2026-12-13/README.md sec. 3 (Stage B 31 % (23-46); E1 64 % (50-89); paired +34.7 pts, 95 % CI 25.9-48.3, P(<= 0) = 0; within-day 59 / 27 %; HEFA 109 %, GS190 115 % point estimates on 3 days; per-era 57/90/64/165 %; 52 of 92 in-sample; 60 of 89 on two 2026 days)
% src: kappa_d, f, delta chi2 7.6: t93 README sec. 1; falsifier f(589 K) > 0.6: docs/specs/crn_stage_b.md sec. 2.3 (stated before the fit, [Medium] magnitude)
% src: H-T two-mode bias / band: computed 2026-12-15 from residuals_final.csv of both runs (Stage B -0.15, 16 %; E1 -0.08, 58 %)
% src: day-level J test not significant: findings F23b (2) (t 1.49 and 1.75 on 10 dof; one day 2022-07-01 gives 56 %); F25 (3) (slope gain robust, total misfit not)
% src: S_589 held at 0.092: findings F22 (kappa_d 1.5e-4, f(589 K) 0.03, Jet A 35 %)
% src: cost: t93 README sec. 4 (r_m 0.082 -> 0.095 carries ~99 % of the pilot-only rise; kappa_d = 0 identical; H-PO 1.54 -> 2.39); GS190 CO x2 84 -> 71 % and lean CO median 1.03 -> 1.19: computed from the two residuals_final.csv (F23 gives 0.71 and 1.19)
% src: alternatives: Murdock GT2026 (references/2026_TurboExpo_Murdock_LII.txt Table 1: Jet A mean BP 493.1 K, final BP 561.8 K at 0.1 MPa; text "jet penetration decreases rapidly as fuel temperatures approach the boiling point"); Philo 2023 via docs/literature/comrad_library.md (philo2023fuel: main flame wings move downstream and inward with fuel T) and comrad_flowfield_inputs.md (IRZ size insensitive to fuel temperature, Sec. 4.1, Fig. 13(b) [Read]); r2 review sec. 4-5 (pilot/main split, unmixedness sign, PLIF, volatility test)
% [Medium] "boiling range higher at 1 MPa, flashing not established": reasoned, no vapour-pressure curve in the repo (crn_stage_b.md table E4 [Low])
```

## Block 17 (pilot-only CO: update numbers, keep "structural")
ANCHOR: `Pilot-only CO is reported only as a bound.` through `After calibration, the median is still 23 times.`
ACTION: replace
TEXT:
```latex
Pilot-only CO is reported only as a bound. The pilot at $\phi$ near 2 makes 7--11~\% CO, and the volumeless mixer
quenches it with the main air to about 1000~K, where it freezes. The calibrated baseline network over-predicts
pilot-only CO by a factor of 6.7 at the median (no case within a factor of two) and NO\textsubscript{x} by 1.5.
% src: crn_stage_a.md ruling 13.4 (pilot phi near 2, 7-11 % CO, quench to ~1000 K); data/processed/calibration/2026-12-11_stageb/holdout.csv H-PO all (median_ratio_co 6.653, frac_inside_factor2_co 0.0, median_ratio_nox 1.538)
```
(The next three sentences, "The excess is structural and not parametric. A finite-length quench mixer is the identified remedy. Exit CO in pilot-only operation is therefore a bound conditional on the quench representation.", stay unchanged.)

## Block 18 (lean branch: replace stale [U6] and Stage A failure reading)
ANCHOR: `The lean pilot-and-main branch, $\phi < 0.42$, is a model limit.` through `These cases are the ones whose combustion efficiency falls below 99.8~\% (Sec.~\ref{sec:results_phi}).`
ACTION: replace
TEXT:
```latex
The lean pilot-and-main branch, $\phi < 0.42$, lies outside the calibration range, and its 43 cases are a prediction.
These are the cases whose combustion efficiency falls below 99.8~\% (Sec.~\ref{sec:results_phi}). The baseline
network predicts their CO level well (median ratio 1.03, 86~\% within a factor of two) but under-predicts
NO\textsubscript{x} (median ratio 0.60), and it misses the trend of lean CO with fuel temperature: the model is flat
($+0.03$ in $\ln$ per 100~K), the measurement falls ($-0.42$). An earlier version of the network over-predicted lean
CO by a factor of 3.4; most of that came from lean reactors falling onto the extinguished branch at the start of the
solution, which the extinction-split treatment removes.
% src: data/processed/calibration/2026-12-11_stageb/holdout.csv H-LEAN all (n 43, NOx 0.600, CO 1.028, CO x2 0.860); findings F18 (Stage A lean CO 3.49 / 21 %, "mostly the cold-start artefact of F15"), F18b (4) (lean CO slope model +0.03, measured -0.42 ln per 100 K, Jet A, phi-adjusted)
```

ANCHOR: `The chemistry is not the cause.` through `The lean branch is not part of the calibration claim.` (rest of the paragraph)
ACTION: replace
TEXT:
```latex
The chemistry is not a large lever: replacing the 71-species mechanism with the detailed one (201 species, 1589
reactions) on 17 cases changed the median CO ratio by 6~\% in the lean branch and 4~\% at nominal $\phi$, in the
earlier version of the network. The remaining lean errors, NO\textsubscript{x} too low and a flat CO trend, point to
what a chain of homogeneous reactors does not capture near the lean limit: local extinction and re-ignition of main
pockets, and the interaction of the main flame with the pilot products. The lean branch is reported, not claimed.
% src: docs/specs/crn_stage_a.md sec. 16 and 16.1 (T65: lean CO 3.37 -> 3.56, +5.7 %; nominal 0.924 -> 0.958, +3.7 %; 17 cases); docs/analysis/insight/A_mechanisms.md (c) (candidates) [Medium]
```

## Block 19 (Conclusion: fuel-temperature sentences)
ANCHOR: `The reactor network does not reproduce this rise, capturing 8~\% of the Jet~A slope.` through `The attribution therefore awaits a per-zone NO budget.`
ACTION: replace
TEXT:
```latex
A reactor network that forms NO only in the pilot and the recirculation zone reproduces 31~\% of this rise. Letting
a share of the main fuel that grows with fuel temperature burn near stoichiometric, about 13~\% at 589~K, raises this
to 64~\% for Jet~A and to about the full measured rise for HEFA-SPK and GS190, which were not in the calibration. We
read this as support for the hypothesis that fuel heating makes part of the main fuel burn near stoichiometric,
plausibly through a change of the spray. It is a sufficient mechanism, not a demonstrated one: vaporisation near the
boiling range, a shift of the main flame, a pilot share of the effect, or a broader main-fuel distribution remain open.
% src: findings F18 (31 %), F25 / t93 README sec. 1, 3 (f 0.13, Jet A 64 %, HEFA 109 %, GS190 115 % point values); alternatives as Block 16
```

## Block 20 (Conclusion: CO paragraph [U6] and pilot-only factors)
ANCHOR: `Pilot-and-main exit CO is quantified within (bound to be inserted).` through `That representation overpredicts pilot-only CO by a factor of 49 before calibration and by 23 after calibration.`
ACTION: replace
TEXT:
```latex
For pilot-and-main operation the network reproduces exit CO with a bias of at most about 15~\% on the calibration
and the in-range hold-outs except GS190 (60~\% high); pilot-only exit CO is a bound conditional on the quench
representation, which over-predicts it by a factor of about 7.
% src: computed from 2026-12-11_stageb/residuals_final.csv (CO bias CAL +0.02, H-T -0.09, H-HEFA -0.10, H-ERA -0.14, H-GS190 +0.50 -> median ratio 1.58); holdout.csv H-PO median_ratio_co 6.65
```

## Block 21 (Conclusion: pressure sentence)
ANCHOR: `On the same pairs, the network gives 0.33, which is too low for both fuels.`
ACTION: replace
TEXT:
```latex
The network gives 0.29, half the Jet~A value, because it forms NO in well-stirred near-stoichiometric reactors and
mixes their products instantly; a measured exponent near 0.5--0.6 points to NO formed after the flame in hot gas that
stays hot for a finite time, which a mixing zone of finite length would add.
% src: findings F18 (0.29 Jet A, 0.28 GS190); crn_stage_b.md sec. 2.3 (PSR exponents, E5 quench mixer); Correa 1993 [Verified]
```

## Block 22 (Conclusion: the two model paragraphs)
ANCHOR: `Before calibration, a seven-element reactor network with four global parameters reproduces the Jet~A pilot-and-main NO\textsubscript{x} and CO within a factor of two, with median ratios of 1.25 and 1.03.` through `The cause is under test.` (the whole paragraph)
ACTION: replace
TEXT:
```latex
A reactor network with four calibrated parameters, calibrated on 52 Jet~A cases at 366 and 589~K, predicts the
held-out cases without refitting. For NO\textsubscript{x} the bias is within 15~\% on the 478~K, HEFA-SPK and era
sets and 30~\% low for GS190, with RMS errors of 0.16--0.32 in $\ln$ on the held-out sets, several times the replicate scatter; every
in-range case lies within a factor of two. CO is reproduced on the same sets except GS190. The model also predicts
the CO level of the lean branch, outside its calibration range, but under-predicts its NO\textsubscript{x} by 40~\%.
The HEFA-SPK and GS190 results use the Jet~A mechanism and test the injector, not the fuel chemistry. The
NO\textsubscript{x} level rests partly on assumed recirculation and air-split inputs, which are carried with their
ranges, and CO on the film entrainment length. The parameters are identified, with the unmixedness of the hot main
fuel the exception once the near-stoichiometric share is present.
% src: Block 15 table (computed from 2026-12-11_stageb/residuals_final.csv); Table params (F18b, F25)
```

## Block 23 (Conclusion: final sentence, resolve "parametric, not structural")
ANCHOR: `Every bound stated here is parametric except the pilot-only CO excess and the NO\textsubscript{x} slope miss, which are structural.`
ACTION: replace
TEXT:
```latex
The limits of the model are of two kinds. Some are parametric: the
recirculation and air-split inputs are assumed and carried with their ranges. Others are structural and are named as
such: the instantaneous mixer, which sets the low pressure exponent and the pilot-only CO excess, and the
representation of the main fuel, which without a near-stoichiometric share cannot respond to fuel heating.
% src: r2 review weakness 6; synthesis item 10 (contradiction); Blocks 12, 16, 17
```

## Block 24 (Abstract: model paragraph; for WP2, which owns the abstract length)
ANCHOR: `A physics-based chemical reactor network of the combustor and the sampling train was implemented in Cantera.` through `The film entrainment length governs CO.` (keep the paragraph's last sentence, "Referencing the measured indices ...")
ACTION: replace
TEXT:
```latex
A chemical reactor network of the combustor, calibrated with four parameters on Jet~A, predicts the NO\textsubscript{x}
of held-out fuel temperatures and fuels within 15--30~\% (HEFA-SPK and GS190 run on the Jet~A mechanism) and the CO
level including the lean branch, but only 31~\% of the fuel-temperature NO\textsubscript{x} rise and half the pressure
exponent. Letting about 13~\% of the main fuel burn near stoichiometric at 589~K, a share that grows with fuel
temperature, recovers 64~\% of the Jet~A rise and about all of it for the other two fuels, supporting a spray-driven
near-stoichiometric mechanism for the fuel-temperature effect.
% src: Blocks 15, 16 (Stage B bias -0.15/-0.30, 31 %, n 0.29; E1 f 0.13, 64 / 109 / 115 %)
```
