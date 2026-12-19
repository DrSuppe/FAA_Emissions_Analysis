# Tight review R3 (modelling referee), 2026-12-19

Scope: docs/paper_ideal/main.tex (671 lines, md5 per handoff), supplement Secs. S3 and S6, findings F84-F86, fit folder data/processed/calibration/2026-12-15_stageb_e1_rmfix_s589fix/fit.json. Items already in the Codex triage (paper_review_2026-12-18_codex_12pp_triage.md) or T219 are marked "pending" and only voted on.

## Verdict

Internally the numbers hold up well: every model number I recomputed (f, softplus offset, film uptake, slope ratios, zone shares) traces to a fit folder or the supplement. Weak spots are the hedges, which are uneven, and three status sentences made stale by this week's compute (LOO, the area refit, the profile band). One robustness claim ("the share's part holds under either pilot treatment") is already contradicted by the draft's own Table 5 row 1, and F86 confirms that row. A one-clause fix is cheap insurance.

## 1. Number mismatches

| # | Quantity | Location A (value) | Location B (value) | Fix | Effort |
|---|---|---|---|---|---|
| 1 | Shared-law slope recovery | main l.566/592: 57 %, l.592 "on the same 89 Jet A cases as the other two networks" | Table S5: 58 % on 89 cases (caption explains 57 % is on 92) | pending T220-3. Minimal: l.592 "(58 % for the shared law on these cases)" | 5 min |
| 2 | Day-to-day slope variation | abstract l.112 "varies 44 % between days", beside 0.041 | l.406: SD 0.017 = 44 % of the mixed-model slope (0.038); l.648 "standard deviation of 44 %"; 0.017/0.041 = 41 % | pending T220-6 | 5 min |
| 3 | Lean-end CO fall | abstract l.112, conclusion l.648, Table 5 l.618: 35 to 45 % | l.467: transferable 20 to 45 %, margin vanishes at 20 % | pending T219 H1 | 10 min |
| 4 | Sweep-day break | l.421, l.441: 443 K | Fig. 4 label 444 K | pending T215 | 5 min |
| 5 | Post-flame duct element | main l.334: "two parallel reacting plug-flow streams" | Table S3 l.290: "Post-flame chain as PSR cascade" | S3: "Post-flame plug flow (PSR cascade, 10/20 cells per segment)" | 2 min |
| 6 | Who proposed the bin | main l.353: network form of the programme's hypothesis (ascent67annual2022) | Table S3 l.293: "spray-change reading of McDonald et al." | S3 row: "Network form of the programme's hypothesis (Ref. ascent67annual2022); ours" | 2 min |
| 7 | Status of the area refit | Table 5 l.624 "a recalibration with the corrected areas is in progress"; S3.5 l.344-345 "the refit with corrected areas will check", "will be repeated" | F84, F85: both area-corrected fits finished and failed the multistart gate | "a recalibration with the corrected areas has not yet passed its convergence checks, so the network numbers are provisional" (same length) | 5 min |
| 8 | Leave-one-day-out | l.384 "A leave-one-day-out test was not run." | data/processed/calibration/loo_rmfix (11 folds finished, summary not run), loo_baseline (running/paused) | "A leave-one-day-out refit is not yet evaluated." | 2 min |
| 9 | Profile band of kappa_d | main l.390 "profile band 2.5 to 5.9e-4", l.563 and l.467 f "0.06 to 0.13" given as plain intervals | Table S4 caption l.356, S3.3 l.310: "interim: three profile points plus the optimum, the far points pending" (F40: points at 0, 5e-4, 1e-3) | main l.390: "(profile band from three points, 2.5 to 5.9e-4)" | 3 min |
| 10 | Main-only recovery | abstract, l.576, conclusion: 71 % (single value) | S3.7 l.396: "over the profile band of kappa_d ... about 35 to 85 %" | see over-claim O2 | 5 min |
| 11 | Pressure exponent | abstract, conclusion, Table 3: 0.5 to 0.6, "resolved" | l.495 + S6: pair 0.57 uncorrected; T3 term one-sided downward 0.05-0.10 (coefficient 0.35 +/- 0.29, not distinguishable from zero); phi correction +0.02-0.03; regression 0.48 | pending B14. The range is defensible as a bracket of estimators [Medium]; keep it, apply B14 "could account for" | 2 min |
| 12 | Two-mode lean bias population | Table 4 lean row n = 43 | supplement src l.522: two-mode -0.38 is the mean over 44 H-LEAN cases | none in the paper; note in the src comment | 1 min |
| 13 | Findings record, not paper | F86: "against the E1-rmfix fit (J 1.067, kappa_d 4.7e-4) ... 3.6-fold" | 2026-12-14_stageb_e1_rmfix/fit.json kappa_d 4.898e-4 (paper l.390, Table S4: 4.9e-4); 4.90/1.27 = 3.9-fold [Verified]. 4.7e-4 is the area-corrected F84 value | correct F86 to "4.9e-4 ... 3.9-fold" (3.7-fold against the area-corrected 4.7e-4) | 2 min |

