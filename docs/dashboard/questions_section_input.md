# FAA input for the dashboard "questions" section (T178, 2026-12-16)

Status of the scaffold (research-dashboard, read only): commit 9f0bc13 on main already ships `[questions] path`, a `/questions` page,
`[[navigation.groups]]` and `[navigation.purposes]`. Its direction is user -> coordinator (the user asks, an agent answers in the file).
FAA's need is the opposite: coordinator -> user (agents ask, the user answers). The two are different flows; see "Gap" below.

## 1. How FAA uses the todo table today
- `docs/paper_tracking/todo.md`: pipe table `id | owner | status | item | since | source | last`. Owners `user`, `CEO` (`[owners]` titles: "Your input needed" / "CEO / agents").
- Status is one controlled word plus optional qualifier (`waiting: user`, `waiting: T64`, `doing: fit running`); `last` is one line, history in `todo_log.md`.
- The ToDo tab already lanes by owner then status, so the owner=user lane IS today's question list. Currently 2 rows `user | waiting: user` (T119, T167).
- Decisions live in `docs/paper_tracking/decisions.md` as `## D<n> title` blocks with `status:` lines (`decided <date>: ...`); findings in `docs/findings.md` (F rows).

## 2. Fields a questions section needs from FAA
| field | FAA source today |
|---|---|
| id | todo `id` (T-row) |
| question text | todo `item` (full ask, often with numbered checks) |
| state | `status`: `waiting: user` = open; `done` = answered; `dropped` |
| since | todo `since` |
| answer | todo `last` (one line) plus `todo_log.md` entry; longer answers in the D-row |
| fed decision / finding | todo `source` (D<n>, F<n>, `verifier`, `abstract claims 1`) |
| link to D-row | `source` when it starts with D; scaffold should link `D<n>` to `/decisions#D<n>` |
Missing today: an explicit answered date (derive from the todo_log line or add `answered:`), and a separate `answer` field longer than 140 chars.

## 3. Mapping, no re-entry
A view filtered on `owner == user` and `status` starting with `waiting` gives the open list from the existing rows. Answered = `owner == user` and `status == done`
(T1 is one). Nothing is copied. Optional dedicated file `docs/paper_tracking/questions.md` only if the scaffold wants free-text answers; then the
scaffold's own format (`### Q<n> (date)`, `status: open|answered`, `answer:`) applies and FAA would use it for ad-hoc user questions to the CSO, not for agent asks.

## 4. Gap and proposed stanza
Scaffold gap: `/questions` reads only its own markdown file; it cannot filter the todo register. Two options for the owner:
(a) add `[questions] source = "todo"` with `owner = "user"`, `status_prefix = "waiting"` (preferred: single source of truth, no re-entry);
(b) FAA uses the file only (agents write `### Q<n>` entries there, user answers by editing): works today but duplicates the T-rows.
Config that works TODAY (option b, file path only):
```toml
[questions]
path = "docs/paper_tracking/questions.md"
```
Proposed after the owner adds the todo-backed mode (key names are a suggestion, not implemented):
```toml
[questions]
path = "docs/paper_tracking/questions.md"   # optional free-text ad-hoc questions
from_todo = { owner = "user", open_status_prefix = "waiting", answered_status = ["done"], link_source_to_decisions = true }
```
Navigation (implemented; routes are the scaffold's: /todo /decisions /findings /reviews /future-testing /compute /data /questions, home / "What changed"):
```toml
[[navigation.groups]]
label = "Work"
purpose = "What is open, who owes what, and what was decided"
pages = ["/todo", "/questions", "/decisions", "/findings"]
[[navigation.groups]]
label = "Paper"
purpose = "Draft, reviews and planned measurements"
pages = ["/paper", "/paper-diff", "/reviews", "/future-testing"]
[[navigation.groups]]
label = "Run"
purpose = "Data, compute and fits"
pages = ["/data", "/compute", "/fits", "/results"]
```
Digest tab: not a route in the scaffold, `[digest] path` feeds the home-page "For you" block, which already links the open-question count.

## 5. Consolidation points FAA cares about
1. Questions and the owner=user ToDo lane must not diverge: one source (the todo table), questions page a filtered view, badge = count of `waiting: user`.
2. Every question row shows its D/F link both ways (D-row `question:` field lists the T-row that asks it).
3. Answering must stay a one-line edit (status to `done`, `last` replaced, old line to todo_log.md), per the status discipline; no second place to update.
4. Grouping must keep all URLs and the existing exact-status dashboard match; Compute, Data, Fits stay reachable and the nav badge for compute pill is unchanged.
