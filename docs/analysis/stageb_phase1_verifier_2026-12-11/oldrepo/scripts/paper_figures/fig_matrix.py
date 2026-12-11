"""Figure 1 (fig:matrix): phi_metered vs T_fuel, colour fuel, marker mode, level bands shaded."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _style as S  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

NAME = "matrix"


def main(argv=None) -> int:
    a = S.parse_args(__doc__, argv)
    d = S.load_measured(a.emissions)
    d = d.dropna(subset=["t_fuel_avg_k", "phi_metered"])
    d = d[d["fuel"].isin(S.FUELS)]
    rows = [{"fuel": f, "mode": m, "n": int(((d.fuel == f) & (d["mode"] == m)).sum())} for f in S.FUELS for m in S.MODE_MARKERS]
    rows.append({"fuel": "all", "mode": "all", "n": len(d)})
    num = pd.DataFrame(rows)
    if a.check:
        return S.finish(a, NAME, num)
    fig, ax = plt.subplots(figsize=(S.COL1, 2.4))
    for lv in S.LEVELS:
        ax.axvspan(lv - S.LEVEL_TOL, lv + S.LEVEL_TOL, color="0.9", zorder=0, lw=0)
    for f in S.FUELS:
        c = S.FUEL_COLOURS[f]
        for m, mk in S.MODE_MARKERS.items():
            s = d[(d.fuel == f) & (d["mode"] == m)]
            ax.scatter(s.t_fuel_avg_k, s.phi_metered, s=14, marker=mk, edgecolor=c,
                       facecolor=c if m == "pilot_and_main" else "none", linewidth=0.7, zorder=3)
    ax.set_xlabel(r"fuel temperature $T_\mathrm{fuel}$ (K)")
    ax.set_ylabel(r"equivalence ratio $\phi$ (-)")
    n = {f: int((d.fuel == f).sum()) for f in S.FUELS}
    h = S.fuel_handles(S.FUELS, n) + [
        Line2D([], [], marker="o", ls="none", ms=4, mfc="0.3", mec="0.3", label="pilot and main"),
        Line2D([], [], marker="^", ls="none", ms=4, mfc="none", mec="0.3", label="pilot only")]
    ax.set_ylim(top=d.phi_metered.max() + 0.12)
    ax.legend(handles=h, loc="upper left", ncol=2, fontsize=6.5, columnspacing=0.8, handletextpad=0.2, borderaxespad=0.1)
    return S.finish(a, NAME, num, fig)


if __name__ == "__main__":
    sys.exit(main())
