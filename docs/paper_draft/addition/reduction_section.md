# WP8 proposed text: data reduction and uncertainty (reviewers r1 items 1, 3, 5; r4 section 2; synthesis 1, 6, 7)
% Facts: docs/findings.md F13, F19, F24, F25, F26, F27; docs/analysis/t93_2026-12-13/slope_bootstrap.md; docs/analysis/t51_drift_2026-12-11/{drift_timeseries.md, o2_signature.md, film_bias_era.md}; docs/data/o2_sensor.md
% Note for the architect: the day bootstrap reports a standard deviation (68 %), not a 95 % interval, for the measured slope. Text says "one standard deviation".
% Note: slope_bootstrap.md has NO measured within-day slope, only the model/measured ratio with a day fixed effect. Block (b) says so and does not invent a number.

## Block (a): fuel-temperature slope with day-level uncertainty

ANCHOR (Results, "Effect of Fuel Heating on the Pilot-and-Main Flame", replaces the sentence block ending "...(20 cases) and 0.016 ... for GS190 (3 cases only)."; the same change applies to the "0.040 ± 0.002" / "0.024 ± 0.006" sentences in the abstract-adjacent summary at main.tex line 114 and in the Conclusion near line 922)

ACTION: replace

TEXT:
NO\textsubscript{x} rises with fuel temperature at fixed equivalence ratio. For $\phi$ within 0.02 of 0.49,
a linear fit of EI\textsubscript{NOx} against $T_\mathrm{fuel}$ gives a slope of
0.041~$\pm$~0.005~g\,kg$^{-1}$\,K$^{-1}$ for Jet~A (90 cases on 12 test days, 298--584~K).
The uncertainty is the standard deviation of a bootstrap that resamples whole test days rather than single cases,
because cases from one day share the same rig state and are not independent. It is more than twice the pointwise
regression error of 0.002, which treats every case as independent. The HEFA-SPK slope is 0.024~g\,kg$^{-1}$\,K$^{-1}$
(20 cases on 3 days) and the GS190 slope 0.016~g\,kg$^{-1}$\,K$^{-1}$ (3 cases). For these two fuels, and for any
single campaign year with three days or fewer, there are too few test days for a usable interval, so the values are
point estimates only.

% src: slope_bootstrap.md run e1, Jet A all/EI_NOx: n 92 cases, 12 days, "meas slope boot mean +- std" 0.04118 +- 0.0052 (this band is the F13 band phi 0.47-0.51; the 90-case 0.040 +- 0.002 fit is the OLS in abstract_number_check.md line 3, same data family, the day-level sd is taken from the bootstrap and applied to the 0.041 point value: [Medium], architect to confirm that the 90-case OLS slope and the 92-case bootstrap slope are the same quantity to 0.001); HEFA 0.024 (F13) and GS190 0.016 (abstract_number_check.md) are point estimates, bootstrap sd 0.016 and 0.021 over 3 days each are unstable (slope_bootstrap.md reading item 4 and 6) and are deliberately not quoted
% src: pointwise error 0.002 = OLS standard error in the current text (abstract_number_check.md line 3)
% src for per-era (not in text, available if a reviewer asks): Jet A 2025 0.040 +- 0.011 (3 days), 2026 61 cases on 2 days no interval, 2021 0.027 +- 0.074 and 2022 0.092 +- 0.12 (3 days each, unusable)
% note: the same replacement is needed in the summary paragraph (line 114: "0.040 ± 0.002 ... Jet A and 0.024 ± 0.006 ... HEFA-SPK") and the Conclusion: write "0.041 ± 0.005 (day bootstrap, 12 days) for Jet A and 0.024 (3 days, point estimate) for HEFA-SPK". The narrower-band sentence "0.042 ± 0.002 (89 cases)" should read "0.042 ± 0.005 (89 cases, 11 to 12 days)" [Medium: the 0.0052 sd is for the 92/89-case set, F25 gives 0.04199 +- 0.0052 for the 89-case Stage B set].

## Block (b): within-day statement

ANCHOR: directly after the block (a) text, i.e. after "...so the values are point estimates only."

ACTION: insert after

TEXT:
The day bootstrap covers the variation between test days, which is the part a pointwise error ignores. Refitting
the model and the measurement with test day as a fixed effect, so that only the change within a day contributes,
gives the same picture: the ratio of modelled to measured slope is 59~\% within days against 64~\% for the pooled fit.
We did not need to interpret the within-day measured slope on its own, and no separate interval for it is quoted.

