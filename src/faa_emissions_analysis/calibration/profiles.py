"""Conditional and full profiles and the profile band (spec calibration.md 7, D35).

The band is a profile-likelihood-style interval, not a posterior: the set of values of one parameter for which the
objective is within a width of its minimum. A band touching a range limit is reported as "at the limit", never as a
value (D5). Two width rules (`band_width`):
  - number w: J <= J_min + w (the old rule; w = 1 moves the typical residual by about one sigma, a sensitivity band);
  - "chi2": J <= J_min + band_delta_chi2 / (2 N_cal). J is the MEAN over N_cal cases of (rho_NOx + rho_CO)/2, so
    chi2 = 2 N_cal J for unclipped residuals and delta chi2 = 1 (a 1-sigma profile-likelihood interval) is
    delta J = 1/(2 N_cal) (D35).
On a coarse grid the piecewise-linear chord lies above the profile near its minimum and crosses the threshold too early, so
under "chi2" the quoted band is a parabola fitted to the points within 5 sigma (`band_quadratic`); the chord band and the
parabola misfit (rms / width) are reported next to it, and the chord is the fallback when fewer than 3 points qualify.
"""

from __future__ import annotations

from typing import Callable, Sequence

import numpy as np
import pandas as pd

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
    """Interval around x_star where J <= j_min + width, read as the piecewise-linear crossing between adjacent grid
    points (a cubic spline overshoots between sparse points, T78). Anchored at (x_star, j_min), walk outward on
    each side until J exceeds the threshold and interpolate linearly between the last inside and the first outside
    point. A side with no outside grid point is open: flagged 'at the limit' (value None)."""
    order = np.argsort(values)
    x, y = np.asarray(values, float)[order], np.asarray(J, float)[order]
    thr = j_min + width + 1e-12

    def walk(step: int) -> float | None:
        # anchor (theta*, J_min); candidates are the grid points strictly beyond theta* in this direction, nearest first
        idx = [k for k in range(len(x)) if (x[k] - x_star) * step > 0]
        idx.sort(key=lambda k: abs(x[k] - x_star))
        xin, yin = x_star, j_min
        for k in idx:
            if y[k] > thr:
                return float(xin + (x[k] - xin) * (thr - yin) / (y[k] - yin))
            xin, yin = x[k], y[k]
        return None

    lo, hi = walk(-1), walk(+1)
    return {"lower": lo, "upper": hi, "at_lower_limit": lo is None, "at_upper_limit": hi is None}


def band_quadratic(values: Sequence[float], J: Sequence[float], x_star: float, j_min: float, width: float, window_sigma: float = 5.0) -> dict | None:
    """Parabola band (T93): least-squares J = a (x - x0)^2 + c through the profile points with J - j_min <= window_sigma^2 * width
    (within window_sigma sigma) plus the anchor (x_star, j_min); band = x0 +/- sqrt(width / a). None if fewer than 3 points
    qualify or the fit is not convex (a <= 0); the caller then falls back to the chord band."""
    x, y = np.asarray(values, float), np.asarray(J, float)
    keep = (y - j_min) <= window_sigma**2 * width
    x, y = np.append(x[keep], x_star), np.append(y[keep], j_min)
    if len(x) < 3:
        return None
    p = np.polyfit(x, y, 2)
    if not p[0] > 0:
        return None
    a, x0 = float(p[0]), float(-p[1] / (2 * p[0]))
    c = float(p[2] - p[1] ** 2 / (4 * p[0]))
    half = float(np.sqrt(width / a))
    misfit = float(np.sqrt(np.mean((np.polyval(p, x) - y) ** 2)) / width)
    return {"lower": x0 - half, "upper": x0 + half, "x0": x0, "a": a, "c": c, "n_points": int(len(x)), "misfit": misfit}


def band_width(profiles_cfg: dict, n_cal: int, n_resid: int | None = None) -> tuple[str, float]:
    """(rule, delta J) from the config `profiles` block (D35): a number = delta J itself, "chi2" = band_delta_chi2 / n_resid, with n_resid the
    number of residual terms in J (D37 B: fit.json `n_resid`); absent = 2 n_cal (two residuals per case, every run before D37 B)."""
    b = profiles_cfg["band"]
    if isinstance(b, str):
        if b.lower() != "chi2":
            raise ValueError(f"profiles.band must be a number or 'chi2', got {b!r}")
        return "chi2", float(profiles_cfg.get("band_delta_chi2", 1.0)) / (float(n_resid) if n_resid else 2.0 * n_cal)
    return "deltaJ", float(b)


def profile_bands(prof: pd.DataFrame, theta_star: Sequence[float], names: Sequence[str], j_min: float, box: Box, width: float = 1.0, rule: str = "deltaJ") -> pd.DataFrame:
    rows = []
    for i, n in enumerate(names):
        p = prof[prof.param == n]
        if len(p) < 3:  # partial merge: not enough points yet
            continue
        b = chord = band(p.value.to_numpy(), p.J.to_numpy(), theta_star[i], j_min, box.lo[i], box.hi[i], width)
        extra = {}
        if rule == "chi2":  # quoted band = parabola near the minimum; chord kept as a comparison (coarse grid, T93)
            q = band_quadratic(p.value.to_numpy(), p.J.to_numpy(), theta_star[i], j_min, width)
            extra = {"chord_lower": chord["lower"], "chord_upper": chord["upper"], "quad_x0": None, "quad_n_points": 0, "quad_misfit": None, "band_method": "chord-fallback"}
            if q is not None:
                lo_lim, hi_lim = q["lower"] <= box.lo[i], q["upper"] >= box.hi[i]
                b = {"lower": None if lo_lim else q["lower"], "upper": None if hi_lim else q["upper"], "at_lower_limit": lo_lim, "at_upper_limit": hi_lim}
                extra.update(quad_x0=q["x0"], quad_n_points=q["n_points"], quad_misfit=q["misfit"], quad_a=q["a"], band_method="quadratic")
        txt = ("at the limit" if b["at_lower_limit"] and b["at_upper_limit"] else
               f"{'<' + format(box.lo[i], 'g') if b['at_lower_limit'] else format(b['lower'], '.4g')} to "
               f"{'>' + format(box.hi[i], 'g') if b['at_upper_limit'] else format(b['upper'], '.4g')}")
        rows.append({"param": n, "theta_star": float(theta_star[i]), "J_min": j_min, "band_lower": b["lower"], "band_upper": b["upper"],
                     "at_lower_limit": b["at_lower_limit"], "at_upper_limit": b["at_upper_limit"], "reading": txt, "method": "linear-grid", "rule": rule, "width": width, **extra})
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
