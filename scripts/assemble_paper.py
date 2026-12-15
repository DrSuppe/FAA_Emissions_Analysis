#!/usr/bin/env python3
"""Assemble docs/paper_ideal/main.tex from main_template.tex (the Overleaf file with marker blocks) and
sections/<name>.tex. A marker block `%% BEGIN section:<name>` ... `%% END section:<name>` is replaced by the
section file when it exists; otherwise the template's own lines (the Overleaf headings) are kept. Run after
editing any section; the paper-diff compares the assembled main.tex with the Overleaf main.tex."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# 2026-12-15: docs/paper_ideal/main.tex is edited directly since the reviewer response; the sections/*.tex are stale. While the
# lock file ASSEMBLE_DISABLED exists next to main.tex, this script must not overwrite it (it did so three times via the dashboard).
if (ROOT / "docs/paper_ideal/ASSEMBLE_DISABLED").exists():
    print("assemble_paper: disabled by docs/paper_ideal/ASSEMBLE_DISABLED; main.tex left untouched")
    sys.exit(0)
IDEAL = ROOT / "docs" / "paper_ideal"


def assemble(template: Path = IDEAL / "main_template.tex", sections: Path = IDEAL / "sections",
             out: Path = IDEAL / "main.tex") -> list[str]:
    text = template.read_text(encoding="utf-8")
    used = []

    def repl(m: re.Match) -> str:
        name = m.group(1)
        f = sections / f"{name}.tex"
        if f.is_file():
            used.append(name)
            return f"%% BEGIN section:{name} (from sections/{name}.tex)\n" + f.read_text(encoding="utf-8").rstrip() + f"\n%% END section:{name}"
        return m.group(0)

    text = re.sub(r"%% BEGIN section:(\w+)\n.*?%% END section:\1", repl, text, flags=re.S)
    out.write_text(text, encoding="utf-8")
    return used


if __name__ == "__main__":
    used = assemble()
    print("assembled main.tex with sections:", ", ".join(used) or "none (template only)")
    sys.exit(0)
