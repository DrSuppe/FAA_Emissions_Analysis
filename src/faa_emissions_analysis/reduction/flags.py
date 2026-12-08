"""Quality flags (spec section 3.9). Thresholds [Guess] live in configs/reduction.yaml."""
from __future__ import annotations

import numpy as np
import pandas as pd


def case_flags(row: dict, cfg: dict) -> dict:
    """Per-case flags from the window stats and sheet values already in *row* (snr_low is set campaign-wide)."""
    fl = cfg["flags"]
    co2_tr, nox_tr = row.get("co2_trend_rel", np.nan), row.get("nox_trend_rel", np.nan)
    drift = bool((np.isfinite(co2_tr) and abs(co2_tr) > fl["drift_co2_rel"])
                 or (np.isfinite(nox_tr) and abs(nox_tr) > fl["drift_nox_rel"]))
    bs = row.get("bad_scans_mean", np.nan)
    cb = row.get("carbon_balance_pct_sheet", np.nan)  # percent
    beta = row.get("beta_n2", np.nan)
    lo, hi = fl["closure_lo"], fl["closure_hi"]
    out_cb = bool(np.isfinite(cb) and not lo <= cb / 100.0 <= hi)
    out_beta = bool(np.isfinite(beta) and not lo <= beta <= hi)
    return {
        "drift_flag": drift,
        "bad_scans": bool(np.isfinite(bs) and bs > 0),
        "short_window": bool(row.get("n_valid", 0) < fl["min_valid"]),
        "carbon_closure_out": out_cb or out_beta,
    }


def snr_low_flags(snr: pd.Series, percentile: float) -> pd.Series:
    """True where the window-mean SNR is below the campaign percentile (default 5th)."""
    thr = np.nanpercentile(snr.to_numpy(float), percentile) if snr.notna().any() else np.nan
    return snr < thr
