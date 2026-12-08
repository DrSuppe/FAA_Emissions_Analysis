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
from faa_emissions_analysis.reduction.pipeline import reduce_cases  # noqa: E402

# our legacy-mode column -> sheet column of cases.csv
SHEET_MAP = {
    "co2_pct_wet": "co2_pct_wet", "o2_pct_wet": "o2_pct_wet", "h2o_pct_wet": "h2o_pct_wet",
    "co_ppm_wet": "co_ppm_wet", "no_ppm_wet": "no_ppm_wet", "no2_ppm_wet": "no2_ppm_wet",
    "uhc_ppm_wet": "uhc_ppm_wet", "ei_co_g_kg_legacy": "ei_co_g_kg", "ei_no_g_kg_legacy": "ei_no_g_kg",
    "ei_no2_g_kg_legacy": "ei_no2_g_kg", "ei_nox_g_kg_legacy": "ei_nox_g_kg", "ei_uhc_g_kg_legacy": "ei_uhc_g_kg",
    "eta_b_pct_legacy": "eta_b_pct",
}


def git_hash() -> str:
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True,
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
        # PerTest column names are not known to this code (volume was unmounted at write time): columns
        # shared by name with our table are compared on the case key; extend SHEET_MAP/pertest_map when seen.
        per = pd.read_excel(pt, sheet_name=cfg["paths"]["pertest_sheet"])
        key = next((c for c in per.columns if str(c).lower() in ("case", "case_id", "caseid")), None)
        if key is not None:
            per = per.set_index(key)
            for c in [c for c in red.columns if c in per.columns and c != "case"]:
                a = red.set_index("case")[c].reindex(per.index)
                b = per[c]
                ok = a.notna() & pd.to_numeric(b, errors="coerce").notna()
                if ok.any():
                    bb = pd.to_numeric(b[ok])
                    err = ((a[ok] - bb) / bb.replace(0, np.nan)).abs()
                    rows.append({"reference": "PerTest", "column": c, "n": int(ok.sum()),
                                 "max_rel_err": float(err.max()), "worst_case": err.idxmax(),
                                 "tolerance": cfg["validation"]["pertest_rel_tol"]})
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


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cases", default="data/processed/cases.csv")
    ap.add_argument("--config", default="configs/reduction.yaml")
    ap.add_argument("--out", default=None, help="default data/processed/emissions/<date>_<githash>")
    args = ap.parse_args()
    cfg_path = Path(args.config)
    cfg = load_yaml(cfg_path)
    gh = git_hash()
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
    lines = [f"# Emissions reduction {out.name}", "", f"{len(red)} cases reduced, {len(missing)} skipped (PRN not found).", "",
             "Water rule: flag only (re-wetting not ported). See docs/specs/reduction.md.", "", "## beta_N2 and metered/cb ratios per fuel", "",
             red.groupby("fuel")[["beta_n2", "ei_nox_ratio_metered_cb", "ei_co_ratio_metered_cb"]].describe().T.to_string(), "",
             "## Flags", "", red[["water_condensing", "drift_flag", "snr_low", "bad_scans", "short_window",
                                  "carbon_closure_out", "fuel_unmapped", "line_test_candidate"]].sum().to_string(), "",
             "## Steadiness (trend over window, relative)", "",
             red[["co2_trend_rel", "nox_trend_rel", "co_trend_rel"]].abs().describe().to_string(), "",
             "## Validation", "", val.to_string(index=False) if len(val) else "(none)", ""]
    (out / "README.md").write_text("\n".join(lines))
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
