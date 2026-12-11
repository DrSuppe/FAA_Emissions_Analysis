"""Figure 6 (fig:closure): beta_n2 and EI_metered/EI_cb (NOx) per test day, colour fuel, era boundaries marked.

Era boundary: a gap of more than ERA_GAP_DAYS between consecutive test days (the data are the 2020-21 and the
2025-26 campaigns; the spec names no other definition).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _style as S  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

NAME = "closure"
ERA_GAP_DAYS = 180


def main(argv=None) -> int:
    a = S.parse_args(__doc__, argv)
    d = S.load_measured(a.emissions)
    d = d[d.fuel.isin(S.FUELS)]
    days = sorted(d.test_date.unique())
    pos = {pd.Timestamp(t): i for i, t in enumerate(days)}
    gaps = [i for i in range(1, len(days)) if (days[i] - days[i - 1]) / np.timedelta64(1, "D") > ERA_GAP_DAYS]
    era_of = np.searchsorted(gaps, np.arange(len(days)), side="right")
    rows = []
    for t in days:
        for f in S.FUELS:
            s = d[(d.test_date == t) & (d.fuel == f)]
            if s.empty:
                continue
            b, r = s.beta_n2.dropna(), s.ei_nox_ratio_metered_cb.dropna()
            rows.append({"test_date": pd.Timestamp(t).date(), "fuel": f, "era": int(era_of[pos[pd.Timestamp(t)]]), "n": len(s),
                         "beta_median": b.median(), "beta_p16": b.quantile(0.16), "beta_p84": b.quantile(0.84),
                         "ratio_nox_median": r.median(), "ratio_nox_p16": r.quantile(0.16), "ratio_nox_p84": r.quantile(0.84)})
    day = pd.DataFrame(rows)
    med = d.groupby("fuel").ei_nox_ratio_metered_cb.median().reindex(S.FUELS)
    summ = pd.DataFrame({"test_date": ["all days"] * 3, "fuel": S.FUELS, "n": [int((d.fuel == f).sum()) for f in S.FUELS],
                         "ratio_nox_median": med.values})
    num = pd.concat([day, summ], ignore_index=True)
    if a.check:
        return S.finish(a, NAME, num)
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(S.COL2, 3.0), sharex=True, gridspec_kw={"hspace": 0.12})
    ax1.axhspan(0.85, 1.15, color="0.9", lw=0, zorder=0)
    for f in S.FUELS:
        s = day[day.fuel == f]
        x = [pos[pd.Timestamp(t)] for t in s.test_date]
        c = S.FUEL_COLOURS[f]
        ax1.errorbar(x, s.beta_median, yerr=[s.beta_median - s.beta_p16, s.beta_p84 - s.beta_median], fmt="o", ms=3, color=c,
                     elinewidth=0.8, capsize=0, zorder=3)
        ax2.errorbar(x, s.ratio_nox_median, yerr=[s.ratio_nox_median - s.ratio_nox_p16, s.ratio_nox_p84 - s.ratio_nox_median],
                     fmt="o", ms=3, color=c, elinewidth=0.8, capsize=0, zorder=3)
    for g in gaps:
        for ax in (ax1, ax2):
            ax.axvline(g - 0.5, color="0.4", ls=":", lw=0.8)
    ax2.axhline(1.0, color="0.5", lw=0.6)
    ax1.set_ylabel(r"$\beta_{\mathrm{N}_2}$ (-)")
    ax2.set_ylabel(r"EI$_\mathrm{NOx}$ metered / c.b. (-)")
    ax2.set_xticks(range(len(days)))
    ax2.set_xticklabels([pd.Timestamp(t).strftime("%y-%m-%d") for t in days], rotation=90, fontsize=5.5)
    ax2.set_xlabel("test day (date order)")
    n = {f: int((d.fuel == f).sum()) for f in S.FUELS}
    ax1.legend(handles=S.fuel_handles(S.FUELS, n), loc="upper left", ncol=3, fontsize=6.5)
    return S.finish(a, NAME, num, fig)


if __name__ == "__main__":
    sys.exit(main())
