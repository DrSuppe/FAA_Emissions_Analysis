"""Figure 2 (fig:ei_tfuel): EI NOx, CO, UHC vs T_fuel; pilot-and-main at phi 0.47-0.51 and pilot-only; OLS per fuel and mode."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _style as S  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

NAME = "ei_tfuel"
PHI_BAND = (0.47, 0.51)
DAY_BOOT_SD = 0.0052  # Jet A P+M day-bootstrap sd of the NOx slope, slope_bootstrap.csv run e1 (12 days)
SPECIES = [("ei_nox_g_kg", r"EI$_\mathrm{NOx}$ (g/kg)"), ("ei_co_g_kg", r"EI$_\mathrm{CO}$ (g/kg)"),
           ("ei_uhc_g_kg", r"EI$_\mathrm{UHC}$ (g/kg)")]


def select(d):
    d = d.dropna(subset=["t_fuel_avg_k", "phi_metered"])
    d = d[d.fuel.isin(S.FUELS)]
    pm = (d["mode"] == "pilot_and_main") & d.phi_metered.between(*PHI_BAND)
    return d[pm | (d["mode"] == "pilot_only")]


def main(argv=None) -> int:
    a = S.parse_args(__doc__, argv)
    d = select(S.load_measured(a.emissions))
    fits, rows = {}, []
    for col, _ in SPECIES:
        for f in S.FUELS:
            for m in S.MODE_MARKERS:
                if col == "ei_uhc_g_kg":
                    continue  # points only: noise around zero
                s = d[(d.fuel == f) & (d["mode"] == m)].dropna(subset=[col])
                if m == "pilot_and_main" and f != "Jet A":
                    s = s[S.in_p4_band(s)]
                # Jet A P+M uses the paper's slope set (phi 0.47-0.51, 92 cases on 12 days, one case at 2 MPa),
                # so the drawn line is the 0.041 g/kg/K of the text; its error is the day bootstrap below.
                if len(s) >= 5:  # GS190 has 3 in-band P+M cases: points only, no fit
                    fit = S.ols(s.t_fuel_avg_k, s[col])
                    fits[(col, f, m)] = fit
                    rows.append({"species": col, "fuel": f, "mode": m, **fit, "n_fit": fit["n"],
                                 "slope_sd_day_bootstrap": DAY_BOOT_SD if (col, f, m) == ("ei_nox_g_kg", "Jet A", "pilot_and_main") else float("nan"),
                                 "p4_band": ("all (one case at 2 MPa)" if f == "Jet A" else S.P4_LABEL) if m == "pilot_and_main" else "all (about 0.5 MPa)"})
    num = pd.DataFrame(rows)
    if a.check:
        return S.finish(a, NAME, num)
    fig, axs = plt.subplots(3, 1, figsize=(S.COL1, 5.4), sharex=True)
    for ax, (col, lab) in zip(axs, SPECIES):
        for f in S.FUELS:
            c = S.FUEL_COLOURS[f]
            for m, mk in S.MODE_MARKERS.items():
                s = d[(d.fuel == f) & (d["mode"] == m)].dropna(subset=[col])
                if s.empty:
                    continue
                solid = (m == "pilot_and_main") & S.in_p4_band(s)  # off-pressure pilot-and-main points are hollow
                for sel, fc in ((solid, c), (~solid, "none")):
                    ax.scatter(s.t_fuel_avg_k[sel], s[col][sel], s=9, marker=mk, edgecolor=c, linewidth=0.6,
                               facecolor=fc, alpha=0.85, zorder=3)
                if (col, f, m) in fits:
                    S.draw_fit(ax, fits[(col, f, m)], c, ls="-" if m == "pilot_and_main" else "--", lw=0.9)
        ax.set_ylabel(lab)
    axs[-1].set_xlabel(r"fuel temperature $T_\mathrm{fuel}$ (K)")
    h = []
    for f in S.FUELS:
        for m, mk in S.MODE_MARKERS.items():
            ft = fits.get(("ei_nox_g_kg", f, m))
            mode_lab = 'P+M' if m == 'pilot_and_main' else 'PO'
            if ft is None:
                if f in set(d.fuel[d["mode"] == m]):
                    h.append(Line2D([], [], marker=mk, ms=3.5, ls="none", color=S.FUEL_COLOURS[f],
                                    mfc=S.FUEL_COLOURS[f] if m == "pilot_and_main" else "none",
                                    label=f"{S.FUEL_LABELS[f]}, {mode_lab}: points only"))
                continue
            # error shown only where it is the day bootstrap (Jet A P+M, docs/analysis/t93_2026-12-13/slope_bootstrap.csv);
            # the pointwise OLS error treats cases as independent and is not shown
            err = f"$\\pm${DAY_BOOT_SD:.3f}" if (f, m) == ("Jet A", "pilot_and_main") else ""
            lab = f"{S.FUEL_LABELS[f]}, {mode_lab}: {ft['slope']:.3f}{err}"
            h.append(Line2D([], [], marker=mk, ms=3.5, ls="-" if m == "pilot_and_main" else "--", lw=0.9, color=S.FUEL_COLOURS[f],
                            mfc=S.FUEL_COLOURS[f] if m == "pilot_and_main" else "none", label=lab))
    lo, hi = axs[0].get_ylim()
    axs[0].set_ylim(lo, hi + 0.6 * (hi - lo))  # headroom for the legend; limits still follow the data
    axs[0].legend(handles=h, loc="upper left", fontsize=6, ncol=1, handletextpad=0.3, labelspacing=0.2, borderaxespad=0.1,
                  title="NOx slope (g/kg/K; $\\pm$ day bootstrap); P+M: $\\phi$ 0.47-0.51, p$_4$ 0.9-1.1 MPa (hollow: off band); PO: pilot only",
                  title_fontsize=5.5)
    return S.finish(a, NAME, num, fig)


if __name__ == "__main__":
    sys.exit(main())
