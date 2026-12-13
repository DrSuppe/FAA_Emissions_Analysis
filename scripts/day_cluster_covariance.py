#!/usr/bin/env python
"""Day-clustered (cluster-robust sandwich) covariance of the least-squares fit (docs/specs/t93_uncertainty.md, Definitions).

    python scripts/day_cluster_covariance.py --run <run> [--config <yaml>] [--workers 8] [--smoke]

Needs <run>/fit.json (theta*). Evaluates the unit-box forward-difference Jacobian at theta* (h = optimizer.diff_step),
then with Huber weights w_i and residuals r_i:
    A = J^T W J,  V_iid = pinv(A),  g_d = sum_{i in day d} w_i r_i J_i,
    V_cl = V_iid (sum_d g_d g_d^T) V_iid * G/(G-1)        (G = number of test days; Cameron & Miller 2015, CR1-style).
Both are converted to theta units with lsq_fit.sigma_theta. G < 20-30 makes cluster-robust SEs biased low.
Writes <run>/uncertainty/day_cluster.json and <run>/uncertainty/jacobian.csv. --smoke: first 3 CAL cases (code path only).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", required=True)
    ap.add_argument("--config", help="calibration config (default configs/calibration.yaml)")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--smoke", action="store_true", help="first 3 CAL cases only (numbers meaningless)")
    a = ap.parse_args()

    from faa_emissions_analysis.calibration import lsq_fit
    from faa_emissions_analysis.calibration import morris_setup as ms
    from faa_emissions_analysis.calibration.context import make_context
    from faa_emissions_analysis.calibration.fit import Box
    from faa_emissions_analysis.calibration.objective import Objective

    run = Path(a.run).resolve()
    fit = json.loads((run / "fit.json").read_text())
    ctx = make_context(a.config, str(run))
    cfg, names = ctx.cfg, ctx.names
    delta, h = float(cfg["loss"]["delta"]), float(cfg["optimizer"].get("diff_step", 1e-2))
    theta = np.array([fit["theta"][n] for n in names], float)
    box = Box(ctx.box.lo, ctx.box.hi)
    cal = list(ctx.sets["CAL"])[:3] if a.smoke else list(ctx.sets["CAL"])
    runner = ms.ModelRunner(ctx.cases, a.workers, stage="fit", solver=cfg.get("solver"), params=ctx.params, config_path=str(REPO / cfg["network_config"]))
    try:
        obj = Objective(ctx.targets, ctx.sigma_fit, cal, runner, cfg["cells"]["fit"], cfg["clip"], cfg.get("loss"))
        order: list = []  # case order of the residual table, which fixes the row order of the residual vector (NOx, CO interleaved per case)

        def resid(th):
            res = obj.residuals(th)
            if not order:
                order.extend(res["case"].astype(float).tolist())
            return lsq_fit.residual_vector(res)

        ev = lsq_fit.Evaluator(resid, box, delta, verbose=False)
        x = box.to_unit(theta)
        J = lsq_fit.fd_jacobian(ev, x, h)
        r = ev.r(x)
    finally:
        runner.close()

    case = np.repeat(np.array(order, float), 2)
    species = np.tile(np.array(["NOx", "CO"]), len(order))
    assert len(case) == len(r) == J.shape[0], (len(case), len(r), J.shape)
    cdf = ctx.cases.copy()
    cdf["case"] = cdf["case"].astype(float)
    date = pd.Series(cdf.set_index("case")["test_date"]).reindex(case).astype(str).to_numpy()
    if pd.isna(pd.Series(date)).any() or (date == "nan").any():
        raise SystemExit("some CAL cases have no test_date in cases.csv")

    w = lsq_fit.robust_weights(r, delta)
    A = (J * w[:, None]).T @ J
    V_iid = np.linalg.pinv(A)
    days = sorted(set(date))
    G = len(days)
    meat = np.zeros_like(A)
    for d in days:
        g = ((w * r)[date == d, None] * J[date == d]).sum(axis=0)
        meat += np.outer(g, g)
    V_cl = V_iid @ meat @ V_iid * (G / (G - 1) if G > 1 else np.nan)
    s_iid, s_cl = lsq_fit.sigma_theta(V_iid, box), lsq_fit.sigma_theta(V_cl, box)

    out = run / "uncertainty"
    out.mkdir(exist_ok=True)
    rec = {"smoke": a.smoke, "theta": dict(zip(names, theta.tolist())), "sigma_iid": dict(zip(names, s_iid.tolist())), "sigma_cl": dict(zip(names, s_cl.tolist())),
           "inflation": dict(zip(names, (s_cl / s_iid).tolist())), "G": G, "n_rows": int(len(r)), "h": h, "n_cal": len(order), "loss_delta": delta,
           "fit_json_sigma_theta": fit.get("sigma_theta"), "days": {d: int((date == d).sum()) for d in days},
           "note": "cluster-robust SEs with G < 20-30 are biased low; V_cl = A^-1 (sum_d g_d g_d^T) A^-1 G/(G-1)"}
    (out / "day_cluster.json").write_text(json.dumps(rec, indent=2))
    jdf = pd.DataFrame(J, columns=names)
    jdf.insert(0, "test_date", date)
    jdf.insert(0, "species", species)
    jdf.insert(0, "case", case)
    jdf.to_csv(out / "jacobian.csv", index=False)
    print(f"G {G} days, {len(r)} rows, h {h}; n_eval {len(ev.hist)}")
    print(pd.DataFrame({"sigma_iid": s_iid, "sigma_cl": s_cl, "inflation": s_cl / s_iid}, index=names).to_string())
    print(f"fit.json sigma_theta: {fit.get('sigma_theta')}")


if __name__ == "__main__":
    main()
