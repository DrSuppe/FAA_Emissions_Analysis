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


def within_day_ratio(g: pd.DataFrame, log: bool) -> float:
    """Day fixed-effect slope ratio: demean t_fuel and EI per test day, then OLS (model over measured)."""
    x = g.t_fuel_avg_k - g.groupby("test_date").t_fuel_avg_k.transform("mean")
    out = []
    for col in ("EI_NOx_model", "ei_nox_g_kg"):
        y = np.log(g[col]) if log else g[col]
        yd = y - y.groupby(g.test_date).transform("mean")
        out.append((x * yd).sum() / (x * x).sum() if (x * x).sum() > 1e-9 else np.nan)
    return out[0] / out[1]


def group_stats(g: pd.DataFrame, log: bool, B: int, rng):
    Sm, Ss = _daysums(g, "EI_NOx_model", log), _daysums(g, "ei_nox_g_kg", log)
    G = len(Sm)
    sm0, ss0 = _slopes(Sm.sum(0)), _slopes(Ss.sum(0))
    res = dict(n_cases=len(g), n_days=G, ratio=sm0 / ss0 if np.isfinite(sm0) and np.isfinite(ss0) else np.nan,
               slope_model=sm0, slope_meas=ss0, ratio_within_day=within_day_ratio(g, log))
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


def paired(dE: pd.DataFrame, dB: pd.DataFrame, B: int, seed: int) -> pd.DataFrame:
    """Paired comparison E1 - Stage B on the common cases of each group, same day draws for both runs."""
    common = set(dE.case) & set(dB.case)
    dE, dB = dE[dE.case.isin(common)], dB[dB.case.isin(common)]
    rows = []
    for metric, log in (("EI_NOx", False), ("lnEI_NOx", True)):
        for fuel, gE in dE.groupby("fuel"):
            for era in ["all"] + sorted(gE.era.unique()):
                a = gE if era == "all" else gE[gE.era == era]
                b = dB[(dB.fuel == fuel) & dB.case.isin(a.case)]
                a = a[a.case.isin(b.case)]
                if a.empty:
                    continue
                SmE, SmB, Ss = (_daysums(a, "EI_NOx_model", log), _daysums(b, "EI_NOx_model", log),
                                _daysums(a, "ei_nox_g_kg", log))
                G = len(Ss)
                sE, sB, s0 = (_slopes(S.sum(0)) for S in (SmE, SmB, Ss))
                rE, rB = sE / s0, sB / s0
                row = dict(fuel=fuel, era=era, metric=metric, n_cases=len(a), n_days=G, ratio_e1=rE, ratio_stageb=rB,
                           diff=rE - rB, ratio_e1_within_day=within_day_ratio(a, log),
                           ratio_stageb_within_day=within_day_ratio(b, log))
                if G < 3:
                    row.update({k: np.nan for k in ["d_p16", "d_p84", "d_p2.5", "d_p97.5", "P_diff_le_0", "corr_boot"]})
                else:
                    rng = np.random.default_rng(seed)
                    idx = rng.integers(0, G, size=(B, G))
                    cnt = np.stack([np.bincount(r, minlength=G) for r in idx]).astype(float)
                    bs = _slopes(cnt @ Ss)
                    with np.errstate(divide="ignore", invalid="ignore"):
                        x1, x2 = _slopes(cnt @ SmE) / bs, _slopes(cnt @ SmB) / bs
                    ok = np.isfinite(x1) & np.isfinite(x2)
                    df_ = (x1 - x2)[ok]
                    q = np.percentile(df_, [16, 84, 2.5, 97.5])
                    row.update({"d_p16": q[0], "d_p84": q[1], "d_p2.5": q[2], "d_p97.5": q[3],
                                "P_diff_le_0": float((df_ <= 0).mean()), "corr_boot": float(np.corrcoef(x1[ok], x2[ok])[0, 1])})
                rows.append(row)
    return pd.DataFrame(rows)


def fmt(r):
    return "n/a" if not np.isfinite(r) else f"{100 * r:.0f}"


