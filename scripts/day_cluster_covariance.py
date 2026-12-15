#!/usr/bin/env python
"""Day-clustered (cluster-robust sandwich) covariance of the least-squares fit (docs/specs/t93_uncertainty.md, Definitions).

    python scripts/day_cluster_covariance.py --run <run> [--config <yaml>] [--workers 8] [--smoke]
                                             [--hessian-weights irls|psi] [--reuse-jacobian]

Needs <run>/fit.json (theta*). Evaluates the unit-box forward-difference Jacobian at theta* (h = optimizer.diff_step),
then with Huber residuals r_i and delta = loss.delta:
    score        g_d = sum_{i in day d} psi(r_i) J_i,  psi(r) = w_i r_i  (IRLS weight w_i times r_i, which equals the Huber psi)
    Hessian      A   = J^T diag(h_i) J,  h_i = w_i ("irls": delta/|r| on clipped rows) or psi'(r_i) ("psi": 1 inside delta, 0 on
                 the clipped linear rows; the M-estimator sandwich of Huber 1981). --hessian-weights picks h_i in the
                 reported sigma_iid / sigma_cl / inflation; BOTH weightings are always written (keys *_irls, *_psi). The score
                 always uses psi(r_i) = w_i r_i, whatever the Hessian weights.
    V_iid = pinv(A),  V_cl = V_iid (sum_d g_d g_d^T) V_iid * G/(G-1)   (G = number of test days; CR1, Cameron & Miller 2015).
Both are converted to theta units with lsq_fit.sigma_theta. G < 20-30 makes cluster-robust SEs biased low.
--reuse-jacobian reads <run>/uncertainty/jacobian.csv (and its column `r`, else r_nox/r_co of <run>/residuals_cal_fit.csv
matched on case and species) and runs no model evaluation. --smoke: first 3 CAL cases (code path only).
Writes <run>/uncertainty/day_cluster.json and <run>/uncertainty/jacobian.csv (columns case, species, test_date, r, parameters).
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


def sandwich(J: np.ndarray, r: np.ndarray, date: np.ndarray, delta: float, box, kind: str) -> tuple[np.ndarray, np.ndarray, int]:
    """(sigma_iid, sigma_cl, G) in theta units for Hessian weights `kind` ("irls" or "psi"); the score is always w r."""
    from faa_emissions_analysis.calibration import lsq_fit

    w = lsq_fit.robust_weights(r, delta)
    h = w if kind == "irls" else (np.abs(r) <= delta).astype(float)
    A = (J * h[:, None]).T @ J
    V_iid = np.linalg.pinv(A)
    days = sorted(set(date))
    G = len(days)
    meat = np.zeros_like(A)
    for d in days:
        g = ((w * r)[date == d, None] * J[date == d]).sum(axis=0)
        meat += np.outer(g, g)
    V_cl = V_iid @ meat @ V_iid * (G / (G - 1) if G > 1 else np.nan)
    return lsq_fit.sigma_theta(V_iid, box), lsq_fit.sigma_theta(V_cl, box), G


def row_labels(targets: pd.DataFrame, order) -> tuple[np.ndarray, np.ndarray]:
    """(case, species) per row of lsq_fit.residual_vector: NOx then CO per case, the CO row only when the case's use_co is not False (D37 B)."""
    use = targets.set_index(targets.case.astype(float))["use_co"] if "use_co" in targets else None
    case, species = [], []
    for c in order:
        case.append(c), species.append("NOx")
        if use is None or bool(use.loc[c]):
            case.append(c), species.append("CO")
    return np.array(case, float), np.array(species)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", required=True)
    ap.add_argument("--config", help="calibration config (default configs/calibration.yaml)")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--smoke", action="store_true", help="first 3 CAL cases only (numbers meaningless)")
    ap.add_argument("--hessian-weights", choices=["irls", "psi"], default="psi", help="weights in A for the reported sigma (both are always written)")
    ap.add_argument("--reuse-jacobian", action="store_true", help="read <run>/uncertainty/jacobian.csv, no model evaluation")
    a = ap.parse_args()

    from faa_emissions_analysis.calibration import lsq_fit
    from faa_emissions_analysis.calibration.fit import Box

    run = Path(a.run).resolve()
    fit = json.loads((run / "fit.json").read_text())
    out = run / "uncertainty"
    out.mkdir(exist_ok=True)
    if a.reuse_jacobian:
        from faa_emissions_analysis.calibration.params import ParamSet
        from faa_emissions_analysis.calibration.targets import load_cal_config

        cfg = load_cal_config(a.config)
        ps = ParamSet.from_config(cfg)
        names, box = ps.names, Box(ps.low, ps.high)
        jdf = pd.read_csv(out / "jacobian.csv")
        if "r" not in jdf:  # same row order as the residual table: NOx then CO per case (CO only where use_co); matched on case and species
            res = pd.read_csv(run / "residuals_cal_fit.csv")
            co = res[res["use_co"].astype(bool)] if "use_co" in res else res  # D37 (B): excluded CO terms are not Jacobian rows
            long = pd.concat([res[["case"]].assign(species="NOx", r=res["r_nox"]), co[["case"]].assign(species="CO", r=co["r_co"])])
            jdf = jdf.merge(long, on=["case", "species"], how="left", validate="one_to_one")
            assert jdf["r"].notna().all(), "residuals_cal_fit.csv does not cover every Jacobian row"
        delta, h = float(cfg["loss"]["delta"]), float(cfg["optimizer"].get("diff_step", 1e-2))
        J, r, case, species, date = jdf[names].to_numpy(float), jdf["r"].to_numpy(float), jdf["case"].to_numpy(float), jdf["species"].to_numpy(), jdf["test_date"].astype(str).to_numpy()
        n_cal = len(set(case))
    else:
        from faa_emissions_analysis.calibration import morris_setup as ms
        from faa_emissions_analysis.calibration.context import make_context
        from faa_emissions_analysis.calibration.objective import Objective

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
        case, species = row_labels(ctx.targets, order)  # the same use_co mask as lsq_fit.residual_vector
        assert len(case) == len(r) == J.shape[0], (len(case), len(r), J.shape)
        cdf = ctx.cases.copy()
        cdf["case"] = cdf["case"].astype(float)
        date = pd.Series(cdf.set_index("case")["test_date"]).reindex(case).astype(str).to_numpy()
        if (date == "nan").any():
            raise SystemExit("some CAL cases have no test_date in cases.csv")
        n_cal = len(order)
        jdf = pd.DataFrame(J, columns=names)
        jdf.insert(0, "r", r)
        jdf.insert(0, "test_date", date)
        jdf.insert(0, "species", species)
        jdf.insert(0, "case", case)
        jdf.to_csv(out / "jacobian.csv", index=False)

    s = {k: sandwich(J, r, date, delta, box, k) for k in ("irls", "psi")}
    G = s["psi"][2]
    sel = s[a.hessian_weights]
    days = sorted(set(date))
    rec = {"smoke": a.smoke, "hessian_weights": a.hessian_weights, "theta": {n: fit["theta"][n] for n in names},
           "sigma_iid": dict(zip(names, sel[0].tolist())), "sigma_cl": dict(zip(names, sel[1].tolist())), "inflation": dict(zip(names, (sel[1] / sel[0]).tolist())),
           **{f"sigma_{t}_{k}": dict(zip(names, s[k][i].tolist())) for k in s for i, t in ((0, "iid"), (1, "cl"))},
           "inflation_psi": dict(zip(names, (s["psi"][1] / s["psi"][0]).tolist())), "inflation_irls": dict(zip(names, (s["irls"][1] / s["irls"][0]).tolist())),
           "G": G, "n_rows": int(len(r)), "h": h, "n_cal": n_cal, "n_clipped_rows": int((np.abs(r) > delta).sum()), "loss_delta": delta,
           "fit_json_sigma_theta": fit.get("sigma_theta"), "days": {d: int((date == d).sum()) for d in days}, "reused_jacobian": a.reuse_jacobian,
           "note": "V_cl = A^-1 (sum_d g_d g_d^T) A^-1 G/(G-1) (CR1); score g_d = sum psi(r_i) J_i with psi = w r. With G = 11 the CR1 sandwich is biased low "
                   "(cluster-robust SEs with G < 20-30), so 95 % intervals should use t(G-1) = t(10) = 2.23, not 1.96. psi weights follow Huber 1981 "
                   "(psi' = 0 on clipped rows); irls weights delta/|r| are the Gauss-Newton Hessian of lsq_fit.covariance."}
    (out / "day_cluster.json").write_text(json.dumps(rec, indent=2))
    print(f"G {G} days, {len(r)} rows ({rec['n_clipped_rows']} clipped), h {h}, reported weights: {a.hessian_weights}")
    for k in ("irls", "psi"):
        print(f"\nHessian weights {k}:")
        print(pd.DataFrame({"sigma_iid": s[k][0], "sigma_cl": s[k][1], "inflation": s[k][1] / s[k][0]}, index=names).to_string())
    print(f"\nfit.json sigma_theta: {fit.get('sigma_theta')}")


if __name__ == "__main__":
    main()
