# Consolidation audit 2026-12-28 (D52, workstream A)

Auditor pass over the repo at a3fc0ab (codex/init, 610 commits) on 2026-12-28. Every statement points at a path, commit or
tag; what could not be checked is marked [unverified]. Board files were read, not edited (todo.md changes are in section d).

Summary of the state: the GT2027 draft was submitted from Overleaf a170a38 (paper repo tag `submitted-2026-12-22`, 545
lines) without the last correction diff (docs/paper_ideal/diff_for_overleaf_2026-12-22e.diff). Compute is NOT idle: the
leave-one-day-out baseline fold 2021-04-21 is still SIGSTOPped since 2026-12-19 (pid 71034, state T, nice 20, with its
chain wrappers 70154/71025 and scripts/queue_priority_now.sh pid 7636 alive for 10 days). feat/e2-burnout (tip 546b352,
2026-12-18) is still unmerged, and scripts/queue_after_priority.sh (T222) was never started.

## (a) Inventory

### Paper sources and hand-over diffs
- Submitted text: papers/2027_TurboExpo_Kayser_Emissions/main.tex at a170a38 ("final version for draft submission"), tag
  `submitted-2026-12-22`; parents 13ebf16 ("last cut to 13 pages"), a6a563c. Read-only for agents.
- Agent "ideal": docs/paper_ideal/main.tex (+ references.bib, references_overleaf.bib, Figures/, asmeconf.cls/.bst).
  Frozen predecessors: main_pre_2026-12-08_skeleton.tex, main_pre_2026-12-14.tex, main_long_2026-12-16.tex/.pdf (tag
  paper-long-25pp-2026-12-16), main_12pp_2026-12-18.tex, supplement_12pp_2026-12-18.tex, supplement.tex (supplement dropped
  by D49 on 2026-12-21, file kept).
- Hand-over diffs and change notes (docs/paper_ideal/): diff_for_overleaf_2026-12-20 (WP44-45), -21 (rebase, final3),
  -21b (WP49), -21c (WP50), -21d (WP50 closed), -21e (WP51 supplement drop), -22a (WP52), -22b (WP53), -22c (WP54),
  -22d (WP55b), -22e (WP56, repairs a170a38, NOT in the submitted text); each with CHANGES_for_overleaf_<same>.md;
  delta_since_diff_c/d_2026-12-21.diff for partial merges. Also abstract_199w.txt, abstract_number_check.md, PLAN.md,
  REVIEW_COVER_NOTE.md, checks.json (modified, uncommitted), ASSEMBLE_DISABLED (assembler lock).
- Tags (30, all `paper-*`): long-25pp (12-16), 12pp-round10/stage4 (12-16), 12pp-d43 (12-17), 15pp-final, 15pp-wp34,
  14pp-wp33, 13pp-wp31, 12pp-cut, 12pp-final (12-18), 12pp-night, 12pp-wp42a/b, 13pp-wp42c (12-19), 13pp-wp42d, wp43, wp45
  (12-20), 13pp-rebase, 13pp-final, 13pp-final2, 14pp-final3, wp49, wp50 (+ paper-wp50), wp51 (12-21), wp52, wp53, wp55
  (+ paper-wp55), wp56 (12-22). No tag in this repo marks the submission; it lives only in the paper repo.
- Uncommitted clutter in docs/paper_ideal: "main 2/3/4.fls" (Finder duplicates), main.fls, main.fdb_latexmk,
  supplement.aux/.bbl/.blg, Figures/COMRAD_schematic_V2.pdf (untracked; the schematic may belong in the bundle).

### Specs (docs/specs/, 17)
calibration, compaction_12pp, competing_elements, consolidation_2026-12-28, crn_stage_a, crn_stage_b, dashboard, figures,
heat_loss_proposal, ingestion, journal_mechanism_program, journal_statistics, paper_wp49_hamburg_round, pressure_exponent,
reduction, reviewer_response_2026-12-15, t93_uncertainty.

