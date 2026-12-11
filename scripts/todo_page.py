# Ported from the LNG project dashboard, feat/gui-iteration @ e19d975, 2026-11-17
"""ToDo page: renders docs/paper_tracking/todo.md (table: id, owner, status, item, since, source) grouped by owner.

Library plus CLI:  python scripts/todo_page.py --out todo.html [--md path] [--show open|all]
Status open | doing | waiting | done | dropped owners user | CEO (user first). Done and dropped sit collapsed at the bottom (?show=all expands them).
"""
from __future__ import annotations

import argparse
import html
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dashboard_md as md  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
MAIN_CHECKOUT = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
REL = Path("docs/paper_tracking/todo.md")
COLS = ("id", "owner", "status", "item", "since", "source", "last")  # last: one-line current state (optional column)
OWNERS = ("user", "CEO")
BADGES = {"open": "st-open", "doing": "st-doing", "waiting": "st-waiting", "done": "st-decided", "dropped": "st-dropped"}
CLOSED = ("done", "dropped")  # hidden in the default view and not counted as "not done"


def parse(md: str) -> list[dict]:
    """Rows of the markdown table in file order; header and separator lines are skipped."""
    rows = []
    for line in md.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if len(cells) < len(COLS) - 1 or cells[0].lower() == "id" or set(cells[0]) <= set("-: "):
            continue
        d = dict(zip(COLS, cells + [""] * (len(COLS) - len(cells))))
        d["status"] = d["status"].strip()
        d["kind"] = d["status"].split(":", 1)[0].strip().lower()  # controlled word; an optional qualifier follows a colon ("doing: fit running")
        rows.append(d)
    return rows


CSS = """
.tp{--card:#fff;--line:#d0d7de;--mute:#57606a;--link:#0969da;font-family:-apple-system,Segoe UI,sans-serif;font-size:13.5px;max-width:1500px}
.tp .head{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 16px;margin:0 0 12px;line-height:1.6}
.tp .strip{display:flex;flex-wrap:wrap;gap:6px 14px;align-items:center;margin:0 0 6px}
.tp .strip .who{font-weight:600;min-width:130px}
.tp .tile{display:inline-block;min-width:74px;text-align:center;border:1px solid;border-radius:8px;padding:3px 10px;font-size:12px}
.tp .tile b{display:block;font-size:17px;line-height:1.2}
.tp .tile.zero{opacity:.45}
.tp h2{margin:22px 0 4px;font-size:18px;border-bottom:2px solid var(--line);padding-bottom:3px}
.tp h3{margin:14px 0 6px;font-size:14px;text-transform:uppercase;letter-spacing:.04em;color:var(--mute)}
.tp .card{background:var(--card);border:1px solid var(--line);border-left-width:5px;border-radius:8px;padding:7px 14px;margin:0 0 8px;line-height:1.5;max-width:1100px}
.tp .card.k-open{border-left-color:#afb8c1}.tp .card.k-doing{border-left-color:#d4a72c}.tp .card.k-waiting{border-left-color:#54aeff}
.tp .card.k-done{border-left-color:#4ac26b}.tp .card.k-dropped{border-left-color:#d0d7de}
.tp .card .top{margin:0 0 2px}
.tp .card .ttl{font-size:14px}
.tp .card .tid{color:var(--mute);font-family:ui-monospace,Menlo,monospace;font-size:12px;margin-right:6px}
.tp .card ul{margin:3px 0 3px 18px;padding:0}.tp .card li{margin:1px 0}
.tp .card details summary{cursor:pointer;color:var(--link);font-size:12px;margin:2px 0}
.tp .latest{color:var(--mute);border-top:1px dashed var(--line);margin-top:4px;padding-top:3px;font-size:12.5px}
.tp .foot{color:var(--mute);font-size:11.5px;margin-top:3px}
.tp .badge{display:inline-block;border-radius:12px;padding:1px 10px;font-size:12px;margin-right:8px;border:1px solid}
.tp .st-open{background:#eaeef2;color:#424a53;border-color:#afb8c1}
.tp .st-doing{background:#fff8c5;color:#7d4e00;border-color:#d4a72c}
.tp .st-waiting{background:#ddf4ff;color:#0a3069;border-color:#54aeff}
.tp .st-dropped{background:#f6f8fa;color:#8c959f;border-color:#d0d7de;text-decoration:line-through}
.tp .st-decided{background:#dafbe1;color:#116329;border-color:#4ac26b}
.tp .meta{color:var(--mute);font-size:12px}
.tp details.closed{margin-top:22px}.tp details.closed>summary{cursor:pointer;font-size:15px;font-weight:600}
.tp .sort a{margin-left:8px;padding:1px 8px;border:1px solid var(--line);border-radius:10px;text-decoration:none;color:var(--link)}
.tp .sort a.on{background:var(--link);color:#fff;border-color:var(--link)}
"""

GROUPS = (("doing", "Doing"), ("waiting", "Waiting"), ("open", "Open"))
TITLES = {"user": "Your input needed", "CEO": "CEO / agents"}
MAX_BULLETS = 6


