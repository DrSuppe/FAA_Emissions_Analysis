"""Dashboard pages (spec docs/specs/dashboard.md): cards, markdown, /file confinement, decisions and todo parsing."""
from __future__ import annotations

import sys
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import dashboard_changes as dc  # noqa: E402
import dashboard_md as md  # noqa: E402
import decisions_page as dp  # noqa: E402
import fit_dashboard as fd  # noqa: E402
import results_gallery as rg  # noqa: E402
import todo_page as tp  # noqa: E402

import pytest  # noqa: E402

FINDINGS = """| # | Date | Finding | Evidence | Status |
|---|---|---|---|---|
| F1 | 2026-10-01 | The first thing we learned is that the model reproduces the fuel effect on CO2. More text. | `docs/results/a/2026-10-01_abc1234/` | **quotable** |
| F2 | 2026-10-02 | The second finding is covered by a curated card and must not get an auto card here. | `docs/results/a/2026-10-02_abc1234/` | provisional |
"""


def _repo(tmp_path: Path) -> Path:
    (tmp_path / "docs/results/a/2026-10-01_abc1234").mkdir(parents=True)
    (tmp_path / "docs/results/a/2026-10-01_abc1234/p.png").write_bytes(b"\x89PNG")
    (tmp_path / "docs/results/a/2026-10-02_abc1234").mkdir(parents=True)
    (tmp_path / "docs/findings.md").write_text(FINDINGS, encoding="utf-8")
    (tmp_path / "docs/dashboard").mkdir(parents=True)
    (tmp_path / "docs/dashboard/changes.yaml").write_text("""
- {date: 2026-10-03, time: "09:00", title: Older card, summary: s1, status: done}
- {date: 2026-10-05, time: "08:00", title: Newer card, summary: s2, status: running, finding: F2,
   numbers: ["a: 1"], table: {columns: [x, y], rows: [[1, 2]]},
   links: [{label: pic, path: docs/results/a/2026-10-01_abc1234/p.png}, {label: gone, path: docs/nope.png}]}
""", encoding="utf-8")
    return tmp_path


def test_curated_cards_sorted_and_rendered(tmp_path):
    root = _repo(tmp_path)
    cards = dc.all_cards(root)
    titles = [c["title"] for c in cards]
    assert titles.index("Newer card") < titles.index("Older card")
    html_ = dc.render_card(next(c for c in cards if c["title"] == "Newer card"), root, {})
    assert "running" in html_ and "<table" in html_ and "a: 1" in html_
    assert "/img?path=docs/results/a/2026-10-01_abc1234/p.png" in html_      # PNG -> thumbnail
    assert "gone: not yet merged" in html_                                    # missing file does not fail


def test_finding_without_card_gets_auto_card(tmp_path):
    root = _repo(tmp_path)
    auto = [c for c in dc.all_cards(root) if c.get("auto")]
    assert [c["finding"] for c in auto] == ["F1"]                             # F2 is named by a curated card
    assert "reproduces the fuel effect" in auto[0]["summary"]
    assert any("p.png" in lk["path"] for lk in auto[0]["links"])
    assert "F1" in dc.render_changes(root)


def test_shipped_changes_yaml_has_the_seed_cards():
    cards = dc.load_curated(REPO)
    assert len(cards) >= 3
    assert "GT2027 abstract accepted" in {c["title"] for c in cards}
    assert all(c["status"] in dc.STATUSES for c in cards)
    assert all(c.get("date") and c.get("title") and c.get("summary") for c in cards)


def test_nav_bar_has_exactly_the_seven_tabs():
    bar = rg.nav_bar("changes")
    for label in ("What changed", "Paper", "Paper diff", "Decisions", "ToDo", "Data", "Compute"):
        assert f">{label}</a>" in bar
    assert bar.count("<a ") == 7 and "FAA" in bar


def test_markdown_renderer_sample():
    src = """# Title

Some **bold**, *ital*, `a<b` and [link](http://x.y) with <script>.

- one
  - nested
- two

1. first
2. second

| a | b |
|---|---|
| 1 | 2 |

```
code <x>
```

---
"""
    h = md.render(src)
    assert "<h1>Title</h1>" in h and "<strong>bold</strong>" in h and "<em>ital</em>" in h
    assert "<code>a&lt;b</code>" in h and '<a href="http://x.y">link</a>' in h
    assert "<script>" not in h and "&lt;script&gt;" in h
    assert "<ul><li>one<ul><li>nested</li></ul></li><li>two</li></ul>" in h
    assert "<ol><li>first</li><li>second</li></ol>" in h
    assert "<table><tr><th>a</th><th>b</th></tr><tr><td>1</td><td>2</td></tr></table>" in h
    assert "<pre><code>code &lt;x&gt;</code></pre>" in h and "<hr>" in h


