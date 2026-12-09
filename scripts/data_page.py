"""Data tab: one card per test day from data/processed/cases.csv (built by scripts/build_cases.py), newest first.

Library plus CLI:  python scripts/data_page.py --out data.html [--csv path] [--fuel F] [--type T]
Stdlib only (csv); the table is small enough that pandas is not needed. Filters are query parameters (/data?fuel=HEFA&type=LII):
a day card is kept when its fuel matches and the day has at least one row of that test type.
"""
from __future__ import annotations

import argparse
import csv
import html
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = Path("data/processed/cases.csv")
FIG = Path("docs/figures/data/matrix_phi_vs_tfuel.png")
MISSING = "cases.csv not found: run <code>python3 scripts/build_cases.py</code> (it needs references/FAA_TestSummary.xlsx)."


def _f(v, fmt: str, scale: float = 1.0) -> str:
    try:
        x = float(v)
    except (TypeError, ValueError):
        return ""
    return "" if x != x else format(x * scale, fmt)


def _b(v) -> bool:
    return str(v).strip().lower() == "true"


def load(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


CSS = """
.dp{font-family:-apple-system,Segoe UI,sans-serif;font-size:13.5px;max-width:2400px}
.dp .head{background:#fff;border:1px solid #d0d7de;border-radius:8px;padding:10px 16px;margin:0 0 12px;line-height:1.7}
.dp .card{background:#fff;border:1px solid #d0d7de;border-radius:8px;padding:8px 16px;margin:0 0 8px;line-height:1.55}
.dp .meta{color:#57606a;font-size:12px}
.dp .chip{display:inline-block;margin:0 4px 0 0;padding:1px 9px;border:1px solid #d0d7de;border-radius:10px;text-decoration:none;color:#0969da;font-size:12px}
.dp .chip.on{background:#0969da;color:#fff;border-color:#0969da}
.dp .fuel{display:inline-block;border-radius:12px;padding:1px 10px;font-size:12px;margin-left:8px;border:1px solid #afb8c1;background:#eaeef2}
.dp .fuel.unm{background:#fff8c5;border-color:#d4a72c;color:#7d4e00}
.dp table{border-collapse:collapse;margin:6px 0;font-size:12.5px} .dp td,.dp th{border:1px solid #d0d7de;padding:3px 8px;text-align:right}
.dp th{background:#f6f8fa} .dp td.l,.dp th.l{text-align:left}
.dp img{max-width:100%;border:1px solid #d0d7de;border-radius:6px;background:#fff}
"""
COLS = (("case", "case", "l"), ("test name", "test_name", "l"), ("P3 (MPa)", None, ""), ("T3 (K)", None, ""), ("phi total", None, ""),
        ("phi pilot", None, ""), ("phi main", None, ""), ("t_fuel_avg (K)", None, ""), ("mdot_film (kg/s)", None, ""),
        ("EI NOx", None, ""), ("EI CO", None, ""), ("EI UHC", None, ""), ("flags", None, "l"))


def _cells(r: dict) -> list[str]:
    flags = ", ".join(x for x, on in (("sim. LII", _b(r.get("simultaneous_lii"))), ("LII day", _b(r.get("is_lii_day")))) if on)
    return [r["case"], r["test_name"], _f(r.get("p3_pa"), ".3f", 1e-6), _f(r.get("t3_k"), ".0f"), _f(r.get("phi_total"), ".3f"),
            _f(r.get("phi_pilot"), ".3f"), _f(r.get("phi_main"), ".3f"), _f(r.get("t_fuel_avg_k"), ".0f"),
            _f(r.get("mdot_film_kg_s"), ".3f"), _f(r.get("ei_nox_g_kg"), ".2f"), _f(r.get("ei_co_g_kg"), ".2f"),
            _f(r.get("ei_uhc_g_kg"), ".2f"), flags]


def _stamps() -> str:
    """Modification times of the figure and of cases.csv, so a stale figure is visible on the tab (user 2026-12-09; the
    dashboard_ctl.sh refresh loop rebuilds the figure hourly)."""
    import time
    out = []
    for label, rel in (("figure", FIG), ("cases.csv", REL)):
        try:
            out.append(f"{label} {time.strftime('%Y-%m-%d %H:%M', time.localtime((ROOT / rel).stat().st_mtime))}")
        except OSError:
            out.append(f"{label} missing")
    return ", ".join(out)


def render_body(rows: list[dict], fuel: str = "", ttype: str = "", fig_url: str | None = None) -> str:
    e = html.escape
    ftir = [r for r in rows if _b(r["has_ftir"])]
    days = sorted({r["test_date"] for r in rows}, reverse=True)
    fuels = sorted({r["fuel"] for r in rows})
    types = sorted({r["test_type"] for r in rows})
    day_fuel = {d: next(r["fuel"] for r in rows if r["test_date"] == d) for d in days}
    summary = (f'<b>Data</b> &middot; {len(rows)} cases &middot; {len(ftir)} FTIR cases &middot; {len(days)} test days &middot; '
               f'fuels: {e(", ".join(fuels))} &middot; <code>data/processed/cases.csv</code>')

    def chips(kind: str, values: list[str], cur: str, other: str, other_key: str) -> str:
        def href(v: str) -> str:
            q = [f"{kind}={v}"] if v else []
            q += [f"{other_key}={other}"] if other else []
            return "/data" + ("?" + "&".join(q) if q else "")
        return "".join(f'<a class="chip{" on" if v == cur else ""}" href="{e(href(v))}">{e(v or "all")}</a>' for v in [""] + values)
    head = (f'<div class="head">{summary}<br>fuel: {chips("fuel", fuels, fuel, ttype, "type")}'
            f'<br>test type: {chips("type", types, ttype, fuel, "fuel")}</div>')
    fig = (f'<div class="card"><b>Test matrix</b> <span class="meta">phi_total vs average fuel temperature, FTIR cases, colour = fuel, '
           f'marker = test type (<code>scripts/make_matrix_figure.py</code>); {_stamps()}</span><br><img src="{e(fig_url)}" alt="test matrix"></div>'
           if fig_url else '<div class="card meta">matrix figure not built yet: run <code>python3 scripts/make_matrix_figure.py</code></div>')
    out = []
    for d in days:
        drows = [r for r in rows if r["test_date"] == d]
        if (fuel and day_fuel[d] != fuel) or (ttype and not any(r["test_type"] == ttype for r in drows)):
            continue
        fr = [r for r in drows if _b(r["has_ftir"])]
        cnt = Counter(r["test_type"] for r in drows)
        cfgs = ", ".join(sorted({r["config"] for r in drows if r["config"]}, key=lambda x: (len(x), x)))
        n_sim = sum(_b(r["simultaneous_lii"]) for r in drows)
        unm = " unm" if day_fuel[d] == "UNMAPPED" else ""
        card = (f'<div class="card"><b>{e(d)}</b><span class="fuel{unm}">{e(day_fuel[d])}</span> '
                f'<span class="meta">&middot; config {e(cfgs)} &middot; {len(drows)} cases: '
                f'{e(", ".join(f"{k} {v}" for k, v in sorted(cnt.items())))} &middot; {len(fr)} FTIR cases &middot; '
                f'{n_sim} simultaneous LII</span>')
        if fr:
            card += ("<table><tr>" + "".join(f'<th class="{c}">{e(n)}</th>' for n, _, c in COLS) + "</tr>" +
                     "".join("<tr>" + "".join(f'<td class="{c}">{e(v)}</td>' for (_, _, c), v in zip(COLS, _cells(r))) + "</tr>"
                             for r in fr) + "</table>")
        out.append(card + "</div>")
    if not out:
        out.append('<div class="card">no test day matches the filter</div>')
    return f'<style>{CSS}</style><div class="dp">{head}{fig}{"".join(out)}</div>'


def page_body(root: Path = ROOT, fuel: str = "", ttype: str = "") -> str:
    """Body of the /data tab; a friendly message when the CSV (git-ignored) has not been built or is unreadable."""
    p = Path(root) / REL
    if not p.exists():
        return f'<style>{CSS}</style><div class="dp"><div class="head">{MISSING}</div></div>'
    try:
        rows = load(p)
        if not rows or "has_ftir" not in rows[0]:
            raise ValueError("unexpected columns")
    except (OSError, ValueError, KeyError, csv.Error) as exc:
        return f'<style>{CSS}</style><div class="dp"><div class="head">cases.csv unreadable ({html.escape(str(exc))}): rebuild with <code>python3 scripts/build_cases.py</code>.</div></div>'
    fig = f"/img?path={FIG.as_posix()}" if (Path(root) / FIG).is_file() else None
    return render_body(rows, fuel, ttype, fig)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", required=True)
    ap.add_argument("--root", default=str(ROOT))
    ap.add_argument("--fuel", default="")
    ap.add_argument("--type", default="")
    a = ap.parse_args(argv)
    body = page_body(Path(a.root), a.fuel, a.type)
    Path(a.out).write_text(f'<!doctype html><html><head><meta charset="utf-8"><title>Data</title></head>'
                           f'<body style="background:#f6f8fa;margin:16px">{body}</body></html>', encoding="utf-8")
    print(f"wrote {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
