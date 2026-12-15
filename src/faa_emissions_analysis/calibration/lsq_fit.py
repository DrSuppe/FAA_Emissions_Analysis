"""Trust-region least squares with the Huber loss, multi-start, parameter-tolerance stop, cliff check and the a-priori
Jacobian identifiability check (spec docs/specs/crn_stage_b.md 3 and 4).

Residual vector: r = (r_nox, r_co) per case in sigma_fit units, failed values at r_fail (objective.residual_table).
J = mean_i huber_rho(r_i, delta) over the residual elements equals the calibration.md 2c objective (mean over cases of
(rho_nox + rho_co) / 2), and scipy's cost with loss='huber', f_scale=delta is 0.5 sum_i f_scale^2 rho_s(z_i) = 0.5 sum huber_rho,
so cost = J * n_cases [Verified by algebra: inside delta f_scale^2 z = r^2; outside f_scale^2 (2 sqrt(z) - 1) = 2 delta |r| - delta^2].
So the loss='huber' fit minimises exactly the J that the Nelder-Mead stages report.

Everything works in the unit box x in [0, 1]^n (Box). Finite-difference step diff_step = 1e-2 in x (spec 4: 100x the
cliff scale, 1e4x the solver noise). The Jacobian is supplied to scipy as a callable, so scipy asks for it exactly at the
accepted iterates; that is where the parameter-tolerance stop is tested: every |step_i| < xtol_sigma * sigma_i with
sigma_i from the Gauss-Newton covariance (J^T W J)^-1 at the iterate, W = robust (Huber) weights min(1, delta/|r|).
References: Branch, Coleman, Li (1999) SIAM J. Sci. Comput. 21:1-23 (trust-region reflective), scipy.optimize.least_squares;
Brun, Reichert, Kuensch (2001) Water Resour. Res. 37:1015, doi:10.1029/2000WR900350 (collinearity index) [unverified formula, recalled].
"""

from __future__ import annotations

import itertools
import time
from pathlib import Path
from typing import Callable, Mapping, Sequence

import numpy as np
from scipy.optimize import least_squares
from scipy.stats import qmc

from .fit import Box, DeadlineReached
from .objective import huber_rho

ResidFn = Callable[[np.ndarray], np.ndarray]  # theta (physical) -> residual vector


def residual_vector(res) -> np.ndarray:
    """(r_nox, r_co) interleaved per target row of a residual table (Huber raw residuals, failed = r_fail)."""
    r = np.column_stack([res.r_nox.to_numpy(float), res.r_co.to_numpy(float)])
    if "use_co" in res:  # D37 (B): drop the CO entry of cases whose CO is excluded (cal_extra_sets_species)
        return r.ravel()[np.column_stack([np.ones(len(res), bool), res.use_co.to_numpy(bool)]).ravel()]
    return r.ravel()


def j_of(r: np.ndarray, delta: float) -> float:
    return float(np.mean(huber_rho(np.asarray(r, float), delta)))


class StopFit(Exception):
    def __init__(self, reason: str):
        super().__init__(reason)
        self.reason = reason


class Evaluator:
    """Cached residual evaluations in the unit box; logs every real evaluation as
    ``eval n J=<J> theta=[...] t=<s>s start=<k>`` (the Nelder-Mead format plus the start index)."""

    def __init__(self, resid: ResidFn, box: Box, delta: float, log_path: Path | None = None, verbose: bool = True, deadline_s: float | None = None):
        self.resid, self.box, self.delta, self.log_path, self.verbose, self.deadline_s = resid, box, delta, log_path, verbose, deadline_s
        self.cache: dict[tuple, np.ndarray] = {}
        self.hist: list[dict] = []  # {x, J, start}
        self.start = 0
        self.t0 = time.perf_counter()

    def r(self, x) -> np.ndarray:
        x = np.clip(np.asarray(x, float), 0.0, 1.0)
        key = tuple(np.round(x, 12))
        if key in self.cache:
            return self.cache[key]
        if self.deadline_s is not None and time.perf_counter() - self.t0 > self.deadline_s:
            raise DeadlineReached
        th = self.box.to_theta(x)
        r = np.asarray(self.resid(th), float)
        self.cache[key] = r
        j = j_of(r, self.delta)
        self.hist.append({"x": x.copy(), "J": j, "start": self.start})
        line = f"eval {len(self.hist)} J={j:.6f} theta=[{', '.join(f'{v:.6g}' for v in th)}] t={time.perf_counter() - self.t0:.1f}s start={self.start}"
        if self.log_path is not None:
            with open(self.log_path, "a") as fh:
                fh.write(line + "\n")
        if self.verbose:
            print(line, flush=True)
        return r

    def j(self, x) -> float:
        return j_of(self.r(x), self.delta)


