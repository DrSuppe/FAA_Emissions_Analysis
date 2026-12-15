# FAA parity notes, 2026-12-15 (T132)

Run: `RD_PARITY_DIR=/tmp/rd_parity_t132 scripts/parity.sh faa` in the scaffold (main @ 6290c9b), pin df88e03.
Result before: pass 22, allowed 176, pending 0, FAIL 8 (the LNG session saw 9; the ninth is `readonly:sources`, which did not trip in this run, see 3).
No change was possible on the FAA side: the pin, the frozen fixture (an rsync snapshot of this repo taken at every run, so it already
carries the current registers), the allow rules and the read-only check are all defined in the scaffold
(`tests/parity/snapshot.py`, `tests/parity/allow/faa.md`, `tests/parity/harness.py`). Nothing in this repo needs refreshing.

## Failures and causes (4 routes each: /decisions, ?sort=status, ?sort=number, ?sort=bogus)
1. `ids`: new-only `D38`. D38 has status `scoped 2026-12-15`, which the old page (pin) treats as awaiting. The old awaiting
   card puts the id in `<h3><span class="badge st-open">scoped</span>D38 ...</h3>` (verified by rendering the pinned server
   on the fixture), while the harness extracts old ids only from `<b>` inside `card`/`old` ancestors or `.tid`. Awaiting cards
   were never exercised before because no decision was awaiting at the earlier runs. Not a real regression: both sides list D38.
   D39 (status decided by default) is found on both sides.
2. `badge-texts`: `missing: {'scoped': 1, 'decided 2026-12-15': 4, ...}`. The existing allow row
   (`/decisions* | badge-texts | ^missing: \{('decided \d{4}-\d\d-\d\d': \d+(, )?)+\}$`) covers dated "decided" chips only.
   The old chip text `scoped` (first word of the status line) has no counterpart in the new lanes, so the whole detail string no
   longer matches, and the dated entries fail with it.

## Proposed scaffold changes (for the LNG session)
- A. `tests/parity/harness.py`, `Feat._close`: also take the id from an `h3` (or any `h2/h3` inside a `card`) matching
  `^[TD]\d+[a-z]?\b` for old awaiting cards. Alternative: an allow row `| /decisions* | ids | ^item ids old-only \[\], new-only \['D\d+'\]$ |`,
  but A is better because it keeps the id-set check honest for every awaiting decision.
- B. `tests/parity/allow/faa.md`, replace the badge-texts row by one that allows any non-"decided" old status word too:
  `^missing: \{('(decided \d{4}-\d\d-\d\d|scoped|open|proposed)': \d+(, )?)+\}$`
  (reason `user request 2026-12-11: one standard dashboard: Decided chip without date (S2); awaiting status words become lane chips`).
  Better still: make the status word set generic (`[a-z]+`), because statuses are free text first words in decisions.md.
  Check the new page does show the status for D38 somewhere (assert it in a unit test instead of the allow row if it does not).
- C. Read-only check (`harness.py`, `git_state` and the `readonly:sources` row): `git status --porcelain` of the live FAA repo changes
  during a run because agents edit and commit docs and tools write `.obsidian/workspace.json`, `docs/paper_ideal/*.fdb_latexmk`
  (untracked) and compute outputs. Proposed: snapshot `git ls-files -z docs scripts src | xargs git hash-object` style content
  hashes only for the files the harness reads (or `git status --porcelain --untracked-files=no -- <fixture-copied paths>`), and compare
  those before and after, or drop the source-repo row and keep the per-paper-repo rows (`readonly:papers/...`), which are the actual
  contract (dashboard never writes the paper repo). The dashboard itself reads the fixture, not the source, so source changes during
  the run cannot come from it. Do the same for `papers/2027_TurboExpo_Kayser_Emissions` only if Overleaf pulls run during parity.

Expected after A+B: FAIL 0 for FAA (not run, scaffold is not mine to edit).
