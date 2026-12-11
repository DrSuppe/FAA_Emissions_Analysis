#!/usr/bin/env python
"""One full-profile point (docs/specs/calibration.md 7): parameter pinned at one of 7 grid values over its range, the
other three re-optimised by Nelder-Mead (maxfev 100). One point per job.

    python scripts/run_profiles.py --out <run> --param S0 --point 3 [--workers 8]
    python scripts/run_profiles.py --out <run> --param S0 --point 3 --dry-run       # prints the arguments, runs nothing
    python scripts/run_profiles.py --out <run> --write-jobs jobs/profiles.sh        # the 28 job lines

Needs <run>/fit.json (theta*). Result: <run>/profiles_full/<param>_<point>.json; merge with scripts/merge_profiles.py.
Jobs: SLURM array `grep -v '^#' jobs/profiles.sh | sed -n "${SLURM_ARRAY_TASK_ID}p" | bash`, or GNU parallel `parallel -j4 < jobs/profiles.sh`.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))

from faa_emissions_analysis.calibration.params import ParamSet  # noqa: E402
from faa_emissions_analysis.calibration.profiles import full_profile_point, grid  # noqa: E402
from faa_emissions_analysis.calibration.targets import load_cal_config  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True)
    ap.add_argument("--param")
    ap.add_argument("--point", type=int)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--config", help="calibration config (default configs/calibration.yaml)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--write-jobs")
    a = ap.parse_args()
    cfg = load_cal_config(a.config)
    ps = ParamSet.from_config(cfg)
    names = ps.names
    n_pts = cfg["profiles"]["points"]
    out = Path(a.out).resolve()
    if a.write_jobs:
        cfg_arg = f" --config {Path(a.config).resolve()}" if a.config else ""
        lines = [f"python scripts/run_profiles.py --out {out} --param {n} --point {k} --workers {a.workers}{cfg_arg}" for n in names for k in range(n_pts)]
        header = ["#!/usr/bin/env bash", f"# {len(lines)} full-profile jobs (docs/specs/calibration.md 7); one line = one job, run from the repo root.",
                  "# SLURM array: #SBATCH --array=1-%d ; body: grep -v '^#' jobs/profiles.sh | sed -n \"${SLURM_ARRAY_TASK_ID}p\" | bash" % len(lines),
                  "# GNU parallel: parallel -j4 < jobs/profiles.sh   (comment lines are no-ops)"]
        p = Path(a.write_jobs)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("\n".join(header + lines) + "\n")
        print(f"wrote {p} ({len(lines)} jobs)")
        return
    if a.param not in names or a.point is None or not 0 <= a.point < n_pts:
        ap.error(f"need --param in {names} and --point in 0..{n_pts - 1}")
    i = names.index(a.param)
    spec = cfg["free"][i]
    value = float(grid(spec["low"], spec["high"], n_pts)[a.point])
    fit = json.loads((out / "fit.json").read_text())
    theta = [fit["theta"][n] for n in names]
    if a.dry_run:
        print(f"dry run: {a.param} = {value:g} (point {a.point} of {n_pts}, range {spec['low']} to {spec['high']}); others start at theta* = {theta}; "
              + (f"fitter least_squares (trf, Huber delta {cfg['loss']['delta']}, xtol_sigma {cfg['optimizer'].get('xtol_sigma', 0.1)}, diff_step {cfg['optimizer'].get('diff_step', 1e-2)}, max_iter {cfg['optimizer'].get('max_iter', 60)}, start from the neighbouring point if done); "
                 if (cfg.get('optimizer') or {}).get('kind') == 'least_squares' else f"maxfev {cfg['profiles']['maxfev_full']}; ")
              + f"result -> {out / 'profiles_full' / f'{a.param}_{a.point}.json'}")
        return
    from faa_emissions_analysis.calibration import morris_setup as ms
    from faa_emissions_analysis.calibration.context import make_context
    from faa_emissions_analysis.calibration.fit import Box
    from faa_emissions_analysis.calibration.objective import Objective

    ctx = make_context(a.config, str(out))
    runner = ms.ModelRunner(ctx.cases, a.workers, stage="fit", solver=ctx.cfg.get("solver"), params=ctx.params, config_path=str(Path(__file__).resolve().parents[1] / ctx.cfg["network_config"]))
    try:
        obj = Objective(ctx.targets, ctx.sigma_fit, ctx.sets["CAL"], runner, cfg["cells"]["fit"], cfg["clip"], cfg.get("loss"))
        d = out / "profiles_full"
        d.mkdir(exist_ok=True)
        if (cfg.get("optimizer") or {}).get("kind") == "least_squares":  # Stage B: the fit stage's fitter; start from the neighbour nearer theta* if it is done
            from faa_emissions_analysis.calibration import lsq_fit

            oc = cfg["optimizer"]
            g = grid(spec["low"], spec["high"], n_pts)
            nb = a.point - 1 if a.point > int(np.argmin(np.abs(g - theta[i]))) else a.point + 1
            start = json.loads((d / f"{a.param}_{nb}.json").read_text())["theta"] if (d / f"{a.param}_{nb}.json").exists() else theta
            r = lsq_fit.profile_point_lsq(lambda th: lsq_fit.residual_vector(obj.residuals(th)), Box(ctx.box.lo, ctx.box.hi), start, i, value, float(cfg["loss"]["delta"]),
                                          float(oc.get("xtol_sigma", 0.1)), float(oc.get("diff_step", 1e-2)), int(oc.get("max_iter", 60)), d / f"{a.param}_{a.point}.log", a.point)
        else:
            r = full_profile_point(obj, Box(ctx.box.lo, ctx.box.hi), theta, i, value, cfg["profiles"]["maxfev_full"], cfg["fit"]["simplex_step"], cfg["fit"]["xatol"], cfg["fit"]["fatol"], d / f"{a.param}_{a.point}.log")
        (d / f"{a.param}_{a.point}.json").write_text(json.dumps({"param": a.param, "point": a.point, "value": value, **r}, indent=2))
        print(f"{a.param} = {value:g}: J {r['J']:.4f} after {r['n_eval']} evaluations")
    finally:
        runner.close()


if __name__ == "__main__":
    main()
