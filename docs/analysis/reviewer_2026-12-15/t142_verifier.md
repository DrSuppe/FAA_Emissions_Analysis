# T142 verifier, branch agent-t142-2026-12-15 @ ae33b2e

Verdict: MERGE.

(a) Diff scope (git diff codex/init...HEAD): 5 files. targets.py (+4 lines, extra-set filter), report.py (n_co), loo_chain.sh (guard + 2 caffeinate lines), tests/test_calibration.py (2 new tests, 2 merge_profiles fixtures gain n_cal/n_resid), docs/specs/calibration.md (2 doc lines, the documentation-in-same-commit rule). Nothing else. Worktree status clean.
Guard condition is correct: it only fires when cal_exclude_days AND cal_extra_sets are both set; `days` is already defined earlier in make_sets for the exclude branch.

(b) make_context with the branch source and main data (src copied to /tmp/ov, data/configs symlinked, since the worktree has no cases.csv):
- calibration_stageb_e1_hpo.yaml: CAL 68, no H-PO (already merged into CAL), H-LEAN 44 etc.; the 16 CO-excluded come from the extra-set path, unchanged (no cal_exclude_days there, so the new branch is not entered).
- calibration_stageb_e1_lowS.yaml: CAL 52, H-PO 16.
- loo/rmfix_2026-10-22.yaml: CAL 40, H-DAY 12, H-PO 16 (no cal_extra_sets, new branch not entered).
Caveat: I printed set sizes, not the CO-excluded count itself (16 = H-PO size in hpo); the code path producing it is untouched.

(c) holdout_table on a 12-row synthetic residual table, with and without use_co, main-checkout vs branch: all pre-existing columns are identical (DataFrame.equals True in both cases). New column n_co inserted at position 3 (after n), not appended. n_co equals n without use_co; with alternating use_co it is 4/3/1/2/2 vs n 8/6/2/4/4. Note for consumers: any positional (iloc) reader of holdout.csv would shift; grep of scripts/src found no iloc/usecols readers.

(d) `zsh -n scripts/loo_chain.sh`: OK. `caffeinate -i env FOO=1 BAR=2 sh -c 'echo $FOO $BAR'` prints `1 2`, so env assignments pass through to the child (OMP_NUM_THREADS, VECLIB_MAXIMUM_THREADS reach python). This differs in form from run_calibration_chain.sh, which `export`s them and runs `caffeinate -i -w $$ &`; the effect (single-thread BLAS, machine awake) is the same, and in loo_chain only the two single-start final/readme invocations are wrapped (the chain's own fit stages run inside run_calibration_chain.sh, which has its own caffeinate). Guard: `[[ -x .venv/bin/python ]]` after the cd to repo root. Passes in the main checkout; in the worktree (no .venv) it prints "run from the main checkout (no .venv/bin/python here)" and exits 1. Verified both.

(e) pytest tests/test_calibration.py -k "exclude_days or n_co or merge_profiles": 4 passed. tests/test_network_stage_b_phase3.py (run separately, since -k deselects it otherwise): 10 passed, 6 skipped. The skips were not investigated.

Residual notes (not blocking): edge case by design, dropped cases belong to no set (documented in the spec); new test asserts this for 5 not in CAL and H-DAY == [1, 2].
