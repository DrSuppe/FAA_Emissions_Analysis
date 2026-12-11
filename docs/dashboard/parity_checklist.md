# FAA dashboard parity checklist (acceptance test for the merged scaffold)

Snapshot 2026-12-11 ~10:40, live server 127.0.0.1:8771, repo `.../FAA/FAA_Emissions_Analysis`.
Sources read: scripts/{fit_dashboard,todo_page,decisions_page,data_page,compute_page,dashboard_md,dashboard_changes,results_gallery(nav_bar, TABS)}.py,
paper_diff.py (docstring + function index only, not read line by line), dashboard_ctl.sh, compute_control.sh, docs/specs/dashboard.md, tests/test_dashboard.py.
`pytest tests/test_dashboard.py` = 16 passed (2.9 s). Test names below are abbreviated: drop the `test_` prefix.
Legend: [T] covered by a named test; [NT] no test, check by hand or add one.

NOTE: docs/specs/dashboard.md is stale in places (says compute_control.sh, Results tab and `/results` are "dropped"; compute tab exists since
2026-12-07 and `/results` is routable). Treat the code as the contract, this checklist as the corrected spec.

## 0. Server level (scripts/fit_dashboard.py, dashboard_ctl.sh)

Inputs: CLI `--host` (default 127.0.0.1; non-loopback prints an "no authentication" warning), `--port` (8771), `--gallery-refresh` (300 s; 0 = none).
- [ ] `ROOT = parents[1]` of the script; stdlib + PyYAML only; ThreadingHTTPServer; `Cache-Control: no-store` on every response; `log_message` silenced.
- [ ] Every page is rebuilt from files on each request (no cache). [NT]
- [ ] Nav bar on every page: title "FAA", exactly 7 tabs in order What changed `/`, Paper `/paper`, Paper diff `/paper-diff`, Decisions `/decisions`, ToDo `/todo`, Data `/data`, Compute `/compute`; active tab highlighted. [T nav_bar_has_exactly_the_seven_tabs]
- [ ] `/results` is routable but has NO tab (its own nav_bar call uses active="results"). [T pages_render_with_nav_and_missing_files covers 200]
- [ ] `<title>` = "FAA <page>"; wide layout (max 2400 px) for paperdiff, decisions, todo, data, compute; 1300 px otherwise.
- [ ] Meta refresh: `/`, `/paper` and `/results` = `--gallery-refresh` (300 s live); `/compute` = 30 s fixed; `/paper-diff`, `/decisions`, `/todo`, `/data` = none. `<meta http-equiv="refresh">` present only when refresh truthy. [NT]
- [ ] `/` and `/paper` show a HH:MM:SS clock in the nav bar (`extra`); compute shows its own clock in the card header. [NT]
- [ ] Page exceptions return HTTP 500 text `page failed: ...` (gallery: `gallery failed:`) rather than killing the server. [NT]
- [ ] Unknown path -> 404 `not found`. [T removed_routes_are_gone: /board, /plot.png]
- [ ] `/file?path=REL`: allowed suffixes .md (rendered as a page through dashboard_md, active tab "changes", path shown as a note) and .csv .json .yaml .yml .txt (text/plain); resolved path must be a file inside ROOT; refuses `..`, absolute, symlink escape, NUL byte, missing, empty, .py. [T file_route_confinement_and_suffixes]
- [ ] `/img?path=REL`: PNG only, same confinement (resolve, `ROOT in parents`). [NT: only /file is tested]
- [ ] `/paper-diff/latexdiff.pdf` (GET): builds the latexdiff PDF on demand (up to 3 min), serves application/pdf, else 500 with the error text. [NT]
- [ ] Hourly refresh loop (dashboard_ctl.sh): `REFRESH_S=3600`; runs `scripts/make_matrix_figure.py`, logs to `logs/dashboard_refresh.log`, pid in `logs/dashboard_refresh.pid`; new derived figures are added as lines in `refresh()`. Commands `start|stop|status|restart|refresh|refresh-loop`. `start` also starts the loop (idempotent: "already running"); `stop` kills server and loop; `status` prints server pid + loop pid, interval and last log line; `restart` = stop, sleep 1, start. Server found by `lsof` on port 8771; log `logs/dashboard.log`. [NT: shell script untested]
- Live check: `scripts/dashboard_ctl.sh status` (do not restart).

