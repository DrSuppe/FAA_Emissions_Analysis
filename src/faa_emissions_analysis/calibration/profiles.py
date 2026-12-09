"""Conditional and full profiles and the J <= J_min + 1 band (spec calibration.md 7).

The band is a profile-likelihood-style interval, not a posterior: the set of values of one parameter for which the
objective (mean squared scaled residual) is within one unit of its minimum, i.e. the shift that moves the typical
residual by about one sigma. A band touching a range limit is reported as "at the limit", never as a value (D5).
"""

from __future__ import annotations

from typing import Callable, Sequence

import numpy as np
import pandas as pd
from scipy.interpolate import CubicSpline

from .fit import Box, nelder_mead


def grid(low: float, high: float, n: int = 7) -> np.ndarray:
    return np.linspace(low, high, n)


def conditional_profile(fun: Callable[[np.ndarray], float], theta_star: Sequence[float], names: Sequence[str], box: Box, points: int = 7, j_star: float | None = None) -> pd.DataFrame:
    """For each parameter, `points` values over its range with the others held at theta*. One row per evaluation."""
    ts = np.asarray(theta_star, float)
    rows = []
    for i, n in enumerate(names):
        for k, v in enumerate(grid(box.lo[i], box.hi[i], points)):
            th = ts.copy()
            th[i] = v
            rows.append({"param": n, "point": k, "value": float(v), "J": float(fun(th))})
    return pd.DataFrame(rows)


def band(values: Sequence[float], J: Sequence[float], x_star: float, j_min: float, low: float, high: float, width: float = 1.0) -> dict:
    """Interval around x_star where the cubic-spline interpolant of J <= j_min + width. A side that reaches the range
    end is flagged 'at the limit' (value None)."""
    order = np.argsort(values)
    x, y = np.asarray(values, float)[order], np.asarray(J, float)[order]
    x, keep = np.unique(x, return_index=True)
    y = y[keep]
    if x_star not in x:
        x = np.append(x, x_star)
        y = np.append(y, j_min)
        o = np.argsort(x)
        x, y = x[o], y[o]
    sp = CubicSpline(x, y)
    xs = np.linspace(low, high, 4001)
    ok = sp(xs) <= j_min + width + 1e-12
    i0 = int(np.argmin(np.abs(xs - x_star)))
    lo_i = i0
    while lo_i > 0 and ok[lo_i - 1]:
        lo_i -= 1
    hi_i = i0
    while hi_i < len(xs) - 1 and ok[hi_i + 1]:
        hi_i += 1
    at_lo, at_hi = lo_i == 0, hi_i == len(xs) - 1

    def cross(a: int, b: int) -> float:  # linear crossing between grid points a (inside) and b (outside)
        fa, fb = sp(xs[a]) - (j_min + width), sp(xs[b]) - (j_min + width)
        return float(xs[a] + (xs[b] - xs[a]) * fa / (fa - fb)) if fa != fb else float(xs[a])

    return {
        "lower": None if at_lo else cross(lo_i, lo_i - 1), "upper": None if at_hi else cross(hi_i, hi_i + 1),
        "at_lower_limit": bool(at_lo), "at_upper_limit": bool(at_hi),
    }


def profile_bands(prof: pd.DataFrame, theta_star: Sequence[float], names: Sequence[str], j_min: float, box: Box, width: float = 1.0) -> pd.DataFrame:
    rows = []
    for i, n in enumerate(names):
        p = prof[prof.param == n]
        if len(p) < 3:  # partial merge: not enough points yet
            continue
        b = band(p.value.to_numpy(), p.J.to_numpy(), theta_star[i], j_min, box.lo[i], box.hi[i], width)
        txt = ("at the limit" if b["at_lower_limit"] and b["at_upper_limit"] else
               f"{'<' + format(box.lo[i], 'g') if b['at_lower_limit'] else format(b['lower'], '.4g')} to "
               f"{'>' + format(box.hi[i], 'g') if b['at_upper_limit'] else format(b['upper'], '.4g')}")
        rows.append({"param": n, "theta_star": float(theta_star[i]), "J_min": j_min, "band_lower": b["lower"], "band_upper": b["upper"],
                     "at_lower_limit": b["at_lower_limit"], "at_upper_limit": b["at_upper_limit"], "reading": txt})
    return pd.DataFrame(rows)


def full_profile_point(fun: Callable[[np.ndarray], float], box: Box, theta_start: Sequence[float], i_fixed: int, value: float, maxfev: int = 100, step: float = 0.1, xatol: float = 1e-3, fatol: float = 1e-3, log_path=None) -> dict:
    """Profile point with parameter i_fixed pinned at `value` and the other three re-optimised (Nelder-Mead in the
    reduced unit box, maxfev 100)."""
    free = [j for j in range(len(theta_start)) if j != i_fixed]
    sub = Box(box.lo[free], box.hi[free])

    def g(th_free: np.ndarray) -> float:
        th = np.asarray(theta_start, float).copy()
        th[free] = th_free
        th[i_fixed] = value
        return fun(th)

    r = nelder_mead(g, sub, np.asarray(theta_start, float)[free], xatol, fatol, maxfev, step, 20, log_path, tag=f"profile i={i_fixed} v={value:.6g}")
    th = np.asarray(theta_start, float).copy()
    th[free] = r["theta"]
    th[i_fixed] = value
    return {"theta": th.tolist(), "J": r["J"], "n_eval": r["n_eval"], "converged": r["converged"], "wall_s": r["wall_s"]}
