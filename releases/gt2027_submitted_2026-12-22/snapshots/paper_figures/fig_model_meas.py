"""Figure 5 (fig:model_meas): measured vs model EI NOx and EI CO after calibration, log-log, colour by set.

Input: the U6 calibration run folder (residuals_final.csv, fit.json, holdout.csv). Read-only.
Sets follow calibration/report.py final_figure: the `set` column may hold several memberships separated by ';'
(e.g. 'CAL;H-ERA'); H-ERA is an overlapping era hold-out and is not a colour, so each case is coloured by its first
non-H-ERA membership; cases with none are grey 'other' (unassigned, e.g. off-level Jet A).
Bands: factor 2 (dotted) and +/- 2 sigma_ln (dashed), sigma_ln = fit.json sigma_ln.nox / .co (the floors used in the fit).
"Inside 2 sigma_ln" is |ln(model/measured)| <= 2 sigma_ln. The numbers CSV is compared with holdout.csv by the test.
NB: the first fit (2026-12-08_c1fc4e6) is unconverged; regenerate after the re-fit (D21).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _style as S  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, FormatStrFormatter, NullFormatter  # noqa: E402

NAME = "model_meas"
CAL_RUN = "2026-12-11_stageb"
SETS = ["CAL", "H-T", "H-HEFA", "H-GS190", "H-PO", "H-LEAN", "H-P20"]  # H-LEAN (phi < 0.42) and H-P20 are shown as their own sets
# Okabe-Ito (colour-blind safe); distinct from the fuel colours because here colour means set, not fuel.
SET_COLOURS = {"CAL": "#0072B2", "H-T": "#56B4E9", "H-HEFA": "#009E73", "H-GS190": "#D55E00", "H-PO": "#CC79A7", "H-LEAN": "#E69F00", "H-P20": "#000000", "H-ERA": "#999933", "other": "0.6"}
SET_MARKERS = {"CAL": "o", "H-T": "s", "H-HEFA": "D", "H-GS190": "^", "H-PO": "v", "H-LEAN": "X", "H-P20": "P", "H-ERA": "o", "other": "o"}
OBS = {"nox": ("ei_nox_meas", "EI_NOx_model", r"EI$_{\mathrm{NOx}}$"), "co": ("ei_co_meas", "EI_CO_model", r"EI$_{\mathrm{CO}}$")}


def default_calibration() -> Path:
    return S.find_data_root() / "data/processed/calibration" / CAL_RUN


def memberships(s) -> set:
    return set() if pd.isna(s) else set(str(s).split(";"))


def plot_label(s) -> str:
    m = sorted((x for x in memberships(s) if x != "H-ERA"), key=lambda x: (x == "CAL", x))  # D37 (B): a case in CAL and H-PO is drawn as H-PO
    return m[0] if m else ("H-ERA" if "H-ERA" in memberships(s) else "other")


def numbers_table(res: pd.DataFrame, sigma: dict) -> pd.DataFrame:
    rows = []
    for key, (meas, mod, _) in OBS.items():
        ln = np.log(res[mod] / res[meas])
        for name in SETS + ["H-ERA"]:
            sel = res["set"].map(lambda s: name in memberships(s))
            if key == "co" and name == "CAL" and "use_co" in res:  # D37 (B): CAL CO metrics only over cases whose CO counts in the loss
                sel &= res["use_co"].astype(bool)
            g = ln[sel].dropna()
            rows.append({"set": name, "observable": key, "n": len(g), "median_ratio": float(np.exp(g.median())),
                         "frac_inside_2sigma": float((g.abs() <= 2 * sigma[key]).mean()),
                         "frac_inside_factor2": float((g.abs() <= np.log(2)).mean()), "sigma_ln": sigma[key]})
    return pd.DataFrame(rows)


def main(argv=None) -> int:
    pre = argparse.ArgumentParser(add_help=False)
    pre.add_argument("--calibration", type=Path, default=None,
                     help="U6 calibration run folder (default data/processed/calibration/" + CAL_RUN + ")")
    pre_a, rest = pre.parse_known_args(argv)
    a = S.parse_args(__doc__, rest)
    cal = Path(pre_a.calibration) if pre_a.calibration else default_calibration()
    res = pd.read_csv(cal / "residuals_final.csv")
    fit = json.loads((cal / "fit.json").read_text())
    sigma = {"nox": fit["sigma_ln"]["nox"], "co": fit["sigma_ln"]["co"]}
    num = numbers_table(res, sigma)
    if a.check:
        return S.finish(a, NAME, num)
    res["lab"] = res["set"].map(plot_label)
    fig, axes = plt.subplots(1, 2, figsize=(S.COL2, 3.2))
    for ax, (key, (meas, mod, name)) in zip(axes, OBS.items()):
        v = res[[meas, mod]]
        lo, hi = v.min().min() * 0.7, v.max().max() * 1.4
        xs = np.array([lo, hi])
        for lab in ["other", "H-ERA"] + SETS:  # grey underneath
            g = res[res.lab == lab]
            if len(g):
                ax.scatter(g[meas], g[mod], s=9, marker=SET_MARKERS[lab], color=SET_COLOURS[lab], alpha=0.8, lw=0,
                           zorder=2 if lab == "other" else 3)
        ax.plot(xs, xs, color="k", lw=0.8, zorder=1)
        for f in (2.0, 0.5):
            ax.plot(xs, xs * f, color="k", ls=":", lw=0.8, zorder=1)
        for f in (np.exp(2 * sigma[key]), np.exp(-2 * sigma[key])):
            ax.plot(xs, xs * f, color="k", ls="--", lw=0.7, zorder=1)
        ax.set(xscale="log", yscale="log", xlim=(lo, hi), ylim=(lo, hi),
               xlabel=f"measured {name} (g/kg)", ylabel=f"model {name} (g/kg)")
        ax.set_aspect("equal", adjustable="box")
        # plain tick labels, no minor labels: the default log minor labels overlapped (e.g. 3x10^1 / 4x10^1)
        ticks = [t for t in (1, 2, 5, 10, 20, 50, 100, 200) if lo <= t <= hi]
        for axis in (ax.xaxis, ax.yaxis):
            axis.set_major_locator(FixedLocator(ticks))
            axis.set_major_formatter(FormatStrFormatter("%g"))
            axis.set_minor_formatter(NullFormatter())
    n = res.lab.value_counts()
    pretty = {"other": "off-level, in no set", "H-ERA": "era check only", "CAL": "calibration", "H-T": "Jet A 478 K",
              "H-HEFA": "HEFA-SPK", "H-GS190": "GS190", "H-PO": "pilot-only", "H-LEAN": r"lean, $\phi<0.42$",
              "H-P20": "2 MPa"}  # paper names of the sets (Table holdout), no internal set IDs on the figure
    h = [Line2D([], [], marker=SET_MARKERS[k], ls="none", ms=4, color=SET_COLOURS[k], label=f"{pretty.get(k, k)} (n={int(n.get(k, 0))})")
         for k in SETS + ["H-ERA", "other"]]
    h += [Line2D([], [], color="k", lw=0.8, label="1:1"), Line2D([], [], color="k", ls=":", lw=0.8, label="factor 2"),
          Line2D([], [], color="k", ls="--", lw=0.7, label=r"$\pm2\sigma_{\ln}$")]
    axes[1].legend(handles=h, loc="upper left", fontsize=6.5, handlelength=1.6, labelspacing=0.25, borderaxespad=0.2)
    fig.tight_layout()
    return S.finish(a, NAME, num, fig)


if __name__ == "__main__":
    sys.exit(main())