% src: slope_bootstrap.md run e1, Jet A all EI_NOx: ratio 64 % (95 % CI 50-89), within-day (day fixed-effect) ratio 59 %; the file gives the model/measured ratio only, NOT the measured within-day slope itself. If the architect wants the measured within-day slope in g/kg/K, it needs a one-line refit (demeaned EI on demeaned T_fuel per day), not done here (no model or data runs).
% note: the ratio refers to model E1; if the paper's model section already quotes 64 %, this sentence duplicates it and could be cut to the first sentence.

## Block (c): closure step in "Metered Basis and Probe Representativeness"

ANCHOR: the paragraph beginning "The ratio drifts with the test campaign, not with the fuel." (replaces it entirely; the preceding paragraph on EI_met stays)

ACTION: replace

TEXT:
The ratio changes with the test campaign, not with the fuel, and it changes as a step rather than a drift. The dry
carbon ratio, measured over predicted CO\textsubscript{2} for complete combustion of the metered fuel and air, is 1.018 on the 2022
days and 0.973 on the 2025 and 2026 days, a drop of 4.6~\%. It is the same for Jet~A and HEFA-SPK once the fuel
hydrogen-to-carbon ratio is accounted for. The step sits between September 2022 and the start of the 2025 campaign
(30 September 2025). Within each campaign the daily medians are flat (interquartile range about 0.01). The
O\textsubscript{2} ratio moves the other way, from 1.044 to 1.094. Two fuel certificates of analysis, from March 2024
and October 2025, differ in density by 0.07~\% and in heating value by 0.04~\%, about sixty times too little to
explain the step, so a change of fuel lot is excluded. The analyzer method is unchanged over the whole period (the same
154 recorded columns, a single CO\textsubscript{2} column, identical cell temperature and pressure), so a change of
recipe is excluded as well. We do not use the O\textsubscript{2} channel to decide between the remaining
explanations. It is a separate sensor cell with a stated accuracy of $\pm$0.25~\% absolute, no calibration record
exists, and the manufacturer has noted that the sensor type was discontinued for poor reliability and that this unit
may not work. The remaining candidates are an error in the metered fuel-to-air ratio, for instance the fuel flow
meter scale or the air venturi constants, and a sampling or leak effect in the line. Both are consistent with the
carbon data and cannot be separated without a certified span gas through the line or the meter records. This is
unresolved.

The consequence for the results is limited. The emission indices are formed on the carbon-balance basis, which uses
the measured CO\textsubscript{2}, CO and UHC and not the metered flows, so they do not depend on the metered fuel-to-air ratio.
Only a CO\textsubscript{2} span error in the analyzer would change them, and none is on record. The metered-basis ratio
is therefore reported per campaign (1.018 for 2022, 0.973 for 2025--2026 in the dry carbon form above) as the statement
of probe representativeness, and the metered equivalence ratio carries a systematic uncertainty of about 3~\%
(one standard deviation) within each campaign, with a possible offset of 4.6~\% between the 2022 and the
2025--2026 campaigns.

% src: docs/findings.md F19 (Cd 1.018 2022 / 0.972 2025-26, day sd 0.004 / 0.008, step 4.6 %; fuel properties and condensation excluded; phi_metered systematic about 3 % 1 sigma per era, named 4.6 % offset), F26 (jump not drift; CO2 1.018 -> 0.973, O2 1.044 -> 1.094; flat within campaign, IQR ~0.01; step between 2022-09 and 2025-09-30), F24 (COA density 813.0 vs 813.6 kg/m3 = +0.07 %, net heat 43.227 vs 43.243 MJ/kg = +0.04 %; "~60x larger composition change"; FTIR PRN columns identical 154, single CO2 column, cell T/P unchanged), F27 (Electrovac SO-XX-250, accuracy 1 % of range = +/-0.25 % abs, no calibration record, MKS 2023-07-26 email), docs/data/o2_sensor.md; docs/analysis/t51_drift_2026-12-11/{drift_timeseries.md, o2_signature.md, film_bias_era.md}
% src: candidates: F19 ranked list (fuel coriolis gain or DAQ scaling; probe sampling) narrowed by F26 to "metered fuel/air ratio or a sampling/leak effect", downgraded by F27 because the O2 evidence is unverified: stated here as "remaining candidates, unresolved" [Medium]
% note on dropped content: the old text's beta values (0.84-0.88 vs 1.07-1.14), "attributed to metering or analyzer span", and the HEFA residue 0.02-0.05 were removed: beta is the same closure re-expressed (r = -0.95) and the film-mixing statement is carried by the film subsection; keep the beta sentence if the architect wants the link to the nitrogen-film subsection (it still holds, it is just redundant). The old sentence "within 5 % of one at the median for every fuel" is superseded by the per-era values; the overall medians in the preceding paragraph (0.973 Jet A, 0.954 HEFA, 1.006 GS190) stay.
% note: F19 says the metered-basis EI on three condensing days reads about 2.6 % high: those cases are already flagged and re-wetted, not repeated here.
% note: the paragraph in the film subsection that says the O2-based phi sits 9 % below metered "because the measured O2 exceeds the prediction. That excess is not yet explained" should add: "the O2 channel is a separate sensor of uncertain condition (see below)": one clause, no new numbers.

