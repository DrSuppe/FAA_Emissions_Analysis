# Journal mechanism programme (D44 synthesis, 2026-12-17)

> **Revision 2026-12-17 (after review).** Source: `docs/paper_sections/program_review_2026-12-17_r2_modeling.md` (r2) and
> `program_review_2026-12-17_r4_insight.md` (r4). Changes: (1) Sec. 3 "today" statement rewritten in three labelled layers
> (entailed from data / kinetics-constrained / hypothesis); four over-claims fixed (pilot heating now "one GS190 day, four
> points"; lean CO and UHC "fall, slope ratio 1.2 (0.4-2.1)" instead of "at least as fast"; "main fuel near stoichiometric"
> -> "a source above about 2300 K, under the main-circuit lever, not located"; the "therefore ... film-diluted" clause marked
> hypothesis, "film-diluted" dropped from the data layer); earlier vaporisation demoted to a labelled hypothesis with its
> pre-stated falsifiers; "kinetic estimates show" -> "indicate"; the inverted spray-NOx expectation stated with the literature
> to engage; sensible heat stated once, as a ratio of rises (a fifth to two fifths by the stoichiometric sensitivity that governs most of the NO; up to three fifths only if the lean-flame sensitivity applied; the forward run gives a fifth, F60). (2) Sec. 4: in-model sufficiency matrix 4e with new
> elements E6 (main fuel at the pilot interface) and S_main(T) (main-bank unmixedness), every test tagged accommodated or
> predicted; ONE primary decision rule DR (4f), referenced from `competing_elements.md` Sec. 4 and `journal_statistics.md` 1.6;
> N2O dropped from scoring everywhere; T4b scores the as-run -1.84 definition (F65); T5 unavailable (F68); mass-budget check
> MB added; data-only items D7-D11 (liner-dP proxy for R1 = T196, 825 Hz overlay, film-flow x T_fuel, leave-one-day-out per
> premise, constants and literature); R2's internal contradiction fixed; E3 demoted to a 1 h screen; E5, E4, tier 2 and LOO
> beyond B, E and screen survivors deferred; R1 first among rig asks, with the confounded step predicted before the run.
> (3) Sec. 6: r4's three rejection grounds added as risks 4-6 with mitigations. (4) Sec. 6b: gap-statement corrections.
> Sec. 2: the three routes read as one line of evidence (r4 Sec. 4); T191 closed as F68.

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
  measured -0.73). Two size estimates give delta f 0.13-0.33 depending on how the NOx is attributed (Zeldovich at phi 1, 1 ms: 0.17, or 0.13-0.15 if the pilot carries 15-25 % of the rise; CO/NOx with a pilot NO floor of 0.63-0.85: 0.28-0.33); both rest on restrictive attribution and are not independent (revised 2026-12-17 after the Codex review, quorumA_spray_model.md section 8)
  and equilibrium O, so they are **not independent** (r4) [Medium; screening fits on 60 cases, recalled spray constants
  unverified, SMD 6 um from the correlation is unphysical]. The classic prevaporisation picture has the wrong sign; this
  model inverts it (Sec. 3, layer 3; Sec. 6b).
- **Chemistry (F67).** Of all candidates scored on the joint sign pattern (NO, NO2/NOx, CO, N2O, lean CO/UHC/NO2), only
  "near-stoichiometric NO source + better burnout" fits every sign [Medium, 0-D, signs only]; "flame shift toward the
  pilot + burnout" survives weaker [Low-Medium]; a hotter or longer bulk post-flame zone is too slow by >10x (0.7 ppm/ms vs
  59 ppm needed) [Medium].

**Agreement, read as one line of evidence (r4).** All three routes read the same findings (F55-F61), so their agreement is
one line of evidence, not three. They put the NO increment in a source near stoichiometric temperature under the main-circuit
lever and require a second, coupled change (less fuel burning late and cold). The spray model makes the two one cause, which
removes the parsimony penalty the logic assigned to the pocket-plus-burnout variant. **Status: hypothesis** (wording for the
paper: "the only candidate in our matrix consistent with every sign", once matrix 4e exists; not "convergence"). Nothing in
the network yet implements the film-side draw, and its direct competitor E6 (same NO source, other donor and air source) is
not yet built.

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
curve is steepest. K4 what saturates. K5 role of the 825 Hz dynamics. The former evidence conflict T191 is closed as **F68: undetermined** (interaction on all 12
Jet A days +0.003 [-0.058, +0.072] per 0.1 phi per 100 K); premise P11 "slope grows toward lean" reads undetermined and
excludes nothing; the phi-scaling discriminator (T5) is unavailable until D3 bounds the lean CO slopes.

