#!/usr/bin/env python
"""Morris screening of the ten inputs of docs/specs/calibration.md section 4 on the 20-case screening subset.

    python scripts/run_morris.py --out data/processed/calibration/<run>            # about 30 min on 8 workers
    python scripts/run_morris.py --dry-run                                         # prints the plan, runs nothing

Writes morris.csv (input, observable, config, mu_star, sigma, mu, rank), morris_runs.csv (the 110 trajectory points in
physical units, so a re-run is identical), morris_cases.csv (per run and case model output, config carried) and morris.png.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))

from faa_emissions_analysis.calibration import morris_setup as ms  # noqa: E402
from faa_emissions_analysis.calibration.context import make_context  # noqa: E402
from faa_emissions_analysis.calibration.params import ParamSet  # noqa: E402


def plot(df: pd.DataFrame, path: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    d = df[df.config == "all"]
    obs = list(ms.OBSERVABLES)
    fig, axes = plt.subplots(1, len(obs), figsize=(4.2 * len(obs), 4))
    free = {"S0", "S1", "q", "L_e"}
    for ax, o in zip(axes, obs):
        g = d[d.observable == o]
        for _, r in g.iterrows():
            ax.scatter(r.mu_star, r.sigma, c="tab:red" if r.input in free else "tab:blue", s=22)
            ax.annotate(r.input, (r.mu_star, r.sigma), fontsize=7, xytext=(3, 3), textcoords="offset points")
        ax.set(xlabel="mu* (per full input range)", ylabel="sigma", title=o)
    axes[0].scatter([], [], c="tab:red", label="free (fitted)")
    axes[0].scatter([], [], c="tab:blue", label="flow-field / hardware")
    axes[0].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out")
    ap.add_argument("--config")
    ap.add_argument("--workers", type=int)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    ctx = make_context(a.config, a.out)
    cfg, mc = ctx.cfg, ctx.cfg["morris"]
    sub = ms.screening_subset(ctx.targets, mc["subset"])
    groups = ms.group_names(sub)
    n_runs = mc["trajectories"] * (len(mc["inputs"]) + 1)
    print(f"Morris: {len(mc['inputs'])} inputs, {mc['trajectories']} trajectories, {n_runs} evaluations x {len(sub)} cases, "
          f"{cfg['cells']['screening']} cells, configs {groups}; out {ctx.out}")
    if a.dry_run:
        print(sub[["case", "fuel", "mode", "config", "phi_metered", "t_fuel_k"]].to_string(index=False))
        return
    workers = a.workers or cfg["workers"]
    runner = ms.ModelRunner(ctx.cases, workers, stage="screening", solver=cfg.get("solver"), params=ParamSet.legacy())
    (ctx.out / "run.json").write_text(json.dumps({"stage": "screening", "cells": cfg["cells"]["screening"], "solver": runner.tolerance}, indent=2))
    runs, case_rows, t0 = [], [], time.perf_counter()

    def model_fn(unit: dict) -> np.ndarray:
        free, ov = ms.unit_to_values(unit, cfg)
        theta = [free["S0"], free["S1"], free["q"], free["L_e"]]
        model = runner.run(theta, sub.case.tolist(), cfg["cells"]["screening"], ov)
        o = ms.observables(model, sub)
        k = len(runs)
        runs.append({"run": k, **{f"unit_{n}": v for n, v in unit.items()}, **free, **ov})
        keep = model[[c for c in ("case", "config", "mode", "fuel", "EI_NOx_model", "EI_CO_model", "T_sample_k", "T_M3", "error") if c in model]].copy()
        keep.insert(0, "run", k)
        case_rows.append(keep)
        print(f"  run {k + 1}/{n_runs}  t={time.perf_counter() - t0:.0f}s", flush=True)
        return np.array([o[(ob, g)] for ob in ms.OBSERVABLES for g in groups], float)

    res = ms.run_morris(model_fn, cfg, groups)
    runner.close()
    res.to_csv(ctx.out / "morris.csv", index=False)
    pd.DataFrame(runs).to_csv(ctx.out / "morris_runs.csv", index=False)
    pd.concat(case_rows).to_csv(ctx.out / "morris_cases.csv", index=False)
    sub.to_csv(ctx.out / "morris_subset.csv", index=False)
    plot(res, ctx.out / "morris.png")
    print(f"done in {time.perf_counter() - t0:.0f}s -> {ctx.out}")
    print(res[res.config == "all"].pivot(index="input", columns="observable", values="mu_star").round(4).to_string())


if __name__ == "__main__":
    main()