@pytest.fixture()
def server(tmp_path, monkeypatch):
    root = _repo(tmp_path)
    (root / "docs/notes.md").write_text("# Hello\n", encoding="utf-8")
    (root / "docs/data.csv").write_text("a,b\n1,2\n", encoding="utf-8")
    (root / "docs/secret.py").write_text("x = 1\n", encoding="utf-8")
    outside = tmp_path.parent / "outside_secret.json"
    outside.write_text("{}", encoding="utf-8")
    (root / "docs/link.json").symlink_to(outside)
    monkeypatch.setattr(fd, "ROOT", root)
    fd.Handler.cfg = {"gallery_refresh": 0}
    srv = ThreadingHTTPServer(("127.0.0.1", 0), fd.Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{srv.server_address[1]}"
    srv.shutdown()


def _get(url):
    try:
        with urllib.request.urlopen(url) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, ""


def test_file_route_confinement_and_suffixes(server):
    assert _get(server + "/file?path=docs/notes.md")[0] == 200
    assert "<h1>Hello</h1>" in _get(server + "/file?path=docs/notes.md")[1]
    assert _get(server + "/file?path=docs/data.csv") == (200, "a,b\n1,2\n")
    for bad in ("docs/secret.py", "../outside_secret.json", "/etc/hosts", "docs/link.json", "docs/missing.md", "", "docs/%00.md"):
        assert _get(server + "/file?path=" + bad)[0] == 404, bad


def test_removed_routes_are_gone(server):
    for path in ("/board", "/plot.png"):
        assert _get(server + path)[0] == 404, path


def test_pages_render_with_nav_and_missing_files(server):
    for path in ("/", "/results", "/paper"):
        code, body = _get(server + path)
        assert code == 200, path
        assert "What changed" in body and "ToDo" in body and "FAA" in body
    body = _get(server + "/paper")[1]                                          # no sections in the temp repo:
    assert "not yet merged" not in body and "Figure 2" not in body             # absent files give no card


def test_decisions_parse_gives_status_and_owner_for_d1():
    decisions, _ = dp.parse((REPO / dp.REL).read_text(encoding="utf-8"))
    d1 = next(d for d in decisions if d["title"].startswith("D1 "))
    assert d1["status"] in ("open","proposed","decided","revised") and d1["owner"] == "user"
    assert len(decisions) >= 8


def test_todo_rows_grouped_by_owner():
    rows = tp.parse((REPO / tp.REL).read_text(encoding="utf-8"))
    assert any(r["id"] == "T1" and r["owner"] == "user" for r in rows)
    assert {r["owner"] for r in rows} <= set(tp.OWNERS)
    body = tp.render_body("| id | owner | status | item | since | source |\n|---|---|---|---|---|---|\n"
                          "| T1 | user | open | a | 2026-11-17 | x |\n| T2 | CEO | open | b | 2026-11-17 | y |\n")
    assert body.index("T1") < body.index("T2")                                 # user group first


def test_data_tab_with_and_without_cases_csv(server, tmp_path):
    code, body = _get(server + "/data")                                        # temp repo has no data/processed/cases.csv
    assert code == 200 and "build_cases.py" in body and "Data</a>" in body
    csv_dir = tmp_path / "data/processed"
    csv_dir.mkdir(parents=True)
    (csv_dir / "cases.csv").write_text(
        "case,test_date,test_name,test_type,config,fuel,has_ftir,simultaneous_lii,is_lii_day,p3_pa,t3_k,phi_total,phi_pilot,phi_main,"
        "t_fuel_avg_k,mdot_film_kg_s,ei_nox_g_kg,ei_co_g_kg,ei_uhc_g_kg\n"
        "1,2026-10-15,FAA_20261015_Test004,Emissions,8,HEFA,True,False,True,1000000,800,0.3,0.5,0.2,400,0.1,10.5,5.5,0.1\n"
        "2,2026-10-15,FAA_20261015_Test001,LII,8,HEFA,False,False,True,,,,,,,,,,\n"
        "3,2025-10-07,FAA_20251007_Test001,Emissions,2,UNMAPPED,True,False,False,,,,,,,,,,\n", encoding="utf-8")
    code, body = _get(server + "/data")
    assert code == 200 and "FAA_20261015_Test004" in body and "2 test days" in body and "2 FTIR cases" in body
    assert body.index("2026-10-15") < body.index("2025-10-07")                  # newest first
    body = _get(server + "/data?fuel=HEFA")[1]
    assert "2026-10-15" in body and "FAA_20251007_Test001" not in body
    assert "FAA_20261015_Test004" in _get(server + "/data?type=LII")[1]


def test_compute_tab_renders_with_and_without_results(server, tmp_path):
    code, body = _get(server + "/compute")
    assert code == 200 and "Compute control" in body and "none yet" in body and "no logs/*.log" in body
    root = fd.ROOT
    (root / "logs").mkdir(exist_ok=True)
    (root / "logs/job.log").write_text("line one\nline two\n", encoding="utf-8")
    run = root / "data/processed/crn_stage_a/2026-12-07_abc1234"
    run.mkdir(parents=True)
    (run / "README.md").write_text("# Run\n\nFirst paragraph of the reading.\n\nMore.\n", encoding="utf-8")
    (run / "run.json").write_text('{"code_hash": "abc1234", "args": {"S0": 0.2}}', encoding="utf-8")
    code, body = _get(server + "/compute")
    assert code == 200 and "job.log" in body and "line two" in body
    assert "First paragraph of the reading." in body and "code_hash=abc1234" in body and "More." not in body
    assert "2026-12-07_abc1234/README.md" in body


_TODO_MD = ("| id | owner | status | item | since | source | last |\n|---|---|---|---|---|---|---|\n"
            "| T1 | CEO | doing: chain running | Re-fit the model. First step; second step; third; fourth; fifth; sixth; seventh; eighth. "
            "Ninth sentence. | 2026-12-10 | D27 | eval 97 |\n"
            "| T2 | user | waiting: user | Decide per case: [295] GS190, config 5. [297] GS190, config 5. | 2026-12-09 | T63 |  |\n"
            "| T3 | user | open | A plain open item. | 2026-12-09 | x |  |\n"
            "| T4 | CEO | done | Finished thing. | 2026-12-01 | x |  |\n")


def test_todo_badge_qualifier_grouping_and_bullets():
    body = tp.render_body(_TODO_MD)
    assert 'class="badge st-doing">doing: chain running</span>' in body        # qualifier kept on the badge
    assert body.index("Your input needed") < body.index("CEO / agents")        # user section first
    ceo = body[body.index("<h2>CEO / agents"):]
    assert ceo.index("Doing (1)") < ceo.index("Done and dropped")               # doing group, closed group last
    assert "<b class=\"ttl\">Re-fit the model.</b>" in body                     # first sentence is the bold title
    assert body.count("<li>") >= 8 and "more (" in body                          # long item: bullets, overflow behind <details>
    assert body.count("<li>[29") == 2                                            # case list: one bullet each
    assert '<details class="closed">' in body and "Finished thing" in body      # done is collapsed, not dropped
    assert '<b>Latest:</b> eval 97' in body and "T3" in body
    assert tp.render_body(_TODO_MD, show="all").count("<details class=\"closed\" open>") == 1


_DEC_MD = ("# Decisions\n\n## D28 New layout\nstatus: open\nowner: user\n\n**Situation.** First fact. Second fact.\n\n"
           "**Complication.** A problem. Another one.\n\n"
           "**Options.** (A) Keep it. Repercussion: cheap. (B) Change it (a bit). Repercussion: one night. (C) (B) plus more.\n\n"
           "**Recommendation.** (B) now. Decision requested: B, A, or C.\n\n"
           "## D27 Decided one\nstatus: decided 2026-12-10: **(B)** widen the range; then re-fit.\nowner: user\n\n"
           "**Situation.** Old fact.\n\n**Options.** (A) No. (B) Yes.\n\n"
           "## D1 Old format\nstatus: decided 2026-12-07: COMRAD\nowner: user\nblocks: model\n"
           "options: (a) pilot and main. (b) keep the June point.\nrecommendation: (a); confirm the probe.\n\n"
           "## D2 Free text\nstatus: decided 2026-12-08 (user)\nowner: user\nSome plain paragraph.\n\n- item one\n- item two\n")


def test_decisions_labelled_layout_and_ordering():
    body = dp.render_body(_DEC_MD)
    for head in ("Situation", "Complication", "Options", "Recommendation"):
        assert f"<h4>{head}</h4>" in body
    d28 = body[body.index("D28 New layout"):body.index("Decided (")]
    assert d28.count('<ul class="opts"><li>') == 1 and d28.count("<li><b>(") == 3  # one bullet per option
    assert "<b>Repercussion:</b> one night" in d28 and "(C)</b> (B) plus more" in d28
    assert body.index("Awaiting your decision") < body.index("D28 New layout") < body.index("Decided (")
    assert body.index("D27 Decided one") < body.index("D1 Old format")           # decided: most recent first
    assert "Decided: B" in body and 'class="badge st-decided">decided 2026-12-10' in body
    assert '<details class="grp">' in body and '<details class="old">' in body    # decided ones collapsed


def test_decisions_old_formats_still_render():
    body = dp.render_body(_DEC_MD)
    old = body[body.index("D1 Old format"):]
    assert "<h4>Options</h4>" in old and "<b>(b)</b> keep the June point" in old   # inline-field layout gets option bullets
    assert "<h4>Recommendation</h4>" in old
    free = body[body.index("D2 Free text"):]
    assert "Some plain paragraph." in free and "<li>item one</li>" in free         # unlabelled body goes through dashboard_md
    decisions, _ = dp.parse(_DEC_MD)
    assert [d["owner"] for d in decisions] == ["user"] * 4                         # body text never leaks into owner


def test_split_bullets_helpers():
    assert md.split_bullets("One thing (e.g. this. That). Two; three.") == ["One thing (e.g. this. That).", "Two", "three."]
    assert md.split_options("Pick: (A) x (B) y")[1] == [("A", "x"), ("B", "y")]