def fd_jacobian(ev: Evaluator, x: np.ndarray, h: float) -> np.ndarray:
    """Forward differences in the unit box (backward when x_i + h leaves the box); columns = parameters."""
    x = np.asarray(x, float)
    r0 = ev.r(x)
    cols = []
    for i in range(len(x)):
        s = h if x[i] + h <= 1.0 else -h
        xi = x.copy()
        xi[i] += s
        cols.append((ev.r(xi) - r0) / s)
    return np.column_stack(cols)


def robust_weights(r: np.ndarray, delta: float) -> np.ndarray:
    """rho'(z) of the Huber loss: 1 inside delta, delta/|r| beyond (IRLS weight)."""
    a = np.abs(r)
    return np.where(a <= delta, 1.0, delta / np.maximum(a, 1e-300))


def covariance(J: np.ndarray, r: np.ndarray, delta: float) -> np.ndarray:
    """Gauss-Newton covariance (J^T W J)^-1 in unit-box coordinates; residuals are already in sigma_fit units, so no s^2 factor."""
    w = robust_weights(r, delta)
    return np.linalg.pinv((J * w[:, None]).T @ J)


def sigma_theta(cov_unit: np.ndarray, box: Box) -> np.ndarray:
    """Physical-unit parameter sigmas from the unit-box covariance."""
    return np.sqrt(np.clip(np.diag(cov_unit), 0.0, None)) * (box.hi - box.lo)


def collinearity_index(J: np.ndarray, subset: Sequence[int]) -> float:
    """Brun et al. 2001: 1 / sqrt(min eigenvalue of the unit-length-normalised J_K^T J_K); large = near-collinear."""
    sub = J[:, list(subset)]
    nrm = np.linalg.norm(sub, axis=0)
    if np.any(nrm == 0):
        return float("inf")
    lam = np.linalg.eigvalsh((sub / nrm).T @ (sub / nrm))[0]
    return float("inf") if lam <= 1e-300 else float(1.0 / np.sqrt(lam))


def jacobian_diagnostics(J: np.ndarray, names: Sequence[str]) -> dict:
    """SVD of the unit-box (parameter-range scaled) Jacobian: singular values, condition number, weakest right singular
    vector (the parameter combination the data constrain least), column norms, and the worst collinearity index over
    all parameter subsets of size >= 2."""
    u, sv, vt = np.linalg.svd(J, full_matrices=False)
    cond = float(sv[0] / sv[-1]) if sv[-1] > 0 else float("inf")
    worst = {"index": 0.0, "subset": []}
    for k in range(2, len(names) + 1):
        for sub in itertools.combinations(range(len(names)), k):
            g = collinearity_index(J, sub)
            if g > worst["index"]:
                worst = {"index": g, "subset": [names[i] for i in sub]}
    return {
        "singular_values": [float(s) for s in sv], "condition_number": cond,
        "weakest_singular_vector": dict(zip(names, [float(v) for v in vt[-1]])),
        "column_norms": dict(zip(names, [float(v) for v in np.linalg.norm(J, axis=0)])),
        "collinearity_index_max": float(worst["index"]), "collinearity_worst_subset": worst["subset"],
    }


