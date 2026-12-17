# Programme review R4 (senior combustion scientist, editor's view), 2026-12-17

Read: `docs/specs/journal_mechanism_program.md`, `quorumA_{logic,spray_model,chemistry}.md`, `docs/literature/journal_mechanism_lit_2026-12-17.md`,
`docs/paper_ideal/main.tex` (abstract, introduction, mechanism test, limits table, conclusion). No runs. Literature I cite from memory is [unverified].

**Verdict.** The model half (C1-C5, M4) is incremental. The progress sits in a data-only refutation (L3 + lean CO) and one rig
intervention (R1). Put the effort there.

## 1. Real progress or incremental modelling?
- The element fits are incremental and underpowered: day-level MDE ~15 in delta chi2 vs today's ~6 (F63), so the likely LOO outcome
  is "not distinguishable". That is an honest pass matrix, but nobody remembers it.
- **The memorable result, if R1 comes in:** fuel heating and atomising-air velocity act through one spray clock. Concretely, NOx and
  CO from the T_fuel sweep and from the U_A step collapse onto one curve in ln(tau/t_v), and heating is worth a stated number of
  % of U_A (spray note: +10 % U_A ~ +35 K, atomisation lever). A mechanism and a design rule for fuel-cooled engines in one.
- **Memorable today, no runs:** the programme's own 2022 hypothesis (near-stoichiometric share, rest leaned at unchanged mixing)
  is refuted by conservation plus the lean-end CO sign. Citable; make it a numbered result, not a table row.

## 2. Is the gap statement honest?
Mostly yes, and the "do not claim" list is right. Three corrections:
- **Concavity is not new to the programme.** The gap note says "no prior study reports" the concave form, but the paper's own
  introduction cites the 2023 presentation reporting "a larger gain below 478 K than above". The novelty is the quantified shape:
  convex vs concave against Zeldovich (lemma L2), and the 1/T vs quadratic comparison. It is not the existence of flattening.
- **Lu et al. 2020 (CFD, LDI, NO +48 %, CO -5 % via better evaporation and mixing) is uncomfortably close** to the convergent
  picture: earlier vaporisation raises NO and lowers CO. The novelty against it is experimental, with the joint species and the
  lean-end sign. It is not the idea itself. Say so.
- **The search is too thin for a mechanism paper** (9 searches, abstracts only). Missing: (i) classic spray-NOx work where coarser
  sprays raise NOx via near-stoichiometric droplet burning (Rink and Lefebvre, CST, late 1980s [unverified]), the "wrong-sign
  classic picture" the central claim inverts; (ii) LPP prevaporisation studies, NOx falling as prevaporisation rises [unverified].
  Izadi 2024 (NOx "little change" with evaporation degree) is counter-evidence that needs an answer, not a footnote.
- **Where the novelty lies:** a data-only joint-species elimination with named auxiliaries; the pilot/main bound; the kinetic
  exclusion of bulk post-flame NO. A network test of elements is novel only if it survives out of sample.
- **T191 bearing (F68).** The phi dependence of the ln NOx slope is undetermined: interaction on all 12 Jet A days +0.003
  [-0.058, +0.072] per 0.1 phi per 100 K; band slopes 0.206 (<0.40, 4 d) / 0.245 (0.40-0.44, 4 d) / 0.289 [0.213, 0.356] (0.47-0.51,
  9 d) / 0.409 (0.51-0.60, 2 d); lean intervals erratic, lower ends ~0.18. CO/NOx by band (chemistry memo, same cut): d ln CO
  -0.27 / -0.38 / -0.23 / -0.11, coupling -1.3 / -1.5 / -0.79 / -0.24; no band intervals on record except the matched -0.79
  [-1.45, -0.61]. Consistent with T191: the NOx band slopes reproduce to 0.01-0.03, and "coupling steepens toward lean" comes from
  CO, not from NOx. In the premise table, "slope grows toward lean" (P11) must read **undetermined**. It excludes nothing, and the
  phi-scaling discriminator between pockets+burnout and flame shift is unavailable until D3 bounds the lean CO slopes.

## 3. The mechanism statement (sec. 3, "today")
The level is right: entailed clauses first, open forks named. One sentence to remove, one to add.
- **Remove (or demote):** "Earlier vaporisation of the heated fuel would produce both." It is unmarked abduction in a paragraph
  claiming every clause traces to data. Move it after "these data do not decide" as "One candidate ...", with its falsifier.
