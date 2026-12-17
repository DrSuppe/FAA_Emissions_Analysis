# Journal mechanism programme (D44 synthesis, 2026-12-17)

Status: **programme spec, decided structure (D44), open decisions in sec. 7.** Synthesis of quorum A (logic F64, spray F66,
chemistry F67; `docs/analysis/journal_program_2026-12-17/quorumA_*.md`) and quorum B (`competing_elements.md`,
`journal_statistics.md`, `docs/literature/journal_mechanism_lit_2026-12-17.md`), with F58-F65 and the T182 rule.
No runs were made for this note. Fork labels: **K1-K5** = scientific forks (sec. 2); **F1-F4** = user decisions of
`competing_elements.md` (sec. 7). Confidence tags as in the sources.

## 1. Situation and complication
**Situation.** The Turbo Expo paper (draft due 2026-12-21, 12 pages) shows that fuel heating raises NOx at fixed phi by more
than sensible heat allows, that the main circuit carries it, and that a near-stoichiometric pocket element in a reactor
network captures about half the slope; the mechanism is "consistent with, not demonstrated". Three theorists and three
researchers have since worked, independently, on what the existing data and models can establish for a journal version.

**Complication.** The pocket element as built fails a data-only test (lean-end CO sign), its in-sample gain is not
significant once days are the unit (F63), and no competitor element has ever been made to produce numbers, so "the exhaust
favours X" is abduction, not a test. Compute is the bottleneck (12.5 h per calibration chain; a leave-one-day-out set is
11 chains), and before 12-21 only work that can change a sentence of the conference paper may take priority (T182).

## 2. The convergent picture (status: hypothesis, consistent with every sign, untested as an element)
Three routes reached the same structure without seeing each other's output:
- **Logic (F64).** The pocket element as built (a share f of main fuel burns at phi 1 with its own air; the rest of the main
  fuel is leaned at unchanged mixing) is excluded by modus tollens: lemma L3 gives phi_rem = phi_m (1-f)/(1 - f phi_m)
  = 0.33-0.43, where the global CO-phi relation (auxiliary A2) predicts lean-end CO rising; it falls 42 %. The exclusion is
  data-only but rests on A2 and on 22 lean cases / 5 days [Medium]. The variant "share grows **and** the rest burns out
  better" survives, at the price of a clause the pocket idea does not supply.
- **Spray (F66).** One variable supplies that clause: the fraction f of main fuel vaporised while still in the hot
  near-injector zone. Heating raises f; the extra hot-burning fuel is drawn from the **late, cool, film-side pool**, not from
  the lean premixed main. Then NOx rises and CO falls together (d ln CO/d ln NOx = -f/(1-f) gives f 0.41-0.50 from the
  measured -0.73). Two independent sizes agree: delta f 0.17 (Zeldovich at phi 1, 1 ms) and 0.21 (CO/NO ratio) [Medium;
  screening fits on 60 cases, recalled spray constants unverified]. The classic prevaporisation picture has the wrong sign.
- **Chemistry (F67).** Of all candidates scored on the joint sign pattern (NO, NO2/NOx, CO, N2O, lean CO/UHC/NO2), only
  "near-stoichiometric NO source + better burnout" fits every sign [Medium, 0-D, signs only]; "flame shift toward the
  pilot + burnout" survives weaker [Low-Medium]; a hotter or longer bulk post-flame zone is too slow by >10x (0.7 ppm/ms vs
  59 ppm needed) [Medium].

**Convergence.** All three put the NO increment in main fuel burning near stoichiometric and require a second, coupled change
(less fuel burning late and cold). The spray model makes the two one cause, which removes the parsimony penalty the logic
assigned to the pocket-plus-burnout variant. **Status: abduction.** Nothing in the network yet implements the film-side draw.

**Corrections the quorum imposes on current wording.**
1. **N2O is not evidence against pockets.** Every network variant, including sensible heat only, predicts N2O rising (F60);
   a test that fails for the null fails the auxiliary (skeletal N2O chemistry, no sampling line), not the hypothesis. The
   chemist adds that the N2O-CO covariance is the expected ratio of frozen lean flame-front gas (0.001-0.0025 ppm/ppm vs
   0.0027 measured), but a 0.27 % spectral leak gives the same slope. N2O stays indicative and exploratory.
