"""Figure 4 (fig:crn): schematic of the Stage A reactor network (docs/specs/crn_stage_a.md sections 12-14).

Element names from configs/crn_stage_a.yaml (sections pilot_primary / pilot_secondary / main, films set1 / set2) and the
flow-split symbols r_p, r_m, r_back_main. No data, no numbers in the drawing; free parameters S0, S1, q, L_e are
labelled where they act.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _style as S  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

NAME = "crn"
INK, PARAM = "0.15", "#7a1f5c"
FILL = {"bank": "#dce9f5", "R": "#f6e3c8", "mix": "#e8e8e8", "core": "#f3f3f3", "film": "#dff0e0", "merge": "#e8e8e8"}


def box(ax, x, y, w, h, text, fc, fs=6.5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.8", fc=fc, ec=INK, lw=0.7, zorder=2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=INK, zorder=3)


def arrow(ax, p0, p1, lw=0.8, ls="-", col=INK, style="-|>"):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle=style, mutation_scale=6, lw=lw, ls=ls, color=col, zorder=4, shrinkA=0, shrinkB=0))


def line(ax, pts, lw=0.8, col=INK, ls="-"):
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=col, lw=lw, ls=ls, zorder=1, solid_capstyle="butt")


# ASME 6 pt minimum at placed size (2026-12-21): placed at \textwidth = 542 pt, scale 1.386, so a mathtext
# sub/superscript (0.7 x fs) needs fs >= 6.2; labels with subscripts use fs >= 6.5 (sub 6.3 pt placed).
def label(ax, x, y, t, fs=6.5, col=INK, ha="center", va="center", **kw):
    ax.text(x, y, t, ha=ha, va=va, fontsize=fs, color=col, zorder=5, **kw)


def draw(ax) -> None:
    # PSR banks: three Gauss-Hermite bins each; air and fuel weights set by S0 (and S1 through the fuel-temperature law)
    banks = [("PP", "pilot primary", 29), ("PS", "pilot secondary", 20), ("M", "main", 11)]
    for sym, nm, y in banks:
        box(ax, 9, y, 17 if sym != "M" else 11, 6.5, f"{sym}: {nm}\n3 bins", FILL["bank"])
        arrow(ax, (1, y + 4.8), (9, y + 4.8))
    # two-mode network only: near-stoichiometric main-fuel bin D (phi = 1, share f of the main fuel), drawn dashed
    ax.add_patch(FancyBboxPatch((21, 11.2), 5, 3.6, boxstyle="round,pad=0,rounding_size=0.6", fc="white", ec=INK, lw=0.7, ls="--", zorder=2))
    label(ax, 23.5, 13.0, r"D: $\phi$=1", fs=5.5)
    line(ax, [(20, 13.0), (21, 13.0)], ls="--")
    line(ax, [(26, 13.0), (29, 13.0)], ls="--")
    label(ax, 48, 4.5, r"dashed: bin D, share $f$ of the main fuel at $\phi = 1$ (two-mode network only)", fs=6, ha="left")
    label(ax, 0.5, 40.2, "fresh fuel + air", ha="left", fs=6)
    label(ax, 20, 37.6, r"$S_0,\ S_1$: bin spread", col=PARAM, fs=6.5)
    # bank outflow bus to the mixer and to R
    for sym, nm, y in banks:
        if sym == "M":
            line(ax, [(20, y + 5.0), (29, y + 5.0)])
        else:
            line(ax, [(26, y + 3.2), (29, y + 3.2)])
    line(ax, [(29, 13.0), (29, 32.2)])
    arrow(ax, (29, 23.2), (36, 23.2))
    # recirculation PSR R (below the mixer), fed by the pilot and main bank outflows
    box(ax, 31, 1.5, 11, 6, "R", FILL["R"], fs=7)
    line(ax, [(29, 14.2), (29, 4.5)])
    arrow(ax, (29, 4.5), (31, 4.5))
    label(ax, 29.8, 11.0, r"$r_p$, $r_m$", fs=6.5, ha="left")
    label(ax, 43.5, 4.5, r"$q$", col=PARAM, fs=7, ha="left")
    label(ax, 36.5, -0.9, "recirculation PSR", fs=6)
    # return arrows: to the pilot root (1 - r_back_main) and to the main reactants (r_back_main)
    line(ax, [(31, 2.2), (5.5, 2.2), (5.5, 12.5)])
    arrow(ax, (5.5, 12.5), (9, 12.5))
    label(ax, 8, 0.6, r"$r_{\mathrm{back,main}}$: to main reactants", fs=6.5, ha="left")
    line(ax, [(31, 6.6), (3.5, 6.6), (3.5, 30.6)])
    arrow(ax, (3.5, 21.6), (9, 21.6))
    arrow(ax, (3.5, 30.6), (9, 30.6))
    label(ax, 8, 8.2, r"$1-r_{\mathrm{back,main}}$: to pilot root", fs=6.5, ha="left")
    # adiabatic mixer
    box(ax, 36, 14, 10, 20, "adiabatic\nmixer", FILL["mix"])
    # two-stream duct: film (wall layer) above core, slot sets 1 and 2, entrainment e_C(x)
    cy = 17.5
    ax.add_patch(FancyBboxPatch((52, cy), 36, 6.5, boxstyle="round,pad=0,rounding_size=0.8", fc=FILL["core"], ec=INK, lw=0.7, zorder=2))
    label(ax, 70, cy + 3.2, "core C (PFR cells)", fs=6.5)
    ax.add_patch(FancyBboxPatch((52, cy + 9.5), 36, 6.5, boxstyle="round,pad=0,rounding_size=0.8", fc=FILL["film"], ec=INK, lw=0.7, zorder=2))
    label(ax, 70, cy + 12.7, r"film F (N$_2$, PFR cells)", fs=6.5)
    arrow(ax, (46, cy + 3.2), (52, cy + 3.2))
    for x, t in ((55.5, "slot set 1"), (74.0, "slot set 2")):
        arrow(ax, (x, 38.0), (x, cy + 16.0))
        label(ax, x, 39.6, r"N$_2$ " + t, fs=6.5)
    for x in (60, 66, 82):
        arrow(ax, (x, cy + 6.5), (x, cy + 9.5), lw=0.7, col=INK)
    label(ax, 67.5, cy + 8.0, r"$e_C(x)$", fs=6.5, ha="left")
    label(ax, 83.5, cy + 8.0, r"$L_e$", col=PARAM, fs=7, ha="left")
    # duct wall heat loss q
    for x in (58, 66, 74):
        arrow(ax, (x, cy), (x, cy - 2.2), lw=0.6, col=PARAM)
    label(ax, 77, cy - 1.2, r"$q$ (wall heat loss)", col=PARAM, fs=6.5, ha="left")
    # merge at the probe tip
    box(ax, 91.5, cy + 2.0, 8.3, 12, "merge\nat probe\ntip", FILL["merge"], fs=6)
    line(ax, [(88, cy + 3.2), (90, cy + 3.2), (90, cy + 6)])
    arrow(ax, (90, cy + 6), (91.5, cy + 6))
    line(ax, [(88, cy + 12.7), (90, cy + 12.7), (90, cy + 10)])
    arrow(ax, (90, cy + 10), (91.5, cy + 10))


def main(argv=None) -> int:
    a = S.parse_args(__doc__, argv)
    num = pd.DataFrame([{"element": "schematic", "note": "no data; topology from docs/specs/crn_stage_a.md sections 12-14"}])
    if a.check:
        return S.finish(a, NAME, num)
    fig, ax = plt.subplots(figsize=(S.COL2, 2.6))
    ax.set_xlim(0, 100)
    ax.set_ylim(-2.5, 41)
    ax.set_aspect("auto")
    ax.axis("off")
    draw(ax)
    return S.finish(a, NAME, num, fig)


if __name__ == "__main__":
    sys.exit(main())
