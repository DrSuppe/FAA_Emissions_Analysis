"""Figure 3 (fig:ei_phi): EI NOx and CO vs phi at the three fuel-temperature levels; OLS for NOx per fuel where n >= 4.

Pilot-and-main cases only (pilot-only phi 0.26-0.31 does not overlap the sweeps); the spec does not say, so this is
reported in SOURCES.md. The pooled row is a common slope with separate intercepts per (fuel, level).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _style as S  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

NAME = "ei_phi"
LEVELS = ["366", "478", "589"]
PANELS = [("ei_nox_g_kg", r"EI$_\mathrm{NOx}$ (g/kg)"), ("ei_co_g_kg", r"EI$_\mathrm{CO}$ (g/kg)")]


def main(argv=None) -> int:
    a = S.parse_args(__doc__, argv)
    d = S.load_measured(a.emissions)
    d = d.dropna(subset=["t_fuel_avg_k", "phi_metered", "ei_nox_g_kg", "ei_co_g_kg"])
    d = d[d.fuel.isin(S.FUELS) & (d["mode"] == "pilot_and_main") & d.level.isin(LEVELS)]
    rows, fits = [], {}
    for lv in LEVELS:
        for f in S.FUELS:
            s = d[(d.level == lv) & (d.fuel == f)]
            s = s[S.in_p4_band(s)]
            if len(s) >= 4:
                ft = S.ols(s.phi_metered, s.ei_nox_g_kg)
                fits[(lv, f)] = ft
                rows.append({"level_k": lv, "fuel": f, "n": ft["n"], "n_fit": ft["n"], "p4_band": S.P4_LABEL, "slope_g_kg_per_0p1phi": 0.1 * ft["slope"],
                             "se_per_0p1phi": 0.1 * ft["slope_se"], "intercept": ft["intercept"],
                             "x_min": ft["x_min"], "x_max": ft["x_max"]})
    grp = d.groupby(["fuel", "level"]).phi_metered
    dfit = d[S.in_p4_band(d)]
    g = dfit[dfit.groupby(["fuel", "level"]).phi_metered.transform("count") >= 4]
    key = [g.fuel, g.level]
    x = g.phi_metered - g.groupby(key).phi_metered.transform("mean")
    y = g.ei_nox_g_kg - g.groupby(key).ei_nox_g_kg.transform("mean")
    slope = float((x * y).sum() / (x * x).sum())
    dof = len(g) - g.groupby(["fuel", "level"]).ngroups - 1
    se = float(np.sqrt(((y - slope * x) ** 2).sum() / dof / (x * x).sum()))
    rows.append({"level_k": "pooled", "fuel": "pooled", "n": len(g), "n_fit": len(g), "p4_band": S.P4_LABEL, "slope_g_kg_per_0p1phi": 0.1 * slope, "se_per_0p1phi": 0.1 * se})
    num = pd.DataFrame(rows)
    if a.check:
        return S.finish(a, NAME, num)
    fig, axs = plt.subplots(2, 3, figsize=(S.COL2, 3.6), sharex=True, sharey="row")
    for j, lv in enumerate(LEVELS):
        for i, (col, lab) in enumerate(PANELS):
            ax = axs[i, j]
            for f in S.FUELS:
                s = d[(d.level == lv) & (d.fuel == f)]
                inb = S.in_p4_band(s)  # off-pressure points are hollow
                c = S.FUEL_COLOURS[f]
                ax.scatter(s.phi_metered[inb], s[col][inb], s=8, color=c, alpha=0.85, linewidth=0, zorder=3)
                ax.scatter(s.phi_metered[~inb], s[col][~inb], s=8, facecolor="none", edgecolor=c, alpha=0.85, linewidth=0.5, zorder=3)
                if i == 0 and (lv, f) in fits:
                    S.draw_fit(ax, fits[(lv, f)], S.FUEL_COLOURS[f])
            if i == 0:
                ax.set_title(f"{lv} K")
                txt = "\n".join(f"{S.FUEL_LABELS[f]}: {0.1 * fits[(lv, f)]['slope']:.1f}" for f in S.FUELS if (lv, f) in fits)
                ax.text(0.04, 0.96, "slope (g/kg per 0.1 $\\phi$)\n" + txt, transform=ax.transAxes, va="top", fontsize=5.8)
            if j == 0:
                ax.set_ylabel(lab)
            if i == 1:
                ax.set_xlabel(r"equivalence ratio $\phi$ (-)")
    n = {f: int((d.fuel == f).sum()) for f in S.FUELS}
    from matplotlib.lines import Line2D
    h = S.fuel_handles(S.FUELS, n) + [Line2D([], [], marker="o", ls="none", ms=4, mfc="none", mec="0.4", mew=0.6,
                                              label="p$_4$ outside 0.9-1.1 MPa, not fitted")]
    axs[1, 1].legend(handles=h, loc="upper right", fontsize=6.5, title="fits on filled points", title_fontsize=6.5)
    fig.tight_layout()
    return S.finish(a, NAME, num, fig)


if __name__ == "__main__":
    sys.exit(main())
