# GT2027-203162, round 3: combined verdict (experimental, modeling, insight)

Read: the three round-2 reviews, docs/paper_ideal/main.tex (all, 1014 lines, 141 comment lines), main.pdf (18 pp., compiled 2026-12-15 01:03, same minute as the .tex) pp. 10-11 and 14-16 (Figs. 4, 5, 8, 9). No analysis folders were opened, so numbers are judged for internal consistency only. Anything from memory is marked [unverified].

**Bottom line.** Most round-2 items are now closed in the text. The sampling-train and fuel-metering placeholders were removed by cutting the claims, the regression baseline is in, and the mechanism claims are at the right weight. The paper is now minor-revision quality except for five citation and drawing gaps, a few leftover inconsistencies, and its length.

## 1. Checklist of round-2 "new problem", "placeholder" and "must change" items

| Item (reviewer) | Status | Where / what is missing |
|---|---|---|
| Regression baseline "(to be inserted)" (R1 2.1, R2) | Resolved | Sec. 5.5: "matches or beats the network for NOx on every set ... RMS 0.18 and 0.35 against 0.65 and 0.59". The network's value is restated as CO transfer, zone budget and mechanism. |
| Model NO2/NOx at the tip and homogeneous line change (R1, R2, R4) | Resolved by cut | Sec. 4.6: "no sampling-line element, so the change ... is not computed". Sec. 5.5 gives the model value at the plane: 0.07 vs 0.08 measured, 0.43 vs 0.35. The Introduction no longer claims the train is "treated explicitly". It still has the motivating paragraph on line effects (Intro para. 4), which the paper now does not answer. Shorten it to one sentence. |
| Model fuel metering, equal mass or equal phi (R1, R2) | Resolved | Sec. 4.3: "uses the metered fuel mass flow ... equivalence ratio is not matched to the value reported for the fuel". |
| Zeldovich citation (R1, R2, R4) | **Open** | Sec. 5.5: "With the Zeldovich rate and equilibrium oxygen atoms (citation to be inserted)". |
| Fletcher-Heywood, Ballal-Lefebvre not in the bib (R1, R2) | **Open** | Table 4 and Sec. 4.1 name them as plain text with no \cite. |
| McDonald follow-on study citable? (R1, R2 3g) | **Open, worse** | Intro: "A follow-on study with Jet A and GS190 at 10 and 20 bar reported ... up to 72 %". It now has **no citation at all** (the CITE-NEEDED marker was removed). It also uses bar, while the rest of the paper uses MPa. Cite it as a submitted or in-review manuscript, or drop the sentence. |
| Geometry "will be checked against the drawings", probe hole diameter, vessel setpoint (R1, R2, R4) | **Open** | Sec. 2.1 ("will be checked against the drawings") and Sec. 2.3 ("the hole diameter will be added", "setpoint to be added"). |
| Acknowledgments (all) | **Open** | "Acknowledgments to be added." |
| Abstract matches body: realistic n, HEFA/GS190 as point estimates, mechanism sentence, no "physics-based" or x2 headline (R1 2.2, R2 3h, R4) | Resolved | Abstract (195 words): "realistic uncertainty 0.05 to 0.10", "point estimates ... (three test days each)", "31 to 64 % ... sufficient but not demonstrated". The knee and the sensible-heat fraction are in. |
| Abstract: day count on the Jet A slope, and a film/probe-plane caveat on EI_CO and efficiency (R1 2.2, R1 #3) | Partly | The abstract has "in the model its level is set by the cold nitrogen wall film" but does not say that the measured CO and efficiency are specific to this film and probe plane. "12 test days" is missing (it is in the Conclusion). |
| Fig. 5 legend shows pointwise errors (R1 2.3, R4) | Resolved | Legend: "Jet A P+M: 0.041±0.005; HEFA-SPK P+M: 0.024; GS190 P+M: points only". |
| HEFA/GS190 "0.3-0.6 x Jet A" ratio (R1 2.4) | Resolved | The ratio is gone. The values are point estimates with "no interval". |
| Film mixing: "fully mixed" vs "cannot tell" vs "merge is measured" (R1 2.5, R2 3a) | Resolved, with one dangling reference | Sec. 4.1: "The full merge there is imposed, not computed ... e_C = 0.51 ... 0.33 ... cannot distinguish full from partial mixing". Sec. 2.1 now says "consistent with". The value cited there, "1.03 ± 0.09 for Jet A (Sec. 3)", **appears nowhere in Sec. 3**, which reports beta 0.84-0.88 and 1.07-1.14 instead. |
| Flash boiling stated both ways (R1 2.6, R2, R4) | Resolved | Alternative 1 is now "a spray or atomisation property ... would give the bend without any flashing, which Sec. 5.1 excludes". The FBP argument is gone. Weak point remaining: the saturation temperature is still "estimated from the atmospheric distillation curve" (Sec. 5.1). |
| kappa_d uncertainty and Delta chi^2 (R1 2.7) | Partly | Sec. 4.5: "day-clustered SD came out below the independent-case one, so the profile band is quoted, and Delta chi^2 = 7.6 is on the independent-case scale". This is honest. The paper still gives no day-clustered Delta chi^2 (R1 estimated about 3.6). |
| "Slope is not a fit target" (R1 2.7, R2) | Resolved | Sec. 5.5: "The slope is not fitted directly, but it is not independent of the fit either ... 52 of the 92". |
| Lean-pilot overstatement "only a main-side source" (R1 2.8, R2 3e) | Resolved | Sec. 5.3 now ends "points to a source that does not need a near-stoichiometric pilot". |
| Two networks confuse readers (R1 2.9) | Resolved | Sec. 5.5: "levels and CO are reported from the baseline network, and the two-mode network is used only for the fuel-temperature mechanism". |
| Table 6 prose generous (R1 2.10) | Partly | "HEFA-SPK and the era check have as small a bias as the calibration set" is still there (+0.05 and +0.01 against 0.00). GS190 CO is now called "the weakest". The calibration CO RMS of 0.34 (R2) is not commented on. |
| "Fuel temperature as strong a lever as phi" (R1 2.11) | **Open** | Sec. 5.1 still has it, from standardised coefficients 0.16 vs 0.18. It compares ranges, not sensitivities. Qualify or delete it. |
| Slope populations 92 / 90 / 89 (R1 2.12, R4) | Partly | 0.041 is now the only quoted slope. The 89-case paired set (Sec. 5.5) and the 90-case CO set are not reconciled with the 92 cases in one clause. |
| "Genuine transfer" for the paraffins (R2) | Resolved | "This is a weaker test than it looks. The element is fuel-blind ... about 0.026 to 0.030". |
| "Effect in the main circuit by construction" (R2) | Resolved | "+2.8 g/kg comes through the pilot and +2.2 g/kg through the near-stoichiometric bin ... S_589 ... does not identify". The decoupled refit (compute) was not run, which is disclosed. |
| Zone-budget limits: 3 cases, case 237 on another day, no NNH route (R2) | **Open** | Neither the text nor the Fig. 8 caption says this is three cases on one configuration. "A prompt contribution of roughly a quarter" has no NNH clause. |
| Paired bootstrap "models fixed" (R2 3c) and "replicate band" mislabel | Resolved | "(both models held fixed, no refit per draw)" and "2 sigma_ln floor band". |
| Huber definition and reduced chi^2 (R2) | Partly | "rho = r^2 ... not r^2/2" is stated. The sentence that J_min ≈ 1.12 implies a reduced chi^2 near 1 is missing. |
| Baseline sigmas conditional but "the parameters are identified" (R2 #4) | Partly | The Table 5 caption says "conditional 1 sigma", but Sec. 4.5 and the Conclusion still say "all four parameters are identified". Qualify this, or cluster the baseline sigmas too. |
| Max main-bin phi 0.55 vs 0.46 (R2 3b, R4) | Resolved | Both places now say about 0.46. |
| Heated "independently" vs "together" (R2 3d) | Resolved | Sec. 2.2: "separate heaters ... In these tests the circuits were heated together". |
| Sensible-heat range 300-480 vs 366-589 (R2 3f) | Resolved | Both ranges are given. |
| 478 K bias is the knee (R2, R4) | Resolved | Bullet 3: "the remaining bias at 478 K is the signature of the knee". |
| Dynamics missing from the alternatives (R4) | Resolved for review | Third alternative. "A check of the pressure fluctuations is in progress" must become a result or be removed before the final version. |
| Mechanism finding as a stated contribution (R4); n-at-366 K test in the Conclusion (R4) | **Open** / partly | The Intro still lists three contributions: matrix, reduction, network. The Conclusion names the finite mixer but not the falsifiable test of n at 366 K. |
| 27 grey points in Fig. 9 (R2 #1) | Resolved | Caption: "off-level cases that belong to no set, most of them pilot-only". |
| Dangling "Refitting", duplicate headings (R1 #6) | Resolved | The source still has 141 comment lines ("% src", CITE-NEEDED). Strip them before sharing the .tex. |
| Same-day T_fuel step; per-era measured slopes (R1 #1) | Partly / open | The bend is shown within two single days. The per-era measured slopes behind 57/90/64/165 % are still not given. |

## 2. Things the latest edits broke or left inconsistent

1. **The abstract overstates CO transfer.** It says "transfers CO to the other fuels", but GS190 CO has a bias of +0.50 with 11 % of cases in band (Table 6), and the Conclusion says "except GS190 (60 % high)". Change it to "to HEFA-SPK and the lean branch".
2. **Regression sentence (Sec. 5.5).** "a median error of a factor of two to three hundred on the HEFA-SPK and GS190 sets" is ambiguous (2-300x?) and implausibly large for an OLS fit in ln EI [Medium]. Check the number, and say which T_fuel values leave the 366-589 K calibration range (the ambient HEFA cases?). Paraffin cases at 366-589 K are not extrapolations.
3. **Sensible-heat fraction.** "a fifth to two fifths" follows from 15-19 % against 48-69 %. The 300-480 K pair (12-16 % against 65-87 %) gives one seventh to one quarter, yet the text concludes "So ... a fifth to two fifths" right after quoting it. Give both ranges or drop the second pair.
4. **HEFA H/C.** Sec. 5.3 says "its H/C awaits the lot certificate". Table 2 gives a certificate H/C of 2.162 for HEFA. Delete the clause.
5. **Set sizes.** Fig. 9 legend "era check only (n=33)" against Table 6 "Era 2026/2025, 71". The 2 MPa set has n=5 against 16 cases near 2 MPa (12 paired). HEFA set 38 against 31 HEFA P+M cases at the three levels in Table 3. Each is probably a set-membership rule (overlaps, phi < 0.42 goes to lean, off-level cases included). Write the rule once under Table 6.
6. **Era numbers.** beta 0.84-0.88 is quoted for "three 2020-2021 days", while the dry-carbon ratio 1.018 is for "2022 days", with the step "between September 2022 and 2025". Two quantities on two different early epochs read as a mismatch. Also, 0.973 is used both for the 2025-26 dry-carbon ratio and for the all-era Jet A median of EI_met/EI. Confirm this is a coincidence or say they are the same thing.
7. **Fig. 4 (p. 10).** The centre panel draws a two-segment CO fit that plunges to about -1.5 g/kg near 580 K, and the CO break histogram piles up at the 560 K edge. The text says "CO shows no such bend". Drop the CO segment line, or say the CO break is at the range edge (no interior break). Remove the AICc strings and the code label "t_fuel_avg" from the panels.
8. **Fig. 8 (p. 14) uses internal labels.** "Stage B", "E1", "~9.5 bar", "Stage B vs E1 at their fitted parameters". Use "baseline / two-mode" and MPa. The negative pilot share in the pilot-only case needs one sentence of physics (reburn? [Guess]), not just the caption note.
9. **Linear headline beside the knee.** "a rise of about 12 g/kg over the 285 K heating range" (Sec. 5.1) is the linear extrapolation that R4 asked to caveat. Quote the measured 48-69 % instead.
10. **The Intro calls McDonald's main-circuit attribution "based on reasoning rather than on a combustor model"**, while Sec. 5.5 shows the network splits the modelled rise 2.8 pilot / 2.2 main. Add "the network here does not confirm the circuit either" to keep it fair.

## 3. Length: 18 pp. to about 12 (not applied)

The body runs pp. 1-15 and the references (41+) pp. 15-18, about 2.7 pp. Reaching 12 needs about 6 pp. cut from the body. Turbo Expo has no hard page cap that I know of, but 10-14 pp. is typical [unverified; check the GT2027 author kit].

- Sec. 3.1, 3.3, 3.6 and 3.8 (steady windows, dry air, phi, validation) merged into one paragraph: 0.5 p.
- Sec. 3.5 closure narrative: keep the step, its size and "unresolved", drop the certificate/recipe/O2-sensor history (one sentence each in the appendix). Fig. 10 to the appendix: 0.8 p.
- Sec. 3.4 four film assumptions to two sentences. Sec. 3.7's two paragraphs merged: 0.4 p.
- Fig. 2 (matrix scatter) dropped, since Table 3 carries it. Table 1 geometry folded into the Fig. 1 caption: 0.4 p.
- Sec. 4.1 extinction-cut quadrature detail and Table 4 (precedents) to the appendix: 0.6 p.
- Sec. 4.5 Morris settings, profile/Huber/Student-t mechanics and screening mu* values to the appendix. Keep Table 5 and one paragraph: 0.9 p.
- Sec. 4.6 and 4.7 (sampling train, numerical closure) to one sentence each: 0.4 p.
- Sec. 5.4 pressure block halved (confounds into one sentence), Fig. 7 reduced to one panel: 0.6 p.
- Sec. 5.5: the pilot-only CO, lean-branch and chemistry-swap paragraphs into one paragraph; the "limits" and "cost" paragraphs into a 4-row table: 0.8 p.
- Fig. 5 UHC row dropped (UHC is "small" in one sentence): 0.15 p.
- Conclusion cut from about 1.3 to about 0.6 p. (it restates Sec. 5 numbers): 0.7 p.

Total about 6.2 pp. Fallback if the venue enforces about 10 pp.: move the whole two-mode mechanism into the planned second paper and keep the baseline network plus the zone budget (about 2 more pp.).

## 4. Verdicts

**Turbo Expo: minor revision (accept once fixed).** The experimental core is sound and honestly bounded: a day-bootstrapped slope, a knee seen within single days, the sensible-heat bound, film-aware reduction, and a regression baseline that frames the network as interpretive. The text no longer claims more than its analyses show. It would still be returned for the uncited McDonald follow-on, the open Zeldovich/Fletcher/Ballal citations, the drawing placeholders, the CO-transfer line in the abstract and 18 pages. All of these are writing, with no new compute needed.

**Journal (JEGTP/C&F): major revision.** The mechanism is "sufficient, not demonstrated". It is in-sample for Jet A, half carried by an unidentified S_589 acting on the pilot, linear while the data saturate, and fuel-blind while the data are not. The pilot and main heating are collinear (no circuit-selective run). EI_CO transfer, line effects and the 2022/2025 closure step have no independent analyzer, span gas, traverse or film-rate test. The journal paper should be built around the knee, with circuit-selective heating plus p' and n at 366 K as its new data.

## 5. What the author must still do by hand

1. Values from the drawings: Table 1 geometry, probe hole diameter, heated-vessel setpoint. Then delete "nominal / will be checked".
2. Acknowledgments: sponsor and grant number, facility staff, fuel suppliers (Dixie Services, SwRI, Shell). The funding wording comes from the PI [unverified which program].
3. Zeldovich / equilibrium-O citation. A standard choice is Zeldovich 1946 for the mechanism plus a rate source such as Hanson and Salimian 1984 or Baulch et al. [all unverified; check the edition and page].
4. McDonald follow-on: decide whether it is citable (submitted/in review, with co-author permission). If not, drop the 72 % sentence. Convert "10 and 20 bar" to MPa.
5. Bib entries for Fletcher and Heywood 1971 (AIAA paper) and Ballal and Lefebvre 1973 (Cranfield report) [details unverified].
6. Jet A H/C and molar mass are still legacy values. Get a hydrogen-content measurement (ASTM D7171 or D5291 [unverified]) or keep the footnote.
7. The p' check: insert the result or delete "in progress".
8. Regenerate Figs. 4 and 8 (labels, CO segment line). Confirm the GT2027 page rule. Strip the "% src"/CITE-NEEDED comments before sharing the .tex. Get co-author sign-off on the author list and the mechanism wording.
