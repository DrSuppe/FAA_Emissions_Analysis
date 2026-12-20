# Improvement pass, Reader 3 (senior editor), 2026-12-20

Base: `docs/paper_ideal/main.tex`, 524 lines (layout rework plus co-author pass). Line numbers below are that file. Read-only review. All numbers quoted are already in main.tex or in `docs/analysis/loo_rmfix.md`. Nothing here adds a finding or decision number to the paper text.

## 1. Ten sentence-level improvements (body)

Ordered by value. "Conf." = confidence that meaning and numbers are preserved.

**1. l.216-218, stray heading (structural, highest value).**
Current: `\subsection{Diagnostics}` immediately followed by `\subsection{Combustor}`.
Proposed: delete l.218 (`\subsection{Combustor}`), so the sampling paragraph sits under "Diagnostics".
Why: the PDF prints an empty "Diagnostics" subsection and a second "Combustor" subsection. Words: -1. Conf.: high.
(Also l.220: "(setpoint to be added)" is still a placeholder.)

**2. l.311, garbled definition of the bin.**
Current: "of the main fuel, with $T_{fm}$ the main-circuit fuel temperature, fuel burns in one bin at $\phi = 1$, with its own stoichiometric share of the main air, the residence time of the main bank and its recycle. Here $T_{fm}$ is the main-circuit fuel temperature."
Proposed: "of the main fuel burns in one bin at $\phi = 1$, with its own stoichiometric share of the main air, the residence time of the main bank and its recycle. Here $T_{fm}$ is the main-circuit fuel temperature."
Why: $T_{fm}$ is defined twice and "fuel, ... fuel burns" does not parse. Words: -8. Conf.: high.

**3. l.346, "only" points the wrong way.**
Current: "A straight line with the same day offsets only gives 9.8~g/kg, or 68~\% of the same level."
Proposed: "A straight line with the same day offsets gives 9.8~g/kg instead, or 68~\% of the same level."
Why: 9.8 is larger than 6.4-7.0, "only" tells the reader the opposite. Words: 0. Conf.: high.

**4. l.442, the "because" clause explains the wrong number.**
Current: "This is 31~\% of the slope, with a 95~\% interval over resampled test days of 23--46~\%. It gives 57 and 44~\% for HEFA-SPK and GS190 because it has no hot main gas on which heating can act (Sec.~\ref{sec:model_twomode})."
Proposed: "This is 31~\% of the slope (95~\% interval over resampled test days 23--46~\%), because the network has no hot main gas on which heating can act (Sec.~\ref{sec:model_twomode}). It gives 57 and 44~\% for HEFA-SPK and GS190."
Why: as written, the missing hot main gas "explains" the higher paraffinic recoveries. Words: -2. Conf.: high (pure reorder).

**5. l.454, "The 71 % captures about 70 %" and the dangling "it".**
Current: "Because both networks share it, the 31~\% base is itself uncertain, while the increment between the networks is mainly the near-stoichiometric bin. The 71~\% captures about 70~\% of the slope above 427~K (0.0097 against 0.0136~g\,kg$^{-1}$\,K$^{-1}$), leaving 0.7~g/kg, and does not confirm the element's size below 427~K."
Proposed: "Both networks share this pilot channel, so the 31~\% base is itself uncertain, while the increment between them is mainly the near-stoichiometric bin. Above 427~K on the main-only series, the two-mode network gives 0.0097 against the measured 0.0136~g\,kg$^{-1}$\,K$^{-1}$, about 70~\% of the slope, and leaves 0.7~g/kg of the rise. It does not confirm the element's size below 427~K."
Why: two percentages of different things in one clause, and "it" follows a sentence about heating the pilots alone. Words: +6. Conf.: high.

**6. l.456, recovery comparison (Codex item, still applies).**
Current: "When the test days are resampled jointly, it is 9 percentage points (6--15) above the baseline, with no resample at or below zero, and 18 (14--26) below the shared-law network. It keeps about a third (27--39~\%) of the shared network's gain."
Proposed: "In the paired day bootstrap, the separate-pilot fit gains 9 percentage points (6--15) over the baseline and trails the shared-law fit by 18 (14--26). No resample gives a gain at or below zero. The separate-pilot fit keeps about a third (27--39~\%) of the shared-law fit's gain."
Why: "it" has three candidate referents (recovery, refit, main unmixedness). Words: +2. Conf.: high.

