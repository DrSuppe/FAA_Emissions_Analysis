#!/usr/bin/env python
"""Stage B phase 1: quadrature resolution study (spec docs/specs/crn_stage_b.md 1.5) and the case-62 jump test (6.1).

    OMP_NUM_THREADS=1 PYTHONPATH=src python scripts/stageb_smoothness_study.py all --workers 4

Writes data/processed/diagnostics/2026-12-11_stageb_phase1/{resolution.csv, jump.csv, README.md}.
Legacy = Gauss-Hermite with N nodes in the main bank (smoothing off, hard S floor). Smoothed = extinction-split
quadrature with N_b burning nodes plus the extinguished node, softplus S floor (eps 0.01), 2 passes.
All runs: 10 PFR cells per segment, fit-stage solver tolerances (rtol 1e-7, atol 1e-12) as in the drift analysis.
"""

from __future__ import annotations

import argparse
import dataclasses
import multiprocessing as mp
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))
OUT = REPO / "data" / "processed" / "diagnostics" / "2026-12-11_stageb_phase1"

CASES6 = [62.0, 31.0, 21.0, 51.0, 15.0, 228.0]
NS = [3, 5, 9, 17]
THETA_D21 = dict(S0=0.40, S1=-0.0017, q=3.0, L_e=0.52)  # spec 2.3: D21 theta
# jump pair of the drift analysis (D27 evaluations 74 and 101, docs/analysis/fit_drift_2026-12-10/exp_jump.csv)
E74 = dict(S0=0.390342, S1=-0.001674, q=4.55619, L_e=0.505430)
E101 = dict(S0=0.389677, S1=-0.001669, q=4.55494, L_e=0.503453)
# unit-box ranges of the D27 fit (configs/calibration_d27.yaml): S0 [0, 0.5], S1 [-8e-3, 2e-3], q [0, 8], L_e [0.1, 2]
RANGE = {"S0": (0.0, 0.5), "S1": (-8.0e-3, 2.0e-3), "q": (0.0, 8.0), "L_e": (0.1, 2.0)}
SIGMA_CO, HUBER_DELTA, J_NORM = 0.224, 2.0, 114.0  # case-62 sigma_fit and J normalisation, REPORT.md section 2
THRESH_J, THRESH_STEP = 0.01, 2.0e-3


def md(df: pd.DataFrame, index: bool = True) -> str:
    """Plain markdown table (no tabulate dependency)."""
    d = df.reset_index() if index else df
    cols = [" / ".join(map(str, c)) if isinstance(c, tuple) else str(c) for c in d.columns]
    rows = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in d.iterrows():
        rows.append("| " + " | ".join(f"{v:.4g}" if isinstance(v, (float, np.floating)) else str(v) for v in r) + " |")
    return "\n".join(rows)


def unit_dist(a: dict, b: dict) -> float:
    return float(np.sqrt(sum(((a[k] - b[k]) / (RANGE[k][1] - RANGE[k][0])) ** 2 for k in RANGE)))


def huber_rho(r: float) -> float:
    r = abs(r)
    return r * r if r <= HUBER_DELTA else 2.0 * HUBER_DELTA * r - HUBER_DELTA**2


def _worker(job):
    from faa_emissions_analysis.calibration.overrides import apply_overrides
    from faa_emissions_analysis.model.case_inputs import build_case_inputs
    from faa_emissions_analysis.model.network import run_case
    from faa_emissions_analysis.model.network_config import load_network_config
    from faa_emissions_analysis.model.network_types import FreeParameters

    case, theta, scheme, n, tag = job
    cfg = apply_overrides(load_network_config(REPO / "configs" / "crn_stage_a.yaml"), {"solver_rtol": 1e-7, "solver_atol": 1e-12}, 10)
    d = cfg.defaults
    if scheme == "legacy":
        secs = tuple(dataclasses.replace(s, n_bins=n) if s.name == "main" else s for s in cfg.sections)
        cfg = dataclasses.replace(cfg, sections=secs)
    else:
        q = {**d.quadrature, "scheme": "extinction_split", "n_burning": n}
        cfg = dataclasses.replace(cfg, defaults=dataclasses.replace(d, quadrature=q, s_floor={"kind": "softplus", "eps": 0.01}))
    row = pd.read_csv(REPO / "data" / "processed" / "cases.csv")
    row = row[row.case.astype(float) == case].iloc[0].to_dict()
    ci = build_case_inputs(row, cfg)
    t0 = time.perf_counter()
    out = dict(tag=tag, case=case, scheme=scheme, n=n, **theta, ei_co_meas=row["ei_co_g_kg"], ei_nox_meas=row["ei_nox_g_kg"])
    try:
        r = run_case(ci, cfg, FreeParameters(**theta))
        out.update(EI_NOx=float(r.ei["EI_NOx"]), EI_CO=float(r.ei["EI_CO"]), error=r.error,
                   lost=r.closure.get("n_burning_started_extinguished", np.nan), passes=r.closure.get("passes_used", np.nan),
                   T_main_min=min(s.T_k for s in r.states if s.name.startswith("M")))
    except Exception as exc:  # noqa: BLE001
        out.update(EI_NOx=np.nan, EI_CO=np.nan, error=f"{type(exc).__name__}: {str(exc)[:120]}", T_main_min=np.nan)
    out["wall_s"] = time.perf_counter() - t0
    return out