def identify(resid: ResidFn, box: Box, names: Sequence[str], theta0: Sequence[float], delta: float, h: float = 1e-2,
             cond_max: float = 100.0, gamma_max: float = 15.0, n_gate: int | None = None, log_path: Path | None = None, verbose: bool = True) -> dict:
    """A-priori check (spec 3): forward-difference Jacobian at theta0, SVD. `names`/`box` may carry extra columns after the
    first `n_gate` (the fixed flame-zone fraction, the spec's 6th column); the pass/fail gate uses the first n_gate columns
    (the free set), the extended matrix is reported next to it."""
    ev = Evaluator(resid, box, delta, log_path, verbose)
    x0 = box.to_unit(theta0)
    J = fd_jacobian(ev, x0, h)
    r0 = ev.r(x0)
    n = n_gate or len(names)
    d = jacobian_diagnostics(J[:, :n], list(names)[:n])
    out = {
        "names": list(names)[:n], "theta0": [float(v) for v in theta0][:n], "J0": j_of(r0, delta), "n_residuals": int(len(r0)), "step_unit_box": h, "n_eval": len(ev.hist),
        **d, "cond_max": cond_max, "collinearity_max": gamma_max,
        "pass_condition": bool(d["condition_number"] < cond_max), "pass_collinearity": bool(d["collinearity_index_max"] < gamma_max),
    }
    if n < len(names):
        out["extended"] = {"names": list(names), **jacobian_diagnostics(J, list(names))}
    out["pass"] = bool(out["pass_condition"] and out["pass_collinearity"])
    return out


def fit_lsq(ev: Evaluator, x0: np.ndarray, delta: float, xtol_sigma: float = 0.1, diff_step: float = 1e-2, max_iter: int = 60) -> dict:
    """One trust-region least-squares run from x0 (unit box). Stops when every accepted step is < xtol_sigma * sigma_i."""
    n_eval0 = len(ev.hist)
    state = {"prev": None, "n_jac": 0, "last_x": None, "last_J": None, "stop": None, "accepted": [np.clip(np.asarray(x0, float), 0.0, 1.0)]}

    def fun(x):
        return ev.r(x)

    def jac(x):
        x = np.asarray(x, float)
        J = fd_jacobian(ev, x, diff_step)
        state["n_jac"] += 1
        state["last_x"], state["last_J"] = x.copy(), J
        state["accepted"].append(x.copy())  # scipy evaluates the Jacobian only at accepted iterates
        if state["prev"] is not None:
            cov = covariance(J, ev.r(x), delta)
            sig = np.sqrt(np.clip(np.diag(cov), 0.0, None))
            if np.all(np.abs(x - state["prev"]) < xtol_sigma * sig):
                state["stop"] = "xtol_sigma"
                raise StopFit("xtol_sigma")
        if state["n_jac"] > max_iter:
            state["stop"] = "max_iter"
            raise StopFit("max_iter")
        state["prev"] = x.copy()
        return J

    x0 = np.clip(np.asarray(x0, float), 0.0, 1.0)
    reason = None
    try:
        res = least_squares(fun, x0, jac=jac, bounds=(np.zeros_like(x0), np.ones_like(x0)), method="trf", loss="huber", f_scale=delta,
                            xtol=1e-12, ftol=1e-12, gtol=1e-8, max_nfev=3 * max_iter)
        reason = f"scipy: {res.message}"
        state["accepted"].append(np.asarray(res.x, float))
    except StopFit as e:
        reason = e.reason
    except DeadlineReached:
        reason = "deadline"
    # the reported point is the best ACCEPTED iterate, never a finite-difference probe (which may sit at a lower J by noise)
    acc = []
    for xa in state["accepted"]:
        try:
            acc.append({"x": xa, "J": ev.j(xa)})
        except DeadlineReached:
            pass
    best = min(acc, key=lambda h: h["J"]) if acc else {"x": x0, "J": float("inf")}
    xb = best["x"]
    J = state["last_J"] if state["last_x"] is not None and np.allclose(state["last_x"], xb, atol=1e-12) else None
    if J is None:
        try:
            J = fd_jacobian(ev, xb, diff_step)
        except DeadlineReached:
            J = None
    out = {"x": xb, "J": float(best["J"]), "n_eval": len(ev.hist) - n_eval0, "n_iter": state["n_jac"], "termination": reason, "converged_xtol_sigma": reason == "xtol_sigma"}
    if J is not None:
        cov = covariance(J, ev.r(xb), delta)
        out.update(cov_unit=cov, jac=J)
    return out


