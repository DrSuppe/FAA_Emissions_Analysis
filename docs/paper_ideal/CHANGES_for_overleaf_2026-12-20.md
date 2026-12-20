# Changes to weave into Overleaf, 2026-12-20 (WP43, WP44, WP45)

Base: the Overleaf main.tex at commit d6576d5 ("MB changes V2", Fri 19:11). Diff: `diff_for_overleaf_2026-12-20.diff` (unified, paragraph-level; the file keeps the Overleaf layout). Copy over whole: `references.bib` (Lu et al. authors, two internal notes removed, SAE entries now cited, NREL and ASCENT entries cleaned) and `Figures/` (five regenerated figures, see the end). `supplement.tex` also changed (listed last). Compiles to 13 pages, supplement 15, zero undefined references.

## Abstract and front matter
- Abstract replaced by the 188-word version (ASME: 200 words or fewer); every number kept except the straight-line 68 % and "if its CO yield is typical", which stay in the body and conclusion. "in day-adjusted fits", "observed" lean CO, "holds in both fits".
- Title typo "High- Pressure Swirl Stabilized" fixed; PDF metadata title and the full author list.
- Keywords: "CRN" spelled out. Nomenclature: T_fuel "mass-flow-weighted".

## Introduction
- Contributions paragraph replaced by the three-question paragraph (T223), with one sentence on why it matters for a fuel-cooled engine; the fuel comparison stays as a bound.
- "An engine running on a drop-in fuel therefore still has to meet these limits" (the engine is certified, not the fuel).

## Experiment and data reduction
- Stray empty "Diagnostics" heading removed (the duplicate "Combustor" heading is gone).
- Table 1 footnote and Sec. 2.2: the reduction used fixed legacy properties per fuel (Jet A H/C 1.8995, LHV 43.18; HEFA 2.162, 44.02 in 2025 and 44.108 in 2026; GS190 2.153, 44.00); effect under 0.1 % in phi.
- Fuel-temperature footnote: four 2020-11-13 cases use the main-line temperature (291 K), one case has none. Highest main-circuit fuel temperature 605 K (was 603).
- SAE ARP1256 and ARP1533 now cited; "NOx is reported as NO2".
- Probe uniformity caveat kept; fuel paragraph: HEFA CO excess about 1.5 standard errors, same-era NOx "within about 2 to 4 %", and two sentences from the new sensitivity analysis: the level ranking survives every variant, the slope ordering does not (HEFA-SPK 0.048 to 0.051 g/kg/K on two days once flagged cases are removed).

## Reactor-network model
- Eq. (2) prose repaired (stray "fuel", T_fm defined once).
- Sec. 4.3: the assumed flow-field inputs are stated (flame zone 40 % of the window, split 0.40/0.30/0.15/0.15, r_p = b = 0.5, wall temperatures 900 and 600 K, pilot air follows pilot fuel).
- Sec. 4.4: "The fitted two-mode network leaves S_589 unidentified"; restart disclosure (two starts from earlier optima reached the minimum, two random starts did not; the profile band is local and provisional); the leave-one-day-out result (nine of eleven days, held-out NOx RMS 0.101 against 0.093 in-sample, CO 0.40 against 0.36, kappa_d spread 14 %) replaces "not reported here".
- Fig. 2 caption maps S_0, S_1, r_back,main to S_366, S_589, b and names the extinguished node.

## Results
- Sec. 5.1: the 44 % day spread names its denominator (0.038, Table S6); flagged-cases-removed slope kept; the HEFA 0.024 slope now described as resting on four cases of one day and not surviving flag removal; "gives 9.8 g/kg instead".
- Sec. 5.2 retitled "The Sensible-Heat Estimate".
- Sec. 5.3: the 0.883 factor is stated as carried over from the 11 paired cases (lean pair 0.99); the "about 0.7 f" clause deleted.
- Sec. 5.4: HEFA CO "about 1.5 standard errors, not statistically resolved".
- Sec. 5.5 (pressure): 14 of 16 cases matched (was 12), GS190 0.43 +/- 0.05 on 5 cases, regression on 38 cases 0.45 +/- 0.08 (0.55 with the phi term), T3 effect 0.06 to 0.11 (also in Table 2), "12 of the 14"; Fig. 6 regenerated from the rerun and its caption now names marker and line style.
- Sec. 5.7: "numerically close to", "in both fits"; the share's contribution "shrinks to about a quarter when the unmixedness at 589 K is held at its baseline value (Table 5)"; the separate-pilot fit's pilot-only NOx "is not evaluated here"; the main-only test named as the four-point GS190 series on one day above 427 K with a two-point reference slope; the screen sentence says "above the baseline's 1.26 ... measured bin means"; "no hot main gas" clause attached to the Jet A 31 %; "share the pilot channel"; "the 71 % of the rise corresponds to about 70 % of the slope".
- Table 4 and the supplement's full table: two-mode GS190 -0.22 / 0.24 and lean -0.39 / 0.48 on the baseline's cases; caption says so; n defined as cases with NOx.
- Table 5: wall-areas row states the q-A equivalence (fit = geometric areas with multiplier 0.79) and the refit's sensitivity (same optimum within 10 % in S_366 and 4 % in kappa_d, S_589 unidentified, multistart check incomplete); "Share negligible below 366 K" row; "in both fits" in the pilot row; Fig. 7b caption explains the grey both-circuits series.

## Conclusion
- "By a stoichiometric thermal-NO estimate" on the third-to-two-fifths; "in day-adjusted fits"; "across the nonlinear fits"; lean CO "35 to 45 % over 366 to 589 K", with "observed"; "at 589 K" on the pressure exponent; "the pilot's part falls from 3.0 to 0.9 g/kg when the pilot gets its own unmixedness"; the sentence that the share is negligible below 366 K where the response is steepest, so that part of the rise is unexplained; HEFA CO 1.5 standard errors; fuel comparison scoped to this injector and these campaigns.

## Acknowledgments
- ASCENT disclaimer sentence appended to the funding text.
- PROPOSAL, confirm or strike: "The authors thank Colin T. McDonald and John J. Philo for the earlier fuel-temperature analyses on this rig, on which parts of this work build."
- Your Overleaf changes to the DURIP line and the setpoint (T231) are not in this diff; merge them by hand.

## Supplement (supplement.tex)
- Table S8 two-mode columns on the baseline's cases; "all 92 slope cases have a CO value"; fuel-property footnote e; S3.5 wall-area status; new Table S2b (fuel-ranking sensitivity) after the S2 fuel comparison; Ballal and Lefebvre cited in Table S3; subscript braces. Still open: the phi correction "about 0.02" in Sec. S6 was not recomputed with the two new GS190 pairs.

## Figures (copy the whole Figures folder)
- Figs. 3 to 7 regenerated black-and-white safe: Okabe-Ito colours with distinct lightness, one marker and line style per fuel or day, hatching in Fig. 7a; Fig. 3 legend enlarged; Fig. 4 break relabelled 443 K (the fitted line is unchanged); Fig. 6 and the supplement's two-panel pressure figure from the 2026-12-20 rerun (GS190 five points). Greyscale check passed for every figure (docs/analysis/figures_bw_2026-12-20.md).

## Added 15:10
- Table 5 wall-areas row: "(checked: the two give the same predictions within 0.1 % for every case)", from the forward run of 2026-12-20 (F89).
- Supplement Sec. S6: phi correction recomputed on the 2026-12-20 pairs: 0.016 for Jet A and 0.024 for GS190 (0.020 and 0.031 with the fixed-effects slope).