def run_jobs(jobs, workers):
    with mp.get_context("spawn").Pool(workers, maxtasksperchild=1) as pool:
        return pd.DataFrame(pool.map(_worker, jobs, chunksize=1))


def resolution(workers: int) -> pd.DataFrame:
    jobs = [(c, THETA_D21, sch, n, "res") for c in CASES6 for sch in ("legacy", "split") for n in NS]
    df = run_jobs(jobs, workers)
    df.to_csv(OUT / "resolution.csv", index=False)
    return df


def jump(workers: int) -> pd.DataFrame:
    pts = [("e74", E74), ("e101", E101)]
    for q in np.round(np.linspace(5.0, 5.5, 6), 3):  # q slice (as exp_c62 in the drift analysis)
        pts.append((f"q{q:.2f}", {**E74, "q": float(q), "S0": 0.390342}))
    for s0 in np.round(np.linspace(0.385, 0.395, 6), 4):  # S0 slice at q 4.55
        pts.append((f"S0_{s0:.4f}", {**E74, "q": 4.55, "S0": float(s0)}))
    jobs = [(62.0, th, sch, 3 if sch == "legacy" else 5, tag) for tag, th in pts for sch in ("legacy", "split")]
    df = run_jobs(jobs, workers)
    df.to_csv(OUT / "jump.csv", index=False)
    return df