def write_md(df: pd.DataFrame, out: Path, main_label: str, ref_label: str | None, B: int, seed: int, pr: pd.DataFrame | None = None):
    L = [f"# Slope-ratio day bootstrap (B={B}, seed={seed})", "",
         "Ratio = model slope / measured slope of NOx EI vs fuel temperature (pilot_and_main, phi_metered per-fuel band: GS190 0.51-0.56, others 0.47-0.51 (F13), "
         "x = t_fuel_avg_k), % . CI = percentile interval of the day bootstrap; '--' = fewer than 3 test days "
         "(not estimable). `meas slope` = day-bootstrap mean +- std of the measured slope (g/kg/K for EI, 1/K for ln EI): "
         "the measurement-side share of the CI width.", ""]
    for label in df.run.unique():
        s = df[df.run == label]
        L += [f"## Run: {label}", "", "| fuel | era | metric | n cases | n days | ratio % | within-day ratio % | 68 % CI | 95 % CI | meas slope boot mean +- std |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for _, r in s.iterrows():
            ok = np.isfinite(r.p16)
            ci68 = f"{fmt(r.p16)} - {fmt(r.p84)}" if ok else "--"
            ci95 = f"{fmt(r['p2.5'])} - {fmt(r['p97.5'])}" if ok else "--"
            ms = f"{r.meas_slope_boot_mean:.4g} +- {r.meas_slope_boot_std:.2g}" if ok else "--"
            L.append(f"| {r.fuel} | {r.era} | {r.metric} | {r.n_cases} | {r.n_days} | {fmt(r.ratio)} | {fmt(r.ratio_within_day)} | {ci68} | {ci95} | {ms} |")
        L.append("")
    m = df[(df.run == main_label) & np.isfinite(df.p16)]
    ex1 = m[(m["p2.5"] > 1) | (m["p97.5"] < 1)]
    L += ["## Reading", ""]
    L.append(f"1. 95 % CIs excluding 1 (run {main_label}): " + ("; ".join(
        f"{r.fuel}/{r.era}/{r.metric} ({fmt(r.ratio)} %)" for _, r in ex1.iterrows()) or "none") + ".")
    inc = m[~m.index.isin(ex1.index)]
    L.append("2. 95 % CIs containing 1 (not distinguishable from a perfect slope): " + (
        "; ".join(f"{r.fuel}/{r.era}/{r.metric}" for _, r in inc.iterrows()) or "none") + ".")
    L.append("3. Comparing E1 and Stage B by whether one point ratio lies inside the other's CI is NOT valid: the two ratios share "
             "the measured-slope denominator and the same day draws (bootstrap correlation about 0.86). Use the paired table below.")
    wide = m[(m.n_days <= 6)]
    L.append(f"4. {len(wide)} of {len(m)} estimable groups have only 3-6 test days; their percentile CIs are unstable "
             "(draws with a near-zero measured slope give ratios of order +-10, so a CI end can be far from the point value).")
    L.append("5. Case selection is a reverse-engineered reproduction of the F23b set (see script header); "
             "GS190 uses its own phi band 0.51-0.56 (F13).")
    L.append("6. GS190 95 % intervals (3 days, upper end 700-800 %) are not quotable; Stage B's GS190 set has 8 cases vs E1's 9 in the "
             "per-run tables (the paired table uses the common cases only).")
    if pr is not None:
        L += ["", "## Paired comparison E1 - Stage B (common cases, same day draws)", "",
              "Ratios in %, difference in percentage points. P = bootstrap fraction of draws with diff <= 0. Within-day = day "
              "fixed-effect slope ratio (point estimate).", "",
              "| fuel | era | metric | n cases | n days | E1 % | Stage B % | diff pts | 68 % CI | 95 % CI | P(diff<=0) | within-day E1 / B % |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for _, r in pr.iterrows():
            ok = np.isfinite(r["d_p16"])
            c68 = f"{fmt(r['d_p16'])} - {fmt(r['d_p84'])}" if ok else "--"
            c95 = f"{fmt(r['d_p2.5'])} - {fmt(r['d_p97.5'])}" if ok else "--"
            pp = f"{r.P_diff_le_0:.3f}" if ok else "--"
            L.append(f"| {r.fuel} | {r.era} | {r.metric} | {r.n_cases} | {r.n_days} | {fmt(r.ratio_e1)} | {fmt(r.ratio_stageb)} | "
                     f"{fmt(r['diff'])} | {c68} | {c95} | {pp} | {fmt(r.ratio_e1_within_day)} / {fmt(r.ratio_stageb_within_day)} |")
        L += ["", "### Reading of the paired difference", "",
              "- The paired difference answers whether E1 has a steeper model slope than Stage B on the same cases and days; it removes the shared measurement noise that makes the unpaired CIs misleading.",
              "- Limits: both models are held fixed (no refit per draw), so only test-day sampling is propagated, not parameter uncertainty.",
              "- 52 of the 92 E1 Jet A cases are E1 CAL cases, so the E1 side is in-sample for those.",
              "- 60 of the 89 Jet A cases lie on two 2026 days; the all-era result is dominated by them, and 2026 alone has 2 days (not estimable).",
              "- Groups with < 3 days show the point difference only; 3-day groups (HEFA, GS190, Jet A 2021/22/25) have unstable CIs and should not be quoted."]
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
    pr = None
    if len(a.run) == 2:
        pr = paired(load(a.run[0]), load(a.run[1]), a.B, a.seed)
        pr.to_csv(a.out / "slope_paired.csv", index=False)
        print(pr.round(3).to_string())
    write_md(df, a.out, labels[0], "stageb" if "stageb" in labels[1:] else None, a.B, a.seed, pr)
    print(df[["run", "fuel", "era", "metric", "n_cases", "n_days", "ratio", "p16", "p84", "p2.5", "p97.5"]]
          .round(3).to_string())


if __name__ == "__main__":
    main()