2. **"Main side" is the lever, not the location.** The main-only series (one GS190 day, 4 points) shows the main fuel's
   temperature drives the rise; where the extra NO forms (in the main bank, at the pilot interface) is open.
3. **The 1/T shape fixes the regime, not the lever.** Once the burning fraction may saturate, every spray lever fits equally
   (RMS 0.153-0.160 g/kg), and a quadratic in T beats 1/T by 26 AICc. Shape constrains "linear response AND property X",
   never X alone.
4. **CO/NOx coupling (F65).** Against the measured -0.79, quote the as-run two-mode value -1.84 (twice too steep); -0.81 is
   "fuel temperature alone, paired runs" only.

**Open forks.** K1 property lever (atomisation vs evaporation vs viscosity). K2 where/how (pockets drawing from the late pool
vs flame position/exchange with pilot products vs main fuel into the pilot zone). K3 pilot share below ~430 K, where the
curve is steepest. K4 what saturates. K5 role of the 825 Hz dynamics. Plus one evidence conflict: T191 (phi dependence:
interaction model says the ln slope grows toward lean; within-band slopes say it holds at +0.21-0.26 while CO steepens).

## 3. Mechanism statements
**Today (journal-ready, no new runs; every clause traces to data or textbook thermochemistry except where marked).**
> Near 1 MPa and at fixed overall equivalence ratio, heating the fuel from 366 to 589 K raises NOx by 44-48 %, almost all of
> it as NO, along a concave curve. Sensible heat acting through flame temperature can supply at most 29 % and would give a
> convex curve, so a second effect is required. Above about 430 K the increase follows the main-circuit fuel temperature;
> heating only the pilot fuel adds no resolvable part, and an isolated pilot flame responds at most a quarter as strongly.
> In the same cases CO falls by about 0.8 % per 1 % of NOx, and at the lean end CO and unburnt hydrocarbons fall at least as
> fast. Kinetic estimates show that the added NO cannot come from a hotter or longer lean post-flame zone, which is an order
> of magnitude too slow; it needs main fuel burning close to stoichiometric. A redistribution that only moves main fuel
> into such burning while leaving the rest leaner cannot be the whole effect, because it would raise CO at the lean end.
> The data therefore point to two coupled changes: more main fuel burning hot and near stoichiometric, and less fuel
> burning late in cool, film-diluted gas. Earlier vaporisation of the heated fuel would produce both. The falling NO2
> share follows from HO2-limited conversion in the cooler layers and does not locate the NO. Which spray property is the
> lever, and whether the hot burning sits within the main flame or at its interface with the pilot products, these data
> do not decide.

**After the programme (conditional; the bracket is filled by the outcome, sec. 4 decision rules).**
> A reactor-network element in which heating moves main fuel from a late, film-side pool into near-stoichiometric burning
> reproduces, scored on days it was not calibrated on, the fuel-temperature slope, the lean-end CO sign, the CO-NOx coupling
> and the main-only response, while [a flame-position element / a pocket element at unchanged mixing] fails [named test].
> At fixed fuel temperature, a step in atomising-air velocity moves NOx by [x], which identifies the lever as
> [atomisation / evaporation] [and a cold-fuel pressure exponent of n places the source in pockets / residence].
If two elements pass: "not separable with these data", naming the measurement that splits them. If none passes: the pass
matrix is the result ("no single element of this kind reproduces the joint signature").

## 4. Ranked work plan
Columns: insight; decisiveness (fork closed, decision rule); cost; dependencies; return TE (Turbo Expo draft) / J (journal).