## 1. `/` What changed (dashboard_changes.render_changes)

Purpose: one place for what the agents delivered since last look; cards newest first.
Inputs: `docs/dashboard/changes.yaml` (curated cards: date, title, status in done|running|draft|waiting, summary, optional links/numbers/figure id), `docs/findings.md` (pipe table F1..Fn; a finding without a curated card gets an auto-card titled "Fn (from the findings register)"), lead sentences via `results_gallery.load_findings/lead_sentence`, folder anchors to the /results gallery, links to `/file?path=`.
- [ ] Curated cards sorted newest first and rendered with status class (colour bar: done green, running blue, draft yellow, waiting grey; status pill; finding-id chip; summary; numbers line; thumbnails; links). [T curated_cards_sorted_and_rendered]
- [ ] Findings row without a card gets an auto card (class `auto`, reduced opacity), with its figure links. [T finding_without_card_gets_auto_card]
- [ ] Shipped changes.yaml has the seed cards (>=3, "GT2027 abstract accepted", every card has date/title/summary, valid status). [T shipped_changes_yaml_has_the_seed_cards]
- [ ] Missing yaml/findings -> page still renders. [T pages_render_with_nav_and_missing_files]
- Live: 27 cards = 10 curated done + 2 draft + 15 auto "done" (F1..F17 minus curated); newest on top is F17 (2026-12-11).

## 2. `/paper` (dashboard_changes.render_paper)

Purpose: the agent's paper drafts and review, rendered inline.
Inputs: `docs/paper_sections/*.md` (rendered via dashboard_md), `docs/figures/paper/` figure 2 (+ caption, `fig2_files/fig2_caption`), `docs/paper_review_2026-10-25.md`.
- [ ] Each section file shown with its path as header, markdown rendered (headings, lists, tables, code, links, bold/italic, hr). [T markdown_renderer_sample]
- [ ] Absent sections/figure/review give NO card (no "not yet merged" text, no "Figure 2"). [T pages_render_with_nav_and_missing_files]
- Live: 4 section files (00_where_we_are, 02_fuel_comparison_hypotheses, 03_science_insights_synthesis, 04_crn_swirl_injector_proposal).

## 3. `/paper-diff` (paper_diff.py, 1110 lines, the largest module)

Purpose: GitHub-style diff of the live Overleaf paper (read-only clone) against the agent's ideal `main.tex`; the user ticks hunks as reviewed.
Inputs: `papers/2027_TurboExpo_Kayser_Emissions` (git, `origin/main`, fetched at most once per 60 s, NEVER written/pushed), `docs/paper_ideal/main.tex` (+ `references.bib`, `sections/`, `Figures/`, `checks.json`, `% why:` `% src:` `% bib-add:` `% known-undefined:` comment metadata), `docs/paper_draft/addition`, `docs/paper_draft/figures`, `docs/figures/paper`.
- [ ] Meta strip: live commit short hash + date, BASE, ideal file mtime, "ticked N / M", rebase status (conflict markers), link to latexdiff PDF. Live: `Live 78bd591 2026-12-09`, BASE `?`, ideal modified 2026-12-10 22:07, ticked 0 / 28, "no conflict markers".
- [ ] Hunks: blank/whitespace-only differences ignored; hunk id = SHA-1 of ideal-side text (pure deletions: live text with `del:` prefix) so ticks survive line drift; split view >= 1200 px, unified below; word-level diff; section label per hunk; "copy ideal text" buttons; `% why/src/...` lines stripped from the diff and shown as the hunk note; ordering with ticked ones moved/collapsed (filters "open / ticked / all"). [NT: paper_diff has no test in tests/test_dashboard.py; check for other test files before declaring parity]
- [ ] Figures section ("Figures (7)"): per figure live vs ideal status (same | options changed | file changed | ideal only | live only), thumbnails from live git blobs and local sources, copy buttons. [NT]
- [ ] Bibliography section: per-entry cards live vs ideal (new, changed, repeated-key flag, DOI/title matching, cited-key check, `bib-add` reasons), tickable. [NT]
- [ ] Missing paper clone -> message with the `git clone` command (NOT_INIT) instead of a crash. [NT]
- [ ] latexdiff PDF built on demand from the live tree vs the ideal. [NT]
- POST `/paper-diff/check`: JSON `{hunk_id, checked}`; hunk_id must match `^[0-9a-f]{40}$` else 400 `check failed: ...`; effect: rewrites `docs/paper_ideal/checks.json` (hunk_id -> bool) via `paper_diff.set_check`; 200 `{"ok": true}`. Used by the page JS on tick. [NT]
- [ ] Contract: the paper repo is only fetched and read. Parity test: after a full session `git -C papers/2027_... status` and `git log origin/main` unchanged by the dashboard.