Count: 13 (8 new, 5 pending). Rechecked and consistent [Verified, computed]: f(589) = 4.9e-4 x 223 = 0.109 and band 0.056-0.132; softplus at 366 K = 4.9e-4 x 5 ln2 = 0.0017; film uptake 1-exp(-0.506/0.71) = 0.51 and 1-exp(-0.287/0.71) = 0.33; zone shares 1.9/4.83 = 39 %, 2.2/3.05 = 72 %, 0.86/3.05 = 28 % (Table S5 38/63, 72/28); HEFA slope gap 0.041-0.024 = 0.017 = "one day-level SD"; J and Delta chi2 values main l.390 vs S3.4; parameter values main l.390 vs Table S4.

## 2. Hedge consistency

| Quantity | Qualified at | Unqualified at | Recommendation |
|---|---|---|---|
| All network recoveries (31/57/40/71/81 %) | "provisional": conclusion l.650 (31 % only), Table 5 wall-area row | abstract, intro l.181, Sec. 5.7 | pending T220-1 / T219 H2: one "(provisional)" in the abstract model sentence and one sentence-end in 5.7 |
| kappa_d band, f range | S3.3 and Table S4 "interim" | main l.390, l.467, l.563 | mismatch 9 |
| 71 % main-only | S3.7 "35 to 85 % over the profile band"; l.576 "four points from a single day" | abstract "71 to 81 %", conclusion | over-claim O2 |
| Share contribution robust | Table 5 row 1: f only 0.03 with S_589 held | abstract l.112, l.181, l.596, conclusion l.650, Table 5 pilot row l.628 "holds under either treatment" | Sec. 3 below |
| Two-mode gain significance | l.390 "not significant once days are the unit (t(10) = 1.24, p = 0.24)"; Table 5 paired-bootstrap row | S3.4 l.381 "The more robust evidence for the element is the paired day bootstrap" | S3.4: "The other evidence for the element is ..." (Table 5 says the bootstrap holds both networks fixed) |
| Sensible-heat share | l.458 "by the stoichiometric sensitivity ... about a quarter in the network" | abstract, intro, conclusion "a third to two fifths" | pending B7 |
| Lean CO | l.467 "conditional on the network's f ... one day of direct pairs" | abstract, conclusion "more than ... can remove" | pending T219 H1 |
| HEFA CO 1.16 | was "about 1.5 standard errors" (cut) | l.481 "inside the uncertainty budget" | pending T220-4 |
| Pressure exponent | l.495 "formal", S6 | abstract, Table 3 "resolved" | pending B14 |

## 3. F86 assessment

F86 holds S_589 (and r_m) at the baseline values and refits S_366, L_e, kappa_d. All four starts end at J 1.1092. kappa_d falls to 1.27e-4 +/- 0.99e-4 (curvature, iid cases), so f(589 K) = 1.27e-4 x 223 = 0.028, about 0.03 [Verified, fit.json theta/sigma_theta]. No paper sentence becomes false, because the paper never claims the share survives a held S_589. Table 5 row 1 already says the opposite ("With S_589 held at the baseline value, f(589 K) is only 0.03 and 35 % of the slope is recovered", labelled as resting on the r_m-free fit), and F86 reproduces that 0.03 with r_m held. What becomes over-stated is the robustness sentence repeated five times: "the share's contribution holds under either pilot treatment". Both treatments in the paper let the hot unmixedness fall (shared law: S_589 0.036, unidentified; separate pilot: main S_589 at its lower limit, r_m free). Once S_589 is pinned, the share drops about fourfold (0.03 against 0.11) and is not distinguishable from zero. A referee who later sees the journal paper's held-S_589 fit will read "either pilot treatment" as selective. The draft already holds the counter-evidence, so the fix needs no F86 number and no gate decision.