### 4a. Data-only, now (no queue time)
| # | Item | Insight / decisiveness | Cost | Deps | Return |
|---|---|---|---|---|---|
| D1 | **T191 reconcile** phi dependence (F59 interaction vs within-band slopes) on the same 77 cases | Decides the phi-scaling discriminator between pockets+burnout (NOx flat in ln, CO steepens) and flame shift (NOx collapses lean). Rule: same estimator both ways; quote the one whose day-bootstrap CI survives day+case resampling; if neither, drop "grows toward lean" | 0.5 coder day | none | **TE: high** (Sec. 5.3 carries the F59 sentence) / J: high |
| D2 | **Premise table + recompute script** (~50 lines: prediction matrix x premise states with tags; recomputes survivors when a premise changes) | Makes the elimination auditable; the paper's argument table. Rule: survivors listed per premise set (N2O in/out, lean CO in/out) | 0.5 coder day | D1, D3 | TE: low (one sentence at most) / **J: high** (the backbone) |
| D3 | **CO/NOx by phi band, hardened** (day bootstrap, day+case, 4-day lean bins flagged) | Turns chemist's screen into a quotable number. Rule: claim "coupling steepens toward lean" only if the lean-bin minus matched-bin difference excludes 0 under day bootstrap | 0.5 coder day | D1 (same estimator) | TE: medium (lean-end sentence) / J: high |
| D4 | **UHC lean-end slope** hardened (ln -0.31 [-0.68, -0.09]/100 K now; floor ~3 ppm at matched band) | Pockets alone predict lean UHC up; flame shift predicts no change; burnout predicts down. Rule: if CI excludes 0 with day+case resampling, it becomes the second data-only leg against pockets-alone | 0.25 coder day | none | TE: medium (strengthens the lean-CO sentence) / J: high |
| D5 | **Day mixed model** (`day_mixed_model.py`, REML, NOx and CO) + power table | Fixes the measured slope with day-level se and the MDEs before any competing fit. Rule (acceptance): reproduces 0.041 +/- 0.007 and F59 d within CI | 2 h coder | statsmodels decision (sec. 7) | TE: low / **J: prerequisite** |
| D6 | **Pre-registration freeze commit** (`journal_statistics.md` sec. 1 + manifest md5 + element list) | Converts the competing-element fits into a confirmatory test. Must precede the first competing fit | 0.5 h | D5, F1-F4 decided | TE: none / **J: prerequisite** |

### 4b. Model, now (forward runs or one chain; no competing fits yet)
| # | Item | Insight / decisiveness | Cost | Deps | Return |
|---|---|---|---|---|---|
| M1 | **E1 re-run on the areafix base** (`calibration_stageb_e1_rmfix_areafix.yaml`; baseline `calibration_stageb_areafix.yaml` alongside) | Replaces provisional fitted values; closes the limits-table row "final calibration to be repeated with the corrected areas". Rule: F14 restart check passes, else the paper keeps the row and says "provisional" | 12.5 h per chain (both: 25 h, or ~13 h in parallel) | workers; F1 does not block (paper base kept) | **TE: highest** (parameter sentence, J and delta chi2, one limits row) / J: required equal-footing base |
| M2 | **E3 flame-position grid screen** (b in {0.5, 0.7, 0.9}, config copies only, ~100 case-runs) | First numbers ever for the flame-position alternative. Rule: reachability kill if no b gives the measured NOx rise lower CI with the right lean-CO sign; otherwise E3 enters tier 1. Score per logic rank 1 (slope >= 50 %, CO/NOx in [-1.45, -0.61] as-run, lean CO falling, main-only >= 70 %; **not N2O**) | ~1 h spare workers; 0.25 coder day for the helper if the config route fails | none | TE: medium (the "flame anchoring: open" row can say "a forward screen reaches / does not reach"; screen, not fit) / J: high (K2) |
| M3 | **Film-side-draw pocket element** (= E2 with the late pool feeding a phi-1 bin; `late_fuel.target: film`) + screen | The network form of the convergent picture; the one element predicted to get NOx up and lean CO down together. Rule: screen passes slope lower CI + lean CO falling + CO/NOx in CI, else the convergent picture loses its model support | 0.75-1 coder day + 0.5 verifier day + 1 h screen | coder worktree (symlink data, no heavy runs during a fit) | TE: low (too late to verify by 12-21 for text; at most one hedged clause) / **J: highest** |
| M4 | **LOO day-held-out scoring** (`cv_score.py`) on B and E; then per surviving element | The headline comparison replacing the in-sample delta chi2 (F63). Rule: `journal_statistics.md` sec. 1 item 6 (ELPD > 0, t(10) p < 0.05 Holm; slope-ratio CI covers 100 %; no cost check fails) | 11 chains per model; loo_rmfix fold 1 since 07:46 at ~220 s per evaluation [computed from fit.log], so ~days per model [Guess]; script 3 h | D5, D6 for elements | TE: none / J: high |