## Block (d): "Flags and Uncertainty"

ANCHOR: after the sentence ending "...kept as line-test candidates for the sampling-train check." (end of the first paragraph of the subsection); the existing text stays, this is a new paragraph

ACTION: insert after

TEXT:
The uncertainty of the results has four parts. First, the scatter of replicates: the pooled standard deviation of
$\ln$ EI of 0.017 for NO\textsubscript{x} and 0.059 for CO from same-day groups above, plus the within-case scatter of the 1~Hz samples. Second,
the day-to-day variation in the fuel-temperature slope, which is carried by the day bootstrap in
Section~\ref{sec:results_pm}: 0.005~g\,kg$^{-1}$\,K$^{-1}$ on 0.041 for Jet~A, and no interval for fuels or campaign years
with three test days or fewer. Third, the equivalence ratio, which comes from metered flows, has a systematic
uncertainty of about 3~\% (one standard deviation) within each campaign and a possible 4.6~\% offset between 2022 and
2025--2026, so it should be read as a label of the operating point, not a measurement known to better than that. The
emission indices do not carry this term because they are formed on the carbon balance. Fourth, the analyzer. The
FTIR span for CO\textsubscript{2}, NO and CO is not on record for any campaign, so a common span error cannot be excluded, and it
would scale every emission index in a campaign by the same factor. Separately, the O\textsubscript{2} channel is not used,
because its calibration is undocumented and the sensor is of doubtful condition. We did not propagate the uncertainty of
the facility flow meters beyond what enters the equivalence ratio systematic.

% src: replicate sd 0.017 / 0.059 (existing text, fit.json sigma_ln nox_pooled 0.01723, co_pooled 0.05927); day-level slope sd 0.0052 (slope_bootstrap.md, e1 Jet A all); phi systematic 3 % per era and 4.6 % offset (F19, F26); FTIR span: "no recipe or calibration files on crank" (F24) and no span record found (F19 ranked "FTIR CO2 span" among survivors); O2 sensor (F27, docs/data/o2_sensor.md)
% note: "span for CO2, NO and CO" is the architect's to confirm: the files cited speak about the CO2 span only. Safe version: "The FTIR span is not on record for any campaign". Use the safe version if unconfirmed [Medium].
% note: the last sentence (facility flow meter uncertainty not propagated) is a candid limitation, remove if the user prefers; it is not backed by a file and states what was not done.

## Block (e): fuel temperature is a mean over three circuits (r4)

ANCHOR: Test Matrix, after the sentence "Fuel temperature was set at three nominal levels, 366, 478 and 589~K, for the equivalence-ratio sweeps, and swept continuously from ambient for the fuel-temperature series."

ACTION: insert after

TEXT:
The fuel temperature reported throughout is the mass-flow-weighted mean over the three fuel sections (pilot primary, pilot
secondary and main), which were heated together. The data therefore cannot say whether the effect of heating comes through the
pilot, the main injector, or both.

% src: r4_insight.md section 2 (honest limitation); main.tex line 218 (three independently metered sections, T_fuel mass-flow-weighted average; verified). Remove or soften if WP3 shows a circuit split.
% note: pilot-only cases (T_fuel varies with pilot only) are a partial exception; the sentence applies to the pilot-and-main series.

% ARCHITECT RULINGS 2026-12-15 (for the integrator): (1) quote the bootstrap's own point and sd, 0.041 +/- 0.005 g/kg/K (92 cases, 12 days);
% (2) block (d): use the shorter wording, the span statement covers CO2 only; (3) cut the flow-meter sentence in (d); (4) in (c) keep one
% sentence with the beta values (0.84-0.88 on three 2020-21 days, 1.07-1.14 from October 2025) so the link to the nitrogen-film subsection stays.