**7. l.324, screening sentence contradicts "r_m ranked first" (Codex item, still applies).**
Current: "In that run, four assumed inputs outranked the original free parameters for NO\textsubscript{x}, namely $a_{\mathrm{pilot}}$ ($\pm 20$~\%), $b$, $r_p$ and the flame-zone share. The NO\textsubscript{x} result therefore depends on them. In the baseline, four global parameters are free, namely $S_{366}$, $S_{589}$, the film entrainment length $L_e$ and the main recirculation fraction $r_m$. The last is ranked first for NO\textsubscript{x}."
Proposed: "In that run $r_m$ ranked first for NO\textsubscript{x}, and four inputs that remain assumed, $a_{\mathrm{pilot}}$ ($\pm 20$~\%), $b$, $r_p$ and the flame-zone share, outranked the original free parameters. The NO\textsubscript{x} result therefore depends on them. In the baseline, four global parameters are free, namely $S_{366}$, $S_{589}$, the film entrainment length $L_e$ and $r_m$."
Why: a reader hits "outranked the free parameters" then "r_m is ranked first" and thinks one is wrong. Words: -3. Conf.: medium. ARCHITECT CHECK against Supplement Sec. S3: was r_m one of the "original free parameters" in the screening run? If yes, write "outranked the other original free parameters".

**8. l.330, hold-out list with nested commas.**
Current: "They are Jet~A at 478~K, an interpolation that tests the shape of the response, HEFA-SPK and GS190, a campaign-era set that overlaps the calibration and serves only as a consistency check, and three extrapolations. The extrapolations are the lean branch..."
Proposed: "Jet~A at 478~K is an interpolation that tests the shape of the response. HEFA-SPK and GS190 test the fuel. A campaign-era set overlaps the calibration and serves only as a consistency check. Three sets are extrapolations, namely the lean branch..."
Why: the appositives read as list items, so the reader counts six sets instead of four groups. Words: +2. Conf.: high.

**9. l.446, dangling "held fixed".**
Current: "When the test days are resampled jointly for both networks, held fixed (Table~\ref{tab:limits}), the paired mean gain over the baseline is 27 percentage points (20--40), and no resample gives a gain at or below zero."
Proposed: "Resampling the test days jointly, with both fitted networks held fixed (Table~\ref{tab:limits}), gives a paired mean gain over the baseline of 27 percentage points (20--40), and no resample gives a gain at or below zero."
Why: "held fixed" attaches to nothing, and it is the one caveat Table 5 depends on. Words: 0. Conf.: high.

**10. l.376, conditional placed at the end.**
Current: "Removing all CO from a diverted share $f$ of the main fuel cuts total CO by at most $f$, or about $0.7f$ because the main fuel is about 70~\% of the total, if the diverted fuel's original CO yield equals the main-stream average."
Proposed: "If the diverted fuel had the main-stream average CO yield, removing all of its CO would cut total CO by at most $f$, or about $0.7f$ since the main fuel is about 70~\% of the total."
Why: the condition governs the whole bound but arrives after it. Words: 0. Conf.: high.

Runners-up (apply if time):
- l.409: "It is about as good for CO. It is worse for CO at 2~MPa (0.97 against 0.54) and for HEFA-SPK (0.32 against 0.21)." -> "The regression is about as good for CO, except at 2~MPa (RMS 0.97 against 0.54) and for HEFA-SPK (0.32 against 0.21), where it is worse." Conf.: medium, check in Table S8 that 0.97 and 0.32 are the regression values and that they are RMS.
- l.458 last sentence: "...the hold-out sets other than the pilot-only and lean sets, which informed the choices of $r_m$ and the lean cut, are independent of these choices." -> "...and all hold-out sets except the pilot-only and lean sets are independent of these choices. Those two informed the choices of $r_m$ and the lean cut." +4 words. Conf.: high.
- l.289: "This simplifying assumption tests whether..." -> "Using one pair for all fuels also tests whether...". An assumption does not test. Conf.: high.
- l.371, check only: "The 12 to 16~K therefore give 15 to 19~\%" does not reproduce from 0.012-0.013 per K (linear 14-21 %, compounded 16-23 %). Probably right in Supplement S5, but the architect should confirm the pairing before submission. Not a rewrite.

## 2. Leave-one-day-out sentences (NEW CONTENT, needs the architect's verification)

Source: `docs/analysis/loo_rmfix.md`, base run 2026-12-14_stageb_e1_rmfix (two-mode network, r_m held), 9 of 11 calibration days refit, warm-started at the base optimum, one start each. The 2025-10-07 and 2025-10-22 refits have no final result (the file says "not yet finished"; the brief says "did not converge", the architect should pick the accurate word).

**Replace at l.330** "A leave-one-day-out test is not reported here." with:

> "Refitting the two-mode network nine times, each time without one calibration day, raises the held-out NO\textsubscript{x} RMS on the 45 cases of those days from 0.093 in-sample to 0.101 in $\ln$, and CO from 0.36 to 0.40. Across the refits $\kappa_d$ varies by 14~\% (standard deviation) and $S_{589}$ by 54~\%, consistent with $S_{589}$ not being identified (Supplement Sec.~S3)."

(+50 words, about 3 lines in a column. Shorter fallback, +30 words: "Leaving out one calibration day at a time (nine refits of the two-mode network) raises the held-out NO\textsubscript{x} RMS from 0.093 to 0.101 in $\ln$ and CO from 0.36 to 0.40, and $\kappa_d$ varies by 14~\% across the refits.")