### 4c. Fits (journal; tier 1 of `competing_elements.md`, after D6)
| # | Item | Insight / decisiveness | Cost | Deps | Return |
|---|---|---|---|---|---|
| C1 | **E3 fit** (lambda_b) | K2: flame position as an element. Rule: sec. 4 of competing_elements (supported = passes C and robustly T1-T5; discrimination = every other tier-1 element fails one) | 12.5 h + 1.5 h score | M2 not killed; D6 | J |
| C2 | **E2 fit** (g_366, film target; tau_g 170 K) | K2: late burnout / film-side pool | 12.5 h + 1.5 h; coder as M3 | M3 verified; D6 | J: highest of the fits |
| C3 | **E1-lin fit** on the common base | Reference on equal footing | 12.5 h + 1.5 h | M1 (or reuse M1 if fork F1 = (a)) | J (required) |
| C4 | **E5 fit** (volatility driver on the E2 sink) | K1 via knee position; predicted too sharp unless B ~4500 K | 12.5 h + 1.5 h; 0.25 coder day | C2 code; F4 (B source) | J: lowest (weak tests, MDE ~50 % on fuels) |
| C5 | **LOO per surviving element** + I2 distinguishability (`element_distinguish.py`, 1 h) | Out-of-sample version of C1-C4; I2 first tells which pairs are worth scoring (D_g < 7.9 = < 80 % power) | 11 chains per element [Guess: days each]; restrict to screen survivors | M4 | J |
Tier 2 (E1-sat, E2-free, E4; ~16 h each) only if tier 1 ends with zero or two supported elements (fork F3).

### 4d. Rig (each closes a fork no model run can)
| # | Item | Fork / decision rule | Cost | Return |
|---|---|---|---|---|
| R1 | **Atomising-air velocity (liner dP) step at fixed fuel temperature, 366 and 589 K** | K1 and the spray regime. R = (dNOx/dT)/(dNOx/d ln U_A): 0.59 %/K atomisation, 0.32 evaporation, 0.91 both, ~0.1 viscosity; a null at 366 K rejects the spray-limited picture; response should mostly vanish at 589 K | ~1 rig day, if hardware allows dP at fixed flows | J: highest single test |
| R2 | **Jet A 366 K at 2 MPa** paired with 1 MPa, >= 3 pairs (target sd(n) <= 0.05) | K2: n(366) - n(589) > 2 sd -> pockets; < -2 sd -> residence/position. The spray model predicts n(366) > n(589), the pocket chemistry the reverse | half a rig day | J: high, cheap |
| R3 | **Validated low-range N2O** (span gas 0.5-1 ppm through the probe, or a dedicated analyser) with CO and UHC at the lean end | Burnout leg (N2O down) vs every NO-forming candidate (up); does not split pockets from position | span gas + hours | J: medium (lifts N2O from indicative) |
| R4 | **OH- with fuel-PLIF** at 366/589 K, phi 0.49 and 0.40 | K2 directly: main reaction moves toward the pilot (position) vs fixed location with more near-stoich structure (pockets) vs less late fuel near the film (burnout) | diagnostics campaign | J: decisive, expensive |
| R5 | Jet A main-only and pilot-only series at flat T3, 366-450 K, >= 2 days | K3 pilot share in the steep part; gives a day sd for the main-only result (now 1 day, no replicate) | 1-2 rig days | J: high (the January tests) |

