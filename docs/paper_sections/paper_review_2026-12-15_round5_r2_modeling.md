# GT2027-203162, round 5: Reviewer 2 (reactor networks, calibration, uncertainty)

Reviewed: docs/paper_ideal/main.tex (1089 lines, all, including source comments) and main.pdf (20 pp.), against my round-4 report, findings F36, F39, F40, d37a_verifier.md, rmfix_kappa_band_interim.csv and the tail of profile_kappa.log. Arithmetic marked [Medium] uses rounded paper numbers.

**Bottom line.** Adopting the r_m-held fit was the right call and the modeling section is now cleaner: same parameter count as the baseline, nested, no pilot-only cost, and the regression comparison is correct and in the table. What remains is (a) stale numbers from the free fit (the Introduction still says 64 %, one lean-branch bias, two limits-table rows), (b) three objective values for the same fits, and (c) the weight of kappa_d: its band is interim and asymmetric, and its significance is quoted on the independent-case scale only. The mechanism reading has also not become more main-side, as I hoped in round 4. 54 % of the modelled rise still comes through the pilot, driven by an S_589 the fit does not identify. The text says so once and then the Conclusion reads past it.

## 1. Conference verdict (Turbo Expo): accept after minor revision

All required changes are writing or data in hand (Sec. 5 items 1-6). The negative results (no NOx skill over a regression, n 0.29 vs 0.57, lean end at a quarter of the rise) and the hold-out table are now among the most honest I have seen in a CRN paper at this venue.

## 2. Journal verdict (JEGTP): major revision. Combustion and Flame: not yet