Checks for the architect: (a) the 0.093 / 0.36 in-sample values are on the 45 scored cases, not the 52 of Table 4 (Table 4 shows 0.10 for two-mode on 52), so the "45 cases" qualifier must stay; (b) one warm start per refit biases the refits toward the base optimum, so 14 % is a lower bound on the spread, a clause the supplement should carry; (c) the Supplement reference must exist (S3 or a new LOO paragraph). Derived but not in the file, so leave out unless recomputed: the refit kappa_d range 3.5 to 5.9e-4 K^-1 lies inside the profile band 2.5 to 5.9e-4 of l.332.

**Table 5 (l.475), "Paired day bootstrap" row**, append: "A leave-one-day-out refit (nine days) changes $\kappa_d$ by 14~\% (s.d.) and the held-out NO\textsubscript{x} RMS from 0.093 to 0.101, but its slope recovery was not recomputed". This answers the row's own caveat ("not that the gain would survive a recalibration") as far as the data go, without claiming the slope gain survives. ARCHITECT: if the slope recovery per refit can be scored cheaply, that is the number this row actually needs.

**Table 5 (l.477), "Profile band of $\kappa_d$" row**, optional: "Leave-one-day-out refits stay within the band". Only if the architect confirms the 3.5-5.9e-4 range.

**Sec. 5.7 (l.444)**: after "With the fitted $\kappa_d$ (Sec.~\ref{sec:calibration}, profile band asymmetric)", no change needed if l.330 carries the LOO sentence. Do not add it in two places.

## 3. Section-D items, status in the new file

| D item | Still applies? | Where |
|---|---|---|
| 1. "pilot's part does not" elision | Yes, and l.493 is now worse: "The pilot's contribution does not hold under both treatments" can read as "holds under neither". Suggested: "The pilot's part falls from 3.0 to 0.9~g/kg when the pilot gets its own unmixedness." | l.120, l.171, l.456, l.480 (Table 5), l.493 |
| 1. undefined-before-use terms | Partly. Nomenclature now covers most. Not checked term by term here. | nomenclature l.133-157 |
| 2. Codex l.282 closure | Mostly applied (split into four sentences). Leave as is. | l.259 |
| 2. Codex l.374 screening | Yes | l.324, item 7 above |
| 2. Codex l.406 robustness subject | Applied | l.344 |
| 2. Codex l.421 fraction by 450 K | Applied | l.348 |
| 2. Codex l.592 recovery comparison | Yes | l.456, item 6 above |
| 3. Fig. 2 key (S0/S1, three burning nodes plus an extinguished one) | Yes, caption is geometry only | l.316 |
| 3. Fig. 3 note on 90 vs 92 cases | Yes | l.353 vs l.364 |
| 3. Table 4 n column (common cases?) | Yes, "number of cases with NOx" does not say whether two-mode and regression share the cases | l.412 |
| 3. 363/588 vs 366/589 K | Gone from the text (the lean groups at l.450 now quote 369/577 K means) | - |
| 4. EI basis (NOx as NO2, UHC as CH4) | Yes, no such sentence | l.253 |
| 5. UHC 0.03-0.08 g/kg vs Fig. S3 | Yes, still unchecked | l.364 |
| 5. "about 11 %" vs 10.9/12.8 | Yes | l.376, l.493 |
| 5. 68 % comparator label | Partly: l.346 says "straight line with the same day offsets", the abstract (l.120), l.371 and l.491 say "straight line" only. Acceptable, the body defines it once. | |
| 6. Table 5 row, share zero below 366 K | Applied, without the 0.072 g/kg/K. Adding "(0.072~g\,kg$^{-1}$\,K$^{-1}$ over 300 to 350~K)" is +6 words. | l.471 |
| 7. Fuel-cooled conclusion sentence | Half: "half to 70 % complete by 450 K" is there (l.491), no design implication. Fig. 3 caption still states no finding (Fig. 4 caption l.360 does). | l.491, l.353 |

## 4. Three things I would NOT change even though a reviewer asked

1. **l.259 closure paragraph.** Codex's tighter "We define dry carbon closure..." version is shorter but drops "relative to 2022" and the pilot-only/1 MPa pairing. The current four-sentence version is already readable, and Sec. 2-3 measurement treatment is on the do-not-touch list.
2. **l.344 headline slope and its day spread.** Reviewers asked to lead with the mixed-model slope or cut the subset list. The pooled 0.041 with "uncertainty of the mean, not the day spread" plus the 44 % day sd is the honest pair and matches Table 3. Keep.
3. **Table 5 disclosure wording**, especially "$r_m$ held ... after the pilot-only result was seen" and the wall-area row. A reviewer wanted it shortened. These are the admissions that make the network claims defensible, so length here is cheap.

Also keep "The mechanism has not been demonstrated." as the abstract's last sentence.
