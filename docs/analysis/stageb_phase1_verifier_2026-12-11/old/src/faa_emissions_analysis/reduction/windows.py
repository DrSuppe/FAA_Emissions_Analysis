"""Window statistics and steadiness (spec section 3.2)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from faa_emissions_analysis.reduction.emission_index import UHC_WEIGHTS


def _trend(y: np.ndarray, t: np.ndarray) -> tuple[float, float]:
    """(slope x window length) / mean from a least-squares line; first-half minus second-half mean over std."""
    ok = np.isfinite(y) & np.isfinite(t)
    if ok.sum() < 4:
        return np.nan, np.nan
    y, t = y[ok], t[ok]
    slope = np.polyfit(t, y, 1)[0]
    mean = y.mean()
    rel = slope * (t.max() - t.min()) / mean if mean != 0 else np.nan
    h = len(y) // 2
    sd = y.std(ddof=1)
    diff = (y[:h].mean() - y[h:].mean()) / sd if sd > 0 else 0.0
    return float(rel), float(diff)


def window_stats(df: pd.DataFrame, k1: float, k2: float) -> dict:
    """Mean and sample std (ddof=1) of every channel over rows with NNNN in [k1, k2] (inclusive).

    Also n_window, n_valid (CO2 not NaN), t_start/t_end, and the steadiness numbers for CO2, NOx
    (NO + NO2) and CO: ``<ch>_trend_rel`` and ``<ch>_halfdiff_std``.
    """
    w = df[(df["nnnn"] >= k1) & (df["nnnn"] <= k2)]
    out: dict = {
        "n_window": int(len(w)),
        "n_valid": int(w["co2_pct"].notna().sum()) if "co2_pct" in w else 0,
        "t_start": w["timestamp"].min() if len(w) else pd.NaT,
        "t_end": w["timestamp"].max() if len(w) else pd.NaT,
    }
    chans = [c for c in df.columns if c not in ("label", "nnnn", "timestamp")]
    for c in chans:
        out[f"{c}_mean"] = float(w[c].mean()) if len(w) else np.nan
        out[f"{c}_std"] = float(w[c].std(ddof=1)) if len(w) > 1 else np.nan
    # computeEmissions.m: UHC is formed per spectrum (a missing channel makes the row, or the whole window, NaN)
    uhc = sum(w[k] * wt if k in w else np.nan * w["nnnn"] for k, wt in UHC_WEIGHTS.items()) if len(w) else pd.Series(dtype=float)
    out["uhc_ppm_mean"] = float(uhc.mean()) if len(w) else np.nan
    out["uhc_ppm_std"] = float(uhc.std(ddof=1)) if len(w) > 1 else np.nan
    t = (w["timestamp"] - w["timestamp"].min()).dt.total_seconds().to_numpy() if len(w) else np.array([])
    series = {
        "co2": w["co2_pct"] if "co2_pct" in w else None,
        "nox": (w["no_ppm"] + w["no2_ppm"]) if {"no_ppm", "no2_ppm"} <= set(w.columns) else None,
        "co": w["co_ppm"] if "co_ppm" in w else None,
    }
    for name, s in series.items():
        if s is None or not len(w):
            out[f"{name}_trend_rel"], out[f"{name}_halfdiff_std"] = np.nan, np.nan
        else:
            out[f"{name}_trend_rel"], out[f"{name}_halfdiff_std"] = _trend(s.to_numpy(float), t)
    return out
