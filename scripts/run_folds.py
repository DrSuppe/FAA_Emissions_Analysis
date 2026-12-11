#!/usr/bin/env python
"""Leave-one-fuel-out and leave-one-level-out refits (docs/specs/calibration.md 3 and 7; D10).

    python scripts/run_folds.py --out <run> --fold leave_out=fuel:HEFA [--workers 8]   # one refit, writes <run>/folds/<fold>.csv
    python scripts/run_folds.py --out <run> --fold leave_out=level:366 --dry-run
    python scripts/run_folds.py --out <run> --write-jobs jobs/folds.sh                 # one line per fold
    python scripts/run_folds.py --out <run> --merge                                    # folds.csv

Folds: fuel:{HEFA, GS190, Jet A}, level:{366, 478, 589}. The level:478 fold trains on exactly CAL, so it equals the main fit.
Job lines are run like jobs/profiles.sh (SLURM array or GNU parallel).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))

from faa_emissions_analysis.calibration.targets import load_cal_config, load_targets, make_folds  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True)
    ap.add_argument("--fold")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--config", help="calibration config (default configs/calibration.yaml)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--write-jobs")
    ap.add_argument("--merge", action="store_true")
    a = ap.parse_args()
    out = Path(a.out).resolve()
    cfg = load_cal_config(a.config)
    targets, _ = load_targets(cfg)
    folds = {f.name: f for f in make_folds(targets, cfg.get("cal_phi_min"))}
    if a.write_jobs:
        cfg_arg = f" --config {Path(a.config).resolve()}" if a.config else ""
        lines = [f"python scripts/run_folds.py --out {out} --fold {n} --workers {a.workers}{cfg_arg}" for n in folds]
        p = Path(a.write_jobs)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("\n".join(["#!/usr/bin/env bash", f"# {len(lines)} fold refits (docs/specs/calibration.md 7); one line = one job, run from the repo root.",
                                "# SLURM array: grep -v '^#' jobs/folds.sh | sed -n \"${SLURM_ARRAY_TASK_ID}p\" | bash ; GNU parallel: parallel -j2 < jobs/folds.sh"] + lines) + "\n")
        print(f"wrote {p} ({len(lines)} jobs)")
        return
    if a.merge:
        parts = [pd.read_csv(p) for p in sorted((out / "folds").glob("*.csv"))]
        pd.concat(parts).to_csv(out / "folds.csv", index=False)
        print(f"merged {len(parts)} folds -> {out / 'folds.csv'}")
        return
    if a.fold not in folds:
        ap.error(f"--fold must be one of {list(folds)}")
    f = folds[a.fold]
    if a.dry_run:
        print(f"dry run: fold {f.name}: train n = {len(f.train)}, test n = {len(f.test)}; start {cfg['start']}; maxfev {cfg['fit']['maxfev']}; result -> {out / 'folds' / (f.name.replace(':', '_') + '.csv')}")
        return
    from faa_emissions_analysis.calibration import morris_setup as ms
    from faa_emissions_analysis.calibration.context import make_context
    from faa_emissions_analysis.calibration.folds import run_fold

    ctx = make_context(a.config, str(out))
    runner = ms.ModelRunner(ctx.cases, a.workers, stage="fit", solver=ctx.cfg.get("solver"), params=ctx.params, config_path=str(Path(__file__).resolve().parents[1] / ctx.cfg["network_config"]))
    try:
        d = out / "folds"
        d.mkdir(exist_ok=True)
        name = f.name.replace(":", "_")
        df = run_fold(f, ctx.targets, ctx.sigma_fit, runner, ctx.box, cfg["start"], cfg["fit"], cfg["cells"]["fit"], cfg["clip"], d / f"{name}.log", cfg.get("loss"), ctx.names)
        df.to_csv(d / f"{name}.csv", index=False)
        print(df.to_string(index=False))
    finally:
        runner.close()


if __name__ == "__main__":
    main()
