# GT2027-203162, round 4: Reviewer 2 (reactor networks, calibration, uncertainty)

Reviewed: docs/paper_ideal/main.tex (1043 lines, all) and main.pdf pp. 11-19 (Tables 4-7, Figs. 6-10, Appendices A-E), against my round-1 and round-2 reports, codex_math_checks.md, wall_area_check.md and findings F32-F35. Arithmetic marked [Medium] uses rounded paper numbers.

**Bottom line.** The modeling half now says what it can support. The regression baseline is the most important addition, and the authors draw the right conclusion from it: the network adds no NOx skill, and its value is CO transfer, the zone budget and the mechanism test. What remains is mostly bookkeeping. The appendix split left stale cross-references, and four sentences contradict a table or a source file. One numerical claim, the regression's 200-300x CO miss, looks wrong and must be checked before submission. The r_m-held refit (F32) is not in the text. That is correct while it is provisional, but Table 5 now states a cost the refit contradicts.

## 1. Conference verdict (Turbo Expo): accept after minor revision

Reasons. Every modeling claim is now framed at its evidential weight: "sufficient, not demonstrated"; the slope is implicitly fitted; the paraffin agreement comes from a fuel-blind element; the pilot carries +2.8 of +4.9 g/kg; the 478 K residual is the knee. The negative results are stated plainly: 31 % of the slope, n = 0.29 against 0.57, no NOx skill over a regression. Those are publishable findings.

Strengths: the honest hold-out table with a "what it tests" column; a pre-set falsifier (f < 0.6); a paired day bootstrap with the models held fixed; the structural argument (main bins cannot reach phi = 1); one root for the low n and the pilot-only CO excess (the volumeless mixer); the zone budget; clip handling and the wall-area slip disclosed rather than hidden.

Weaknesses: (i) four of the five NOx-controlling inputs are still assumed, so the NOx level is partly set by assumption (the paper says so); (ii) the mechanism evidence is in-sample for Jet A, and no leave-one-day-out test was run; (iii) the regression comparison is prose only and contains one suspect number (Sec. 5, item 1); (iv) leftovers from the appendix split.

What must change (all writing or data in hand): items 1-7 of Sec. 5 (item 2 is the Table 5 r_m row).

## 2. Journal verdict (JEGTP): major revision. Combustion and Flame: not yet

