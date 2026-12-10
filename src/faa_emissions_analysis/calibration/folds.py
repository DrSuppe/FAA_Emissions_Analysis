"""Leave-one-fuel-out and leave-one-level-out folds (spec calibration.md 3, D10): refit on the train cases with the
same Nelder-Mead settings, predict the left-out cases, report RMS r and the median ratio (config carried per row)."""

from __future__ import annotations

from typing import Mapping

import numpy as np
import pandas as pd

from .fit import Box, nelder_mead
from .objective import Objective, residual_table
from .targets import Fold


def run_fold(fold: Fold, targets: pd.DataFrame, sigma: Mapping[str, float], run_cases, box: Box, start, fit_cfg: Mapping, cells: int, clip: float, log_path=None, loss=None, names=("S0", "S1", "q", "L_e")) -> pd.DataFrame:
    """One refit on fold.train, then the test cases at theta_fold. Returns one row per config of the test set plus 'all'."""
    obj = Objective(targets, sigma, fold.train, run_cases, cells, clip, loss)
    r = nelder_mead(obj, box, start, fit_cfg["xatol"], fit_cfg["fatol"], fit_cfg["maxfev"], fit_cfg["simplex_step"], fit_cfg["window"], log_path, tag=fold.name)
    test = Objective(targets, sigma, fold.test, run_cases, cells, clip, loss).residuals(r["theta"])
    return fold_rows(fold.name, r, test, len(fold.train), names)


def fold_rows(name: str, fit: Mapping, test: pd.DataFrame, n_train: int, names=("S0", "S1", "q", "L_e")) -> pd.DataFrame:
    rows = []
    groups = [("all", test)] + [(str(c), g) for c, g in test.groupby("config")]
    for cfgname, g in groups:
        rows.append({
            "fold": name, "config": cfgname, "n_train": n_train, "n_test": len(g),
            **{f"theta_{n}": fit["theta"][i] for i, n in enumerate(names)},
            "J_train": fit["J"], "n_eval": fit["n_eval"], "converged": fit["converged"],
            "rms_r_nox": float(np.sqrt(np.mean(g.r_nox_raw**2))), "rms_r_co": float(np.sqrt(np.mean(g.r_co_raw**2))),
            "median_ratio_nox": float(np.median(g.EI_NOx_model / g.ei_nox_meas)), "median_ratio_co": float(np.median(g.EI_CO_model / g.ei_co_meas)),
        })
    return pd.DataFrame(rows)
