"""Day-bootstrap CIs on the model/measured NOx fuel-temperature slope ratio (spec docs/specs/t93_uncertainty.md).

Slope ratio = OLS slope of model EI_NOx vs fuel temperature / same slope of measured EI_NOx, same cases, per fuel and
per fuel x era (era = year of test_date), for linear EI and ln EI. Bootstrap resamples TEST DAYS with replacement
(cases on a day move together, because day-level errors are shared), recomputes the ratio, B draws.

Case selection reproducing F23b (the original script was not found in the repo; this selection was reverse-engineered
and reproduces Jet A 64/61 %, HEFA 109/89 %, per-era Jet A 2021/22/25/26 = 165/64/90/57 %): pilot_and_main cases with
phi_metered in the per-fuel band of F13 (GS190 0.51-0.56, others 0.47-0.51), x = t_fuel_avg_k (cases.csv), measured EI_NOx = emissions_cases.csv ei_nox_g_kg (U3 run),
model EI_NOx = <run>/model_final.csv EI_NOx_model. Hold-out and CAL cases both included.

Usage: slope_bootstrap.py --run <run_dir> [--run <ref_run_dir> ...] --out <dir> [--seed 0 --B 2000]
The first --run is the main run; a run whose folder name contains "stageb" and not "e1" is the Stage B reference.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
MAIN = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
PHI_BAND = {"GS190": (0.51, 0.56)}  # per-fuel matched-phi band (F13); all other fuels use the default
PHI_DEFAULT = (0.47, 0.51)


def _first_existing(*rel):
    for base in (ROOT, MAIN):
        for r in rel:
            p = base / r
            if p.exists():
                return p
    raise FileNotFoundError(rel)


def load(run: Path) -> pd.DataFrame:
    m = pd.read_csv(run / "model_final.csv", usecols=["case", "test_date", "fuel", "mode", "EI_NOx_model"])
    c = pd.read_csv(_first_existing("data/processed/cases.csv"), usecols=["case", "t_fuel_avg_k"])
    e = pd.read_csv(_first_existing("data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv"),
                    usecols=["case", "phi_metered", "ei_nox_g_kg"])
    d = m.merge(c, on="case", how="left").merge(e, on="case", how="left")
    d = d[d["mode"] == "pilot_and_main"]
    lo = d.fuel.map(lambda f: PHI_BAND.get(f, PHI_DEFAULT)[0])
    hi = d.fuel.map(lambda f: PHI_BAND.get(f, PHI_DEFAULT)[1])
    d = d[(d.phi_metered >= lo) & (d.phi_metered <= hi)]
    d = d.dropna(subset=["t_fuel_avg_k", "ei_nox_g_kg", "EI_NOx_model"])
    d = d[(d.ei_nox_g_kg > 0) & (d.EI_NOx_model > 0)].copy()
    d["era"] = d.test_date.astype(str).str[:4]
    fj = run / "fit.json"
    cal = {float(x) for x in json.loads(fj.read_text()).get("cal_case_ids", [])} if fj.exists() else set()
    d["cal"] = d.case.isin(cal)
    return d


def _slopes(S):
    """S: (..., 5) sums [n, sx, sy, sxx, sxy] -> slope, nan if undefined."""
    n, sx, sy, sxx, sxy = (S[..., i] for i in range(5))
    with np.errstate(divide="ignore", invalid="ignore"):
        sxx_c = sxx - sx * sx / n
        out = (sxy - sx * sy / n) / sxx_c
    return np.where((n >= 2) & (sxx_c > 1e-9), out, np.nan)


def _daysums(g: pd.DataFrame, ycol: str, log: bool):
    x = g.t_fuel_avg_k.to_numpy(float)
    x = x - x.mean()
    y = g[ycol].to_numpy(float)
    y = np.log(y) if log else y
    rows = pd.DataFrame({"day": g.test_date.to_numpy(), "n": 1.0, "sx": x, "sy": y, "sxx": x * x, "sxy": x * y})
    return rows.groupby("day")[["n", "sx", "sy", "sxx", "sxy"]].sum().to_numpy()


def group_stats(g: pd.DataFrame, log: bool, B: int, rng):
    Sm, Ss = _daysums(g, "EI_NOx_model", log), _daysums(g, "ei_nox_g_kg", log)
    G = len(Sm)
    sm0, ss0 = _slopes(Sm.sum(0)), _slopes(Ss.sum(0))
    res = dict(n_cases=len(g), n_days=G, ratio=sm0 / ss0 if np.isfinite(sm0) and np.isfinite(ss0) else np.nan,
               slope_model=sm0, slope_meas=ss0)
    keys = ["p16", "p84", "p2.5", "p97.5", "meas_slope_boot_mean", "meas_slope_boot_std", "n_valid_draws"]
    if G < 3:
        return {**res, **{k: np.nan for k in keys}}
    idx = rng.integers(0, G, size=(B, G))
    cnt = np.stack([np.bincount(r, minlength=G) for r in idx]).astype(float)  # (B, G) day multiplicities
    bm, bs = _slopes(cnt @ Sm), _slopes(cnt @ Ss)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = bm / bs
    r = r[np.isfinite(r)]
    q = np.percentile(r, [16, 84, 2.5, 97.5]) if len(r) else [np.nan] * 4
    bsv = bs[np.isfinite(bs)]
    return {**res, "p16": q[0], "p84": q[1], "p2.5": q[2], "p97.5": q[3],
            "meas_slope_boot_mean": bsv.mean(), "meas_slope_boot_std": bsv.std(ddof=1), "n_valid_draws": len(r)}


def run_all(d: pd.DataFrame, label: str, B: int, seed: int) -> pd.DataFrame:
    rows = []
    for metric, log in (("EI_NOx", False), ("lnEI_NOx", True)):
        for fuel, gf in d.groupby("fuel"):
            groups = [("all", gf)] + [(era, ge) for era, ge in gf.groupby("era")]
            for era, g in groups:
                rng = np.random.default_rng(seed)  # same stream per group: reproducible, order-independent
                rows.append({"run": label, "fuel": fuel, "era": era, "metric": metric,
                             "n_cal": int(g.cal.sum()), **group_stats(g, log, B, rng)})
    return pd.DataFrame(rows)


def fmt(r):
    return "n/a" if not np.isfinite(r) else f"{100 * r:.0f}"


def write_md(df: pd.DataFrame, out: Path, main_label: str, ref_label: str | None, B: int, seed: int):
    L = [f"# Slope-ratio day bootstrap (B={B}, seed={seed})", "",
         "Ratio = model slope / measured slope of NOx EI vs fuel temperature (pilot_and_main, phi_metered per-fuel band: GS190 0.51-0.56, others 0.47-0.51 (F13), "
         "x = t_fuel_avg_k), % . CI = percentile interval of the day bootstrap; '--' = fewer than 3 test days "
         "(not estimable). `meas slope` = day-bootstrap mean +- std of the measured slope (g/kg/K for EI, 1/K for ln EI): "
         "the measurement-side share of the CI width.", ""]
    for label in df.run.unique():
        s = df[df.run == label]
        L += [f"## Run: {label}", "", "| fuel | era | metric | n cases | n days | ratio % | 68 % CI | 95 % CI | meas slope boot mean +- std |",
              "|---|---|---|---|---|---|---|---|---|"]
        for _, r in s.iterrows():
            ok = np.isfinite(r.p16)
            ci68 = f"{fmt(r.p16)} - {fmt(r.p84)}" if ok else "--"
            ci95 = f"{fmt(r['p2.5'])} - {fmt(r['p97.5'])}" if ok else "--"
            ms = f"{r.meas_slope_boot_mean:.4g} +- {r.meas_slope_boot_std:.2g}" if ok else "--"
            L.append(f"| {r.fuel} | {r.era} | {r.metric} | {r.n_cases} | {r.n_days} | {fmt(r.ratio)} | {ci68} | {ci95} | {ms} |")
        L.append("")
    m = df[(df.run == main_label) & np.isfinite(df.p16)]
    ex1 = m[(m["p2.5"] > 1) | (m["p97.5"] < 1)]
    L += ["## Reading", ""]
    L.append(f"1. 95 % CIs excluding 1 (run {main_label}): " + ("; ".join(
        f"{r.fuel}/{r.era}/{r.metric} ({fmt(r.ratio)} %)" for _, r in ex1.iterrows()) or "none") + ".")
    inc = m[~m.index.isin(ex1.index)]
    L.append("2. 95 % CIs containing 1 (not distinguishable from a perfect slope): " + (
        "; ".join(f"{r.fuel}/{r.era}/{r.metric}" for _, r in inc.iterrows()) or "none") + ".")
    if ref_label:
        ref = df[(df.run == ref_label)].set_index(["fuel", "era", "metric"]).ratio
        ex = [f"{r.fuel}/{r.era}/{r.metric} (E1 {fmt(r.ratio)} vs B {fmt(ref.get((r.fuel, r.era, r.metric), np.nan))} %)"
              for _, r in m.iterrows()
              if np.isfinite(ref.get((r.fuel, r.era, r.metric), np.nan))
              and not (r["p2.5"] <= ref[(r.fuel, r.era, r.metric)] <= r["p97.5"])]
        L.append(f"3. 95 % CIs of {main_label} excluding the {ref_label} point ratio: " + ("; ".join(ex) or "none") + ".")
    else:
        L.append("3. No reference run given.")
    wide = m[(m.n_days <= 6)]
    L.append(f"4. {len(wide)} of {len(m)} estimable groups have only 3-6 test days; their percentile CIs are unstable "
             "(draws with a near-zero measured slope give ratios of order +-10, so a CI end can be far from the point value).")
    L.append("5. Case selection is a reverse-engineered reproduction of the F23b set (see script header); "
             "GS190 uses its own phi band 0.51-0.56 (F13).")
    (out / "slope_bootstrap.md").write_text("\n".join(L) + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", action="append", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--B", type=int, default=2000)
    a = ap.parse_args(argv)
    a.out.mkdir(parents=True, exist_ok=True)
    frames, labels = [], []
    for r in a.run:
        lab = "stageb" if ("stageb" in r.name and "e1" not in r.name) else "e1"
        labels.append(lab)
        frames.append(run_all(load(r), lab, a.B, a.seed))
    df = pd.concat(frames, ignore_index=True)
    df.to_csv(a.out / "slope_bootstrap.csv", index=False)
    write_md(df, a.out, labels[0], "stageb" if "stageb" in labels[1:] else None, a.B, a.seed)
    print(df[["run", "fuel", "era", "metric", "n_cases", "n_days", "ratio", "p16", "p84", "p2.5", "p97.5"]]
          .round(3).to_string())


if __name__ == "__main__":
    main()