The interpretive claims are sound, but the network does not yet explain anything the data alone cannot, beyond CO transfer and the location of NO formation. A journal version needs:
- **Writing:** a regression column in Table 4 (bias/RMS per set) instead of prose; one consolidated uncertainty statement for the network (iid vs day-clustered, sigma_model convention, J_min ~1.05-1.12, so reduced chi^2 ~1); per-zone budget over more than three cases, or the explicit caveat kept.
- **Data in hand:** the S_589 profile is done (<= 0.043); finish and verify the r_m-held refit (F32) and, if it holds, make it the headline two-mode fit (Sec. 5, item 9); recompute the pilot/bin split for it; apply the signed phi correction to n (+0.02) or report both; state the model-phi offset for the paraffins (Sec. 5, item 5).
- **New compute:** leave-one-day-out for both networks (11 refits each from theta*); decoupled pilot and main S; a saturating f(T) scored on the 478 K set; a finite-length quench mixer (the one element that the low n and the pilot-only CO both point to); explicit window radiation with the corrected areas (D38); Sobol or a second Morris pass on the current parameterisation (the published screening is from the (S0, S1) version with the hard S clip).
- **New experiment:** main-only versus pilot-only heating at fixed phi (the only way to settle circuit attribution: circuit temperatures correlate at r 0.94-0.98); n at 366 K (the paper's own discriminator, App. E); fuel PLIF or PDPA at 366/589 K; a radial probe traverse to test the merge/film assumption; recirculation mass flux from the existing PIV to replace the b and r_p brackets.

## 3. What the paper makes me think of

- The regression result reframes the paper: a CRN calibrated on 52 cases is a *hypothesis-testing device*, not a predictor. That framing (CRN as a structured falsification tool, judged by which structural elements the data force) is under-used in the CRN literature (Novosselov 2006, Fichet 2010, Innocenti 2018 are predictive in spirit [unverified characterisation]). The paper could state this as a methodological point.
- Low n and pilot-only CO share one cause, the volumeless mixer. A finite-rate mixing PaSR or an IEM/EMST micromixing element between the pilot and main products [unverified fit to this network] is the natural next structural test, and it predicts that n rises with T_fuel if the extra NO is post-flame.
- The paraffin slope ordering (0.3-0.6x Jet A) is the strongest clue in the data, and the fuel-blind element cannot express it. A fuel-property covariate (viscosity, T10, surface tension; Table 1 already holds some) inside f(T) would turn the mechanism into a testable, fuel-resolved model. With three fuels it is underdetermined, so a volatility-matched fourth fuel is the experiment.
- The knee near 450 K together with exclusion of flashing points to a property that saturates. Droplet heat-up time or viscosity-driven SMD [Guess] both flatten at high T. An atomisation correlation (Lefebvre-type SMD scaling [unverified]) evaluated at the three levels costs an afternoon.
- Bayesian calibration with a discrepancy term (Kennedy and O'Hagan 2001) would replace sigma_model = 0.2 with an estimated quantity. The S_589 non-identification and the r_m/kappa_d trade-off are exactly what a posterior shows better than profiles.

## 4. Status of my earlier findings

| Finding | Status |
|---|---|
| R1-1 text/figure counts, x2 claims | Resolved. Fig. 9 caption now explains the 27 grey points. |
| R1-2 hold-out labelling | Resolved. The abstract carries "Jet A mechanism" only implicitly. Acceptable. |
| R1-3 x2 headline, regression baseline | Resolved in substance. The regression is in, and the abstract and conclusion state "no NOx accuracy over the regression". Open: prose only, no table column; one suspect number (Sec. 5, item 1). |
| R1-4 identifiability numbers | Resolved for the two-mode fit. Baseline: conditional only, now qualified as such. Open: App. C.3 describes profiles and clustering without saying they are two-mode only. |
| R1-5 "physics-based" | Resolved (word gone). The PIV still sets no input; stated. |
| R1-6 parametric vs structural | Resolved. |
| R1-7 structural limit / low-n root | Resolved. |
| R2 "slope not a fit target" | Resolved (l. 705-708). |
| R2 "genuine transfer" | Resolved in the body (fuel-blind bullet). **Partly reopened in the Conclusion** (l. 807-810): "We read this as support" follows the paraffin numbers. Drop them as support, or say "consistent with". |
| R2 "main circuit by construction" | Resolved in the body (+2.8 pilot / +2.2 bin, l. 748). The results paragraph (l. 668-670) and the Conclusion still read main-side only. Add the split there. |
| R2 merge "measured" | Resolved (l. 365: imposed, not computed; carbon cannot distinguish). |
| R2 max main phi 0.55 vs 0.46 | **Wrongly resolved**, see Sec. 5, item 3. |
| R2 replicate band / models fixed / Huber r^2 | Resolved. |
| R2 knee vs linear f, flashing | Resolved (478 K bullet; superheat at chamber pressure; Table 6). |
| R2 fuel metering | Resolved (l. 407), but the consequence is not stated (Sec. 5, item 5). |
| R2 pilot/main heating stated twice | Resolved ("separate heaters, heated together"). |
| R2 sensible-heat range | Resolved (366-589 K given). |
| R2 McDonald "reasoning rather than a model" (Intro) | Open. Citation still "to be inserted", and the network cannot confirm the main-circuit attribution. |

## 5. New problems introduced

1. **Regression CO numbers look wrong [Medium].** L. 633: regression CO "two to three hundred times too low on HEFA-SPK and GS190, because fuel temperature leaves its fitted range". That is ln ratio ~5.5. HEFA and GS190 sit mostly at 366-589 K inside the calibration T and phi envelope, where a linear-in-(phi, T) model of ln EI cannot be off by 5.5. Check the regression code: units of T, a fuel-specific intercept, or pilot-only HEFA cases with phi ~0.28 in the set. Note that Table 4 HEFA network CO RMS 0.21 rules out pilot-only cases in that set. The sentence is also garbled (the clause is duplicated, and "RMS 3.4 on the lean set against 0.2, 0.6 and 0.5" does not say which network value belongs to which set). This is the sentence the CO-transfer claim in the abstract rests on, so it must be right.
2. **Table 5, r_m row, contradicted by F32 (provisional).** "Raised from 0.082 to 0.095 to carry the slope." The r_m-held refit keeps 86 % of kappa_d at a cost of Delta chi^2 1.6, so r_m does not carry the slope. It buys a small fit gain at the price of pilot-only NOx (1.5 to 2.4x). Rephrase now as "raised ... with the near-stoichiometric bin", without "to carry the slope". Do not quote F32 until the final stage and verifier pass.
3. **Max main-bin phi.** L. 374 says "the richest burning bin reaches about 0.46 at most" over the calibration cases. The source comment (l. 391) computes the richest node as ~0.55 at phi_main 0.464; 0.46 is the maximum *mean*. L. 666 ("never richer than about 0.46") refers to the budget cases. Write 0.55 for the calibration set and 0.46 for the budget cases. The structural argument is unaffected.
4. **"None sits at a range limit"** (l. 618) contradicts Table 3 (two-mode S_589 "lower side at the box limit").
5. **Paraffin model phi.** With Jet A stoichiometry and the metered paraffin mass flow, model phi is ~2.5 % below the reported phi (FARst 0.0685 vs 0.0668 [Medium]). At d ln EI/d phi = 3.8 and phi ~0.48 that is ~-4.5 % on model NOx, so the matched-phi HEFA bias would be about +0.10, not +0.05, and the paraffin slope ratios shift slightly. One sentence with the sign.
6. **Appendix split leftovers.** "The screening below" (l. 420) now points to App. C.3. Body Secs. "Sampling Train" and "Numerical Closure" duplicate App. C.4/C.5, and "\subsection{Numerical Closure}" runs on after a sentence (l. 502). App. C.2 is an empty heading (its table floats). App. B opens "The ratio changes..." with no antecedent. App. E refers to Sec. 5.5 for the pilot-only CO factor, which now sits in App. D. App. C.3 reads as if profiles and clustering apply to the baseline (cf. Table 3 caption).
7. **Wall-area disclosure is half done.** L. 428-429 still justify q = 2 by the pipe-flow h of 166 W/m^2K and then state that q = 2 is 79 W/m^2K on the real area. Both cannot be the justification. Say q is an unidentified nuisance fixed by convention, and that on the real area the q = 1-4 bracket spans 39-157 W/m^2K, which barely reaches the convective estimate before radiation. Report what the q = 1 and 4 runs gave (the text mentions them but gives no result).
8. **Closure appendix against Fig. 10 (data side, out of my lane but visible).** The text has beta at 0.84-0.88 early and 1.07-1.14 from October 2025, with daily medians flat (IQR ~0.01). Fig. 10 shows 2022 days at 0.93-0.97, 2021 days up to 1.05, and 2025 days from 0.98 to 1.14. The same ranges recur in the model section (l. 365). Re-derive them from the plotted data.
9. **Mechanism weight.** The body is right. The results paragraph l. 668-670 ("makes hot-fuel spray behaviour in the main circuit a candidate") and the Conclusion omit the pilot half. If F32 confirms with S_589 interior at 0.036-0.040, the pilot narrowing shrinks and the main-side reading gets *stronger*. In that case recompute the split and lead with the r_m-held fit, since it removes the pilot-only cost and the identifiability caveat together. Until then the current weight is correct.

## 6. Three most valuable remaining improvements

1. **Fix the four factual mismatches before submission** (writing / data in hand, hours): the regression CO number and sentence (item 1), the 0.46/0.55 bin phi, "none at a limit", and the Table 5 r_m wording. Add the regression as two columns of Table 4. Clean up the appendix-split references.
2. **Finish, verify and adopt the r_m-held two-mode fit** (compute in progress). If the final stage confirms, it gives an interior S_589, no pilot-only cost and a recomputed pilot/bin split, the cleanest version of the mechanism result. Re-run the slope bootstrap and the zone budget on it, and state the pilot share honestly whatever it turns out to be.
3. **Leave-one-day-out for both networks plus a decoupled pilot/main S** (new compute, journal). LODO gives the first truly out-of-sample Jet A slope ratio. Decoupling tests whether the bin alone carries the main-side share. The experiment that settles attribution is still main-only heating at fixed phi, together with n at 366 K.