def summarise(res: pd.DataFrame | None, jmp: pd.DataFrame | None, timing: dict) -> str:
    L = ["# Stage B phase 1: extinction-split quadrature and softplus S floor", "",
         "Reproduce: `OMP_NUM_THREADS=1 PYTHONPATH=src python scripts/stageb_smoothness_study.py all --workers 4` "
         "(spec docs/specs/crn_stage_b.md 1.5 and 6.1). Legacy = Gauss-Hermite N nodes, hard S floor (smoothing off). "
         "Split = extinction-split, N_b burning nodes + 1 extinguished node, softplus eps 0.01, 2 passes (smoothing on). "
         "10 cells, fit tolerances.", ""]
    if res is not None:
        L += ["## 1. Resolution study (D21 theta, one parameter point; 6 lean CAL cases)", "",
              "Criterion (spec 1.5): |ln EI(N) - ln EI(17)| <= 0.025 NOx, <= 0.05 CO, against the same scheme's N = 17.", ""]
        L += ["| scheme | N (N_b) | max dlnNOx | max dlnCO | worst case (CO) | pass | median wall s |", "|---|---|---|---|---|---|---|"]
        for sch in ("legacy", "split"):
            g17 = res[(res.scheme == sch) & (res.n == 17)].set_index("case")
            for n in NS[:-1]:
                g = res[(res.scheme == sch) & (res.n == n)].set_index("case")
                dn = (np.log(g.EI_NOx) - np.log(g17.EI_NOx)).abs()
                dc = (np.log(g.EI_CO) - np.log(g17.EI_CO)).abs()
                ok = bool((dn <= 0.025).all() and (dc <= 0.05).all())
                L.append(f"| {sch} | {n} | {dn.max():.4f} | {dc.max():.4f} | {int(dc.idxmax())} | {'PASS' if ok else 'FAIL'} | {g.wall_s.median():.1f} |")
            L.append(f"| {sch} | 17 (reference) | - | - | - | - | {g17.wall_s.median():.1f} |")
        L += ["", "Errors: " + str(int((res.error != "").sum())) + " of " + str(len(res)) + " runs failed.", "",
              "Per-case detail (EI at each N):", "", md(res.pivot_table(index=["case", "scheme"], columns="n", values=["EI_NOx", "EI_CO"]).round(3)), ""]
    if jmp is not None:
        L += ["## 2. Case 62 jump test", "",
              "J contribution of case 62 = Huber(ln(EI_CO/meas)/0.224, delta 2)/114 (REPORT.md section 2: sigma_fit 0.224, "
              "Delta rho = 25.2 -> Delta J = 0.221). Step size is the unit-box distance in the D27 box. Acceptance (spec 6.1): "
              f"|dJ| <= {THRESH_J} per {THRESH_STEP:g} unit-box step; last column scales each step to 2e-3 assuming linearity.", ""]
        L += ["| slice | scheme | steps | max step (unit box) | max abs dJ | max abs dJ per 2e-3 | max abs dlnCO per 2e-3 | pass |", "|---|---|---|---|---|---|---|---|"]
        groups = {"pair e74->e101": ["e74", "e101"],
                  "q 5.0-5.5 (S0 0.3903)": [t for t in jmp.tag.unique() if t.startswith("q")],
                  "S0 0.385-0.395 (q 4.55)": [t for t in jmp.tag.unique() if t.startswith("S0_")]}
        detail = []
        for gname, tags in groups.items():
            for sch in ("legacy", "split"):
                g = jmp[(jmp.scheme == sch) & jmp.tag.isin(tags)].sort_values(["S0", "q"] if gname.startswith("S0") else ["q", "S0"])
                if gname.startswith("pair"):
                    g = g.sort_values("S0")
                rows = g.to_dict("records")
                rho = [huber_rho(np.log(r["EI_CO"] / r["ei_co_meas"]) / SIGMA_CO) / J_NORM for r in rows]
                lnc = [np.log(r["EI_CO"]) for r in rows]
                dj, dl, du = [], [], []
                for a, b, ra, rb, la, lb in zip(rows[:-1], rows[1:], rho[:-1], rho[1:], lnc[:-1], lnc[1:]):
                    u = unit_dist(a, b)
                    dj.append(abs(rb - ra))
                    dl.append(abs(lb - la))
                    du.append(u)
                dj, dl, du = np.array(dj), np.array(dl), np.array(du)
                dj2, dl2 = dj * THRESH_STEP / du, dl * THRESH_STEP / du
                ok = bool(dj2.max() <= THRESH_J)
                L.append(f"| {gname} | {sch} | {len(dj)} | {du.max():.2e} | {dj.max():.4f} | {dj2.max():.4f} | {dl2.max():.4f} | {'PASS' if ok else 'FAIL'} |")
                detail.append((gname, sch, g[["tag", "S0", "q", "EI_CO", "EI_NOx", "T_main_min", "wall_s"]].assign(J_co=rho)))
        L += ["", "Note on the scaling: a smooth response scales with step size, so 'per 2e-3' is the fair comparison; a true jump "
              "does not scale (its raw |dJ| stays 0.22 however small the step), so the legacy rows show the raw jump in the 'max abs dJ' column.", ""]
        for gname, sch, g in detail:
            L += [f"### {gname}, {sch}", "", md(g.round(4), index=False), ""]
    L += ["## 3. Run time", "", timing.get("text", ""), ""]
    return "\n".join(L)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=["resolution", "jump", "all", "report"])
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    res = jmp = None
    if a.what in ("resolution", "all"):
        res = resolution(a.workers)
    if a.what in ("jump", "all"):
        jmp = jump(a.workers)
    if a.what == "report":
        res = pd.read_csv(OUT / "resolution.csv") if (OUT / "resolution.csv").exists() else None
        jmp = pd.read_csv(OUT / "jump.csv") if (OUT / "jump.csv").exists() else None
    allr = pd.concat([x for x in (res, jmp) if x is not None])
    timing = {"text": "Median wall-clock per single-case run [s] (4 workers in parallel, so slightly inflated): "
                      + ", ".join(f"{s} N={n}: {allr[(allr.scheme == s) & (allr.n == n)].wall_s.median():.1f}"
                                  for s in ("legacy", "split") for n in sorted(allr[allr.scheme == s].n.unique()))}
    (OUT / "README.md").write_text(summarise(res, jmp, timing), encoding="utf-8")
    print((OUT / "README.md").read_text()[:3000])


if __name__ == "__main__":
    main()