### Analysis notes (docs/analysis/)
- Closure step (F19, F26, F46, F58): t51_drift_2026-12-11/ (SYNTHESIS, recipe and reprocessed-PRN notes),
  closure_debate_2026-12-16*.md (+ cases analyzer, metering, pt, sampling, venturi; round2; plots; tables).
- Calibration and fit diagnostics: fit_drift_2026-12-10/ (F14), stageb_identify/phase1/fit/e1 verifiers (2026-12-11,
  F16-F18b), e1_lowS_verifier_2026-12-13 (F23b), t93_2026-12-13 (F25), loo_rmfix.md (F87), pressure_exponent_scout_2026-12-09.
- Reviewer rounds: reviewer_2026-12-15 .. reviewer_2026-12-18 (F28-F44, F47-F61, F80-F83), t230_checks.md,
  t234_t235_2026-12-20.md, fuel_ranking_sensitivity.md (F88), figures_bw_2026-12-20.md.
- Mechanism and journal programme: insight/ (A-D plans), mechanism_plenum_2026-12-16*.md (F55),
  journal_program_2026-12-17/ (quorum A, e3_screen, lmm, premises.yaml; F64-F79, F82), piv_recirculation_2026-12-12 (F20),
  future_test_design_2026-12-16.md.

### Result folders and their findings row
| folder | row / card | note |
|---|---|---|
| analysis/2026-12-09_pexp, analysis/pressure_exponent | F10 | superseded for the paper by 2026-12-20_pexp |
| analysis/2026-12-20_pexp | none -> F90 appended | T230 rerun on the rebuilt cases.csv, 14 of 16 matched |
| calibration/2026-12-08_c1fc4e6 | F-rows + card (U6) | first fit, unconverged |
| calibration/2026-12-09_d21, 2026-12-10_d27 | F13, F14 | D27 restart check disagreed (T80): not usable |
| calibration/2026-12-11_stageb (F18), _stageb_e1 (F21), 2026-12-12_stageb_e1_fixs589 (F22), 2026-12-13_stageb_e1_lowS (F23), 2026-12-14_stageb_e1_rmfix (F40, paper's two-mode optimum) | rows | |
| calibration/2026-12-15_stageb_e1_sat (F62), _spilot (F80), _rmfix_s589fix (F86) | rows, no README | |
| calibration/2026-12-16_stageb_areafix (F85), 2026-12-16_stageb_e1_rmfix_areafix (F84), 2026-12-20_equiv_areafix_q0787 (F89) | rows, no README | |
| calibration/2026-12-15_stageb_e1_hpo | NONE | fit.json: converged false, deadline reached, 2 of 4 starts finished (agree), J 1.438, no model_final.csv; draft card in (e) |
| calibration/loo_rmfix | F87 | 2025-10-07 fold in _interrupted_2025-10-07; stray "2025-10-22 2" Finder duplicate |
| calibration/loo_baseline | NONE | fold 2021-04-01 complete (holdout.csv, README), 2021-04-21 stopped; draft card in (e) |
| calibration/2026-12-12_stageb_e1_fixs589_crashed_identify | none needed | crash record (chain.log, stage_identify.out) |
| calibration/2026-12-09_8239eaf, 2026-12-10_fa716f4, 2026-12-15_87558ce, 2026-12-15_8fdf1d5, 2026-12-15_nogit (and same-named subfolders in loo_*) | none | EMPTY folders, aborted launches; propose deletion (ask user) |

### Scripts (scripts/, 68 entries) by family
- Data build: prepare_data.py, build_cases.py, merge_profiles.py, tdms_pressure_{calibration,table,timeseries,validate}.py,
  fuel_hydrogen_d3343.py, film_balance_check.py.
- Reduction and data checks: reduce_emissions.py, plot_drift_timeseries.py, slope_bootstrap.py, day_cluster_covariance.py,
  day_mixed_model.py, fuel_ranking_sensitivity.py, pressure_exponent_scout.py, run_pressure_exponent.py, checks/
  (t230_case_checks.py, t230_table4_common.py), abstract_number_check.py, mechanism_truth_table.py.
- Model and calibration: run_forward_model.py, run_crn_cases.py, run_inference.py, run_morris.py, run_calibration.py,
  run_calibration_chain.sh, run_profiles.py, run_folds.py, scan_rback.py, scan_stage_a.py, stageb_smoothness_study.py,
  zone_no_budget.py, u9_fixed_from_d27.py, make_loo_configs.py, loo_chain.sh, loo_one_fold.sh, loo_summary.py,
  profile_{kappa_lowS,kappa_rmfix,s589_lowS}.sh, queue_* (8 queue scripts), followup_after_d27.sh, resume_u6.sh,
  compute_control.sh.
- Figures: paper_figures/ (fig_closure, fig_compact, fig_crn, fig_ei_phi, fig_ei_tfuel, fig_matrix, fig_model_meas,
  fig_t115_knee, make_all, _style), matlab_figures/ (export_figure_data.py, make_all_faa.m, nine fig_*.m), make_matrix_figure.py,
  plot_evolution.py, results_gallery.py.
- Dashboard (owned by the LNG session for the scaffold): fit_dashboard.py, dashboard_ctl.sh, dashboard_ctl_legacy.sh,
  dashboard_changes.py, dashboard_md.py, compute_page.py, data_page.py, decisions_page.py, todo_page.py.
- Paper QA and sync: paper_diff.py, assemble_paper.py (locked by ASSEMBLE_DISABLED), sync_paper_repo.sh.
- Library: src/faa_emissions_analysis/{ingestion, reduction, model, calibration, inference, sensitivity, analysis, plotting}.

## (b) Timeline (git log dates; handoff files 2026-12-11 .. 2026-12-19; decisions.md)
- 2026-02/03/06: repository seeded (10 commits); 2026-10-11 abstract v3.2 submitted; 2026-11-17 abstract accepted,
  dashboard live, D1-D8 (operating point, zoning, sampling, NO2, uncertainty basis, EI basis, GS190, authors).
- 2026-11-23: D9-D13 (Stage A network, calibration design, sample-line test, provenance, paper split).
- 2026-12-07 (38 commits): ingestion and U3 reduction; F1-F4 (film N2 mixed, steady windows, TDMS raw signals, Stage A run 2); D14-D20.
- 2026-12-08 (56): U6 Morris + first unconverged fit (card), paper figures 1-4, 6 (U7); D21 fit weights.
- 2026-12-09 (45): U8 pressure exponent part 1 (F10); D22-D26 (air split, repos, ambition, pressure exponent, uniqueness).
- 2026-12-10 (50): D27 refit fails its restart check (T80); F11-F14 (TDMS calibration, Morris re-screen, network misses the
  fuel-temperature effect, why the optimum moves); D27-D31.
- 2026-12-11 (33): Stage B solver, first converged identified fit (F15-F18b); closure-drift specialists (F19); D32.
- 2026-12-12/13 (44): E1 two-mode main bank (F21-F23b), PIV recirculation (F20), T93 uncertainty (F25); D33-D35.
- 2026-12-14 (16): r_m-held two-mode fit 2026-12-14_stageb_e1_rmfix (the paper's optimum); closure step is a jump (F26-F27); D36.
- 2026-12-15 (123, heaviest day): reviewer-response round; WP1-WP28 on the proposal text; F28-F44 (zone budget, knee,
  regression baseline, wall areas 2.54x too small, Codex math checks, population recount); D37-D39.
- 2026-12-16 (33): closure debate (D40, F45-F46, F58); 25-page long draft tagged; D41 optical paper deferred, D42 length
  pass to 12 pages; exhaust observables F47-F61.
- 2026-12-17 (55): D43-D45; journal mechanism programme (docs/specs/journal_mechanism_program.md, F62-F79); E2/M3/K6
  elements built on feat/e2-burnout (unmerged).
- 2026-12-18 (34): D46 cut 15 -> 12 pages (WP36-WP41, tags 12pp-cut/final); area-corrected refits fail the gate (F84,
  F85); kernel panic under load; F80-F83.
- 2026-12-19 (8): S_589-held fit (F86); pull-tight quorum WP42a, sponsor review WP42b/c (13 pages); LOO baseline paused.
- 2026-12-20 (15): Overleaf becomes the source of truth (898c451); WP43-WP45, D47; F87 LOO rmfix, F88 fuel ranking, F89
  area equivalence; T230 pressure-pair rerun (2026-12-20_pexp).
- 2026-12-21 (39): two rebases (final, final3 14 pages), WP49 Hamburg round (D48), WP50, WP51 supplement dropped (D49), 13 pages.
- 2026-12-22 (1 commit, many tags): WP52-WP56 minimal diffs a-e on the user's merges; D50 external review; Codex quorum
  (docs/paper_sections/quorum_2026-12-22.md) -> T265-T269; user submits a170a38 (diff e not merged, T270).
- 2026-12-23 (2): D51 review wait, sprint rows parked (d4c7136, 290fa8f).
- 2026-12-28 (1): D52 consolidation round, rows T272-T278 (a3fc0ab).

## (c) Open items (all rows not `done`; 64 audited)
Class: CR camera-ready, RP reviewer prework, FP follow-up paper, DROP.
| row | status | current truth (checked 2026-12-28) | class |
|---|---|---|---|
| T9 | dropped | correct (superseded by Stage A) | - |
| T31 | open | TDMS unit test never written; data pipeline is stable | FP |
| T43 | open | raw pressure columns not built; only matters if TDMS pressures enter the follow-up | FP |
| T44 | open | superseded: pilot-only CO handled by Stage B (F18) and the separate-pilot fit (F80) | DROP |
| T51 | parked | closure step ruled in D40/F46/F58; rig span test outstanding (T162/T167) | RP |
| T53 | open | O2 cell is an add-on sensor, cannot be recalibrated from the data (F27); limitation is in the paper [unverified wording] | RP |
| T67 | open | diagnostics sheet not ingested; needed only with the optical data (D41) | FP |
| T75 | parked | part 1 done (F10, F90); part 2 (model exponent) belongs to the journal programme | FP |
| T77 | open | done in the submitted text: a170a38 l.168 holds the "what this data set adds" paragraph (Marchionna 1974 etc.) | DONE |
| T79 | parked | "after the D27 chain": the D27 run is dead (T80); re-scope on the E1-rmfix run or drop | FP |
| T80 | parked | D27 run unusable; superseded by Stage B/E1 (F18, F21-F23) | DROP |
| T84 | parked | no 2026-12-10_zone_budget folder exists; the zone NO budget was done on Stage B as F28 (WP7, 817801b) | DONE |
| T85 | parked | T65 variants at the Stage B optimum, still useful for the film reading | FP |
| T86 | open | per-level fits (calibration_u9_366/589.yaml never created) superseded by the two-mode network (D33) | DROP |
| T87, T88 | parked | optical data on a remote archive; D41 defers to the follow-up | FP |
| T91 | parked | Stage B spec written (docs/specs/crn_stage_b.md), E1 adopted (D33) | DONE |
| T95 | open | condensation-flag threshold change not applied; changes EIs, so not before the reviews | RP |
| T106 | open | T93 code had an in-family verifier PASS (F25); Codex pass never run | DROP (or FP) |
| T111 | open | fuel-meter zero offset per era unresolved; part of the closure explanation | RP |
| T112 | parked | cases.csv regeneration with pending overrides not done; blocked by the stopped compute and /Volumes/kaysert | FP |
| T119 | parked | probe hole into the paper; setpoint and acknowledgments resolved in a170a38 (no placeholder string, ASCENT award line l.520); page limit moot | DONE |
| T120 | parked | S_589 profile merged (F32), bound in the paper | DONE |
| T123 | parked | docs/paper_tracking/future_testing.md exists (25 lines); dashboard tab is the LNG session's | FP |
| T125 | doing: baseline paused | rmfix 10/11 (F87, 2025-10-07 open); baseline 1/11 done (2021-04-01), 2021-04-21 SIGSTOPped since 12-19 (pid 71034) | RP |
| T131 | parked | user's recipe questions; reprocessed 2025-10-22 PRN still not found | RP |
| T135 | open | ambient-CO2 correction on combustion air only (F35) not applied; changes every EI slightly | RP |
| T143 | parked | fit finished, F86 (gate near-miss); the acceptance call is the user's (T192 / F86) | DONE |
| T147 | open | two EI copies still differ (case 646 19.08 vs 19.43) [not re-checked] | RP |
| T150 | open | /paper-diff parity failures of the dashboard scaffold; owned by the LNG session | DROP (hand over) |
| T162 | deferred | span bottle through the probe, rig task for the review cycle; "deferred" is not a status word | RP |
| T167 | parked | span check at exhaust levels, January rig task | RP |
| T179 | parked | supplement dropped (D49) | DROP |
| T180 | parked | test-team questions for the revised design | FP |
| T182 | parked | queue reorder executed; areafix refits finished (F84, F85) | DONE |
| T189 | parked | programme synthesis written (docs/specs/journal_mechanism_program.md); open decisions are T192 | DONE |
| T192 | parked | programme decisions F1-F4 of the spec Sec. 7 still the user's | FP |
| T195 | parked | E2 verified, fixes on feat/e2-burnout; the merge is T200 | DONE |
| T200 | waiting: chains | branch tip 546b352 (12-18) unmerged; the only "chain" is the stopped LOO fold | RP |
| T208 | parked | D45 15-page board superseded by D46 (12 pages) and the submission | DROP |
| T218 | parked | Ballal-Lefebvre cited; McDonald/Philo thanks decided under T237 (done; outcome per handoff: disclosure struck, thanks [unverified]) | DONE |
| T221 | parked | quorum done, WP42a applied (tag paper-12pp-wp42a-2026-12-19) | DONE |
| T222 | doing | queue_after_priority.sh never started (no M3/E2 output folders, no configs/.m3_bound_decided) | RP |
| T231 | parked | a170a38 has no "setpoint" placeholder and no DURIP line; ASCENT award line present | DONE |
| T236 | parked | submitted from Overleaf a170a38 | DONE |
| T251 | waiting | a170a38 contains neither "subcooled" nor "vaporized"; check remaining spray wording against Murdock 2026 | CR |
| T261 | waiting | a170a38 l.395 still says "two Jet A days on two injector configurations"; diff e has the fix | CR |
| T265 | waiting | 2021 fuel identity (36 cases), CRITICAL; no answer on record | CR |
| T266 | waiting | a170a38 l.217 still "five 0.38 mm (0.015 in)" holes vs McDonald 2021 0.89 mm; no answer | CR |
| T267 | waiting | no recompute on disk (grep finds no output) | RP |
| T268 | waiting | dry-air forward run not done | RP |
| T269 | waiting | model-description precision items, user's | CR |
| T270 | waiting | superseded by T278 (diff e becomes the camera-ready list) | DROP (merge into T278) |
| T271 | waiting | user's pick of the review-wait plan, still open; D52 started A-D anyway | RP |
| T272-T275 | doing | D52 workstreams running today | - |
| T276-T278 | waiting | user's questions (PDF in public repo, paper-2 home, a170a38 confirmation) | - |

## (d) Board patch list (todo.md; status word | last column)
Replace, do not append; move the old line to todo_log.md.
| row | status | last |
|---|---|---|
| T44 | dropped | 2026-12-28: superseded by Stage B pilot-only CO (F18) and the separate-pilot fit (F80) |
| T77 | done | 2026-12-28: paragraph in the submitted text (a170a38 l.168, Marchionna 1974 and others) |
| T80 | dropped | 2026-12-28: D27 run unusable (restart disagreement, F14); superseded by Stage B/E1 (F18, F21-F23) |
| T84 | done | 2026-12-28: zone NO budget done on Stage B as F28 (WP7, 817801b); the D27 zone_budget run never ran |
| T86 | dropped | 2026-12-28: per-level fits superseded by the two-mode network (D33); u9 configs never created |
| T91 | done | 2026-12-28: docs/specs/crn_stage_b.md written, E1 adopted (D33), fits F18-F23 |
| T106 | dropped | 2026-12-28: T93 verified in-family (F25); Codex pass not worth it now; reopen with the reviews if asked |
| T119 | done | 2026-12-28: probe hole in the paper; setpoint/acknowledgments resolved in a170a38 (see T231); page limit moot |
| T120 | done | 2026-12-15: S_589 profile merged (F32), S_589 <= 0.043 at one sigma, in the text |
| T125 | parked | 2026-12-28: rmfix 10/11 (F87); baseline 1/11, fold 2021-04-21 SIGSTOPped since 12-19 (pid 71034): resume or kill |
| T143 | done | 2026-12-19: F86, all starts J 1.109, gate near-miss 0.105 sigma; acceptance call in T192 |
| T150 | dropped | 2026-12-28: dashboard scaffold parity belongs to the LNG session; send it there |
| T162 | parked | 2026-12-16 user: rig test for the review cycle (status word normalised from "deferred") |
| T179 | dropped | 2026-12-21: supplement dropped (D49) |
| T182 | done | 2026-12-19: reorder executed; areafix refits finished (F84, F85), S_589-held fit F86 |
| T189 | done | 2026-12-17: synthesis docs/specs/journal_mechanism_program.md; open user decisions in T192 |
| T195 | done | 2026-12-18: E2 verified and fixed on feat/e2-burnout (tip 546b352); merge tracked in T200 |
| T200 | waiting: user | 2026-12-28: feat/e2-burnout 546b352 unmerged; only a stopped LOO fold blocks it: resume or kill (T125) first |
| T208 | dropped | 2026-12-18: 15-page round superseded by D46 (12 pages) and the submission |
| T218 | done | 2026-12-22: Ballal-Lefebvre cited; acknowledgment sentences decided under T237 (done) |
| T221 | done | 2026-12-19: quorum done, WP42a applied (tag paper-12pp-wp42a-2026-12-19) |
| T222 | waiting | 2026-12-28: script never started; gated on T200 merge, configs/.m3_bound_decided and the stopped LOO fold |
| T231 | done | 2026-12-22: no setpoint placeholder or DURIP line in a170a38; ASCENT award line present (l.520) |
| T236 | done | 2026-12-22: submitted from Overleaf a170a38 (paper repo tag submitted-2026-12-22) |
| T251 | waiting: user | 2026-12-28: a170a38 has no "subcooled"/"vaporized"; camera-ready check against Murdock 2026 |
| T261 | waiting: user | 2026-12-28: a170a38 l.395 still "two injector configurations"; diff e fixes it; camera-ready |
| T266 | waiting: user | 2026-12-28: a170a38 l.217 still 0.38 mm holes (McDonald 2021: 0.89 mm); camera-ready |
| T267 | waiting | 2026-12-28: no recompute on disk; reviewer prework, analyst only (no fit) |
| T268 | waiting | 2026-12-28: not run; forward runs only, start after the stopped LOO fold is resolved |
| T270 | dropped | 2026-12-28: merged into T278 (diff e corrections are camera-ready items) |
Optional normalisations (data-pipeline `open` rows the D51 parking missed): T31, T43, T53, T67, T95, T111, T135, T147 ->
`parked` with last "2026-12-28: parked for the review wait (D51); see consolidation_2026-12-28.md (c)".

## (e) Dashboard data gaps
Appended today (unambiguous, README states the result): findings F90 and the changes.yaml card "Pressure-pair analysis
rerun on the rebuilt case table" (2026-12-20_pexp).

Ready to paste, NOT appended (ambiguous or not a result folder):
1. Card, unconverged separate-pilot-and-main run (no README):
```yaml
- date: 2026-12-16
  time: "17:19"  # fit.json mtime
  title: "Pilot-only hold-out fit stopped at its deadline (hpo)"
  status: done
  summary: "Run 2026-12-15_stageb_e1_hpo (holdout_pressure true, 68 calibration cases): 2 of 4 starts finished and agree at J 1.438 after 220 evaluations and 12 h, but the fit is not converged (deadline reached) and no final stage ran (no model_final.csv). Not used in the paper."
  numbers:
    - "J 1.4384, condition number 22.8, 13 clipped residuals, code f731329"
  links:
    - {label: "fit.json", path: "data/processed/calibration/2026-12-15_stageb_e1_hpo/fit.json"}
```
2. Card, LOO baseline (in progress):
```yaml
- date: 2026-12-19
  time: "09:17"
  title: "Leave-one-day-out of the baseline network paused at fold 2 of 11"
  status: waiting
  summary: "Fold 2021-04-01 complete (holdout.csv, README); fold 2021-04-21 paused by SIGSTOP since 2026-12-19 09:17 and still held in memory on 2026-12-28 (pid 71034). Resume with scripts/compute_control.sh resume, or stop it and relaunch scripts/loo_chain.sh baseline 4 later (move the partial fit.log aside first)."
  links:
    - {label: "fold 2021-04-01", path: "data/processed/calibration/loo_baseline/2021-04-01/README.md"}
    - {label: "queue log", path: "data/processed/calibration/queue.log"}
```
3. Card, the submission (the newest card in changes.yaml is 2026-12-18; nothing after the 12-page cut is carded):
```yaml
- date: 2026-12-22
  time: "00:00"  # submission time not recorded; a170a38 committed 2026-12-21 17:46 -0500
  title: "GT2027 draft submitted (13 pages, no supplement)"
  status: done
  summary: "The user submitted Overleaf a170a38 (paper repo tag submitted-2026-12-22). The last repair diff (diff_for_overleaf_2026-12-22e, tag paper-13pp-wp56-2026-12-22) is not in it; its corrections are camera-ready items (D51, D52, T278). The supplement was dropped on 2026-12-21 (D49)."
  links:
    - {label: "diff e", path: "docs/paper_ideal/diff_for_overleaf_2026-12-22e.diff"}
    - {label: "CHANGES e", path: "docs/paper_ideal/CHANGES_for_overleaf_2026-12-22e.md"}
    - {label: "decisions", path: "docs/paper_tracking/decisions.md"}
```
4. Cards also missing for the major fits already in findings (Stage B F18, E1 F21-F23, rmfix F40, areafix F84-F85,
   S_589-held F86, LOO F87, equivalence F89): the findings rows cover them, so the acceptance rule is met; cards optional.
5. Empty result folders (five, listed in (a)): no row; propose deletion to the user (not done, they are not mine).

## (f) Open decisions for the user (deduplicated)
1. Submitted text and camera-ready (T278, T270): confirm a170a38 lacks diff e; the CHANGES e list becomes the camera-ready list.
2. Facts only the user/test logs can settle, all camera-ready: 2021 fuel identity of 36 cases (T265, critical); probe holes
   0.38 vs 0.89 mm and other hardware statements (T266); the two 2 MPa Jet A days' configuration codes (T261); Murdock 2026
   vaporisation wording (T251); model-description precision (T269).
3. Stopped compute: resume or kill the LOO baseline fold pid 71034 (T125), then the e2-burnout merge (T200) and the queue
   (T222) can follow; launch is the user's (kill is denied to agents).
4. Journal programme forks F1-F4 (T192), including whether the S_589-held fit's 0.105-sigma gate near-miss is accepted (F86).
5. Public repo and the PDF (T276); follow-up paper home (T277); which review-wait items to start (T271).
6. Deleting the five empty calibration folders and the Finder duplicates ("main 2/3/4.fls", "loo_rmfix/2025-10-22 2").