## 4. `/decisions` (decisions_page.py)

Purpose: decisions awaiting the user first; decided ones as an archive.
Inputs: `docs/paper_tracking/decisions.md` (found in ROOT, then MAIN_CHECKOUT). Query: `?sort=critical|status|number` (default critical; unknown values fall back to critical).
Format: `## Dn title` blocks; `status/owner/blocks/options/question/recommendation:` field lines (continuation lines extend the field; text after owner or after a blank line is body); body paragraphs with `**Situation.** **Complication.** **Options.** **Recommendation.**` labels; final `## Decided ...` section of `- ` bullets.
- [ ] Header: "N listed, M awaiting your decision", file mtime, link back to /paper-diff, three sort chips with the active one highlighted. [NT]
- [ ] "Awaiting your decision (M)" first; "nothing open" card when 0; decided collapsed in `<details class="grp">` "Decided (N), most recent first", each decision a `<details class="old">` whose summary has the chip + title. [T decisions_labelled_layout_and_ordering]
- [ ] Decided ordered by date in the status line (newest first, D-number tie-break). [T decisions_labelled_layout_and_ordering]
- [ ] Labelled paragraphs render as `<h4>` sub-headed bullet lists (Situation, Complication, Options, Recommendation); Recommendation in the yellow `.rec` box and always last; extra bold labels kept as sections. [T decisions_labelled_layout_and_ordering]
- [ ] Options: one bullet per (A)/(B)/(C) with the letter bold; `Repercussion(s)/Effect(s):` text split onto its own line inside its option; intro text before (A) kept; nested "(B)" inside an option is not split. [T decisions_labelled_layout_and_ordering: 1 `ul.opts`, 3 `<li><b>(`]
- [ ] Decided chip: `decided <date>` badge + a bold "Decided: X" chip with the chosen letter (parsed by 4 patterns incl. `**(B)**`, `option B`, `= B`), plus "Outcome" box from the status text (split into bullets). [T decisions_labelled_layout_and_ordering: "Decided: B", badge `decided 2026-12-10`]
- [ ] Legacy inline-field format (`options:`/`recommendation:`) still renders as Options/Recommendation sections; unlabelled body falls back to dashboard_md (paragraphs, bullet lists). [T decisions_old_formats_still_render]
- [ ] Parser: status word and owner extracted; body text never leaks into owner. [T decisions_parse_gives_status_and_owner_for_d1, decisions_old_formats_still_render]
- [ ] Path-critical flag: `blocks` matches `round|figure|layout|originality` -> amber border + "(path-critical)". [NT]
- [ ] >6 bullets: first 6 shown, "more (n)" `<details>`. [NT directly; T split_bullets_helpers for the splitter]
- [ ] "Decided this week" bullets from the `## Decided` section, in a collapsed group. [NT]
- Live: 32 listed, 0 awaiting, Decided (32) newest D32 "Stage B forks (spec docs/specs/crn_stage_b.md)" 2026-12-11; file mtime 2026-12-11 06:42. (Spec text "D1-D8" is outdated.)

