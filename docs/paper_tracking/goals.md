# Project goals (living document)

Last updated: 2026-12-28 (consolidation audit; source docs/paper_tracking/consolidation_2026-12-28.md).

## Where the project stands
The conference paper for ASME Turbo Expo 2027 (fuel-temperature effects on NOx and CO of a piloted swirl injector in
COMRAD, with a reactor network as the interpretive model) was submitted as a draft. The submitted text is the user's
Overleaf commit a170a38 (paper repo tag submitted-2026-12-22): 13 pages, no supplement. It does not contain the last
repair diff prepared in this repo (docs/paper_ideal/diff_for_overleaf_2026-12-22e.diff, tag paper-13pp-wp56-2026-12-22).
The final paper is due 2027-03-22 (docs/dashboard/changes.yaml, abstract-accepted card). We are in the review wait.

## Goal 1: a clean camera-ready version
1. Re-apply the corrections of docs/paper_ideal/CHANGES_for_overleaf_2026-12-22e.md to whatever the reviewed text is:
   typos and broken sentences, conclusion sentences that became false, and record-checked facts lost in a170a38
   (100 Hz stand logging, HEFA heating value, nitrogen sparging, 62-case count, 15-25 % response, 2 MPa day description).
2. Settle the facts only the test records can answer, then fix the text: whether the four 2021 test days (36 cases) were
   really Jet A (critical: it moves the Jet A population); probe hole size (submitted text says 0.38 mm, McDonald 2021
   reports 0.89 mm, a170a38 line 217); what the facility configuration codes of the two 2 MPa Jet A days mean (a170a38
   line 395); the fuel-state wording against Murdock 2026; the model-description details the quorum found imprecise.
3. Fold in the reviewers' comments; the anticipated-review quorum (docs/paper_sections/anticipated_reviews_2026-12-28/)
   prepares the prework.

## Goal 2: open scientific questions, ranked by return to the paper
1. Is the two-mode network's attribution robust? The wall-area-corrected refits failed the multistart gate with the
   589 K unmixedness at its bound, and the fit holding it fixed missed the gate narrowly (findings F84-F86). A passing
   corrected-area fit decides whether "provisional" can go. Highest return: it touches the central model sentence.
2. Leave-one-day-out of the baseline network (1 of 11 folds; the two-mode network has 10 of 11, F87), so both networks
   carry the same out-of-sample evidence. The paused fold must first be resumed or stopped.
3. Humidity disclosure and the hot/cold bin ratio without the 2 MPa case (analyst recomputes and a dry-air forward run).
4. The 2025 carbon-closure step (about 3-5 %, findings F19, F26, F46, F58): settle with the span checks at exhaust levels
   through the probe (rig, January) and the per-era fuel-meter zero offset. Return: the uncertainty statement.
5. Reduction refinements that shift every EI slightly (ambient-CO2 correction on combustion air only, condensation flag,
   reconciling the two EI tables). Low return for this paper, required before the journal data set is frozen.

## Goal 3: the follow-up journal paper
Scope candidates from docs/specs/journal_mechanism_program.md (Sec. 4) and decision D41:
- Mechanism of the fuel-temperature NOx rise: test competing network elements on one footing (film-side-draw pocket
  element M3 and the burnout control E2, built on branch feat/e2-burnout and not yet merged; interface element E6;
  temperature-dependent main unmixedness), scored by leave-one-day-out under one pre-registered decision rule.
- Data-only discriminators already hardened: lean-end CO fall, UHC slope, CO/NOx coupling by phi band, day mixed model.
- Rig asks: atomising-air (liner dP) step at fixed fuel temperature, Jet A 366 K at 2 MPa pairs, validated low-range N2O,
  OH and fuel PLIF at two fuel temperatures, main-only and pilot-only series on two days.
- Optical diagnostics (LII, OH*, PLIF, PIV) correlated with the emissions, once the archived optical data are retrieved.
Open for the user: where the second paper lives (this repo with its own tracking, or a new repo) and the programme
forks in the spec's Sec. 7.

## References
Decisions D41, D44, D49, D51, D52 (docs/paper_tracking/decisions.md); rows T125, T192, T200, T222, T251, T261, T265-T270,
T276-T278 (docs/paper_tracking/todo.md); findings F19, F26, F46, F58, F84-F87, F90 (docs/findings.md); tags
submitted-2026-12-22 (paper repo), paper-13pp-wp56-2026-12-22; commits a170a38 (paper repo), a3fc0ab, 546b352
(feat/e2-burnout tip).

## Review prework order (added 2026-12-28 evening, D53)
1. Author answers first: 2021 fuel identity, stopped compute, the three consolidation decisions, hardware facts.
2. Compute on the corrected-area network: full-multistart geometric-area calibration, then the joint kappa_d-S589 profile and the 2 x 2 pilot-treatment matrix with leave-one-day-out refits, and the dry-air sensitivity.
3. Analyst: sensible-heat derivation, lean-CO propagation, estimand table for the headline rise, closure-step tables, population definitions.
4. Editor: camera-ready from diff e plus front matter; network specification table and contribution statement once the author decides on the data deposit and on citing McDonald 2021.
Source: docs/paper_sections/anticipated_reviews_2026-12-28/synthesis.md; rows T281 to T291.
