"""Scaled log residuals, clipping and the objective J (spec calibration.md 2).

r_i = ln(EI_model,i / EI_meas,i) / sigma_fit, sigma_fit = sqrt(sigma_ln^2 + sigma_model^2) (spec 2b; sigma_model default 0), clipped at |r| <= clip; J = mean over cases of (r_NOx^2 + r_CO^2) / 2.
A failed or non-positive model value is assigned r = +clip and counted (clipped and failed).
`run_cases(theta, case_ids, n_cells) -> DataFrame` (columns case, EI_NOx_model, EI_CO_model, optional error) is injected,
so tests can use a synthetic model. theta = (S0, S1, q, L_e).
"""

from __future__ import annotations

from typing import Callable, Mapping, Sequence

import numpy as np
import pandas as pd

RunCases = Callable[[Sequence[float], Sequence[float], int], pd.DataFrame]


def residual_table(model: pd.DataFrame, targets: pd.DataFrame, sigma: Mapping[str, float], clip: float = 4.0) -> pd.DataFrame:
    """`sigma` is the fit weight sigma_fit (= sigma_ln when sigma_model is 0; spec 2b). Joined on case id, so independent of row order. Returns one row per target case in `model`'s case list."""
    m = model.copy()
    m["case"] = m["case"].astype(float)
    cols = ["case", "EI_NOx_model", "EI_CO_model"] + (["error"] if "error" in m else [])
    t = targets.merge(m[cols], on="case", how="inner")
    out = t[[c for c in ("case", "fuel", "config", "mode", "level", "era", "t_fuel_k", "phi_metered", "ei_nox_meas", "ei_co_meas") if c in t]].copy()
    out["EI_NOx_model"], out["EI_CO_model"] = t["EI_NOx_model"].to_numpy(float), t["EI_CO_model"].to_numpy(float)
    failed = np.zeros(len(t), dtype=bool)
    if "error" in t:
        failed |= t["error"].fillna("").astype(str).str.len().to_numpy() > 0
    for key, mod, meas in (("nox", "EI_NOx_model", "ei_nox_meas"), ("co", "EI_CO_model", "ei_co_meas")):
        mv, tv = t[mod].to_numpy(float), t[meas].to_numpy(float)
        bad = ~(np.isfinite(mv) & (mv > 0.0)) | failed
        with np.errstate(divide="ignore", invalid="ignore"):
            raw = np.log(mv / tv) / sigma[key]
        raw = np.where(bad, clip, raw)
        out[f"r_{key}_raw"] = raw
        out[f"r_{key}"] = np.clip(raw, -clip, clip)
        out[f"clipped_{key}"] = (np.abs(raw) > clip) | bad
        out[f"failed_{key}"] = bad
    return out


def j_value(res: pd.DataFrame) -> float:
    return float(np.mean((res.r_nox**2 + res.r_co**2) / 2.0))


def n_clipped(res: pd.DataFrame) -> int:
    return int(res.clipped_nox.sum() + res.clipped_co.sum())


class Objective:
    """J(theta) on a fixed case list; keeps the last residual table and counters."""

    def __init__(self, targets: pd.DataFrame, sigma: Mapping[str, float], case_ids: Sequence[float], run_cases: RunCases, n_cells: int, clip: float = 4.0):
        self.targets = targets[targets.case.isin(case_ids)].reset_index(drop=True)
        self.sigma, self.clip, self.run_cases, self.n_cells = sigma, clip, run_cases, n_cells
        self.case_ids = list(self.targets.case)
        self.n_eval = 0
        self.last: pd.DataFrame | None = None

    def residuals(self, theta: Sequence[float], n_cells: int | None = None) -> pd.DataFrame:
        model = self.run_cases(list(theta), self.case_ids, n_cells or self.n_cells)
        return residual_table(model, self.targets, self.sigma, self.clip)

    def __call__(self, theta: Sequence[float]) -> float:
        res = self.residuals(theta)
        self.n_eval += 1
        self.last = res
        return j_value(res)