## 3. Mechanism statements
**Today (journal-ready, no new runs), in three labelled layers.** Layer 1 clauses trace to data or textbook thermochemistry
with the named auxiliary; layer 2 to 0-D kinetic estimates; layer 3 is hypothesis and never enters the abstract or the first
sentence of the conclusion (r2 Sec. 5). Every one-day result carries its population in the same sentence.

> *Layer 1, entailed from the data.* Near 1 MPa and at fixed overall equivalence ratio, heating the fuel from 366 to 589 K
> raises NOx by 44-48 % (fit-dependent), almost all of it as NO, along a curve that is concave on the two sweep days.
> Sensible heat acting through flame temperature accounts for a third to two fifths of that rise by the stoichiometric sensitivity that governs most of the NO (+15 to +19 % NOx against 44-48 %, i.e. 31-43 %; the forward run with everything else frozen gives +10.5 %, i.e. 22-24 %, F60; the lean-flame sensitivity +22 to +29 % would give 46-66 % and is not a bound), and it would
> give a convex curve, so a second effect is required. On one GS190 day with four points, heating only the main circuit
> reproduced the slope above about 430 K, and an isolated pilot flame (HEFA, 0.5 MPa, phi 0.29, one day) responded at most a
> quarter as strongly. In the same cases CO falls by about 0.8 % per 1 % of NOx (95 % CI 0.61-1.45 %). At the lean end CO and
> unburnt hydrocarbons also fall, CO with a slope ratio of 1.2 (0.4-2.1) against the nominal band (UHC: four days, near a
> 3 ppm floor). A redistribution that only moves main fuel into near-stoichiometric burning while leaving the rest leaner at
> unchanged mixing cannot be the whole effect: if the global CO-phi relation holds for the leaned main stream (auxiliary A2),
> it would raise CO at the lean end. The simplest account consistent with all signs therefore needs more NO-forming burning
> and more complete burnout of partly oxidised gas.
>
> *Layer 2, constrained by kinetics (0-D, adiabatic, equilibrium O).* Kinetic estimates indicate that the added NO cannot come
> from a hotter or longer lean post-flame zone, which is about an order of magnitude too slow; it needs a source above about
> 2300 K, which these data place under the main-circuit lever but do not locate. The falling NO2 share is consistent with
> HO2-limited conversion in the cooler layers and does not locate the NO.
>
> *Layer 3, hypothesis.* [Hypothesis] The two changes may be coupled: more fuel burning hot near stoichiometric, and less
> fuel burning late in cool, film-diluted gas. [Hypothesis] One candidate that could produce both is earlier vaporisation of
> the heated main fuel, drawing fuel from the late, film-side pool. This inverts the usual expectation that finer, more
> prevaporised sprays lower NOx (Rink and Lefebvre [unverified]; Izadi et al. 2024 find NOx nearly unchanged with the degree
> of evaporation); it requires early vapour to burn hot before it mixes down, which these data do not show. Pre-stated
> falsifiers: a null NOx response to an atomising-air step at 366 K (R1); lean UHC not falling under day+case resampling
> (D4); the film-draw element M3 failing lean CO or the CO/NOx CI in its screen. Which spray property is the lever, and
> whether the hot burning sits within the main flame or at its interface with the pilot products, these data do not decide.

Notes on the layers. "Exclude" is used only for sensible heat (M1) and for pocket redistribution at unchanged mixing
(conditional on A2); "consistent with" everywhere else. The sensible-heat share is quoted once, as a ratio of rises
(29/48 to 29/44 = 0.60-0.66); the abstract's "two fifths to half" (the unexplained share, or a different quantity) must be
replaced by the same ratio-of-rises form. Superequilibrium O at a lean flame front would raise the lean rates, hence
"indicate", not "show" (r4). The 2300 K figure assumes about 1 ms; phi 1 for 1 ms is an assumption, phi 0.8 needs about 3x
the fuel (r2 clause 8). Literature to engage for layer 3: Izadi et al. 2024, JEGTP 146:121022, doi:10.1115/1.4066234
(`docs/literature/journal_mechanism_lit_2026-12-17.md` row 8, counter-evidence that needs an answer); Lu et al. 2020,
GT2020-14341 (row 14); Rink and Lefebvre, CST, late 1980s, coarser sprays raising NOx via near-stoichiometric droplet
burning, and LPP prevaporisation studies (both [unverified], not yet in the literature list: D11).