## 5. `/todo` (todo_page.py)

Purpose: task list by owner, with status tiles.
Inputs: `docs/paper_tracking/todo.md` pipe table `| id | owner | status | item | since | source | last |` (last optional; MAIN_CHECKOUT first, then ROOT). Query: `?show=open|all` (default open; `all` expands the Done/dropped group).
- [ ] Header: "N listed, M not done" (closed = done|dropped), todo.md mtime, chips "collapsed / expanded". [NT; header strings only]
- [ ] Per-owner tile strip (owners user, CEO first, then any other owner alphabetically): tiles doing / waiting / open / done / dropped with counts, zero tiles dimmed. [NT]
- [ ] Owner sections "Your input needed (n)" before "CEO / agents (n)"; inside, sub-headlines Doing, Waiting, Open (unknown status words sort into Open). [T todo_badge_qualifier_grouping_and_bullets, todo_rows_grouped_by_owner]
- [ ] Status badge shows the full status text including the qualifier after the colon (`doing: chain running`); badge colour/left bar comes from the word before the colon (open grey, doing yellow, waiting blue, done green, dropped grey strikethrough). [T todo_badge_qualifier_grouping_and_bullets]
- [ ] One card per item: id, first sentence as bold title, remaining sentences as bullets (max 6, rest under "more (n)" `<details>`), case lists like `[295] ...` one bullet each. [T todo_badge_qualifier_grouping_and_bullets]
- [ ] "Latest:" line from the `last` column; footer "since <date> . source <ref>". [T todo_badge_qualifier_grouping_and_bullets]
- [ ] Done + dropped collapsed at bottom in `<details class="closed">` "Done and dropped (n)", grouped by owner; `?show=all` renders it `open`. [T todo_badge_qualifier_grouping_and_bullets]
- [ ] Missing todo.md -> "not found" head, no crash. [NT]
- Live: 91 listed, 20 not done (5+15). Tiles user: 0 doing, 5 waiting, 0 open, 27 done, 0 dropped ("Your input needed (5)", all Waiting, first T42). CEO/agents: 2 doing, 6 waiting, 7 open, 43 done, 1 dropped ("CEO / agents (15)"). 27+43+1 = 71 closed in the collapsed group. todo.md mtime 2026-12-11 10:36.

## 6. `/data` (data_page.py)

Purpose: the test matrix by test day, newest first; shows whether the figure/CSV is stale.
Inputs: `data/processed/cases.csv` (git-ignored, built by `scripts/build_cases.py` from `references/FAA_TestSummary.xlsx`; columns incl. case, test_date, test_name, test_type, config, fuel, has_ftir, simultaneous_lii, is_lii_day, p3_pa, t3_k, phi_total/pilot/main, t_fuel_avg_k, mdot_film_kg_s, ei_nox/co/uhc_g_kg), `docs/figures/data/matrix_phi_vs_tfuel.png` (via `/img`, built by `scripts/make_matrix_figure.py`, rebuilt hourly). Query: `?fuel=<fuel>&type=<test type>` (chips keep the other filter).
- [ ] Summary line: "N cases . M FTIR cases . D test days . fuels: ... . data/processed/cases.csv". [T data_tab_with_and_without_cases_csv: "2 test days", "2 FTIR cases"]
- [ ] Figure card with caption and BOTH timestamps: "figure YYYY-MM-DD HH:MM, cases.csv YYYY-MM-DD HH:MM" ("missing" if absent); if the figure file is absent a "not built yet: run make_matrix_figure.py" card. [NT]
- [ ] Fuel and test-type chip rows ("all" + values), active chip highlighted; a day card is kept when its fuel matches AND it has >=1 row of that type; "no test day matches the filter" when empty. [T data_tab_with_and_without_cases_csv: ?fuel=HEFA, ?type=LII]
- [ ] Day cards newest first; each has date, fuel pill (UNMAPPED highlighted yellow), config list, case count by test type, FTIR count, simultaneous-LII count; a table of FTIR cases only (case, test name, P3 MPa, T3 K, phi total/pilot/main, t_fuel_avg K, mdot_film kg/s, EI NOx/CO/UHC, flags "sim. LII"/"LII day"); missing numbers blank. [T data_tab_with_and_without_cases_csv: ordering, content]
- [ ] No cases.csv -> friendly message naming `build_cases.py`; unreadable/unexpected columns -> "cases.csv unreadable (...)" message. [T data_tab_with_and_without_cases_csv (missing case); unreadable case NT]
- Live: 657 cases, 256 FTIR cases, 39 test days; fuels GS190, HEFA, Jet A, UNMAPPED; test types Cold-Flow, Emissions, Ignition, LII, Mie, PIV, PLIF, Ramp; figure 2026-12-11 10:28, cases.csv 2026-12-08 10:23; newest day 2026-10-22 Jet A, config 8.0, 41 cases (Emissions 35, Ignition 3, Ramp 3), 33 FTIR.

