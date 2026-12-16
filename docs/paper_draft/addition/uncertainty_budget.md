# Uncertainty budget for the paper (reviewer round 7, measurement uncertainty)

<!-- src: docs/analysis/reviewer_2026-12-16/t166_uncertainty_budget.md (sections 1-5; numbers from t166_uncertainty_budget.py and its output file). Analyzer bound +/-5 % is [Low]: no NO/NO2/CO span on record, MKS per-gas figure not in hand; replace with the manual value and the span check result when available. -->

ANCHOR: Section "Reduction, Film Balance and Uncertainty", directly after the paragraph beginning "The uncertainty of the results has four parts." (ending "...reported only as a diagnostic of the step.")

ACTION: insert after

TEXT:

Table~\ref{tab:unc_budget} collects these terms for each comparison the paper makes and states which of them cancel. Two of them need a number. No span check of the NO, NO\textsubscript{2} and CO channels is on record for any campaign. The calibration is the manufacturer's reference set, and the daily checks are a zero and background only. We therefore bound the gain of each channel by 5~\% of reading for NO and CO and 10~\% for NO\textsubscript{2}. NO\textsubscript{2} is 8~\% of NO\textsubscript{x} by mass (median), so NO\textsubscript{x} carries about 5~\%. This is about the spread that the choice of reference spectra alone produces on the same spectra (NO 3~\%, CO 1~\%, NO\textsubscript{2} 8~\%), not a measured figure, and a span check through the sampling line is planned. A gain error scales every emission index of a campaign by the same factor, so it cancels in slopes, in ratios within a day and in the pressure pairs, and it only enters absolute levels. The second number is the effect of the metering step on emission levels at a labelled equivalence ratio. With $\mathrm{d}\ln \mathrm{EI_{NOx}}/\mathrm{d}\phi = 4.9$ and $\mathrm{d}\ln \mathrm{EI_{CO}}/\mathrm{d}\phi = -22$ from the Jet~A data, a 5~\% error in $\phi$ near 0.49 is worth 11~\% in NO\textsubscript{x} and a factor of 1.7 in CO. This matters for the fuel comparisons because the fuels did not run in the same campaigns. GS190 ran only in 2022 and HEFA-SPK only in 2025--2026, so each shares a metering era with only part of the Jet~A data. Matched against Jet~A of its own era, HEFA-SPK gives 0.98 times the Jet~A NO\textsubscript{x} and 1.16 times its CO, and GS190 gives 1.00 and 0.92. Matched against the other era, the same ratios become 0.91 and 1.64 for HEFA-SPK and 1.02 and 0.61 for GS190. The difference corresponds to a $\phi$ offset of 3 to 3.6~\% in the direction of the metering step, so the emission data are consistent with the step, although configuration changes between the campaigns also enter this difference. The Jet~A fuel-temperature slope, the break near 450~K, the rise of 48 to 69~\% and the fall of CO with fuel temperature lie well outside the budget, and the Jet~A pressure exponent of 0.5 to 0.6 survives. The differences between the fuels do not. The fuel-temperature slopes of HEFA-SPK and GS190 differ from Jet~A by about one day-level standard deviation, the CO ratios of the same era (1.16 and 0.92) rest on three days each, and one of the three HEFA-SPK days reverses the ordering. The CO ordering of the fuels is therefore an observation, not a result.

\begin{table}[t]
\centering
\caption{Uncertainty budget per comparison. Values in $\ln$ EI (0.01 = 1~\%) unless stated. Era: metering campaign, 2020--2022 or 2025--2026. Terms marked $^{*}$ are bounds, not measured.}
\label{tab:unc_budget}
\footnotesize
\begin{tabular}{p{3.3cm}p{4.6cm}p{2.4cm}l}
\hline
Comparison & Terms that do not cancel & Combined & Outcome \\
\hline
Jet~A NO\textsubscript{x} slope, 0.041~g/kg/K & day 0.005, gain$^{*}$ 0.002, linearity$^{*}$ 0.002, era 0.003 (g/kg/K) & $\pm$0.007~g/kg/K & resolved \\
Break near 450~K & gain cancels; break 443--452~K over data subsets & $\pm$5~K & resolved \\
CO fall with $T_{fuel}$ & replicate 0.06, day & 19 $\pm$ 3~\%/100~K & resolved \\
Jet~A pressure exponent, 0.57 & pairs, configuration, linearity$^{*}$ 0.03 & 0.05--0.10 & resolved as 0.5--0.6 \\
HEFA-SPK and GS190 slopes & day 0.016 and 0.021 (three days each) & $\pm$0.02~g/kg/K & not resolved \\
NO\textsubscript{x} between fuels, same era & day, $H/C$ 0.01 & $\pm$0.03 to 0.07 & no difference \\
CO between fuels, same era & day, replicate 0.06 & $\pm$0.10 & not resolved \\
Any level across eras & metering step, one-sided & NO\textsubscript{x} 0.12, CO 0.53 & dominates \\
Absolute EI\textsubscript{NOx} & gain$^{*}$ 0.05, CO\textsubscript{2} span 0.02, sampling 0.02, $H/C$ 0.003 & $\pm$0.06 & bound \\
\hline
\end{tabular}
\end{table}