**After the programme (conditional; the bracket is filled by the outcome under DR, 4f).**
> A reactor-network element in which heating moves main fuel from a late, film-side pool into near-stoichiometric burning
> reproduces, scored on days it was not calibrated on and on tests it was not designed on (predicted, 4e), the fuel-temperature slope, the lean-end CO sign, the CO-NOx coupling
> and the main-only response, while [a flame-position element / a pocket element at unchanged mixing] fails [named test].
> At fixed fuel temperature, a step in atomising-air velocity moves NOx by [x], which identifies the lever as
> [atomisation / evaporation] [and a cold-fuel pressure exponent of n places the source in pockets / residence].
Verdict words follow DR (4f) only. If two elements pass: "not separable with these data", stated in the abstract, naming the
measurement that splits them. If none passes: the pass matrix is the result ("no single element of this kind reproduces the
joint signature"). The in-model matrix tests sufficiency only, and the paper says so (r2 Sec. 6).

## 4. Ranked work plan
Columns: insight; decisiveness (fork closed, decision rule); cost; dependencies; return TE (Turbo Expo draft) / J (journal).

### 4a. Data-only, now (no queue time)
| # | Item | Insight / decisiveness | Cost | Deps | Return |
|---|---|---|---|---|---|
| D1 | **T191 reconcile** phi dependence (F59 interaction vs within-band slopes) on the same 77 cases | Decides the phi-scaling discriminator between pockets+burnout (NOx flat in ln, CO steepens) and flame shift (NOx collapses lean). Rule: same estimator both ways; quote the one whose day-bootstrap CI survives day+case resampling; if neither, drop "grows toward lean". **Closed as F68: undetermined; P11 reads undetermined; T5 unavailable** | 0.5 coder day | none | **TE: high** (Sec. 5.3 carries the F59 sentence) / J: high |
| D2 | **Premise table + recompute script** (~50 lines: prediction matrix x premise states with tags; recomputes survivors when a premise changes) | Makes the elimination auditable; the paper's argument table. Rule: survivors listed per premise set (N2O in/out, lean CO in/out) | 0.5 coder day | D1, D3 | TE: low (one sentence at most) / **J: high** (the backbone) |
| D3 | **CO/NOx by phi band, hardened** (day bootstrap, day+case, 4-day lean bins flagged) | Turns chemist's screen into a quotable number. Rule: claim "coupling steepens toward lean" only if the lean-bin minus matched-bin difference excludes 0 under day bootstrap | 0.5 coder day | D1 (same estimator) | TE: medium (lean-end sentence) / J: high |
| D4 | **UHC lean-end slope** hardened (ln -0.31 [-0.68, -0.09]/100 K now; floor ~3 ppm at matched band) | Pockets alone predict lean UHC up; flame shift predicts no change; burnout predicts down. Rule: if CI excludes 0 with day+case resampling, it becomes the second data-only leg against pockets-alone | 0.25 coder day | none | TE: medium (strengthens the lean-CO sentence) / J: high |
| D5 | **Day mixed model** (`day_mixed_model.py`, REML, NOx and CO) + power table | Fixes the measured slope with day-level se and the MDEs before any competing fit. Rule (acceptance): reproduces 0.041 +/- 0.007 and F59 d within CI | 2 h coder | statsmodels decision (sec. 7) | TE: low / **J: prerequisite** |
| D6 | **Pre-registration freeze commit** (`journal_statistics.md` sec. 1 + manifest md5 + element list + DR (4f) + accommodated/predicted tags (4e) + structural choices per element: donor, sink, air source, held constants) | Converts the competing-element fits into a confirmatory test. Must precede the first competing fit | 0.5 h | D5, F1-F4 decided | TE: none / **J: prerequisite** |
| D7 | **Natural liner-dP / air-flow variation** at fixed T_fuel and phi (T196, running): free data-only proxy for R1 | K1 before the rig day. Rule: quote d ln NOx/d ln U_A at 366 and 589 K only with a day-bootstrap CI and only if the U_A range is usable on >= 2 days [threshold frozen in D6]; else "no usable natural variation", R1 stays the only route | T196 running | none | TE: none / J: high (sets the R1 prediction) |
| D8 | **825 Hz amplitude overlay** (Hodge 2025) on the NOx knee | K5, otherwise untouched; the instability dies over the same range. Rule: if the amplitude decay and the NOx knee coincide on >= 2 days, K5 enters layer 3 as a named competitor; else "not coincident" | 0.25 coder day | none | J: medium |
| D9 | **Film-flow x T_fuel** (r2): dCO/d(film flow) at 366 vs 589 K in the archive (film/air 0.45-0.50) | A film-side pool predicts a large cold, small hot response. Rule: day bootstrap; with the narrow range, expect "unresolved" and say so | 0.25 coder day | none | J: medium (cheap falsifier) |
| D10 | **Leave-one-day-out for every data-only premise** (main-only, pilot-only, lean CO, lean UHC, CO/NOx coupling, slope, concavity) | r4 rejection ground 2. Rule: a premise whose conclusion flips when any one day is dropped leaves layer 1 and is reported as day-dependent; single-day premises are stated as single-day (no LODO possible) | 0.5 coder day | D2, D3, D4 | TE: medium / **J: prerequisite** |
| D11 | **Constants and literature**: verify spray constants (sigma(T), T_c, airblast coefficients, k1) against Lefebvre and Ballal 2010, El-Shanawany and Lefebvre 1980, CRC 635 [all as recalled, unverified]; extend the search (Rink and Lefebvre spray-NOx; LPP prevaporisation; an answer to Izadi 2024); state the NO2 conversion bound of the 464 K sample line | r4 rejection ground 3. Rule: no SMD, sigma(T) or Delta f number printed until verified; print ratios with their sensitivity to the recalled exponents | 0.5-1 researcher day | none | J: prerequisite |

### 4b. Model, now (forward runs or one chain; no competing fits yet)
| # | Item | Insight / decisiveness | Cost | Deps | Return |
|---|---|---|---|---|---|
| M1 | **E1 re-run on the areafix base** (`calibration_stageb_e1_rmfix_areafix.yaml`; baseline `calibration_stageb_areafix.yaml` alongside) | Replaces provisional fitted values; closes the limits-table row "final calibration to be repeated with the corrected areas". Rule: F14 restart check passes, else the paper keeps the row and says "provisional" | 12.5 h per chain (both: 25 h, or ~13 h in parallel) | workers; F1 does not block (paper base kept) | **TE: highest** (parameter sentence, J and delta chi2, one limits row) / J: required equal-footing base |
| M2 | **E3 grid screen, 1 h, screen only** (b in {0.5, 0.7, 0.9}, config copies only, ~100 case-runs). Not presented as "the flame-position competitor": as specified it changes b, i.e. vitiation/preheat of the main, which the chemist excludes on magnitude (r2 Sec. 3); no E3 fit | First numbers for a weak form of flame shift. Rule: reachability kill if no b gives the measured NOx rise lower CI with the right lean-CO sign; a pass is reported as a screen result only. Score per logic rank 1 (slope >= 50 %, CO/NOx in [-1.45, -0.61] as-run, lean CO falling, main-only >= 70 %; **not N2O**) | ~1 h spare workers; 0.25 coder day for the helper if the config route fails | none | TE: medium (the "flame anchoring: open" row can say "a forward screen reaches / does not reach"; screen, not fit) / J: high (K2) |
| M3 | **Film-side-draw pocket element = E1 + E2** (the E2 late pool as donor feeding E1's phi-1 bin as sink; `late_fuel.target: film`) + screen. E2 alone is kept as the burnout-only control (it cannot make the NO, r2) | The network form of the convergent picture; the one element predicted to get NOx up and lean CO down together. Rule: screen passes slope lower CI + lean CO falling + CO/NOx in CI, else the convergent picture loses its model support | 0.75-1 coder day + 0.5 verifier day + 1 h screen | coder worktree (symlink data, no heavy runs during a fit) | TE: low (too late to verify by 12-21 for text; at most one hedged clause) / **J: highest** |
| M5 | **E6 interface element** (main fuel reacting at the pilot interface; `competing_elements.md` 2) + screen | The direct competitor of M3: same NO source, different donor and air source; predicts the response fading where the pilot zone runs lean and no lean UHC fall. Without it an M3 pass is not discrimination | 0.5 coder day + 1 h screen | coder worktree | J: highest with M3 |
| M6 | **S_main(T) screen** (main-bank unmixedness varying with T_fuel, pilot S held; config flag on base (c)) | The first referee question; probably fails lean CO like E1, but must be shown | 0.25 coder day + 0.5-1 h screen | F1 | J: high (referee) |
| M4 | **LOO day-held-out scoring** (`cv_score.py`) on B and E; then per surviving element only (no LOO beyond B, E and screen survivors) | The headline comparison replacing the in-sample delta chi2 (F63). Rule: DR (4f) item 3 (ELPD > 0, t(10) p < 0.05 Holm; slope-ratio CI covers 100 %; gate passed) | 11 chains per model; loo_rmfix fold 1 since 07:46 at ~220 s per evaluation [computed from fit.log], so ~days per model [Guess]; script 3 h | D5, D6 for elements | TE: none / J: high |

### 4c. Fits (journal; tier 1 of `competing_elements.md`, after D6)
| # | Item | Insight / decisiveness | Cost | Deps | Return |
|---|---|---|---|---|---|
| C1 | ~~E3 fit~~ **deferred**: E3 is a 1 h screen only (M2) | - | - | - | - |
| C2 | **M3 fit** (film draw = E1 + E2; g_366, film donor, phi-1 sink; tau_g 170 K) | K2: late film-side pool feeding hot burning. Rule: DR (4f) | 12.5 h + 1.5 h; coder as M3 | M3 verified and screen passed; D6 | J: highest of the fits |
| C6 | **E6 fit** (kappa_h) | K2: main fuel at the pilot interface, the M3 competitor. Rule: DR | 12.5 h + 1.5 h | M5 screen survives; D6 | J: high |
| C7 | **S_main(T) fit** (lambda_s) | Conventional unmixedness. Rule: DR | 12.5 h + 1.5 h | M6 screen survives; D6 | J: high (referee) |
| C3 | **E1-lin fit** on the common base | Reference on equal footing | 12.5 h + 1.5 h | M1 (or reuse M1 if fork F1 = (a)) | J (required) |
| C4 | **E5 fit: deferred** (r2: weak tests, B unsourced) | K1 via knee position; predicted too sharp unless B ~4500 K | 12.5 h + 1.5 h; 0.25 coder day | C2 code; F4 (B source) | J: lowest (weak tests, MDE ~50 % on fuels) |
| C5 | **LOO per surviving element** + I2 distinguishability (`element_distinguish.py`, 1 h) | Out-of-sample version of C1-C4; I2 first tells which pairs are worth scoring (D_g < 7.9 = < 80 % power) | 11 chains per element [Guess: days each]; restrict to screen survivors | M4 | J |
Tier 2 (E1-sat, E2-free, E4; ~16 h each): **deferred**; only if tier 1 ends with zero or two supported elements (fork F3).

### 4d. Rig (each closes a fork no model run can)
| # | Item | Fork / decision rule | Cost | Return |
|---|---|---|---|---|
| R1 | **First rig ask. Atomising-air velocity (liner dP) step at fixed fuel temperature, 366 and 589 K** | K1 and the spray regime. At fixed P4 and phi a dP step also changes air flow, residence time and pilot loading: before the run, the base and the surviving elements predict the confounded step, filed with D6, so the measurement is a predicted test (D7 sets the prior). R = (dNOx/dT)/(dNOx/d ln U_A): 0.59 %/K atomisation, 0.32 evaporation, 0.91 both, ~0.1 viscosity; a null at 366 K rejects the spray-limited picture; response should mostly vanish at 589 K | ~1 rig day, if hardware allows dP at fixed flows | J: highest single test | R1 numbers (corrected 2026-12-17, residence penalty d ln(tau / t_v) / d ln U_A = 1.18): R = (dNOx/dT) / (dNOx / d ln U_A) = 0.50 %/K atomisation, 0.27 evaporation, 0.77 both, about 0.12 viscosity; a +10 % U_A step equals 19 / 35 / 12 K of fuel heating; a null response at 366 K rejects the spray-limited picture in this form and the response should mostly disappear at 589 K; the base model and surviving elements must predict the confounded step before the run; R1 tests a quantitative prediction and does not uniquely identify the lever (airflow, slip, convective evaporation, pilot loading and residence covary with U_A).
| R2 | **Jet A 366 K at 2 MPa** paired with 1 MPa, >= 3 pairs (target sd(n) <= 0.05) | K2: n(366) - n(589) > 2 sd -> {pockets, spray}; < -2 sd -> residence/position. Pockets and the spray model **both** predict n(366) > n(589) (fixed after r4: the former text gave pockets the reverse, contradicting the logic memo's table and this rule), so R2 separates both from residence/position, not from each other | half a rig day | J: high, cheap |
| R3 | **Validated low-range N2O** (span gas 0.5-1 ppm through the probe, or a dedicated analyser) with CO and UHC at the lean end | Burnout leg (N2O down) vs every NO-forming candidate (up); does not split pockets from position | span gas + hours | J: medium (lifts N2O from indicative) |
| R4 | **OH- with fuel-PLIF** at 366/589 K, phi 0.49 and 0.40 | K2 directly: main reaction moves toward the pilot (position) vs fixed location with more near-stoich structure (pockets) vs less late fuel near the film (burnout) | diagnostics campaign | J: decisive, expensive |
| R5 | Jet A main-only and pilot-only series at flat T3, 366-450 K, >= 2 days | K3 pilot share in the steep part; gives a day sd for the main-only result (now 1 day, no replicate) | 1-2 rig days | J: high (the January tests) |

### 4e. In-model sufficiency matrix (after review): elements and test tags
Base: per fork F1 (r2 recommends (c), S frozen in T, as the primary base, (b) as sensitivity; user's call, Sec. 7). One
element parameter each, identical fitter and objective (`competing_elements.md` 1). **A** = accommodated (the element's
structure, driver or a held constant was chosen with that test's outcome in view); **P** = predicted. Only P tests count as
confirmation under DR; an A pass is consistency only. Disputed tags default to A; tags and their one-line reasons are frozen
in D6. Not scored for any element: **N2O** (indicative only, until R3) and **T5** (phi x T; unavailable, F68: undetermined).
T4b scores the as-run two-mode definition (E1 as run: -1.84; F65), not the paired -0.81.

| Element (role) | CAL slope | T1 main-only | T2 478 K | T3 lean CO | T4a NO2/NOx | T4b CO/NOx | T6 pressure | MB mass budget |
|---|---|---|---|---|---|---|---|---|
| E1-lin (reference) | A (fit) | A | P | P | P | P | P | P |
| M3 = E1 + E2 film draw (convergent picture) | A (fit) | A | A (tau_g 170 K from F50) | **A** (built because E1 failed it) | P | **A** (built for the sign) | P | P |
| E6 main fuel at the pilot interface (M3's direct competitor) | A (fit) | A | P | P | P | P | P | P |
| S_main(T) main-bank unmixedness (referee control) | A (fit) | A | P | P | P | P | P | P |
| E2 late burnout (burnout-only control; cannot make the NO) | A (fit) | A | A (tau_g) | A | P | A | P | P |
| E3 (1 h screen only, weak flame shift) | A (fit) | A | P | P | P | P | P | P |

T1 is A for every element because the driver T_fm was chosen after the GS190 main-only series. Out-of-data predicted tests
(highest weight): the R1 confounded step and the R2 ordering, filed before the run; new January days. M3's only in-data
predicted tests are T4a, T6 and MB, so an M3 "pass" rests on them and on R1/R2 (r4 rejection ground 1).
MB (mass budget, new): the late pool must burn out almost completely (efficiency 99.92 %, UHC near a 3 ppm floor), so the
model's lean and matched-band CO and UHC levels at 366 and 589 K must match the measured floors (pass bounds frozen in D6;
`competing_elements.md` 3). It also tests whether ln CO = c + ln(1 - f) (all CO from the pool) is an assumption or a result.
Deferred: E4, E5, tier 2, and LOO beyond B, E and screen survivors (r2 Sec. 6).

### 4f. Primary decision rule DR (the single rule; `competing_elements.md` Sec. 4 and `journal_statistics.md` 1.6 point here)
Applied per element X on the common base after the D6 freeze. Each test is scored at the optimum and both ends of the
profile band of the element parameter; "robust" = same outcome at all three (`competing_elements.md` 3).
1. **Gate.** X converged (`journal_statistics.md` 1.2); passes C (parameter identified, not at a bound, falsifier not
   triggered); no cost check fails (1.5); no robust fail of an accommodated test or of MB. Otherwise X "fails" (named test).
2. **Consistent (sufficiency).** Gate passed and every scorable predicted test (4e) robustly passed. Band-dependent
   outcomes are reported as such and are not passes.
3. **Supported over B** (the only use of "supported"). Consistent AND day-held-out ELPD difference vs B > 0 with one-sided
   t(10) p < 0.05, Holm-corrected over the K elements scored, AND the LOO slope-ratio 95 % CI includes 100 %. A consistent
   element without the ELPD result is "consistent, not distinguishable from B with this data set", never "supported".
4. **Discriminated.** X supported AND every other tier-1 competitor (E1-lin, M3, E6, S_main(T); E2 and E3 are a control and
   a screen) robustly fails at least one predicted test or is worse in paired ELPD by more than the MDE
   (`journal_statistics.md` 5). The paper names the failing test per element.
5. **J guard.** X must not be worse than the best competitor by N_CAL x Delta J > 3.84; J or delta chi2 never decides and is
   never cited as evidence (F63).
6. **Reporting.** None consistent: the pass matrix is the result. Two or more consistent and none discriminated: "not
   separable with these data" in the abstract, naming the splitting measurement (R1, R2, R4). An A pass is consistency,
   never confirmation. A prediction filed before a rig run and then met counts as a predicted test of the highest weight.
7. **Tier 2** (only if F3 opens it): the guard of item 5, and the extra parameter must change a predicted-test outcome.

## 5. Queue order, 2026-12-17 to 12-21 (T182: before the draft, only what can change a sentence)
Running now: LOO rmfix (fold 2021-04-01, 4 workers). It cannot change a conference sentence: **back burner, fewer cores.**
1. **Now:** M1 E-areafix chain (12.5 h) at priority; B-areafix in parallel if workers allow, else right after. Done by
   12-18 evening (parallel) or 12-19 morning (serial) [Guess at worker contention]. Restart check, then the parameter
   sentence and the wall-area row are updated in the text pass of 12-19/20. If the check fails: keep the row, say provisional.
2. **Now, spare workers:** M2 E3 screen (~1 h, screen only). Result goes into the flame-anchoring row only as "forward
   screen", no fit, not called "the flame-position competitor".
3. **Now, coders (no queue):** D1 (T191, closed as F68), D4, D3 in that order (each can change a Sec. 5 sentence); D2 after
   them; D10 (leave-one-day-out per premise) on D2-D4; D7 (T196, running), D8, D9 as data-only side items; D11 by a researcher.
4. **12-18, coder worktree:** M3 film-side-draw element (E1 + E2) + verifier; screen (1 h) only after the verifier passes.
   Not for the conference text unless verified by 12-19 noon, and then as a single hedged clause. E6 (M5) and S_main(T) (M6)
   coded and screened next, so M3 never runs without its competitor.
5. **After 12-21 (journal):** D5 -> D6 freeze (DR, tags, structural choices) -> C3 (E1-lin), C2 (M3), C6 (E6), C7 (S_main)
   for screen survivors only -> M4/C5 LOO on B, E and survivors only. Before R1: the model predicts the confounded step.
   Minimum decisive set ~4 h screens + up to 4 x 12.5 h fits + ~6 h scoring before LOO [Medium; fewer fits if screens kill].
Deferred with reason: E3 fit (weak form, r2); E4, E5 (weak tests, B unsourced) and tier 2 (only on a tie or no winner); LOO
beyond B, E and survivors; Laplace evidence (supplement only); Fisher partition (after the element fits exist).

## 6. Reviewer-side risks
1. **Over-claiming from an untested element.** The convergent picture has never produced a number; the pocket element that
   did was partly refuted. Mitigation: the conference text keeps "consistent with"; the journal names a mechanism only under
   DR (4f), and the mechanism paragraph keeps the three labelled layers of Sec. 3.
2. **N2O is indicative.** No detection limit on record, ambient not measured, half the trend tied to CO, a spectral leak
   unexcluded. Mitigation: N2O is exploratory in the protocol and dropped from scoring for every element (former T4c) until R3.
3. **The in-sample gain is not significant at the day level (F63).** delta chi2 ~6 vs a day-level MDE ~15; one day gives
   4.69 of it. Mitigation: never quote delta chi2 as evidence for pockets; the journal headline is the LOO score and the
   pass/fail pattern, with "not distinguishable with this data set" stated where the MDE says so.
4. **Rejection ground 1 (r4): the winning element was designed on the data it is scored on.** M3 exists because E1 failed
   lean CO on these cases; neither day-held-out LOO nor a freeze made after that choice undoes it. Mitigation: tags A/P
   (4e) with only P tests counting under DR; the design-on-data of the winning element (and the post-data choices already in
   the limits table: r_m held, lean cut 0.42, wall-area slip, film donor, phi-1 sink, g_366 pool) disclosed in the paper;
   a prediction it was not tuned for (R1 step, R2 ordering, new January days) required before "mechanism" is written.
5. **Rejection ground 2 (r4): the data-only legs are one or two days deep.** Mitigation: leave-one-day-out for every
   data-only premise (D10; `journal_statistics.md` 1.9); a premise that flips leaves layer 1; single-day results are stated
   with their population (fuel, P, phi, days) in the same sentence; R5 for a main-only day sd.
6. **Rejection ground 3 (r4): unverified constants and unconfronted literature.** Mitigation: spray constants verified
   against Lefebvre and Ballal 2010, El-Shanawany and Lefebvre 1980 and CRC 635, or not printed (ratios only, with their
   sensitivity to the recalled exponents); the NO2 conversion bound of the 464 K sample line stated; the inverted spray-NOx
   sign engaged against Rink and Lefebvre, LPP prevaporisation studies and Izadi 2024 (D11).

### 6b. Gap statement (corrections after review, r4 Sec. 2)
- **Concavity is not new to the programme.** The paper's own introduction cites the 2023 presentation ("a larger gain below
  478 K than above"). The novelty is the quantified shape: convex vs concave against Zeldovich (lemma L2), and the 1/T vs
  quadratic comparison, not the existence of flattening.
- **Lu et al. 2020 (GT2020-14341; CFD, LDI, NO +48 %, CO -5 % via better evaporation and mixing) is close** to the layer-3
  picture. The novelty against it is experimental (joint species, the lean-end sign, the main/pilot bound), not the idea.
- **Spray-NOx classics to engage:** coarser sprays raising NOx via near-stoichiometric droplet burning (Rink and Lefebvre,
  CST, late 1980s [unverified]), LPP prevaporisation studies with NOx falling as prevaporisation rises [unverified], and
  Izadi 2024 (NOx "little change" with evaporation degree) as counter-evidence that needs an answer, not a footnote. The
  current search (9 searches, abstracts only) is too thin for a mechanism paper: D11.
- **Where the novelty lies:** a data-only joint-species elimination with named auxiliaries (make the refutation of the 2022
  pocket-at-unchanged-mixing hypothesis a numbered result); the pilot/main bound; the kinetic exclusion of bulk post-flame NO.
  A network test of elements is novel only if it survives out of sample.

## 7. Open decisions for the user
Each: options, repercussion, recommendation.
- **F1 pilot channel base for all elements.** (a) S_589 free as in the paper: every element can borrow the same pilot
  channel, blurring discrimination; (b) separate S_pilot, if `_spilot` passes its restart check; (c) S frozen in T: cleanest,
  one fewer free parameter. **Recommend (b), fallback (c).** Blocks D6. After review: r2 recommends **(c) as the primary
  base** (the only base where the element alone carries the T response; F43: S_589 carries 2.6 of 4.83 g/kg) with (b) as
  sensitivity; S_main(T) is distinct from the base only under (b) or (c). Open for the user.
- **F2 E2 target.** film (ties to the paper's CO-survival argument and to the spray model's donor pool) vs core vs
  recirculation. **Recommend film**; core as forward sensitivity only.
- **F3 tier 2.** Fit always (~48 h more) or only if tier 1 ends with zero or two supported. **Recommend conditional.**
- **F4 vapour-pressure source for E5.** CRC 635 vs distillation-derived. **Recommend CRC 635**; E5 waits; if no source by
  the freeze, drop E5 from the pre-registered list rather than fix B by recall.
- **Rig days.** Which of R1-R5 to request for January. **Recommend R1 (one day) + R2 (half day) first** (order revised after review, see end of item): R2 is cheap and
  splits pockets from residence; R1 identifies the lever and tests the spray regime. R5 if the rig allows a second day; R3
  needs only a span gas and should ride along. R4 is a separate campaign. **After review (r4): R1 first** (decisive; a null
  at 366 K kills the spray picture), with the confounded step predicted by the model before the run; R2 second, now
  justified as {pockets, spray} vs residence/position.
- **statsmodels in .venv.** Install (MixedLM REML, less custom code to verify) vs ~80 lines of scipy REML. **Recommend
  install** into the project venv; the verifier cross-checks one fit against OLS with day dummies either way.
- **Journal target.** JEGTP (dataset + engineering bound, the group's venue, uncertainty analysis expected) vs Combustion
  and Flame (mechanism by validated modelling or measurement; needs a claim beyond one rig). **Recommend: write for JEGTP
  now; switch to Combustion and Flame only if one element is supported and discriminated out of sample and R1 or R2 is in.**
- **LOO scope** (new). 11 chains per model at the current fold speed is days per element. **Recommend LOO only for B, E and
  the tier-1 screen survivors**, with I2 run first to skip pairs that cannot separate.

## Addendum 2026-12-17 evening: screen results
- E3 (flame position via the recirculation share) is killed: at best 27 % slope recovery (F72).
- E2 (burnout-only control) behaves as expected: CO falls with heating, lean CO falls, no NO (F73).
- M3 (fuel moved from the film-side pool into the near-stoichiometric bin) adds under 1 % NOx at the g_366 that keeps CO near the measured level: the film sink makes about 20x the measured CO per unit fuel, so the pool CO allows is 15x too small for the NO (F73). New fork K6: the late-burning sink is too cold in the network; a warmer sink (recirculation or dilution region, where real late fuel burns out to 99.92 % efficiency) is the next variant to screen before any M3 fit is read as a refutation. Until then the Layer-3 hypothesis stands as stated, and the network cannot test it in its current form.
- K6 screened (F74): a post-flame core sink burns the late fuel out (CO per unit fuel down 12x) and makes the hypothesis testable (M3 + postflame_0, g_366 box to 0.2) at the cost of the lean CO(T) sign, which then must come from S(T); the recirculation sink makes NO when cold and is out. Queue after the merge: M3 postflame_0 first, E2 film as control.
- Codex programme review (F75): lemma algebra right, the sign transfer needs A2 strong, the magnitude bound (CO fall <= f) is the stronger data-only argument; strike "three fifths"; reconcile the 10-cell vs 20-cell objective grids before attaching the day test; spray memo needs the evaporated-mass integral and the residence penalty (divide the R1 sensitivities by 1.18); feasibility screen of required hot yield vs cold CO across elements before any LOO (T204 after E6 / S_main(T) exist).
- E6 and S_main(T) screened (F78): E6 is O2-limited at the pilot interface (NOx ratio peaks at 1.27; the cap falsifier triggers); S_main(T) narrowing leaves NOx unchanged (the main-bank unmixedness is not the lever here). Architect decisions 2026-12-17: no S_main(T) fit (the screen answers the referee question); E6 fit only if the recirculation-outflow variant (T206) lifts the cap; the feasibility matrix on one base now reads: NO can be carried only by the near-stoichiometric bin; the late-pool feed to that bin (M3 postflame) is the one open test. Fit queue after the merge: (1) E1 on the areafix base (already in the priority queue), (2) M3 postflame_0 with g_366 box to 0.2, (3) E2 film as the burnout control; LOO only for the baseline, E1 and any survivor.
- E6 closed (F79): with the recirculation feed the O2 cap lifts but the recycle the banks lose costs more NO than the interface adds; saturates at +4 points. No E6 fit. The in-model sufficiency matrix is now: bin (E1 / M3 postflame) open; E2 control; E3, E6, S_main(T), recirc sink closed by screens.
