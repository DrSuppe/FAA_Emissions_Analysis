#!/usr/bin/env python3
"""Reduce the FTIR PRN files to one emissions row per case (spec docs/specs/reduction.md, unit U3).

Reads cases.csv and the PRN files (read-only), writes under data/processed/emissions/<date>_<githash>/:
emissions_cases.csv, validation.csv, run.json, README.md, carbon_closure.png, ei_vs_phi.png.
Validation: legacy-mode results against the sheet columns of cases.csv (5 %) and, when the kaysert workbook
is reachable, against its PerTest sheet (1e-6 relative).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from faa_emissions_analysis._yaml import load_yaml  # noqa: E402
from faa_emissions_analysis.reduction.fuel_props import load_fuels  # noqa: E402
from faa_emissions_analysis.reduction.pipeline import compare_pertest, reduce_cases  # noqa: E402

# our legacy-mode column -> sheet column of cases.csv
SHEET_MAP = {
    "co2_pct_wet": "co2_pct_wet", "o2_pct_wet": "o2_pct_wet", "h2o_pct_wet": "h2o_pct_wet",
    "co_ppm_wet": "co_ppm_wet", "no_ppm_wet": "no_ppm_wet", "no2_ppm_wet": "no2_ppm_wet",
    "uhc_ppm_wet": "uhc_ppm_wet", "ei_co_g_kg": "ei_co_g_kg", "ei_no_g_kg": "ei_no_g_kg",
    "ei_no2_g_kg": "ei_no2_g_kg", "ei_nox_g_kg": "ei_nox_g_kg", "ei_uhc_g_kg": "ei_uhc_g_kg",
    "eta_b_pct": "eta_b_pct",
}


def git_hash() -> str:
    """`git describe --always --dirty` (suffix -dirty when tracked files have uncommitted changes)."""
    try:
        return subprocess.run(["git", "describe", "--always", "--dirty"], cwd=ROOT, capture_output=True, text=True,
                              check=True).stdout.strip()
    except Exception:
        return "nogit"


def validate(red: pd.DataFrame, cases: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """Rows: (reference, column, n, max relative error, worst case). Sheet reference always; PerTest if readable."""
    rows = []
    ref = cases.set_index("case")
    for ours, theirs in SHEET_MAP.items():
        a = red.set_index("case")[ours]
        b = ref.loc[a.index, theirs]
        ok = a.notna() & b.notna() & (b != 0)
        if not ok.any():
            continue
        err = ((a[ok] - b[ok]) / b[ok]).abs()
        rows.append({"reference": "sheet", "column": ours, "n": int(ok.sum()), "max_rel_err": float(err.max()),
                     "worst_case": err.idxmax(), "tolerance": cfg["validation"]["sheet_rel_tol"]})
    pt = Path(cfg["paths"]["pertest_xlsx"])
    if pt.exists():
        per = pd.read_excel(pt, sheet_name=cfg["paths"]["pertest_sheet"])
        rows += compare_pertest(red, per, cfg).to_dict("records")
    return pd.DataFrame(rows)


def figures(red: pd.DataFrame, out: Path) -> None:
    colors = {"Jet A": "#1f77b4", "HEFA": "#2ca02c", "GS190": "#d95f02", "UNMAPPED": "#7f7f7f"}
    fig, ax = plt.subplots(1, 2, figsize=(11, 4), constrained_layout=True)
    for fu, g in red.groupby("fuel"):
        ax[0].plot(g["case"], g["beta_n2"], ".", color=colors.get(fu), label=fu)
        ax[1].plot(g["case"], g["ei_nox_ratio_metered_cb"], ".", color=colors.get(fu), label=fu)
    ax[0].axhline(1, color="k", lw=0.5)
    ax[1].axhline(1, color="k", lw=0.5)
    ax[0].set(xlabel="case", ylabel="beta_N2 (film N2 share in sample)")
    ax[1].set(xlabel="case", ylabel="EI_NOx metered / carbon balance")
    ax[0].legend()
    fig.savefig(out / "carbon_closure.png", dpi=150)
    plt.close(fig)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4), constrained_layout=True)
    tf = red["t_fuel_avg_k"] if "t_fuel_avg_k" in red else pd.Series(np.nan, index=red.index)
    for fu, g in red.groupby("fuel"):
        for i, (col, lab) in enumerate((("ei_nox_g_kg", "EI NOx [g/kg]"), ("ei_co_g_kg", "EI CO [g/kg]"))):
            hot = tf.loc[g.index] > 400 if tf.notna().any() else pd.Series(False, index=g.index)
            ax[i].plot(g.loc[~hot, "phi_metered"], g.loc[~hot, col], "o", ms=4, color=colors.get(fu), label=fu)
            ax[i].plot(g.loc[hot, "phi_metered"], g.loc[hot, col], "^", ms=5, color=colors.get(fu))
            ax[i].set(xlabel="phi_total (metered)", ylabel=lab)
    ax[1].set_yscale("log")
    ax[0].legend()
    fig.savefig(out / "ei_vs_phi.png", dpi=150)
    plt.close(fig)


def steadiness_figure(red: pd.DataFrame, out: Path) -> None:
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.5), constrained_layout=True)
    for a, c, lim, lab in ((ax[0], "co2_trend_rel", 0.02, "CO2"), (ax[1], "nox_trend_rel", 0.05, "NOx")):
        v = red[c].abs().dropna()
        a.hist(v, bins=40)
        a.axvline(lim, color="r", lw=1)
        a.set(xlabel=f"|{lab} relative trend over window|", ylabel="cases", title=f"{lab}: red = drift threshold {lim}")
    fig.savefig(out / "steadiness.png", dpi=150)
    plt.close(fig)


def era(row: pd.Series) -> str:
    if row["fuel"] == "HEFA":
        return "HEFA days"
    y = int(str(row["test_date"])[:4])
    return "Jet A 2026" if y >= 2026 else "2020-21" if y <= 2021 else "2022 to 2025-10 (Jet A, GS190)"


def write_readme(red: pd.DataFrame, val: pd.DataFrame, cfg: dict, out: Path, missing: list, gh: str) -> None:
    mode = str(cfg["water"]["mode"]).lower()
    nflag = int(red["water_condensing"].sum())
    ncorr = int((red["water_factor"] != 1.0).sum())
    water = (f"Water rule: water.mode = {mode}; {nflag} cases flagged water_condensing, {ncorr} of them corrected by the legacy "
             f"re-wetting (waterCorrection.m port), {nflag - ncorr} left uncorrected. Reported EI basis: dry facility air "
             f"(x_H2O,amb = 0); *_humid columns are a sensitivity.")
    red = red.assign(era=red.apply(era, axis=1))
    order = ["2020-21", "2022 to 2025-10 (Jet A, GS190)", "HEFA days", "Jet A 2026"]
    t_era = red.groupby("era").agg(n=("case", "size"), median_phi_sheet_over_metered=("phi_total_sheet_over_metered", "median"),
                                   median_phi_metered=("phi_metered", "median")).reindex(order)
    t_ratio = red.groupby("fuel")["ei_nox_ratio_metered_cb"].describe(percentiles=[.1, .5, .9])
    t_day = red.groupby(["test_date", "fuel"]).agg(n=("case", "size"), median_beta_n2=("beta_n2", "median"),
                                                   median_ei_metered_over_cb=("ei_nox_ratio_metered_cb", "median"),
                                                   median_sheet_carbon_balance_pct=("carbon_balance_pct_sheet", "median"))
    flags = ["water_condensing", "drift_flag", "snr_low", "bad_scans", "short_window", "carbon_closure_out", "fuel_unmapped",
             "line_test_candidate", "sheet_has_ei", "window_inverted"]
    dev = red.assign(dev=red["beta_n2"] - red.groupby("test_date")["beta_n2"].transform("median"))
    chk = dev[dev["dev"].abs() > 0.2][["case", "test_date", "beta_n2", "dev"]]
    lines = [f"# Emissions reduction {out.name}", "", f"Code hash (git describe --always --dirty): {gh}.",
             f"{len(red)} cases reduced, {len(missing)} skipped (PRN not found).", "", water, "",
             "Equivalence ratio: phi_metered = (m_fuel / m_air) / FAR_st(H/C) is the reported phi; the sheet phi_total is echoed "
             "as phi_total_sheet. beta_n2 uses all exhaust carbon (CO2 + CO + UHC); beta_n2_co2only is the CO2-only value.", "",
             "## phi_total (sheet) over phi_metered, per era", "", t_era.to_string(), "",
             "## EI_metered / EI_cb (identical for every species by construction; shown for NOx)", "", t_ratio.to_string(), "",
             "## Per day: median beta_n2, EI_metered/EI_cb, sheet carbon balance", "", t_day.to_string(), "",
             "## beta_n2 per fuel", "", red.groupby("fuel")["beta_n2"].describe(percentiles=[.1, .5, .9]).to_string(), "",
             "## Window check items (beta_n2 more than 0.2 from its day median)", "",
             chk.to_string(index=False) if len(chk) else "(none)", "",
             "## Flags (counts)", "", red[flags].sum().to_string(), "",
             "## Steadiness", "", "steadiness.png shows the histograms of |relative trend| for CO2 and NOx against the drift thresholds; "
             "the table gives the same numbers.", "", red[["co2_trend_rel", "nox_trend_rel", "co_trend_rel"]].abs().describe().to_string(), "",
             "## Validation", "", val.to_string(index=False) if len(val) else "(none)", ""]
    (out / "README.md").write_text("\n".join(lines))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cases", default="data/processed/cases.csv")
    ap.add_argument("--config", default="configs/reduction.yaml")
    ap.add_argument("--out", default=None, help="default data/processed/emissions/<date>_<githash>")
    ap.add_argument("--allow-dirty", action="store_true", help="run on uncommitted changes; hash carries -dirty")
    args = ap.parse_args()
    cfg_path = Path(args.config)
    cfg = load_yaml(cfg_path)
    gh = git_hash()
    if gh.endswith("-dirty") and not args.allow_dirty:
        sys.exit(f"working tree is dirty ({gh}); commit first or pass --allow-dirty")
    out = Path(args.out) if args.out else Path("data/processed/emissions") / f"{dt.date.today().isoformat()}_{gh}"
    if "data/processed" not in out.resolve().as_posix():
        sys.exit("refusing to write outside data/processed/")
    out.mkdir(parents=True, exist_ok=True)
    cases = pd.read_csv(args.cases, low_memory=False)
    fuels = load_fuels(Path(cfg["paths"]["fuels"]))
    prn_dir = Path(cfg["paths"]["prn_dir"])
    red = reduce_cases(cases, cfg, fuels, prn_dir, Path(cfg["paths"]["cache_dir"]))
    missing = red.attrs.get("missing", [])
    if red.empty:
        sys.exit(f"no PRN found in {prn_dir}; nothing reduced ({len(missing)} cases skipped)")
    cfg_hash = hashlib.sha256(cfg_path.read_bytes()).hexdigest()[:12]
    red["code_hash"], red["config_hash"] = gh, cfg_hash
    red.to_csv(out / "emissions_cases.csv", index=False)
    val = validate(red, cases, cfg)
    val.to_csv(out / "validation.csv", index=False)
    figures(red.merge(cases[["case", "t_fuel_avg_k"]], on="case", how="left"), out)
    (out / "run.json").write_text(json.dumps({
        "date": dt.datetime.now().isoformat(timespec="seconds"), "code_hash": gh, "config_hash": cfg_hash,
        "config": str(cfg_path), "cases": str(args.cases), "n_reduced": len(red), "n_missing_prn": len(missing),
        "missing_cases": [int(m) for m in missing], "prn_dir": str(prn_dir),
    }, indent=2))
    steadiness_figure(red, out)
    write_readme(red, val, cfg, out, missing, gh)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
