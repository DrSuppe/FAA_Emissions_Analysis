"""Hold-out table and the calibrated measured-vs-model figure (spec calibration.md 8)."""

from __future__ import annotations

from typing import Mapping, Sequence

import numpy as np
import pandas as pd

from .objective import residual_table


def holdout_table(res: pd.DataFrame, sets: Mapping[str, np.ndarray], sigma: Mapping[str, float], band_sigmas: float = 2.0, sigma_fit: Mapping[str, float] | None = None, extra: Sequence[str] = ()) -> pd.DataFrame:
    """Per set and per rig config ('all' first): n, RMS r, median model/measured ratio, fraction inside the band
    |ln ratio| <= band_sigmas * sigma_ln (`sigma` is sigma_ln of the measurement, unchanged by sigma_model), and the fraction
    inside a factor 2 (frac_inside_factor2_*); sigma_fit_nox / sigma_fit_co record the fit weights (spec 2b; = sigma_ln if not given). RMS r uses the raw residual; `n_clipped_*` counts residuals beyond the clip (clip loss) or beyond delta (Huber loss, spec 2c)."""
    rows = []
    for name, ids in sets.items():
        g_all = res[res.case.isin(ids)]
        groups = [("all", g_all)] + [(str(int(c)) if float(c).is_integer() else str(c), g) for c, g in g_all.groupby("config")]
        for cfgname, g in groups:
            if len(g) == 0:
                continue
            n_co = int(g.use_co.astype(bool).sum()) if "use_co" in g else len(g)  # T142: cases whose CO counts (every set, also those scored on all cases)
            row = {"set": name, "config": cfgname, "n": len(g), "n_co": n_co}
            for key, mod, meas in (("nox", "EI_NOx_model", "ei_nox_meas"), ("co", "EI_CO_model", "ei_co_meas")):
                if key == "co" and name not in extra and "use_co" in g:  # D37 (B): CO metrics only over cases whose CO counts in the loss
                    gg = g[g.use_co.astype(bool)]
                else:
                    gg = g
                lnr = np.log(gg[mod] / gg[meas])
                row[f"rms_r_{key}"] = float(np.sqrt(np.mean(gg[f"r_{key}_raw"] ** 2)))
                row[f"median_ratio_{key}"] = float(np.exp(np.median(lnr)))
                row[f"frac_inside_{key}"] = float(np.mean(np.abs(lnr) <= band_sigmas * sigma[key]))
                row[f"frac_inside_factor2_{key}"] = float(np.mean(np.abs(lnr) <= np.log(2.0)))
                row[f"sigma_fit_{key}"] = float((sigma_fit or sigma)[key])
                row[f"n_clipped_{key}"] = int(gg[f"clipped_{key}"].sum())
            row["note"] = {"H-PO": ("CO excluded from the loss (D37 B); in CAL for NOx" if name in extra else "CO reported as a bound only (crn 13.4)"), "H-LEAN": "prediction outside the calibration range; model limit (crn 16)"}.get(name, "")
            rows.append(row)
    return pd.DataFrame(rows)


def final_figure(res: pd.DataFrame, sets: Mapping[str, np.ndarray], path, sigma: Mapping[str, float]) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    label = {c: "unassigned" for c in res.case}
    for n, ids in sets.items():
        if n == "H-ERA":
            continue
        for c in ids:
            label[c] = n
    colors = {"CAL": "tab:blue", "H-T": "tab:cyan", "H-HEFA": "tab:green", "H-GS190": "tab:orange", "H-PO": "tab:red", "H-LEAN": "tab:purple", "unassigned": "tab:gray"}
    fig, axes = plt.subplots(1, 2, figsize=(11, 5))
    for ax, key, mod, meas, name in zip(axes, ("nox", "co"), ("EI_NOx_model", "EI_CO_model"), ("ei_nox_meas", "ei_co_meas"), ("EI NOx (as NO2) [g/kg]", "EI CO [g/kg]")):
        for s in colors:
            g = res[res.case.map(label) == s]
            if len(g):
                ax.scatter(g[meas], g[mod], s=18, c=colors[s], alpha=0.8, label=f"{s} (n={len(g)})")
        lo, hi = res[[meas, mod]].min().min() * 0.6, res[[meas, mod]].max().max() * 1.6
        xs = np.array([lo, hi])
        ax.plot(xs, xs, "k-", lw=1)
        for f in (np.exp(2 * sigma[key]), 1 / np.exp(2 * sigma[key])):
            ax.plot(xs, xs * f, "k--", lw=0.7)
        ax.set(xscale="log", yscale="log", xlim=(lo, hi), ylim=(lo, hi), xlabel=f"measured {name}", ylabel=f"model {name}", title=f"{name} (dashed: +/- 2 sigma_ln)")
    axes[0].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