## 7. `/compute` (compute_page.py + compute_control.sh)

Purpose: see and throttle long compute jobs, find the newest result folders.
Inputs: `scripts/compute_control.sh status` (ps scan; PATTERNS = stageb_smoothness_study|zone_no_budget|build_cases|run_crn_cases|run_calibration|run_profiles|run_folds|scan_stage_a|reduce_emissions|run_morris|run_sampler|film_balance_check), `logs/*.log` (6 newest, last 3 non-empty lines each, link to `/file`), result folders `data/processed/{crn_stage_a,emissions,film_balance,morris,calibration}/*` in the main checkout AND in every `.claude/worktrees/*` (12 newest; README first paragraph max 320 chars, `run.json` keys code_hash/git_hash/args/note truncated to 60 chars, up to 3 PNG thumbnails via `/img`, README link via `/file`). Auto-refresh 30 s.
- [ ] State pill: PAUSED (red) if "PAUSED" in status, running (green), idle (grey, "no compute jobs"); job table shows pid, running/PAUSED, process count, elapsed, label. [NT for pill; status text itself exercised by compute_tab test only as page render]
- [ ] Buttons "Pause all" / "Resume all" are HTML forms POSTing `/pause` and `/resume`; both answer 303 -> `/compute`. [NT]
- [ ] Pause = SIGSTOP on every process in each job's tree (memory kept, zero CPU) and SIGTERM on any `caffeinate` child (drops the wake lock so the laptop can sleep); already-stopped jobs skipped; line appended to `$TMPDIR/faa_compute_control.log`. [NT, shell]
- [ ] Resume = SIGCONT on the tree and `nohup caffeinate -i -w <pid>` re-armed; only on jobs in state T. [NT, shell]
- [ ] `auto` mode (shell only): pause on battery, resume on AC, 20 s poll. Not reachable from the page; keep in the script.
- [ ] `control()` whitelists status|pause|resume, 60 s timeout, failure returns text instead of raising. [NT]
- [ ] Note text on the page explains kaysert/crank volume risk for paused jobs. [NT]
- [ ] Empty states: "no logs/*.log", "none yet". [T compute_tab_renders_with_and_without_results]
- [ ] Result card: README first paragraph only ("More." not shown), `code_hash=abc1234` meta, README link `.../2026-12-07_abc1234/README.md`; log name and last lines shown. [T compute_tab_renders_with_and_without_results]
- Live: state running; one job pid 60613, 10 procs, elapsed 35:18, `run_calibration --config configs/calibration_stageb.yaml --out data/processed/calibration/2026-12-11_stageb`; newest result folders 2026-12-11_stageb, 2026-12-10_fa716f4, 2026-12-09_8239eaf, plus worktree agent-ab775d71c73f6650c 2026-12-08_c1fc4e6; first log listed dashboard_refresh.log (12-11 10:28, 8 kB).

