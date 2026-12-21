"""Shared style, data loading and helpers for the paper figures (spec docs/specs/figures.md, U7).

Level rule: nearest of {366, 478, 589} K within 30 K, else "off_level". The spec says it must match
src/faa_emissions_analysis/calibration/targets.py; that module is not merged yet (U6), so the rule is implemented
here as stated and tests/test_paper_figures.py compares against targets.py once it exists.
"""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy import stats  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
RUN = "2026-12-08_0f94eda"
COL1, COL2 = 3.25, 6.75  # in, asmeconf column and text width

# Okabe-Ito colours (colour-blind safe) chosen for distinct greyscale lightness (luma 0.30R+0.59G+0.11B:
# Jet A 87, GS190 119, HEFA 163 of 255) and paired with a marker and a line style, so the fuels stay separable in
# black-and-white print (docs/analysis/figures_bw_2026-12-20.md). Before 2026-12-20: tab10 blue/green/orange, which
# all fall at luma 99-121 and merge in greyscale.
FUEL_COLOURS = {"Jet A": "#0072B2", "HEFA": "#E69F00", "GS190": "#D55E00"}
FUEL_MARKERS = {"Jet A": "o", "HEFA": "s", "GS190": "^"}
FUEL_LS = {"Jet A": "-", "HEFA": "--", "GS190": ":"}
FUEL_LABELS = {"Jet A": "Jet A", "HEFA": "HEFA-SPK", "GS190": "GS190"}
FUELS = list(FUEL_COLOURS)
MODE_MARKERS = {"pilot_and_main": "o", "pilot_only": "^"}
LEVELS = (366.0, 478.0, 589.0)
LEVEL_TOL = 30.0


def assign_level(t_k: float) -> str:
    """Nearest of 366/478/589 K within 30 K -> '366'/'478'/'589', else 'off_level' (also for NaN)."""
    if t_k is None or not np.isfinite(t_k):
        return "off_level"
    c = min(LEVELS, key=lambda lv: abs(t_k - lv))
    return str(int(c)) if abs(t_k - c) <= LEVEL_TOL else "off_level"


def setup_rc() -> None:
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica", "Arial", "Nimbus Sans", "DejaVu Sans"],
        # T256 (2026-12-21, legibility): tick labels 7 -> 8 pt, legend 7 -> 7.5 pt, lines and markers ~1.3x;
        # colours unchanged. In-figure annotations in the figure scripts are >= 7 pt.
        "font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8, "legend.fontsize": 7.5,
        "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.linewidth": 0.7,
        "xtick.major.width": 0.7, "ytick.major.width": 0.7, "xtick.major.size": 3.0, "ytick.major.size": 3.0,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "grid.alpha": 0.25, "grid.linewidth": 0.4,
        "lines.linewidth": 1.3, "lines.markersize": 4.5, "legend.frameon": False, "pdf.fonttype": 42, "ps.fonttype": 42,
        "savefig.dpi": 200,
    })


setup_rc()


def find_data_root() -> Path:
    """data/processed is untracked; in a worktree fall back to the nearest ancestor checkout that has it."""
    for p in [ROOT, *ROOT.parents]:
        if (p / "data/processed/cases.csv").exists():
            return p
    return ROOT


def parse_args(doc: str, argv=None):
    ap = argparse.ArgumentParser(description=doc)
    ap.add_argument("--emissions", type=Path, default=None, help="U3 run folder (default data/processed/emissions/" + RUN + ")")
    ap.add_argument("--out", type=Path, default=ROOT / "docs/paper_ideal/Figures")
    ap.add_argument("--numbers", type=Path, default=ROOT / "docs/figures/paper")
    ap.add_argument("--check", action="store_true", help="print the regression numbers and exit")
    a = ap.parse_args(argv)
    if a.emissions is None:
        a.emissions = find_data_root() / "data/processed/emissions" / RUN
    return a


def load_measured(emissions_dir: Path) -> pd.DataFrame:
    """emissions_cases.csv (carbon-balance EI, phi_metered) joined on `case` with cases.csv (t_fuel_avg_k)."""
    emissions_dir = Path(emissions_dir).resolve()
    em = pd.read_csv(emissions_dir / "emissions_cases.csv")
    sibling = emissions_dir.parents[1] / "cases.csv"  # <data/processed>/emissions/<run> -> <data/processed>/cases.csv
    cases_path = sibling if sibling.exists() else find_data_root() / "data/processed/cases.csv"
    cs = pd.read_csv(cases_path, usecols=["case", "t_fuel_avg_k", "p4_pa"])
    d = em.merge(cs, on="case", how="left").copy()
    d["level"] = [assign_level(t) for t in d["t_fuel_avg_k"]]
    d["test_date"] = pd.to_datetime(d["test_date"])
    return d


P4_BAND_PA = (0.9e6, 1.1e6)  # pilot-and-main fit band, p4_pa from data/processed/cases.csv
P4_LABEL = "0.9-1.1 MPa"


def in_p4_band(d):
    return d["p4_pa"].between(*P4_BAND_PA)


def ols(x, y) -> dict:
    """OLS with the standard error of the slope (scipy.stats.linregress)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    r = stats.linregress(x, y)
    return {"n": len(x), "slope": r.slope, "slope_se": r.stderr, "intercept": r.intercept,
            "x_min": float(x.min()), "x_max": float(x.max())}


def draw_fit(ax, fit: dict, colour, ls="-", lw=1.3):
    """Fit line drawn only over the x-range of the fitted points."""
    xs = np.array([fit["x_min"], fit["x_max"]])
    ax.plot(xs, fit["intercept"] + fit["slope"] * xs, color=colour, ls=ls, lw=lw, zorder=2)


def fuel_handles(fuels=FUELS, counts: dict | None = None):
    from matplotlib.lines import Line2D
    out = []
    for f in fuels:
        lab = FUEL_LABELS[f] + (f" (n={counts[f]})" if counts is not None else "")
        out.append(Line2D([], [], marker=FUEL_MARKERS[f], ls="none", ms=5, color=FUEL_COLOURS[f], label=lab))
    return out


def vcs_hash(path: Path) -> str:
    """Short commit hash of the last commit touching `path` ('uncommitted' if none)."""
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%h", "--", str(path)], cwd=ROOT, capture_output=True,
                             text=True, timeout=10).stdout.strip()
        return out or "uncommitted"
    except Exception:
        return "unknown"


def save(fig, out: Path, name: str) -> list[Path]:
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    paths = []
    for ext in ("pdf", "png"):
        p = out / f"{name}.{ext}"
        fig.savefig(p, bbox_inches="tight", dpi=200)
        paths.append(p)
    plt.close(fig)
    return paths


def finish(a, name: str, numbers: pd.DataFrame, fig=None) -> int:
    """--check prints the regression numbers and exits; otherwise write numbers CSV and the figure."""
    if a.check:
        with pd.option_context("display.width", 220, "display.max_rows", 300, "display.max_columns", 30):
            print(f"--- {name} ---\n{numbers.to_string(index=False)}")
        return 0
    Path(a.numbers).mkdir(parents=True, exist_ok=True)
    p = Path(a.numbers) / f"{name}_numbers.csv"
    numbers.to_csv(p, index=False, float_format="%.6g")
    paths = save(fig, a.out, name)
    print("wrote", *[str(x) for x in paths], str(p))
    return 0