- **Writing:** one uncertainty statement for the two-mode fit (iid profile vs day-clustered, interim band); reconcile the three "fraction recovered" numbers (57 % slope, 68 % zone budget, 76 % level rise at phi 0.49); state the budget as conditional on the assumed a_pilot, b, r_p; say that the pilot-only set helped choose the r_m-held form (Sec. 4).
- **Data in hand:** finish the kappa_d profile (far points 3-6 still running at 17:56 on 15 Dec) and replace the interim band; the day-clustered covariance and the day-grouped misfit test for the r_m-held run (the free fit's cluster/iid sigma ratio was 1.44-1.47); the 2 MPa NOx deficit decomposition (Sec. 5 item 7).
- **New compute:** S_589 held at baseline with r_m held (the limits-table row is from the free fit and is now the most important row, because the 54/42 split depends on S_589); decoupled pilot and main S; zone budget at the ends of the a_pilot +/-20 % and b brackets; leave-one-day-out for both networks; saturating f(T) scored on 478 K; finite-length mixer; budget cases rerun with a mechanism that has NNH and a full N2O route (the skeletal one has no NNH, and the missing NOx sits on the lean branch).
- **New experiment:** main-only vs pilot-only heating at fixed phi (still the only way to settle attribution); n at 366 K; fuel PLIF at 366/589 K; recirculation mass flux from the PIV.

## 3. What the paper makes me think of (paths opened)

- **The CRN as a falsification device, not a predictor.** The regression result now makes this explicit. It deserves one methodological sentence in the Conclusion: the network earns its place by which structures the data force (film for CO, a hot main mode for the slope) and which they reject (the instantaneous mixer). That framing is rare in the CRN literature [unverified characterisation].
- **The attribution is a model-form question, so score model forms out of sample.** Candidates: (pilot-only S change), (main bin), (both), (finite mixer), each scored by leave-one-day-out on the slope and the 478 K set. That is a clean journal design.
- **The lean-end deficit points to chemistry the skeletal mechanism lacks.** The extra NOx of heated fuel sits where the pilot is lean, and the main bin recovers under a quarter of it. NNH and N2O-intermediate routes matter in lean high-pressure flames [Medium, recall; Correa 1993 discusses N2O, unverified location]. Three budget cases with the detailed mechanism cost little.
- **Grey-box hybrid.** Use network-derived features (pilot-zone T, main-bin share) as regression covariates. If they beat the two-variable regression out of sample, the network has predictive value after all.
- **Bayesian calibration with day random effects** (Kennedy and O'Hagan 2001 [unverified detail]) would turn the S_589/kappa_d ridge (r -0.68) and the iid/clustered gap into one posterior instead of three caveats.

## 4. The r_m-held fit: weight, and the override of the agreement rule

**Weight: about right in the abstract and body, overstated in two places.**
- The nesting argument (kappa_d = 0 is the baseline) is correct and is the strongest framing. Fixing r_m at a value estimated on the same data is still a data-dependent choice, so "same parameter count" is fair but not strict. Say so in one clause.
- The r_m-held form was chosen after seeing that the free fit inflated pilot-only NOx (1.5 to 2.4x). The structural argument is principled (the bin carries no fuel in pilot-only, so r_m should not move), but the pilot-only set then stops being a clean hold-out for the two-mode network. "Stays at the baseline 1.54" is a non-cost, not a success. State that the set informed the choice.
- **kappa_d = (4.9 +/- 1.7)e-4 misstates the band.** The profile band is 2.5-5.9e-4 and its vertex is 4.2e-4. Theta* +/- half-width gives 3.2-6.6, which is not the band. Quote "4.9e-4 (profile band 2.5-5.9e-4)" and f(589 K) 0.11 (0.06-0.13). The band is also interim: 3 points + anchor, and the parabola misfit (0.015 in J) exceeds the Delta-chi^2 = 1 threshold in J (0.0096). The quadratic band can therefore move by more than its own definition. Do not submit before the far points close [Medium].
- **Delta chi^2 5.9 is iid.** With the free fit's cluster/iid ratio of about 1.45 in sigma, the day-clustered value would be about 5.9/2.1 = 2.8, so about 1.7 sigma [Medium, borrowed ratio]. The paired day bootstrap of the slope gain (+27, 20-40, models fixed) is the robust evidence. Lead with it, and present Delta chi^2 as secondary with the clustering caveat.
- "The data favour a hot main fuel that is both partly near stoichiometric and otherwise well mixed": "otherwise well mixed" rests on S_589 = 0.036, which the paper itself says is not identified. Cut the clause.

**Override: acceptable in substance, incomplete as written (App. C.3).** Add three facts. (i) Both warm starts began at the free-fit optimum (kappa_d 5.73e-4, d37a_verifier.md item 2), so kappa_d was not approached from both sides. Their agreement shows the local basin, not uniqueness. (ii) One cold start ended on the known S_589 = 0.6 branch, which is a distinct local minimum (J 3.1), not only a "failed start". (iii) The profile that confirms the minimum is interim (above). With those, the override is defensible, because the profile re-optimises S_589 and so walks the ridge. As written, "the profile of kappa_d confirms the minimum" is stated more strongly than the evidence.

## 5. "No NOx skill over a regression": drawn correctly; is the network still justified?

The comparison is fair: 3 coefficients against 4, no fuel dummies after F36, same sets. The conclusion is stated in the abstract, body and Conclusion without hedging, and the CO wording ("about as good", "clearly better only at 2 MPa") matches Table 4. Two sharpenings:
- The regression beats the network on lean NOx by 0.18 vs 0.65, by extrapolating linearly in phi. That is a structural indictment of the network's lean branch, not just a tie. Say it.
- At 2 MPa the network (bias -0.44) is no better than a regression with no pressure term (-0.41). "37 % low, consistent with the low model exponent" does not add up. n 0.29 vs 0.57 over ln 2 explains only about 0.19 in ln (18 %), so about half the deficit is a level error at the 2 MPa conditions [Medium]. The source comment's plain-mean baseline exponent of 0.18 would explain about 0.27. Either quote the decomposition or drop "consistent with".

**Justification of the network:** adequate for a conference paper, thin for a journal. The budget is unvalidated by any observable and conditional on four assumed inputs that outrank every free parameter for NOx. The paper says the inputs are assumed but presents the 85 % pilot share without that condition. The firmest model results are structural and should be named as the network's value next to the budget: the film sets CO (mu* 4.25), and the instantaneous mixer explains both the low n and the pilot-only CO.

## 6. Status of my round-4 items

| Item | Status |
|---|---|
| 1 Regression CO 200-300x | Resolved (F36 bug); regression now two columns of Table 4. |
| 2 Table 5 r_m row | Resolved by adopting r_m held. |
| 3 Max bin phi 0.46/0.55 | Resolved: 0.54 calibration, 0.46 at 589 K / budget cases. |
| 4 "None at a range limit" | Resolved (S_589 one-sigma reaches the floor). |
| 5 Paraffin model phi | Resolved as an estimate (+0.10); note that the two-mode HEFA bias would be about +0.15 on the same logic. |
| 6 Appendix leftovers | Mostly resolved. App. C.4 opens "not modelled either" with no antecedent. |
| 7 Wall-area / q | Open: still justified by the 166 W/m^2K pipe-flow h and then 79 on the real area; q = 1/4 results "not reported". |
| 8 beta ranges | Resolved (App. B matches F36(2)). |
| 9 Mechanism weight / Conclusion "we read this as support" | Open. With 54 % of the modelled rise through the pilot via an unidentified S_589, write "consistent with". The results paragraph ("main circuit a candidate") still omits the pilot half. |
| McDonald follow-on citation | Open ("to be inserted"). |
| R1-4 identifiability, App. C.3 | Resolved (profile stated as kappa_d only; others conditional). |

## 7. New problems (numbers that disagree, adoption leftovers)

1. **Introduction l. 181: "from 31 to 64 %".** Free-fit value; the abstract, body and Conclusion say 57 %.
2. **Lean-branch two-mode bias.** Text (phi-sweep section): "-0.53 in the baseline and -0.48 in the two-mode network, Table 4". Table 4 two-mode lean column: -0.38 / 0.47. Free-fit or lowS leftover.
3. **Three objectives for the same fits.** Table 5: 1.121 / 1.053. App. C.3: baseline 1.124, two-mode 1.067. Profile: kappa_d = 0 at 1.1243. Delta J from Table 5 gives about 7.1 in chi^2 (x104), the text 5.9 (from 1.1243 - 1.0670). This is the 20-cell vs fit-grid difference (F39). Say which grid each number uses, or quote one grid throughout.
4. **Limits table (Table 7), two rows rest on the free fit.** "Total misfit not significant by day; one day > half" (F23b) and "S_589 held: f 0.03, 35 %" (F22, r_m free). Both are flagged TO CHECK in the source. Rerun or mark them "free-fit analysis". The S_589 row matters most (Sec. 2).
5. **kappa_d quote and band** (Sec. 4): symmetric +/- around theta* vs a band centred near 4.2; band interim.
6. **"Fraction of the rise recovered" appears as 57 % (slope), "about two thirds" (budget, 68 %) and 5.0 of 6.6 (76 %, level means at phi 0.49).** All correct for their definitions. A reader will see a contradiction. One sentence reconciles them (slope vs endpoints, three budget cases vs 89, knee).
7. **2 MPa NOx deficit** (Sec. 5): "consistent with the low model exponent" is half true.
8. **Abstract "misses ... the 2 MPa cases"**, while the body says the network is clearly better on 2 MPa CO. Write "2 MPa NOx".
9. **"11 %" twice with different meanings:** f(589 K) = 0.11 of the main fuel, and the bin makes 11 % of exit NOx at 589 K. Rephrase one so they are not read as the same quantity.
10. **Stale source comments** (not printed): Table 4 comment cites the lowS run, the 478 K comment gives -0.08 / 58 %, the Conclusion comment f 0.13 / 64 %. Clean them so the integrator does not reintroduce them.

## 8. Three most valuable remaining improvements

1. **Fix the adoption leftovers and the kappa_d quote before submission** (writing / data in hand, hours): Intro 64 %, lean bias -0.48, the objective grid, the two free-fit limits rows (mark or rerun), kappa_d as theta* with its profile band, once the far points close. Add the day-clustered caveat to Delta chi^2 and lead with the paired-day slope gain.
2. **Rerun S_589-held with r_m held, plus a decoupled pilot/main S** (new compute, about two fits). The headline split (54 % pilot / 42 % bin) hangs on S_589, which the data do not identify. These two fits say whether the main-side reading survives once the pilot cannot narrow for free. That is the paper's central interpretive claim.
3. **Leave-one-day-out over model forms** (new compute, journal): baseline, r_m-held two-mode, saturating f, finite mixer, scored on the Jet A slope, 478 K and lean sets. Together with a detailed-mechanism (NNH/N2O) rerun of the budget cases, this turns "sufficient, not demonstrated" into a ranked comparison of mechanisms. The experiment that settles attribution remains main-only heating at fixed phi, plus n at 366 K.