## 8. `/results` (results_gallery.py, 412 lines; no tab)

Purpose: figure gallery grouped by finding. Inputs: `docs/findings.md`, PNGs referenced from findings via `/img?path=`. Header chips by topic (all / <topic>), sort select (newest first | by topic), sidebar of findings, "N figures in G groups, built <time> from docs/findings.md"; meta refresh = `--gallery-refresh`.
- [ ] 200 with nav bar (active "results", no tab highlighted). [T pages_render_with_nav_and_missing_files]
- [ ] Topic chips and sort select work (client-side JS); finding groups newest first with status, quotable-figure count, evidence links. [NT]
- Live: 7 figures in 3 groups (F8 2026-12-08_c1fc4e6 with 3 figs, F7 2026-12-08_0f94eda 3, F1 Data 1); topics: 2026-12-08_0f94eda, 2026-12-08_c1fc4e6, Data.
- Library dependency: dashboard_changes imports `load_findings`, `lead_sentence`, `nav_bar`, `STYLE` from results_gallery; the shared scaffold must keep these.

## 9. Shared libraries (dashboard_md.py)

- [ ] Markdown subset: `#`..`####`, paragraphs, `-` and `1.` lists (one nesting level), bold, italic, inline code, fenced code, pipe tables, links, hr; HTML-escaped first. [T markdown_renderer_sample]
- [ ] `split_bullets(text, semicolons)` sentence/semicolon splitter that respects parentheses and abbreviations ("e.g."); `split_options` splits `(A) ... (B) ...` at depth 0. [T split_bullets_helpers]
- [ ] `inline()` used by todo/decisions card text.

## 10. POST endpoints, summary

| Endpoint | Body | Effect | Response |
|---|---|---|---|
| POST /pause | none | `compute_control.sh pause` (SIGSTOP tree, kill caffeinate) | 303 -> /compute |
| POST /resume | none | `compute_control.sh resume` (SIGCONT, caffeinate re-armed) | 303 -> /compute |
| POST /paper-diff/check | JSON {hunk_id (40 hex), checked} | writes docs/paper_ideal/checks.json | 200 {"ok": true} / 400 text |
| any other POST | | | 404 |

GET endpoints beyond the tabs: `/file`, `/img`, `/paper-diff/latexdiff.pdf`, `/results`.
None of the three POSTs has a test: add tests (mock `compute_page.control`; use a tmp ideal_dir for `set_check`) as part of parity.

## 11. Coverage gaps to close before declaring parity

No tests exist for: POST /pause, /resume, /paper-diff/check; /img confinement; /paper-diff page and any paper_diff function (check whether another test file covers it; none of the 16 dashboard tests does); /results content; meta-refresh values; dashboard_ctl.sh; compute_control.sh; todo tiles and header counts; decisions sort chips and path-critical flag; data figure/CSV timestamps; compute state pill. The checklist items marked [NT] are the manual verification list.

## 12. What the FAA dashboard lacks that LNG has (from spec "Dropped for now"; I did not open the LNG tree)

From the FAA spec: (1) Results gallery tab (route exists, tab hidden); (2) Board (science board); (3) `/plot.png` (matplotlib plot route, deliberately removed; test asserts 404); (4) the running strip (`dashboard_running.py`, `watch_fits.py`; `nav_bar` still accepts a `strip` argument but FAA never passes one); (5) the spec claims `compute_control.sh` was dropped, but it was added on 2026-12-07, so only items 1-4 remain missing. The spec's "Open decisions" says the board and compute pages were to come "when results exist"; results now exist (F1..F17, calibration runs), so the Board and running strip are the candidates for the merge. Differences also to reconcile: FAA hardcodes MAIN_CHECKOUT, PAPER_REPO, FIG/RESULT_ROOTS, PATTERNS, REFRESH script name, port 8771 and the "FAA" title; the scaffold should make these configuration.
