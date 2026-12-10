"""Nelder-Mead fit of theta (the config `free` list in order; four network parameters until spec 4b) in a scaled unit box, with the per-evaluation log and a restart check
(spec calibration.md 6). Reference: Nelder and Mead (1965), Computer Journal 7(4):308-313; scipy.optimize.minimize."""

from __future__ import annotations

import time
from pathlib import Path
from typing import Callable, Mapping, Sequence

import numpy as np
from scipy.optimize import minimize


class DeadlineReached(Exception):
    """Raised inside the objective when the wall-time budget is used up; the best point so far is returned."""


class Box:
    """Linear map between physical theta and the unit box."""

    def __init__(self, low: Sequence[float], high: Sequence[float]):
        self.lo, self.hi = np.asarray(low, float), np.asarray(high, float)

    def to_unit(self, theta) -> np.ndarray:
        return (np.asarray(theta, float) - self.lo) / (self.hi - self.lo)

    def to_theta(self, x) -> np.ndarray:
        return self.lo + np.asarray(x, float) * (self.hi - self.lo)


def initial_simplex(x0: np.ndarray, step: float) -> np.ndarray:
    """x0 plus one vertex per axis, +step (or -step if that leaves the box)."""
    sim = [x0.copy()]
    for i in range(len(x0)):
        v = x0.copy()
        v[i] = v[i] + step if v[i] + step <= 1.0 else v[i] - step
        sim.append(v)
    return np.array(sim)


def nelder_mead(
    fun: Callable[[np.ndarray], float],
    box: Box,
    theta0: Sequence[float],
    xatol: float = 1e-3,
    fatol: float = 1e-3,
    maxfev: int = 300,
    step: float = 0.1,
    window: int = 20,
    log_path: Path | None = None,
    tag: str = "",
    verbose: bool = True,
    deadline_s: float | None = None,
) -> dict:
    """Minimise fun(theta) over the box. Every real evaluation (cache misses) appends
    ``eval n J=<J> theta=[...] t=<seconds since start>s`` to log_path."""
    t0 = time.perf_counter()
    cache: dict[tuple, float] = {}
    hist: list[tuple[np.ndarray, float]] = []

    def f(x: np.ndarray) -> float:
        x = np.clip(x, 0.0, 1.0)
        key = tuple(np.round(x, 12))
        if key in cache:
            return cache[key]
        if deadline_s is not None and time.perf_counter() - t0 > deadline_s:
            raise DeadlineReached
        th = box.to_theta(x)
        j = float(fun(th))
        cache[key] = j
        hist.append((x.copy(), j))
        line = f"eval {len(hist)} J={j:.6f} theta=[{', '.join(f'{v:.6g}' for v in th)}] t={time.perf_counter() - t0:.1f}s{(' ' + tag) if tag else ''}"
        if log_path is not None:
            with open(log_path, "a") as fh:
                fh.write(line + "\n")
        if verbose:
            print(line, flush=True)
        return j

    x0 = box.to_unit(theta0)
    try:
        res = minimize(
            f, x0, method="Nelder-Mead", bounds=[(0.0, 1.0)] * len(x0),
            options={"xatol": xatol, "fatol": fatol, "maxfev": maxfev, "initial_simplex": initial_simplex(x0, step), "adaptive": False},
        )
        success, message = bool(res.success), str(res.message)
    except DeadlineReached:
        success, message = False, "wall-time deadline reached"
    js = np.array([h[1] for h in hist])
    best = int(np.argmin(js))
    best_so_far = np.minimum.accumulate(js)
    d_last = float(best_so_far[-window - 1] - best_so_far[-1]) if len(js) > window else float("inf")
    xb = hist[best][0]
    return {
        "x": xb, "theta": box.to_theta(xb), "J": float(js[best]), "n_eval": len(hist), "simplex_converged": success,
        "j_change_last_window": d_last, "converged": success and d_last <= fatol, "message": message,
        "wall_s": time.perf_counter() - t0, "history": [(box.to_theta(x).tolist(), j) for x, j in hist],
    }


def restart_check(fun, box: Box, best: Mapping, cfg: Mapping, log_path: Path | None = None) -> dict:
    """Restart Nelder-Mead from the best point with a fresh (smaller) simplex; it agrees if J does not drop by more than
    fatol and the new optimum lies within 0.02 (unit box) of the first on every axis."""
    r = nelder_mead(fun, box, best["theta"], cfg["xatol"], cfg["fatol"], cfg["restart_maxfev"], cfg["restart_step"], cfg["window"], log_path, tag="restart")
    dx = float(np.max(np.abs(r["x"] - best["x"])))
    # plain floats and lists only: fit.json is written with json.dumps(default=float), which cannot take a numpy array
    # (the D21 run lost its restart record this way, 2026-12-09)
    return {"theta": [float(v) for v in r["theta"]], "J": float(r["J"]), "n_eval": int(r["n_eval"]), "wall_s": float(r["wall_s"]), "max_unit_shift": dx,
            "J_improvement": float(best["J"] - r["J"]), "agrees": bool(best["J"] - r["J"] <= cfg["fatol"] and dx <= 0.02)}


def at_limits(theta, box: Box, names: Sequence[str], tol: float = 1e-3) -> dict[str, str]:
    """Range-limit flags (invariant 6): a parameter within tol (unit box) of a bound is 'at_low' / 'at_high'."""
    x = box.to_unit(theta)
    return {n: ("at_low" if v <= tol else "at_high" if v >= 1.0 - tol else "") for n, v in zip(names, x)}