def cliff_check(ev: Evaluator, x: np.ndarray, delta_unit: float = 2e-3, dj_max: float = 0.01) -> dict:
    """Spec 4: evaluate +/- delta_unit (unit box) in each coordinate; |dJ| > dj_max in any of them = cliff_bounded."""
    x = np.asarray(x, float)
    j0 = ev.j(x)
    worst, where = 0.0, None
    for i in range(len(x)):
        for s in (-1.0, 1.0):
            xi = x.copy()
            xi[i] = np.clip(xi[i] + s * delta_unit, 0.0, 1.0)
            if xi[i] == x[i]:
                continue
            d = abs(ev.j(xi) - j0)
            if d > worst:
                worst, where = d, (i, s)
    return {"max_abs_dJ": float(worst), "at": None if where is None else {"coordinate": int(where[0]), "sign": float(where[1])}, "delta_unit": delta_unit, "dj_max": dj_max, "cliff_bounded": bool(worst > dj_max)}


def make_starts(box: Box, explicit: Sequence[Sequence[float]], n_lhs: int, seed: int = 0) -> list[np.ndarray]:
    """Unit-box start points: the explicit theta list (clipped into the box), then n_lhs Latin-hypercube points (seeded)."""
    xs = [np.clip(box.to_unit(t), 0.0, 1.0) for t in explicit]
    if n_lhs:
        xs += [row for row in qmc.LatinHypercube(d=len(box.lo), seed=seed).random(n_lhs)]
    return xs


def multistart(resid: ResidFn, box: Box, names: Sequence[str], starts: Sequence[np.ndarray], delta: float, xtol_sigma: float = 0.1, diff_step: float = 1e-2,
               max_iter: int = 60, j_agree: float = 0.005, cliff: Mapping | None = None, log_path: Path | None = None, verbose: bool = True,
               deadline_s: float | None = None) -> dict:
    """Run fit_lsq from every start; best = lowest J. Agreement (spec 4): all end points within xtol_sigma sigma_i of the best
    (sigma from the best point's covariance, physical units) in every parameter and within j_agree in J."""
    ev = Evaluator(resid, box, delta, log_path, verbose, deadline_s)
    runs = []
    for k, x0 in enumerate(starts):
        ev.start = k
        try:
            run = fit_lsq(ev, x0, delta, xtol_sigma, diff_step, max_iter)
        except DeadlineReached:
            break
        run["finished"] = run["termination"] != "deadline"  # a start cut by --max-hours is recorded but not counted as finished
        runs.append(run)
        if not run["finished"]:
            break
    if not runs or not np.isfinite(min(r["J"] for r in runs)):
        raise DeadlineReached
    pool = [i for i, r in enumerate(runs) if r["finished"]] or list(range(len(runs)))
    ib = min(pool, key=lambda i: runs[i]["J"])
    b = runs[ib]
    th_b = box.to_theta(b["x"])
    sig = sigma_theta(b["cov_unit"], box) if "cov_unit" in b else np.full(len(names), np.nan)
    diag = jacobian_diagnostics(b["jac"], list(names)) if "jac" in b else {}
    ends = []
    for k, r in enumerate(runs):
        th = box.to_theta(r["x"])
        dth = np.abs(th - th_b)
        within = [bool(v) for v in (dth <= xtol_sigma * sig)]
        ends.append({"start": k, "theta": dict(zip(names, map(float, th))), "J": r["J"], "n_eval": r["n_eval"], "n_iter": r["n_iter"], "termination": r["termination"],
                     "converged_xtol_sigma": r["converged_xtol_sigma"], "finished": r["finished"], "dJ_vs_best": float(r["J"] - b["J"]), "within_0.1_sigma": dict(zip(names, within))})
    fin = [e for e in ends if e["finished"]]
    agree = bool(len(fin) >= 2 and all(all(e["within_0.1_sigma"].values()) and abs(e["dJ_vs_best"]) <= j_agree for e in fin))  # over the finished starts only
    try:
        cl = cliff_check(ev, b["x"], **(dict(cliff or {}))) if cliff is not None else None
    except DeadlineReached:
        cl = None
    deadline = len(runs) < len(starts) or not runs[-1]["finished"]
    return {
        "best_start": ib, "theta": dict(zip(names, map(float, th_b))), "J": b["J"], "ends": ends, "n_starts_run": len(runs), "n_starts": len(starts),
        "sigma_theta": dict(zip(names, map(float, sig))),
        "covariance": ({"unit_box": b["cov_unit"].tolist(), "physical": (b["cov_unit"] * np.outer(box.hi - box.lo, box.hi - box.lo)).tolist(), "order": list(names)} if "cov_unit" in b else None),
        "condition_number": diag.get("condition_number"), "jacobian_diagnostics": diag,
        "starts_agree": agree, "n_starts_finished": len(fin), "finished_starts": [e["start"] for e in fin], "reading": "starts agree" if agree else "multimodal or not converged: the end points differ by more than 0.1 sigma or 0.005 in J (see `ends`)",
        "cliff": cl, "n_eval": len(ev.hist), "converged": bool(b["finished"] and b["converged_xtol_sigma"] and agree and cl is not None and not cl["cliff_bounded"]),
        "history": [{"eval": i + 1, "start": h["start"], "J": h["J"], "theta": box.to_theta(h["x"]).tolist()} for i, h in enumerate(ev.hist)],
        "deadline_reached": bool(deadline),
    }


