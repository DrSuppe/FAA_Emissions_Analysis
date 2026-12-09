"""Measured NOx/CO pressure exponent from matched 10-vs-20 bar day pairs (spec docs/specs/pressure_exponent.md, U8 part 1).

EI ~ P^n at fixed phi, T3, T_fuel and reference velocity.  Per pair
    n = ln(EI_hi / EI_lo) / ln(P_hi / P_lo),   sigma_n = sqrt(2) * sigma_ln / ln(P_hi / P_lo)
(spec 2); sigma_ln is the replicate scatter of ln EI.  Pure pandas/numpy; no statsmodels.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

# Replicate scatter of ln EI (1 sigma), docs/specs/calibration.md section 2.
SIGMA_LN_NOX = 0.05
SIGMA_LN_CO = 0.10

# Pairing tolerances (spec 2): phi_metered, fuel temperature [K], T3 [K].  P_HI/P_LO in bar.
TOL = {"dphi": 0.015, "dtfuel": 20.0, "dt3": 40.0, "p_hi_min_bar": 15.0, "p_lo_bar": (8.0, 11.0)}
LEVELS = (366.0, 478.0, 589.0)
LEVEL_TOL = 30.0


def fuel_level(t_k) -> int:
    """Nearest of 366/478/589 K within 30 K, else -1 (same rule as the paper figures)."""
    if t_k is None or not np.isfinite(t_k):
        return -1
    c = min(LEVELS, key=lambda lv: abs(t_k - lv))
    return int(c) if abs(t_k - c) <= LEVEL_TOL else -1


def prepare(cases: pd.DataFrame) -> pd.DataFrame:
    """Add p_bar, mode ('pilot_and_main' if mdot_fuel_main_kg_s > 0), tf_level and mdot_air/p4 to a case table."""
    d = cases.copy()
    d["p_bar"] = d["p4_pa"] / 1e5
    d["mode"] = np.where(d["mdot_fuel_main_kg_s"] > 0, "pilot_and_main", "pilot_only")
    d["tf_level"] = d["t_fuel_avg_k"].map(fuel_level)
    d["mdot_over_p"] = d["mdot_air_kg_s"] / d["p_bar"]
    return d


def inventory(cases: pd.DataFrame) -> pd.DataFrame:
    """Counts and ranges per (pressure level rounded to 0.5 bar, mode, fuel, fuel-temperature level)."""
    d = cases.copy()
    if "p_bar" not in d:
        d = prepare(d)
    d["p_level_bar"] = (d["p_bar"] * 2).round() / 2
    return (d.groupby(["p_level_bar", "mode", "fuel", "tf_level"])
            .agg(n=("case", "size"), phi_min=("phi_metered", "min"), phi_max=("phi_metered", "max"),
                 t3_mean=("t3_k", "mean"), tfuel_mean=("t_fuel_avg_k", "mean"),
                 mdot_over_p_mean=("mdot_over_p", "mean"))
            .round(4).reset_index())


RULES = ("all", "metric", "file_order", "config_day_metric")


def make_pairs(targets: pd.DataFrame, cases: pd.DataFrame, tol: dict | None = None,
               ei_col: str = "ei_nox_g_kg", rule: str = "all") -> pd.DataFrame:
    """Match each high-pressure case in `targets` to its eligible low-pressure partners in `cases` (spec 2).

    Eligible: same fuel, P4 in tol['p_lo_bar'], |dphi|, |dT_fuel|, |dT3| within tolerance.  Partner rule:
      'all' (canonical): every eligible partner; the low side is the mean of ln EI and of ln P over the k partners.
      'metric': one partner, nearest in dphi/0.015 + dT_fuel/20 + dT3/40.
      'file_order': one partner, same config first, then nearest day, ties by file order (the scout's rule).
      'config_day_metric': one partner, same config, then nearest day, then the metric.
    One row per target.  The low side is stored as geometric-mean EI (`ei_lo`) and pressure (`p_lo`), so that
    ln(ei_hi/ei_lo)/ln(p_hi/p_lo) is the all-partners formula; `k` is the partner count and `case_lo` a ';' list.
    Unmatched targets have matched=False and k=0 (listed, not dropped).
    """
    t = {**TOL, **(tol or {})}
    lo_min, lo_max = t["p_lo_bar"]
    lo = cases[(cases.p_bar >= lo_min) & (cases.p_bar <= lo_max)]
    rows = []
    for _, h in targets.iterrows():
        c = lo[(lo.fuel == h.fuel)
               & ((lo.phi_metered - h.phi_metered).abs() <= t["dphi"])
               & ((lo.t_fuel_avg_k - h.t_fuel_avg_k).abs() <= t["dtfuel"])
               & ((lo.t3_k - h.t3_k).abs() <= t["dt3"])].copy()
        base = dict(case_hi=h.case, fuel=h.fuel, config_hi=h.config, date_hi=h.test_date, phi_hi=h.phi_metered,
                    p_hi=h.p_bar, t3_hi=h.t3_k, tfuel_hi=h.t_fuel_avg_k, ei_hi=h[ei_col])
        if c.empty:
            rows.append({**base, "matched": False, "k": 0})
            continue
        c["k_cfg"] = (c.config != h.config).astype(int)
        c["k_day"] = (pd.to_datetime(c.test_date) - pd.to_datetime(h.test_date)).abs().dt.days
        c["k_met"] = ((c.phi_metered - h.phi_metered).abs() / t["dphi"] + (c.t_fuel_avg_k - h.t_fuel_avg_k).abs()
                      / t["dtfuel"] + (c.t3_k - h.t3_k).abs() / t["dt3"])
        if rule == "metric":
            c = c.sort_values("k_met", kind="stable").iloc[:1]
        elif rule == "file_order":
            c = c.sort_values(["k_cfg", "k_day"], kind="stable").iloc[:1]
        elif rule == "config_day_metric":
            c = c.sort_values(["k_cfg", "k_day", "k_met"], kind="stable").iloc[:1]
        elif rule != "all":
            raise ValueError(f"unknown rule {rule!r}")
        m = lambda col: float(c[col].mean())  # noqa: E731
        rows.append({**base, "matched": True, "k": len(c), "case_lo": ";".join(str(int(x)) for x in c.case),
                     "config_lo": ";".join(sorted(set(map(str, c.config)))),
                     "date_lo": ";".join(sorted(set(map(str, c.test_date)))),
                     "phi_lo": m("phi_metered"), "p_lo": float(np.exp(np.log(c.p_bar).mean())),
                     "t3_lo": m("t3_k"), "tfuel_lo": m("t_fuel_avg_k"),
                     "ei_lo": float(np.exp(np.log(c[ei_col]).mean())),
                     "dphi": h.phi_metered - m("phi_metered"), "dt3": h.t3_k - m("t3_k"),
                     "dtfuel": h.t_fuel_avg_k - m("t_fuel_avg_k"), "dday": m("k_day")})
    return pd.DataFrame(rows)


def pair_exponents(pairs: pd.DataFrame, sigma: float) -> pd.DataFrame:
    """Matched rows with n = [ln EI_hi - mean ln EI_lo] / mean ln(P_hi/P_lo) and
    sigma_n = sigma sqrt(1 + 1/k) / mean ln(P_hi/P_lo) (k=1 gives sqrt(2) sigma / ln(P_hi/P_lo))."""
    q = pairs[pairs["matched"]].copy()
    r = np.log(q.p_hi / q.p_lo)
    q["n"] = np.log(q.ei_hi / q.ei_lo) / r
    q["sigma_n"] = sigma * np.sqrt(1.0 + 1.0 / q.k) / r
    q["phi"] = (q.phi_hi + q.phi_lo) / 2
    return q.reset_index(drop=True)


def per_fuel(pe: pd.DataFrame) -> pd.DataFrame:
    """Per fuel and ALL: inverse-variance weighted mean n, formal SE, sample sd and sd/sqrt(N); quoted = max(SE, sd/sqrt(N))."""
    rows = []
    groups = [(f, q) for f, q in pe.groupby("fuel")] + [("ALL", pe)]
    for f, q in groups:
        if len(q) == 0:
            continue
        w = 1.0 / q.sigma_n**2
        se = 1.0 / np.sqrt(w.sum())
        sd = q.n.std(ddof=1) if len(q) > 1 else np.nan
        sem = sd / np.sqrt(len(q)) if len(q) > 1 else np.nan
        rows.append(dict(fuel=f, n_pairs=len(q), n_wmean=(w * q.n).sum() / w.sum(), se_formal=se, sd=sd, sem=sem,
                         n_unweighted=q.n.mean(), sigma_pair_mean=q.sigma_n.mean(),
                         quoted_unc=np.nanmax([se, sem])))
    return pd.DataFrame(rows)


def pooled_regression(df: pd.DataFrame, interaction: bool = False, ei_col: str = "ei_nox_g_kg") -> dict:
    """ln EI = a + n ln(P/10) + b (phi-0.45) + c (T3-760)/100 + d_GS190 [+ e (phi-0.45) ln(P/10)], plain least squares.

    Fuel dummy is added only when df holds more than one fuel.  Returns coefficients, standard errors, N, dof and the
    residual standard deviation.
    """
    y = np.log(df[ei_col].values.astype(float))
    lp = np.log(df.p_bar.values / 10.0)
    ph = (df.phi_metered.values - 0.45)
    cols, names = [np.ones(len(df)), lp, ph, (df.t3_k.values - 760.0) / 100.0], ["a", "n", "b_phi", "c_t3_100K"]
    fuels = sorted(df.fuel.unique())
    for f in fuels[1:]:
        cols.append((df.fuel.values == f).astype(float))
        names.append(f"d_{f}")
    if interaction:
        cols.append(ph * lp)
        names.append("phi_x_lnP")
    X = np.column_stack(cols)
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    res = y - X @ beta
    dof = len(y) - np.linalg.matrix_rank(X)
    s2 = float(res @ res) / dof
    se = np.sqrt(np.diag(s2 * np.linalg.pinv(X.T @ X)))
    return {"interaction": interaction, "N": int(len(y)), "dof": int(dof), "resid_sd": float(np.sqrt(s2)),
            "coef": {k: float(v) for k, v in zip(names, beta)}, "se": {k: float(v) for k, v in zip(names, se)}}