- **Add:** "This inverts the usual expectation that finer, more prevaporised sprays lower NOx; it requires early vapour to burn hot
  before it mixes down, which these data do not show." Without this sentence a referee will think you have not noticed.
- Fix "can supply at most 29 %". It is a +29 % NOx rise, about 60 % of a +44-48 % rise, and the abstract says "two fifths to
  half". Pick one quantity. Also soften "kinetic estimates show" to "indicate": the estimates use equilibrium O, and superequilibrium O
  at a lean flame front would raise the lean values.

## 4. The convergent picture: strongest, weakest, and "abduction"
- **Strongest: the logic exclusion (L3 + lean CO).** Auxiliaries: mass conservation and one named relation (A2). Weak point is
  statistical: 22 lean cases on 5 days, hot level 6 cases (3 from one day); D3/D4 must harden it. Close second: the chemistry
  memo's ">10x too slow" exclusion of bulk post-flame NO, since an order of magnitude survives 0-D caveats.
- **Weakest: the spray model.** SMD 6 um is unphysical (the memo says so); sigma(T), T_c, airblast coefficients and k1 are
  recalled; the unshown donor-pool assumption carries the whole sign; the "two independent sizes" (0.17, 0.21) both assume h = 1
  and equilibrium O, so they are not independent. Its
  value is that it generates R1: a test design, not evidence.
- **Would a referee accept "abduction, three routes converged"?** Not as presented. All three read the same findings (F55-F61),
  so convergence is one line of evidence, not three. Abduction passes only as a labelled hypothesis with a pre-stated falsifier,
  ideally with a prediction confirmed afterwards (R1, or M3 passing a test it was not built for). Drop "convergence"; write "the
  only candidate in our matrix consistent with every sign" and show the matrix.

## 5. Rig tests: which one first
- **R1 (atomising-air step, fixed T_fuel, 366/589 K) is decisive; ask for it first.** It moves the putative cause without touching
  fuel properties; a null at 366 K kills the spray picture. Feasibility caveat: at fixed P4 and phi a dP step changes air flow,
  residence and pilot loading too, so have the model predict the confounded step before the run.
- First check the database for natural liner-dP/air-flow variation at fixed T_fuel and phi: a free data-only proxy for R1.
- **R2 needs an internal fix first.** The spec says the spray model predicts n(366) > n(589) and "the pocket chemistry the
  reverse". But the logic memo's table and the R2 decision rule both assign n(366) > n(589) to pockets. So spray and pockets
  predict the same ordering, and R2 separates them both from residence/position (K2), not from each other. Resolve this before you
  justify the half-day. R3 rides along; R4 is the next paper.

## 6. Journal: JEGTP, as the spec says
JEGTP fits today's material: documented rig data, an engineering bound, uncertainty analysis, a hypothesis-level mechanism.
Combustion and Flame wants a mechanism shown by measurement or validated modelling beyond one rig; ~10 calibration days and
signs-only 0-D chemistry read there as "rig data with speculation". Switch only with R1's collapse plus R4 or an out-of-sample
element pass. R1 alone makes a strong JEGTP paper; I doubt it carries Combustion and Flame [Medium].
Watch the overlap with the Turbo Expo paper: the new content (elimination, R1, out-of-sample test) must be the headline.

## 7. Three reasons I would reject the journal paper even if the programme succeeds
1. **The winning element was designed on the data it is scored on.** M3 exists because E1 failed lean CO on these cases. Neither
   day-held-out LOO nor a freeze made after that choice undoes it. The limits table already lists choices made after seeing the data
   (r_m held, lean cut at 0.42, the wall-area slip). Without a prediction it was not tuned for (R1, R2, new days), "passes" is a fit.
2. **The data-only legs are one or two days deep.** Main-only: 4 points, one GS190 day, carried to Jet A via A3. Pilot-only: one HEFA
   day at 0.5 MPa. Lean CO: 5 days, the hot level partly from one day. N2O: indicative. If dropping a day flips a conclusion, the
   paper is rejected. Report leave-one-day-out for every data-only premise, not only for the network.
3. **Unverified constants and unconfronted literature.** The spray lever uses recalled correlations, an unmeasured Jet A surface
   tension and an unphysical SMD, and it inverts the textbook spray-NOx sign without engaging that literature. NO2 passes a 464 K
   line with no stated conversion bound. Verify the constants against Lefebvre and Ballal 2010 and CRC 635, and cite the counter-results.
