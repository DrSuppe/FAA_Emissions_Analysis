"""Paper Fig. 3 (docs/paper_ideal/Figures/t115_knee_jetA.png): Jet A EI vs fuel temperature, day offsets removed.

Re-draws the 'Fig 1' block of docs/analysis/reviewer_2026-12-15/t115_superheat.py (same 13 x 4 in, 150 dpi PNG) from
the CSVs that scripts/matlab_figures/export_figure_data.py exported from that module (data/processed/matlab_figures/
t115_knee_jetA_{points,curves,meta}.csv). Points, curves and break are read. The bootstrap histogram is NOT taken from
t115_knee_jetA_breakboot.csv: the export drew it from a different position of the module's seeded RNG stream (it calls
knee_block for Jet A only, main() calls it for every fuel first), so its draws differ from the published figure. The
draws are recomputed here by replaying main()'s knee loop in the same order (seed 0, B = 2000; bootstrap only).

Changes vs the original (2026-12-20, black-and-white print; docs/analysis/figures_bw_2026-12-20.md):
  - 12 test days: tab10 repeated colours (10-15 and 10-22 shared colours with 2020-11-13 and 2021-04-01). Now each
    day has its own marker shape, and colours are sampled from cividis (colour-blind safe, lightness monotonic in date),
    so the date order reads as dark (old) to light (recent) in greyscale.
  - legend illegible at print size (fontsize 6 in a 13 in figure placed at 7.53 in, ~3.5 pt): day legend moved to a
    column right of the panels at fontsize 11.5 (6.7 pt placed); 2026-12-21: all other text raised to 11 pt (6.4 pt placed), NOx without subscript, fit legend stays upper left of the NOx panel (now empty), at fontsize 11.
  - T256 (2026-12-21, legibility; same 13 x 4 in, 150 dpi): axis and tick labels 14 pt (8.1 pt placed), legends and
    titles 13 pt (7.5 pt placed); the panel titles that repeated the caption are now one short title per panel; test-day
    key below the panels in two rows of six with larger symbols (a two-column key at the right left the panels too
    narrow for the 14 pt axis labels); markers and lines ~1.3x.
Usage: .venv/bin/python scripts/paper_figures/fig_t115_knee.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _style as S  # noqa: E402,F401
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

D = S.find_data_root() / "data/processed/matlab_figures"
OUT = S.ROOT / "docs/paper_ideal/Figures/t115_knee_jetA.png"
MARKERS = ["o", "s", "^", "v", "D", "P", "X", "<", ">", "p", "h", "*"]


def boot_breaks():
    """Replay the knee loop of t115_superheat.main() in order so the seeded RNG gives the published draws."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("t115", S.ROOT / "docs/analysis/reviewer_2026-12-15/t115_superheat.py")
    t = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(t)
    d = t.load()
    for f in t.BANDS:
        s = d[d.fuel == f]
        for ycol in ("ei_nox_g_kg", "ei_co_g_kg"):
            for fe in (False, True):
                if fe and s.test_date.nunique() < 2:
                    continue
                k = t.knee_block(s, ycol, fe, boot=(s.test_date.nunique() >= 3))
                if (f, ycol, fe) == ("Jet A", "ei_nox_g_kg", True):
                    return np.array(k["_tbs"]), k["tb"]
    raise RuntimeError("Jet A NOx dayFE knee not found")


def main():
    plt.rcdefaults()  # the original was drawn with matplotlib defaults, not the paper rcParams
    # ASME 6 pt minimum (2026-12-21): placed at \textwidth = 542 pt from 936 pt wide, scale 0.579, so every text
    # needs >= 10.4 pt here. All text 11 pt (6.4 pt placed); no mathtext subscripts (NOx written as plain text).
    FS, FL = 14, 13  # T256: axis/tick labels 8.1 pt placed, titles and legends 7.5 pt placed
    plt.rcParams.update({"font.size": FS, "axes.labelsize": FS, "axes.titlesize": FL, "xtick.labelsize": FS,
                         "ytick.labelsize": FS, "legend.fontsize": FL, "axes.linewidth": 1.0})
    p = pd.read_csv(D / "t115_knee_jetA_points.csv", dtype={"test_date": str})
    cv = pd.read_csv(D / "t115_knee_jetA_curves.csv")
    tbs, tb = boot_breaks()
    mt = pd.read_csv(D / "t115_knee_jetA_meta.csv").iloc[0]
    assert tb == mt.tb_nox_k, (tb, mt.tb_nox_k)
    days = sorted(p.test_date.unique())
    cmap = plt.get_cmap("cividis")
    cols = {d: cmap(0.9 * i / (len(days) - 1)) for i, d in enumerate(days)}  # stop at 0.9: top of cividis is pale yellow
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.0))
    day_h = []
    for ax, ycol, tag, lab in ((axs[0], "nox_day_adjusted", "nox", "EI NOx, day-adjusted [g/kg]"),
                               (axs[1], "co_day_adjusted", "co", "EI CO, day-adjusted [g/kg]")):
        for i, d in enumerate(days):
            m = p.test_date == d
            h, = ax.plot(p.t_fuel_avg_k[m], p[ycol][m], MARKERS[i], ms=6.5, alpha=0.85, color=cols[d], mec="k", mew=0.5, label=d)
            if tag == "nox":
                day_h.append(h)
        fit_h = []
        if tag == "nox":
            fit_h += ax.plot(cv.t_fuel_avg_k, cv.nox_two_segment, "k-", lw=2.3, label=f"two-segment,\nbreak {mt.tb_nox_k:.0f} K")
        fit_h += ax.plot(cv.t_fuel_avg_k, cv[f"{tag}_linear"], "k--", lw=1.6, label="linear")
        ax.set_xlabel("mass-weighted fuel temperature [K]")
        ax.set_ylabel(lab)
        ax.set_title({"nox": "NOx", "co": "CO"}[tag])  # T256: the case selection is in the caption
        if tag == "nox":
            ax.legend(handles=fit_h, loc="upper left", handlelength=2.2, frameon=False)
    axs[2].hist(tbs, bins=np.arange(330, 572, 8), alpha=0.6, color="#1f5fa8")
    axs[2].set_xlabel("break in fuel temperature [K]")
    axs[2].set_ylabel("bootstrap draws")  # T256: shortened, the long label overran the shorter panel
    axs[2].set_title("NOx break, bootstrap")
    fig.tight_layout(rect=(0, 0.15, 1, 1), w_pad=1.5)
    fig.legend(handles=day_h, loc="lower center", bbox_to_anchor=(0.5, 0.0), markerscale=1.3, ncol=6,
               title="test day", title_fontsize=FL, frameon=False, handletextpad=0.15, labelspacing=0.3, columnspacing=1.2,
               borderaxespad=0.1)
    fig.savefig(OUT, dpi=150)
    plt.close(fig)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
