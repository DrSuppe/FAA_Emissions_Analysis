# Ported from the LNG project dashboard, feat/gui-iteration @ e19d975, 2026-11-17
"""Decisions page: renders docs/paper_tracking/decisions.md as one card per decision (open first, decided collapsed).

Library plus CLI:  python scripts/decisions_page.py --out decisions.html [--md path]
Format: `## Dn Title` blocks of `key: value` lines (status, owner, blocks, options, question, recommendation); after a
blank line, paragraphs that start with a bold label (**Situation.** **Complication.** **Options.** **Recommendation.**)
are rendered as sub-headed bullet lists, options one bullet per inline (A)/(B)/(C).  A final `## Decided ...` section
of `- ` bullets is listed at the end.  Parser rules: a line `key: value` with a known key starts a field, any other
non-empty line continues the previous field, text after a blank line is body; text before the first `##` is ignored.
Decisions without labels render their body through dashboard_md (markdown).
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dashboard_md as md  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
MAIN_CHECKOUT = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
REL = Path("docs/paper_tracking/decisions.md")
KEYS = ("status", "owner", "blocks", "options", "question", "recommendation")
CRITICAL = re.compile(r"round|figure|layout|originality", re.I)
BADGES = {"open": "st-open", "proposed": "st-proposed", "decided": "st-decided"}
SECTIONS = ("Situation", "Complication", "Options", "Recommendation")
MAX_BULLETS = 6

_H2 = re.compile(r"^##\s+(.*?)\s*$", re.M)
_FIELD = re.compile(r"^(%s):\s*(.*)$" % "|".join(KEYS), re.I)
_LABEL = re.compile(r"^\*\*([A-Z][\w /-]*?)\.?\*\*\.?\s*(.*)$", re.S)
_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
_REP = re.compile(r"\b(Repercussions?|Effects?)\b:?\s*")


def parse(md_text: str) -> tuple[list[dict], list[str]]:
    """-> (decisions in file order, decided bullets).  Each decision: title, the KEYS as strings ('' if absent),
    status_text (the whole status line) and body (blank-line separated paragraphs after the field lines)."""
    parts = _H2.split(md_text)  # [preamble, title1, body1, title2, body2, ...]
    decisions: list[dict] = []
    decided: list[str] = []
    for title, body in zip(parts[1::2], parts[2::2]):
        if title.lower().startswith("decided"):
            decided += [m.group(1).strip() for m in re.finditer(r"^\s*[-*]\s+(.*\S)\s*$", body, re.M)]
            continue
        d = {k: "" for k in KEYS}
        d["title"] = title
        d["body"] = []
        cur, blank, para = None, False, []
        for line in body.splitlines():
            s = line.strip()
            m = _FIELD.match(s) if not (para or (blank and cur is None)) else None
            if m:
                cur, blank = m.group(1).lower(), False
                d[cur] = m.group(2).strip()
            elif not s:
                if para:
                    d["body"].append("\n".join(para))
                    para = []
                blank = blank or cur is not None
            elif blank or para or cur in (None, "owner"):  # text right after owner: is body, not owner
                para.append(s)
            else:
                d[cur] += " " + s
        if para:
            d["body"].append("\n".join(para))
        d["status_text"] = d["status"]
        d["status"] = d["status"].lower().split()[0] if d["status"] else "open"
        decisions.append(d)
    return decisions, decided


def is_critical(d: dict) -> bool:
    return bool(CRITICAL.search(d["blocks"]))


def number(d: dict) -> float:
    """D-number from the title ('D35.2 ...' -> 35.2); titles without one sort last."""
    m = re.match(r"D(\d+)(?:\.(\d+))?", d["title"])
    return float(f"{m.group(1)}.{(m.group(2) or '0').zfill(3)}") if m else float("inf")


def ordered(decisions: list[dict], mode: str = "critical") -> list[dict]:
    """mode 'critical': path-critical first, file order within (the default since 2026-11-11);
    'status': open before proposed before decided, number within; 'number': ascending D-number.
    Sorts are stable, so file order holds for ties."""
    if mode == "number":
        return sorted(decisions, key=number)
    if mode == "status":
        rank = {"open": 0, "proposed": 1, "decided": 2}
        return sorted(decisions, key=lambda d: (rank.get(d["status"], 0), number(d)))
    return sorted(decisions, key=lambda d: not is_critical(d))


def decided_info(d: dict) -> tuple[str, str, str]:
    """-> (date, chosen option letter or '', outcome text) from a status line like
    'decided 2026-12-10: **(B)** re-parameterised fit ...' or 'decided 2026-12-07 (user): (a)'."""
    t = d["status_text"].strip()
    m = _DATE.search(t)
    date = m.group(0) if m else ""
    rest = t[m.end():] if m else t.split(None, 1)[1] if len(t.split(None, 1)) > 1 else ""
    rest = re.sub(r"^\s*\([^)]*\)\s*", "", rest).lstrip(" :").strip()
    letter = ""
    for pat in (r"^\W{0,4}\(?([A-Ca-c])\)?\W{0,4}(?=[\s,.;:)]|$)", r"\*\*\(([A-Za-z])\)\*\*", r"\boption ([A-Ca-c])\b", r"=\s*([A-C])\b"):
        mm = re.search(pat, rest)
        if mm:
            letter = mm.group(1).upper()
            break
    return date, letter, rest


def _date_key(d: dict) -> str:
    m = _DATE.search(d["status_text"])
    return m.group(0) if m else ""


CSS = """
.dp{--card:#fff;--line:#d0d7de;--mute:#57606a;--link:#0969da;font-family:-apple-system,Segoe UI,sans-serif;font-size:13.5px;max-width:1500px}
.dp .head{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 16px;margin:0 0 12px;line-height:1.6}
.dp h2{margin:22px 0 6px;font-size:18px;border-bottom:2px solid var(--line);padding-bottom:3px}
.dp .card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 16px;margin:0 0 10px;line-height:1.55;max-width:1100px}
.dp .card.crit{border-left:5px solid #bf8700}
.dp .card.k-open,.dp .card.k-proposed{border-left:5px solid #d4a72c}
.dp .card.k-decided{border-left:5px solid #4ac26b}
.dp h3{margin:0 0 4px;font-size:15px}
.dp h4{margin:10px 0 2px;font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:var(--mute);border-bottom:1px solid var(--line)}
.dp .badge{display:inline-block;border-radius:12px;padding:1px 10px;font-size:12px;margin-right:8px;border:1px solid}
.dp .st-open{background:#eaeef2;color:#424a53;border-color:#afb8c1}
.dp .st-proposed{background:#fff8c5;color:#7d4e00;border-color:#d4a72c}
.dp .st-decided{background:#dafbe1;color:#116329;border-color:#4ac26b}
.dp .chosen{display:inline-block;font-weight:700;background:#116329;color:#fff;border-radius:6px;padding:0 9px;margin-right:8px;font-size:13px}
.dp .outcome{background:#f0fbf3;border:1px solid #4ac26b;border-radius:6px;padding:4px 10px;margin:6px 0}
.dp .meta{color:var(--mute);margin:2px 0;font-size:12.5px}
.dp .rec{background:#fff8c5;border:1px solid #d4a72c;border-radius:6px;padding:4px 12px;margin:10px 0 0;color:#3d2e00}
.dp .rec h4{border-color:#d4a72c;color:#7d4e00;margin-top:2px}
.dp ul{margin:3px 0 3px 18px;padding:0}.dp li{margin:2px 0}
.dp ul.opts{list-style:none;margin-left:2px}
.dp ul.opts li{border:1px solid var(--line);border-radius:6px;padding:3px 10px;margin:4px 0}
.dp ul.opts .rep{color:var(--mute);margin-top:1px}
.dp ul.opts .rep b{font-weight:600}
.dp details>summary{cursor:pointer}
.dp details.old{margin:0 0 8px;max-width:1100px}
.dp details.old>summary{font-size:14px;padding:4px 0}
.dp details.old>.card{margin-top:4px}
.dp details.grp>summary{font-size:15px;font-weight:600;margin:18px 0 6px}
.dp .more>summary{color:var(--link);font-size:12px}
.dp .sort a{margin-left:8px;padding:1px 8px;border:1px solid var(--line);border-radius:10px;text-decoration:none;color:var(--link)}
.dp .sort a.on{background:var(--link);color:#fff;border-color:var(--link)}
"""


def _bullets(pieces: list[str], cls: str = "") -> str:
    """<ul> of inline-rendered pieces; beyond MAX_BULLETS the rest goes behind a 'more' <details>."""
    if not pieces:
        return ""
    li = [f"<li>{md.inline(p)}</li>" for p in pieces]
    out = f'<ul{f" class={cls}" if cls else ""}>' + "".join(li[:MAX_BULLETS]) + "</ul>"
    if len(li) > MAX_BULLETS:
        out += f'<details class="more"><summary>more ({len(li) - MAX_BULLETS})</summary><ul>{"".join(li[MAX_BULLETS:])}</ul></details>'
    return out


def _options(text: str) -> str:
    """Options as a list, one item per (A)/(B)/(C); Repercussion/Effect text stays inside its option on its own line."""
    intro, opts = md.split_options(text)
    if not opts:
        return _bullets(md.split_bullets(text, semicolons=False))
    out = f"<p>{md.inline(intro)}</p>" if intro else ""
    items = []
    for letter, body in opts:
        m = _REP.search(body)
        main, rep = (body[:m.start()].strip(), body[m.end():].strip()) if m else (body, "")
        items.append(f'<li><b>({letter})</b> {md.inline(main)}'
                     + (f'<div class="rep"><b>{m.group(1)}:</b> {md.inline(rep)}</div>' if rep else "") + "</li>")
    return out + '<ul class="opts">' + "".join(items) + "</ul>"


def _section(name: str, text: str) -> str:
    if name == "Options":
        inner = _options(text)
    else:
        inner = _bullets(md.split_bullets(text, semicolons=False))
    cls = "rec" if name == "Recommendation" else "sec"
    return f'<div class="{cls}"><h4>{html.escape(name)}</h4>{inner}</div>'


def _body_html(d: dict) -> str:
    """Labelled paragraphs -> sub-headed sections; legacy key: value fields; unlabelled leftovers -> markdown."""
    labelled: dict[str, str] = {}
    extra: list[tuple[str, str]] = []
    plain: list[str] = []
    for p in d["body"]:
        m = _LABEL.match(p)
        if m:
            name = m.group(1).strip().title()
            (labelled.__setitem__(name, m.group(2)) if name in SECTIONS else extra.append((name, m.group(2))))
        else:
            plain.append(p)
    legacy = {"Options": d["options"], "Recommendation": d["recommendation"]}
    for k, v in legacy.items():
        if v and k not in labelled:
            labelled[k] = v
    out = []
    if d["question"]:
        out.append(_section("Question", d["question"]))
    out += [_section(n, labelled[n]) for n in SECTIONS if labelled.get(n) and n != "Recommendation"]
    out += [_section(n, t) for n, t in extra]
    if plain:
        out.append(md.render("\n\n".join(plain)))
    if labelled.get("Recommendation"):
        out.append(_section("Recommendation", labelled["Recommendation"]))
    return "".join(out)


def _chip(d: dict) -> str:
    st = d["status"]
    cls = BADGES.get(st, "st-open")
    if st == "decided":
        date, letter, _ = decided_info(d)
        return (f'<span class="badge {cls}">decided{" " + date if date else ""}</span>'
                + (f'<span class="chosen">Decided: {html.escape(letter)}</span>' if letter else ""))
    return f'<span class="badge {cls}">{html.escape(st)}</span>'


def _card(d: dict) -> str:
    e = html.escape
    st = d["status"]
    crit = is_critical(d)
    meta = (f'<div class="meta">owner: <b>{e(d["owner"] or "-")}</b>'
            + (f' &middot; blocks: {e(d["blocks"])}' if d["blocks"] else "") + "</div>")
    outcome = ""
    if st == "decided":
        _, letter, rest = decided_info(d)
        if rest:
            outcome = f'<div class="outcome"><b>Outcome</b>{_bullets(md.split_bullets(rest, semicolons=False))}</div>'
    elif d["status_text"].split(None, 1)[1:]:
        outcome = f'<div class="meta">{md.inline(d["status_text"].split(None, 1)[1])}</div>'
    return (f'<div class="card k-{st if st in BADGES else "open"}{" crit" if crit else ""}"><h3>{_chip(d)}{e(d["title"])}'
            f'{" <span class=meta>(path-critical)</span>" if crit else ""}</h3>{meta}{outcome}{_body_html(d)}</div>')


def _folded(d: dict) -> str:
    """Decided decision as a collapsed <details>: the summary line carries title, date and chosen option."""
    date, letter, _ = decided_info(d)
    return (f'<details class="old"><summary>{_chip(d)}<b>{html.escape(d["title"])}</b></summary>{_card(d)}</details>')


def render_body(md_text: str, mtime: float | None = None, sort: str = "critical") -> str:
    decisions, decided = parse(md_text)
    sort = sort if sort in ("critical", "status", "number") else "critical"
    stamp = datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M") if mtime else "unknown"
    pending = ordered([d for d in decisions if d["status"] != "decided"], sort)
    done = sorted([d for d in decisions if d["status"] == "decided"], key=lambda d: (_date_key(d), number(d)), reverse=True)
    head = (f'<div class="head"><b>Decisions</b> &middot; {len(decisions)} listed, {len(pending)} awaiting your decision &middot; '
            f'<code>decisions.md</code> modified {stamp} &middot; <a href="/paper-diff">back to paper diff</a>'
            f'<span class="sort"> &middot; open ones:' + "".join(
                f'<a class="{"on" if m == sort else ""}" href="/decisions?sort={m}">{label}</a>'
                for m, label in (("critical", "path-critical first"), ("status", "open / proposed"), ("number", "number"))) + "</span></div>")
    out = [f"<h2>Awaiting your decision ({len(pending)})</h2>"]
    out += [_card(d) for d in pending] or ['<div class="card">nothing open</div>']
    if done:
        out.append(f'<details class="grp"><summary>Decided ({len(done)}), most recent first</summary>'
                   + "".join(_folded(d) for d in done) + "</details>")
    if decided:
        out.append('<details class="grp"><summary>Decided this week</summary><div class="card"><ul>'
                   + "".join(f"<li>{md.inline(x)}</li>" for x in decided) + "</ul></div></details>")
    return f'<style>{CSS}</style><div class="dp">{head}{"".join(out)}</div>'


def render(md_text: str, mtime: float | None = None) -> str:
    """Standalone HTML document."""
    return ('<!doctype html><html><head><meta charset="utf-8"><title>Decisions</title></head>'
            f'<body style="background:#f6f8fa;margin:16px">{render_body(md_text, mtime)}</body></html>')


def find_md() -> Path:
    for base in (ROOT, MAIN_CHECKOUT):
        if (base / REL).exists():
            return base / REL
    return ROOT / REL


def page_body(sort: str = "critical") -> str:
    p = find_md()
    if not p.exists():
        return f'<div class="dp"><div class="head">{html.escape(str(REL))} not found</div></div>'
    return render_body(p.read_text(encoding="utf-8"), p.stat().st_mtime, sort)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", required=True)
    ap.add_argument("--md", default=None)
    a = ap.parse_args(argv)
    p = Path(a.md) if a.md else find_md()
    Path(a.out).write_text(render(p.read_text(encoding="utf-8"), p.stat().st_mtime), encoding="utf-8")
    print(f"wrote {a.out} from {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