## 5. Queue order, 2026-12-17 to 12-21 (T182: before the draft, only what can change a sentence)
Running now: LOO rmfix (fold 2021-04-01, 4 workers). It cannot change a conference sentence: **back burner, fewer cores.**
1. **Now:** M1 E-areafix chain (12.5 h) at priority; B-areafix in parallel if workers allow, else right after. Done by
   12-18 evening (parallel) or 12-19 morning (serial) [Guess at worker contention]. Restart check, then the parameter
   sentence and the wall-area row are updated in the text pass of 12-19/20. If the check fails: keep the row, say provisional.
2. **Now, spare workers:** M2 E3 screen (~1 h). Result goes into the flame-anchoring row only as "forward screen", no fit.
3. **Now, coders (no queue):** D1 (T191), D4, D3 in that order (each can change a Sec. 5 sentence); D2 after them.
4. **12-18, coder worktree:** M3 film-side-draw element + verifier; screen (1 h) only after the verifier passes. Not for
   the conference text unless verified by 12-19 noon, and then as a single hedged clause.
5. **After 12-21 (journal):** D5 -> D6 freeze -> C3/C1/C2 (screen survivors only) -> C4 if F4 settled -> M4/C5 LOO on
   survivors. Minimum decisive set ~45 h queue (screens + E1-lin, E3, E2 + scoring) before LOO.
Deferred with reason: tier-2 fits (only on a tie or no winner); E5 (needs a cited B); Laplace evidence (supplement only);
Fisher partition (after the element fits exist).

## 6. Reviewer-side risks
1. **Over-claiming from an untested element.** The convergent picture has never produced a number; the pocket element that
   did was partly refuted. Mitigation: the conference text keeps "consistent with"; the journal names a mechanism only under
   the sec. 4 rule of `competing_elements.md`, and the mechanism paragraph separates data-entailed clauses from abduction.
2. **N2O is indicative.** No detection limit on record, ambient not measured, half the trend tied to CO, a spectral leak
   unexcluded. Mitigation: N2O is exploratory in the protocol, used neither for nor against any element until R3.
3. **The in-sample gain is not significant at the day level (F63).** delta chi2 ~6 vs a day-level MDE ~15; one day gives
   4.69 of it. Mitigation: never quote delta chi2 as evidence for pockets; the journal headline is the LOO score and the
   pass/fail pattern, with "not distinguishable with this data set" stated where the MDE says so.

## 7. Open decisions for the user
Each: options, repercussion, recommendation.
- **F1 pilot channel base for all elements.** (a) S_589 free as in the paper: every element can borrow the same pilot
  channel, blurring discrimination; (b) separate S_pilot, if `_spilot` passes its restart check; (c) S frozen in T: cleanest,
  one fewer free parameter. **Recommend (b), fallback (c).** Blocks D6.
- **F2 E2 target.** film (ties to the paper's CO-survival argument and to the spray model's donor pool) vs core vs
  recirculation. **Recommend film**; core as forward sensitivity only.
- **F3 tier 2.** Fit always (~48 h more) or only if tier 1 ends with zero or two supported. **Recommend conditional.**
- **F4 vapour-pressure source for E5.** CRC 635 vs distillation-derived. **Recommend CRC 635**; E5 waits; if no source by
  the freeze, drop E5 from the pre-registered list rather than fix B by recall.
- **Rig days.** Which of R1-R5 to request for January. **Recommend R2 (half day) + R1 (one day) first**: R2 is cheap and
  splits pockets from residence; R1 identifies the lever and tests the spray regime. R5 if the rig allows a second day; R3
  needs only a span gas and should ride along. R4 is a separate campaign.
- **statsmodels in .venv.** Install (MixedLM REML, less custom code to verify) vs ~80 lines of scipy REML. **Recommend
  install** into the project venv; the verifier cross-checks one fit against OLS with day dummies either way.
- **Journal target.** JEGTP (dataset + engineering bound, the group's venue, uncertainty analysis expected) vs Combustion
  and Flame (mechanism by validated modelling or measurement; needs a claim beyond one rig). **Recommend: write for JEGTP
  now; switch to Combustion and Flame only if one element is supported and discriminated out of sample and R1 or R2 is in.**
- **LOO scope** (new). 11 chains per model at the current fold speed is days per element. **Recommend LOO only for B, E and
  the tier-1 screen survivors**, with I2 run first to skip pairs that cannot separate.
