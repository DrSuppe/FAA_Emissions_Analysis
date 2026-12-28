# Migration plan: the cut after the GT2027 review (draft 2026-12-28, waits for T277)

Purpose: after the Turbo Expo review, everything new goes into a follow-up paper. This plan fixes what is frozen,
what is shared and what moves, so the cut is one afternoon of mechanical work and not a month of untangling.

## The cut
- Frozen: the GT2027 paper and its record. Paper repo tag submitted-2026-12-22 (a170a38); code repo tag
  gt2027-submitted-2026-12-22; the camera-ready work stays in the same tracking files until the camera-ready is
  uploaded, then a second tag (gt2027-camera-ready) closes it. The bundle releases/gt2027_submitted_2026-12-22
  (and later a camera-ready bundle) is the archival copy.
- Shared: data (data/processed/cases.csv and the reduction), the model code (src/faa_emissions_analysis), the
  calibration configs and result folders, the figure style, the dashboard scaffold, the KB entries. These are not
  copied; the follow-up paper points at them by commit.
- Moves: the open mechanism programme (docs/specs/journal_mechanism_program.md, competing_elements.md), the
  reviewer prework that outgrows the camera-ready (dry-air sensitivity, corrected-area multistart, population
  definitions, the 1.33 comparator, GS190 common-case recoveries), the test-design register
  (docs/paper_tracking/future_testing.md), and any new measurement campaign.

## Option (a), recommended: same repository, new tracking namespace
- docs/paper2/ holds todo.md, decisions.md, findings.md (numbering restarts with a prefix, P2-F1, P2-D1) and
  the kickoff document; docs/paper_tracking/ is frozen after the camera-ready (read-only by convention, one
  closing entry).
- papers/ gets the new Overleaf clone when the user creates it; docs/paper2_ideal/ mirrors docs/paper_ideal.
- The dashboard reads the new namespace (one line in docs/dashboard.toml; owner is the LNG session, request
  it there).
- Why: one data table, one model code base, one history; the model refits and the carbon-closure story continue
  seamlessly; authorship is the same group.
- Cost: the repo grows; the board needs a "paper" switch.

## Option (b): new repository
- Fork the code repo at the camera-ready tag; strip docs/paper_tracking, docs/paper_ideal, releases; keep data
  pointers, src, scripts, configs; new tracking from scratch.
- Why only if: a different author set or sponsor, a different data set, or a licence need (the current repo is
  public).
- Cost: two copies of the reduction and model code to keep in sync; results folders split.

## Steps when the cut happens (either option)
1. Tag and bundle the camera-ready state; close every GT2027 row (done or parked with the reason).
2. Run the kickoff skill for the follow-up paper: goal, definition of a good outcome, acceptance criteria,
   small-spec breakdown, documented in the new namespace.
3. Move the open rows classified "follow-up paper" in docs/paper_tracking/consolidation_2026-12-28.md into the
   new todo with new numbers; leave a pointer line in the old row.
4. Re-run the KB filer for the follow-up kickoff and update memory.

## Decision needed (T277): option (a) or (b).
