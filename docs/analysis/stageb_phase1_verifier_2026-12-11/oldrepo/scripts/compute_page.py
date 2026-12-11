"""Compute tab: the project's compute jobs (status, pause, resume through scripts/compute_control.sh), the
newest log files under logs/ and the newest result folders under data/processed/ (also inside agent worktrees).
Stdlib only; every call rebuilds the page from the file system."""
from __future__ import annotations

import html
import json
import subprocess
import time
from pathlib import Path

CONTROL = Path(__file__).resolve().parent / "compute_control.sh"
RESULT_ROOTS = ("data/processed/crn_stage_a", "data/processed/emissions", "data/processed/film_balance",
                "data/processed/morris", "data/processed/calibration")
WORKTREES = ".claude/worktrees"


def control(action: str, root: Path) -> str:
    """Run compute_control.sh <action>; stdout is the job table or the pause/resume log lines."""
    if action not in ("status", "pause", "resume"):
        return f"{action}: not allowed"
    try:
        return subprocess.run(["zsh", str(CONTROL), action], capture_output=True, text=True, timeout=60, cwd=root).stdout
    except (subprocess.TimeoutExpired, OSError) as e:  # noqa: BLE001
        return f"{action}: control script failed ({e})"


def recent_logs(root: Path, n: int = 6) -> list[dict]:
    logs = sorted((root / "logs").glob("*.log"), key=lambda p: p.stat().st_mtime, reverse=True) if (root / "logs").is_dir() else []
    out = []
    for p in logs[:n]:
        lines = [ln for ln in p.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip()]
        out.append({"name": p.name, "rel": p.relative_to(root).as_posix(), "mtime": time.strftime("%m-%d %H:%M", time.localtime(p.stat().st_mtime)),
                    "size_kb": p.stat().st_size / 1024, "tail": lines[-3:]})
    return out


def _lead(readme: Path, limit: int = 320) -> str:
    """First paragraph of a README that is not a heading."""
    if not readme.is_file():
        return ""
    para, buf = "", []
    for ln in readme.read_text(encoding="utf-8", errors="replace").splitlines() + [""]:
        if ln.strip() and not ln.startswith("#"):
            buf.append(ln.strip())
        elif buf:
            para = " ".join(buf)
            break
    return para[:limit] + ("..." if len(para) > limit else "")


def result_folders(root: Path, n: int = 12) -> list[dict]:
    """Newest result folders: each RESULT_ROOT's subfolders (or the root itself when it holds files directly),
    in the main checkout and in every agent worktree."""
    found = []
    bases = [(root, "")] + [(w, w.name) for w in sorted((root / WORKTREES).glob("*")) if (root / WORKTREES).is_dir() and w.is_dir()]
    for base, tag in bases:
        for rr in RESULT_ROOTS:
            d = base / rr
            if not d.is_dir():
                continue
            subs = [s for s in d.iterdir() if s.is_dir()] or ([d] if any(f.is_file() for f in d.iterdir()) else [])
            for s in subs:
                run = s / "run.json"
                meta = {}
                if run.is_file():
                    try:
                        j = json.loads(run.read_text(encoding="utf-8"))
                        meta = {k: j[k] for k in ("code_hash", "git_hash", "args", "note") if k in j}
                    except (ValueError, OSError):
                        meta = {}
                found.append({"rel": s.relative_to(root).as_posix(), "label": (tag + ": " if tag else "") + s.relative_to(base).as_posix(),
                              "mtime": s.stat().st_mtime, "when": time.strftime("%m-%d %H:%M", time.localtime(s.stat().st_mtime)),
                              "lead": _lead(s / "README.md"), "readme": (s / "README.md").is_file(),
                              "pngs": sorted(p.relative_to(root).as_posix() for p in s.glob("*.png")), "meta": meta})
    found.sort(key=lambda r: r["mtime"], reverse=True)
    return found[:n]


def page_body(root: Path, status: str | None = None) -> str:
    status = control("status", root) if status is None else status
    paused = "PAUSED" in status
    state = f'<span class="state {"paused" if paused else "running"}">{"PAUSED" if paused else ("running" if "no compute jobs" not in status else "idle")}</span>'
    logs = "".join(
        f'<tr><td><a href="/file?path={html.escape(l["rel"])}">{html.escape(l["name"])}</a></td><td>{l["mtime"]}</td><td>{l["size_kb"]:.0f} kB</td>'
        f'<td><code>{html.escape(" | ".join(l["tail"]))}</code></td></tr>' for l in recent_logs(root)) or '<tr><td colspan="4">no logs/*.log</td></tr>'
    res = ""
    for r in result_folders(root):
        link = f'<a href="/file?path={html.escape(r["rel"])}/README.md">{html.escape(r["label"])}</a>' if r["readme"] else html.escape(r["label"])
        meta = html.escape(", ".join(f"{k}={str(v)[:60]}" for k, v in r["meta"].items()))
        thumbs = "".join(f'<a class="thumb" href="/img?path={html.escape(p)}"><img src="/img?path={html.escape(p)}" alt=""></a>' for p in r["pngs"][:3])
        res += (f'<div class="chg done"><h3>{link}<small>{r["when"]}</small></h3><p class="sum">{html.escape(r["lead"]) or "(no README)"}</p>'
                f'<p class="nums">{meta}</p><div class="thumbs">{thumbs}</div></div>')
    return f"""<div class="card"><h2>Compute control {state} <small>{time.strftime("%H:%M:%S")}</small></h2>
<form method="post" style="display:inline" action="/pause"><button class="pause" type="submit">Pause all</button></form>
<form method="post" style="display:inline" action="/resume"><button class="resume" type="submit">Resume all</button></form>
<pre>{html.escape(status.strip() or "no compute jobs")}</pre>
<p class="note">Jobs matched by script name (scripts/compute_control.sh PATTERNS). Pause is lossless (SIGSTOP on the process
tree, caffeinate dropped); resume re-arms caffeinate. A paused job that holds a file open on kaysert or crank fails if that
volume disconnects while the laptop sleeps: finish or kill such jobs before closing the lid.</p></div>
<div class="card"><h2>Logs (logs/*.log, newest first)</h2><table class="ct"><tr><th>log</th><th>modified</th><th>size</th><th>last lines</th></tr>{logs}</table></div>
<div class="card"><h2>Result folders (data/processed/*, main checkout and agent worktrees, newest first)</h2>{res or "<p class='note'>none yet</p>"}</div>"""