Recommendation: **one clause**, grounded only on the paper's own Table 5 row (0.03/0.11 = 0.27, [Verified]):
- Sec. 5.7 l.596, replace "The near-stoichiometric share's contribution holds under either pilot treatment, the pilot's part does not, and the baseline's 31 % rests on that pilot channel as well." with "The near-stoichiometric share's contribution holds under either pilot treatment but shrinks to about a quarter when the unmixedness at 589 K is held at its baseline value (Table 5), the pilot's part does not hold, and the baseline's 31 % rests on that pilot channel as well." Cost about one column line of the 16 free.
- Table 5 row 1: drop "($r_m$ free)" from the item **only if** the user accepts the F86 gate (then the row holds for r_m held as well, and the 35 % slope stays labelled as the r_m-free fit's number). Otherwise leave it.
- Abstract and conclusion: no change (word limit). The 5.7 clause plus Table 5 is enough insurance.

## 4. Reproducibility gaps (main + supplement)

1. Fixed flow-field inputs: values of r_p, b, zone volumes and flame-zone share, and the wall temperatures used (only ranges in S3.5). Pending A7. Minimal sentence in S3: "The fixed inputs are r_p = ..., b = ..., ... (configs/<network yaml>)", values to be copied from the network config. Supplement only, no page cost.
2. Parameter bounds of the fits: not stated. From fit.json `free`: S 0.02-0.6, L_e 0.1-2.0 m, kappa_d 0-0.003 K^-1 [Verified for the s589fix folder; check r_m bounds in 2026-12-11_stageb/fit.json]. One sentence in S3.3.
3. Mechanism merge: HyChem A2 + Glarborg (71 species, 538 reactions) is given, but not how duplicate species and thermo were resolved or where the merged file lives. One clause plus availability.
4. Code and data availability: no statement anywhere (grep for available/repository/zenodo: none). One sentence: "The network code, merged mechanism, case list and fit outputs are available from the corresponding author." Cheapest closer of 1-3.
5. Huber failure cap (r_fail = 4, `loss` in fit.json) and the clipped residuals: not stated. Half a sentence in S3.3.
6. Starts: S3.3 describes the baseline and two-mode starts. Separate-pilot starts are in S3.7. Fine.

## 5. Over-claims (evidence: one number, two points or one day)

| Id | Claim (where) | Evidence | Softer wording |
|---|---|---|---|
| O1 | "The share's part holds under either pilot treatment" (abstract, intro, 5.7, conclusion, Table 5) | two fits that both free the hot unmixedness | Sec. 3 clause |
| O2 | "reproduces 71 to 81 % of a main-only heating series" (abstract); 71 % (conclusion) | four points, one day, GS190; 35-85 % over the profile band (S3.7) | abstract: "of a four-point GS190 main-only series"; 5.7 after "(71 %": "about 35 to 85 % over the profile band of the share" |
| O3 | "not distinguishable from the both-circuits slope (0.0139, two cases on two other days)" (l.467, l.576) | two cases | pending A6: "numerically close to" |
| O4 | "an isolated pilot flame heated alone responds 15 to 25 % as strongly (one day)" | one HEFA day, ln-slope ratio | pending B12 |
| O5 | Pressure exponent 0.5-0.6 "resolved" (abstract, Table 3) | 9 cases on 2 days, two configurations, 4 of 9 pairs at phi < 0.42 | Table 3 outcome "0.5-0.6 on two days"; B14 |
| O6 | "The more robust evidence for the element is the paired day bootstrap" (S3.4) | Table 5: holds both networks fixed | "The other evidence ..." |
| O7 | "This is a limit of the structure, not of the parameter values" (l.346) | the S_589 ~ 0.6 branch exists | pending B18 |
| O8 | "the CO ordering ... observation" fine. "a straight line is rejected" (l.421) | no statistic | pending B10 |

## 6. One-day list (ranked, at most eight)

| Rank | Item | Effort | Score 0-3 |
|---|---|---|---|
| 1 | F86 insurance clause in 5.7 (Sec. 3) | 10 min, +1 line | 3 |
| 2 | Stale status: LOO sentence (#8), area refit "in progress" in Table 5 and S3.5 (#7) | 10 min, 0 lines | 3 |
| 3 | One "provisional" in the abstract model sentence and in 5.7 (T220-1, T219 H2) | 10 min, ~0.5 line | 3 |
| 4 | Profile band "from three points" (#9) and the 71 % band 35-85 % in 5.7 (O2) | 10 min, ~0.5 line | 2 |
| 5 | 57/58 population (#1, T220-3) and 44 % denominator (#2, T220-6) | 10 min | 2 |
| 6 | Lean CO: 0.883 named as transferred, drop "about 0.7f" (T220-2); qualify the 35-45 % headline (T219 H1) | 20 min | 2 |
| 7 | Supplement: availability sentence, fit bounds, Huber cap (gaps 2, 4, 5) | 15 min, no page cost | 2 |
| 8 | Supplement wording: Table S3 PFR row (#5) and bin attribution (#6); "other evidence" (O6); F86 record 3.9-fold (#13) | 10 min | 1 |

## 7. Votes

- T219 H1 (lean CO 35-45 vs 20-45): qualify. Conclusion "by 35 to 45 % on five days (20 to 45 % if it is to transfer)". Abstract "probably more than" instead of "more than". Yes.
- T219 H2 (where "provisional" sits): yes, add once in 5.7 and once in the abstract.
- T219 M8 (cost of the separate-pilot fit): yes, add "its pilot-only NOx was not evaluated" (S3.7 l.393 already says so) after "refitted with r_m also free" in 5.7.
- T220-1 provisional: yes, qualify; do not wait (compute frozen, F84/F85 failed).
- T220-2 0.883 / 0.7f: yes, both.
- T220-3 57/58: yes, the five-word parenthesis at l.592.
- T220-4 HEFA CO 1.5 SE: yes, restore.
- T220-5 "numerically close to" / "in both fits": yes. Note "in both fits" alone does not fix O1, so add the Sec. 3 clause too.
- T220-6 2 MPa case and 44 % denominator: yes.
- T220-7 "for NOx": yes.
- T220-8 Fig. 7b grey series in caption: yes.
