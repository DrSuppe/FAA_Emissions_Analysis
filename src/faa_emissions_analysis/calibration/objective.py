"""Scaled log residuals, clipping and the objective J (spec calibration.md 2).

r_i = ln(EI_model,i / EI_meas,i) / sigma_fit, sigma_fit = sqrt(sigma_ln^2 + sigma_model^2) (spec 2b; sigma_model default 0), clipped at |r| <= clip; J = mean over cases of (r_NOx^2 + r_CO^2) / 2.
A failed or non-positive model value is assigned r = +clip and counted (clipped and failed).
Loss option (spec 2c): `loss = {kind: huber, delta, r_fail}` replaces the clip by rho(r) = r^2 (|r| <= delta), 2 delta |r| - delta^2 (beyond); a failed value gets r = r_fail. loss None or {kind: clip} is the clip objective above, bit-identical.
`run_cases(theta, case_ids, n_cells) -> DataFrame` (columns case, EI_NOx_model, EI_CO_model, optional error) is injected,
so tests can use a synthetic model. theta = the config `free` list in order (spec 4b); the runner maps it to FreeParameters and overrides.
"""

from __future__ import annotations

from typing import Callable, Mapping, Sequence

import numpy as np
import pandas as pd

RunCases = Callable[[Sequence[float], Sequence[float], int], pd.DataFrame]


def huber_rho(r: np.ndarray, delta: float) -> np.ndarray:
    """Huber loss in units of sigma_fit: r^2 inside delta, 2 delta |r| - delta^2 outside (continuous value and slope at delta)."""
    a = np.abs(r)
    return np.where(a <= delta, r**2, 2.0 * delta * a - delta**2)


def loss_kind(loss: Mapping | None) -> str:
    kind = "clip" if not loss else loss.get("kind", "clip")
    if kind not in ("clip", "huber"):
        raise ValueError(f"unknown loss kind {kind!r}; expected clip or huber")
    return kind


def residual_table(model: pd.DataFrame, targets: pd.DataFrame, sigma: Mapping[str, float], clip: float = 4.0, loss: Mapping | None = None) -> pd.DataFrame:
    """`sigma` is the fit weight sigma_fit (= sigma_ln when sigma_model is 0; spec 2b). Joined on case id, so independent of row order. Returns one row per target case in `model`'s case list. `loss` per spec 2c (None = clip)."""
    huber = loss_kind(loss) == "huber"
    if huber:
        if "delta" not in loss:
            raise ValueError("loss kind huber needs `delta` (units of sigma_fit; spec calibration.md 2c)")
        delta, r_fail = float(loss["delta"]), float(loss.get("r_fail", 4.0))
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
        if huber:
            raw = np.where(bad, r_fail, raw)
            out[f"r_{key}_raw"] = raw
            out[f"r_{key}"] = raw
            out[f"rho_{key}"] = huber_rho(raw, delta)
            out[f"clipped_{key}"] = (np.abs(raw) > delta) | bad  # linear branch: "beyond delta"
        else:
            raw = np.where(bad, clip, raw)
            out[f"r_{key}_raw"] = raw
            out[f"r_{key}"] = np.clip(raw, -clip, clip)
            out[f"rho_{key}"] = out[f"r_{key}"] ** 2
            out[f"clipped_{key}"] = (np.abs(raw) > clip) | bad
        out[f"failed_{key}"] = bad
    # D37 (B): targets may carry use_co (False = the CO residual of that case does not enter J, the clip count or the residual vector)
    out["use_co"] = t["use_co"].to_numpy(bool) if "use_co" in t else np.ones(len(t), dtype=bool)
    return out


def j_value(res: pd.DataFrame) -> float:
    if "rho_nox" in res:
        if "use_co" in res and not res.use_co.all():  # J = mean of the residual terms that enter; equals the mean of (rho_nox + rho_co)/2 when all do
            return float((res.rho_nox.sum() + res.rho_co[res.use_co].sum()) / (len(res) + int(res.use_co.sum())))
        return float(np.mean((res.rho_nox + res.rho_co) / 2.0))
    return float(np.mean((res.r_nox**2 + res.r_co**2) / 2.0))


def n_resid(targets: pd.DataFrame, case_ids: Sequence[float]) -> int:
    """Number of residual terms that enter J for `case_ids`: one NOx per case plus one CO per case whose use_co is not False (D37 B)."""
    t = targets[targets.case.isin(case_ids)]
    return int(len(t) + (int(t["use_co"].sum()) if "use_co" in t else len(t)))


def n_clipped(res: pd.DataFrame) -> int:
    use = res.use_co if "use_co" in res else True
    return int(res.clipped_nox.sum() + (res.clipped_co & use).sum())


class Objective:
    """J(theta) on a fixed case list; keeps the last residual table and counters."""

    def __init__(self, targets: pd.DataFrame, sigma: Mapping[str, float], case_ids: Sequence[float], run_cases: RunCases, n_cells: int, clip: float = 4.0, loss: Mapping | None = None):
        self.targets = targets[targets.case.isin(case_ids)].reset_index(drop=True)
        self.sigma, self.clip, self.run_cases, self.n_cells = sigma, clip, run_cases, n_cells
        self.loss = loss
        self.case_ids = list(self.targets.case)
        self.n_eval = 0
        self.last: pd.DataFrame | None = None

    def residuals(self, theta: Sequence[float], n_cells: int | None = None) -> pd.DataFrame:
        model = self.run_cases(list(theta), self.case_ids, n_cells or self.n_cells)
        return residual_table(model, self.targets, self.sigma, self.clip, self.loss)

    def __call__(self, theta: Sequence[float]) -> float:
        res = self.residuals(theta)
        self.n_eval += 1
        self.last = res
        return j_value(res)