def profile_point_lsq(resid: ResidFn, box: Box, theta_start: Sequence[float], i_fixed: int, value: float, delta: float, xtol_sigma: float = 0.1,
                      diff_step: float = 1e-2, max_iter: int = 60, log_path: Path | None = None, tag: int = 0, verbose: bool = False) -> dict:
    """Full (re-optimised) profile point (spec 4): parameter i_fixed pinned at `value`, the others fitted by the same
    least-squares fit (Huber loss, bounds, step, 0.1 sigma stop) from theta_start (one start; continuation along the grid)."""
    ts = np.asarray(theta_start, float).copy()
    free = [j for j in range(len(ts)) if j != i_fixed]
    sub = Box(box.lo[free], box.hi[free])

    def full(th_free):
        th = ts.copy()
        th[free] = th_free
        th[i_fixed] = value
        return th

    ev = Evaluator(lambda th_free: resid(full(th_free)), sub, delta, log_path, verbose)
    ev.start = tag
    r = fit_lsq(ev, sub.to_unit(ts[free]), delta, xtol_sigma, diff_step, max_iter)
    return {"theta": full(sub.to_theta(r["x"])).tolist(), "J": r["J"], "n_eval": len(ev.hist), "converged": bool(r["converged_xtol_sigma"]), "termination": r["termination"]}


def profile_grid_lsq(resid: ResidFn, box: Box, names: Sequence[str], theta_star: Sequence[float], points: int, delta: float, xtol_sigma: float = 0.1,
                     diff_step: float = 1e-2, max_iter: int = 60, log_path: Path | None = None):
    """Full profiles of every parameter on `points` grid values over its range: from the grid point nearest theta*, walk outward
    in both directions, each point started from its neighbour's optimum (continuation). Rows: param, point, value, J, n_eval, converged, theta."""
    import pandas as pd

    ts = np.asarray(theta_star, float)
    rows = []
    for i, n in enumerate(names):
        vals = np.linspace(box.lo[i], box.hi[i], points)
        k0 = int(np.argmin(np.abs(vals - ts[i])))
        for ks in (range(k0, points), range(k0 - 1, -1, -1)):
            prev = ts
            for k in ks:
                p = profile_point_lsq(resid, box, prev, i, float(vals[k]), delta, xtol_sigma, diff_step, max_iter, log_path, k)
                prev = np.asarray(p["theta"])
                rows.append({"param": n, "point": k, "value": float(vals[k]), "J": p["J"], "n_eval": p["n_eval"], "converged": p["converged"], **dict(zip(names, p["theta"]))})
    return pd.DataFrame(rows).sort_values(["param", "point"], kind="stable").reset_index(drop=True)