def _card(r: dict) -> str:
    """One compact card: badge + id + first sentence as title, the rest as bullets, Latest line, since/source footer."""
    e = html.escape
    pieces = md.split_bullets(r["item"]) or [r["item"]]
    title, rest = pieces[0], pieces[1:]
    lis = [f"<li>{md.inline(b)}</li>" for b in rest]
    body = ""
    if lis:
        body = "<ul>" + "".join(lis[:MAX_BULLETS]) + "</ul>"
        if len(lis) > MAX_BULLETS:
            body += f'<details><summary>more ({len(lis) - MAX_BULLETS})</summary><ul>{"".join(lis[MAX_BULLETS:])}</ul></details>'
    kind = r["kind"] if r["kind"] in BADGES else "open"
    return (f'<div class="card k-{kind}"><div class="top"><span class="badge {BADGES.get(r["kind"], "st-open")}">{e(r["status"])}</span>'
            f'<span class="tid">{e(r["id"])}</span><b class="ttl">{md.inline(title)}</b></div>{body}'
            + (f'<div class="latest"><b>Latest:</b> {md.inline(r["last"])}</div>' if r.get("last") else "")
            + f'<div class="foot">since {e(r["since"])} &middot; source {e(r["source"])}</div></div>')


def _tiles(rows: list[dict], owner: str) -> str:
    """Summary strip for one owner: a coloured tile per status with its count."""
    mine = [r for r in rows if r["owner"] == owner]
    if not mine:
        return ""
    tiles = "".join(
        f'<span class="tile {BADGES[k]}{" zero" if not n else ""}"><b>{n}</b>{k}</span>'
        for k in ("doing", "waiting", "open", "done", "dropped") for n in [sum(r["kind"] == k for r in mine)])
    return f'<div class="strip"><span class="who">{html.escape(TITLES.get(owner, owner))}</span>{tiles}</div>'


def render_body(md_text: str, mtime: float | None = None, show: str = "open") -> str:
    rows = parse(md_text)
    show = show if show in ("open", "all") else "open"
    e = html.escape
    stamp = datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M") if mtime else "unknown"
    n_open = sum(r["kind"] not in CLOSED for r in rows)
    owners = list(OWNERS) + sorted({r["owner"] for r in rows} - set(OWNERS))
    strips = "".join(_tiles(rows, o) for o in owners)
    head = (f'<div class="head"><b>ToDo</b> &middot; {len(rows)} listed, {n_open} not done &middot; '
            f'<code>todo.md</code> modified {stamp}<span class="sort"> &middot; done/dropped:' + "".join(
                f'<a class="{"on" if m == show else ""}" href="/todo?show={m}">{lab}</a>'
                for m, lab in (("open", "collapsed"), ("all", "expanded"))) + f'</span><div style="margin-top:6px">{strips}</div></div>')
    out = []
    for o in owners:
        live = [r for r in rows if r["owner"] == o and r["kind"] not in CLOSED]
        if not live:
            continue
        out.append(f"<h2>{e(TITLES.get(o, o))} ({len(live)})</h2>")
        for kind, label in GROUPS:
            grp = [r for r in live if r["kind"] == kind]
            if kind == "open":
                grp += [r for r in live if r["kind"] not in dict(GROUPS)]  # unknown status words sort with open
            if grp:
                out.append(f"<h3>{label} ({len(grp)})</h3>" + "".join(_card(r) for r in grp))
    closed = [r for r in rows if r["kind"] in CLOSED]
    if closed:
        inner = "".join(f"<h3>{e(TITLES.get(o, o))}</h3>" + "".join(_card(r) for r in closed if r["owner"] == o)
                        for o in owners if any(r["owner"] == o for r in closed))
        out.append(f'<details class="closed"{" open" if show == "all" else ""}><summary>Done and dropped ({len(closed)})</summary>{inner}</details>')
    if not rows:
        out.append('<div class="card">nothing to show</div>')
    return f'<style>{CSS}</style><div class="tp">{head}{"".join(out)}</div>'


def render(md_text: str, mtime: float | None = None, show: str = "open") -> str:
    return ('<!doctype html><html><head><meta charset="utf-8"><title>ToDo</title></head>'
            f'<body style="background:#f6f8fa;margin:16px">{render_body(md_text, mtime, show)}</body></html>')


def find_md() -> Path:
    for base in (MAIN_CHECKOUT, ROOT):  # main checkout first: it holds the live file
        if (base / REL).exists():
            return base / REL
    return ROOT / REL


def page_body(show: str = "open") -> str:
    p = find_md()
    if not p.exists():
        return f'<div class="tp"><div class="head">{html.escape(str(REL))} not found</div></div>'
    return render_body(p.read_text(encoding="utf-8"), p.stat().st_mtime, show)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", required=True)
    ap.add_argument("--md", default=None)
    ap.add_argument("--show", default="open")
    a = ap.parse_args(argv)
    p = Path(a.md) if a.md else find_md()
    Path(a.out).write_text(render(p.read_text(encoding="utf-8"), p.stat().st_mtime, a.show), encoding="utf-8")
    print(f"wrote {a.out} from {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
