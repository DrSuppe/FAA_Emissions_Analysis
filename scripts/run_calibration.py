#!/usr/bin/env python
"""Calibration driver (docs/specs/calibration.md 6-8): fit on CAL, restart check, conditional profiles, final 20-cell run.

    python scripts/run_calibration.py --out data/processed/calibration/<run> --stage fit        # Nelder-Mead + restart check
    python scripts/run_calibration.py --out <run> --stage identify                              # Stage B: a-priori Jacobian condition check -> identify.json
    python scripts/run_calibration.py --out <run> --stage recover                               # fit.json from fit.log after an interrupted fit
    python scripts/run_calibration.py --out <run> --stage profiles                              # conditional profiles (28 evals)
           python scripts/run_calibration.py --out <run> --stage profiles --bands-only   # bands + figure from existing profiles_conditional.csv
    python scripts/run_calibration.py --out <run> --stage final                                 # 20 cells, all FTIR cases, holdout.csv
    python scripts/run_calibration.py --out <run> --stage readme
    python scripts/run_calibration.py --dry-run                                                 # plan only

Environment: set OMP_NUM_THREADS=1 (and VECLIB_MAXIMUM_THREADS=1) so the 8 worker processes do not oversubscribe the cores.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))

from faa_emissions_analysis.calibration import morris_setup as ms  # noqa: E402
from faa_emissions_analysis.calibration.context import Context, make_context  # noqa: E402
from faa_emissions_analysis.calibration.fit import at_limits, nelder_mead, restart_check  # noqa: E402
from faa_emissions_analysis.calibration.objective import Objective, j_value, loss_kind, n_clipped, residual_table  # noqa: E402
from faa_emissions_analysis.calibration import lsq_fit  # noqa: E402
from faa_emissions_analysis.calibration.profiles import band_width, conditional_profile, profile_bands  # noqa: E402
from faa_emissions_analysis.calibration.objective import n_resid  # noqa: E402
from faa_emissions_analysis.calibration.report import final_figure, holdout_table  # noqa: E402


def md_table(df: pd.DataFrame, index: bool = False) -> str:
    """Markdown table without the optional tabulate dependency."""
    d = df.reset_index() if index else df
    cols = [str(c) for c in d.columns]
    rows = [["" if pd.isna(v) else (f"{v:.4g}" if isinstance(v, float) else str(v)) for v in r] for r in d.itertuples(index=False)]
    return "\n".join(["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)] + ["| " + " | ".join(r) + " |" for r in rows])


def loss_record(ctx: Context) -> dict:
    """Loss settings as used (spec 2c): kind, delta and r_fail for huber, clip for the clip objective."""
    loss = ctx.cfg.get("loss")
    if loss_kind(loss) == "huber":
        return {"kind": "huber", "delta": float(loss["delta"]), "r_fail": float(loss.get("r_fail", 4.0))}
    return {"kind": "clip", "clip": float(ctx.cfg["clip"])}


def params_summary(ps) -> str:
    """Free set (names, kinds, boxes) and fixed values, one line each (spec calibration.md 4b)."""
    L = ["free (theta order): " + "; ".join(f"{p['name']} [{p['kind']}] {p['low']:g} to {p['high']:g}" for p in ps.free)]
    L.append("fixed: " + (", ".join(f"{k} = {v:g}" for k, v in ps.fixed.items()) or "none"))
    return "\n".join(L)


def load_fit(ctx: Context) -> dict:
    return json.loads((ctx.out / "fit.json").read_text())


def theta_star(ctx: Context, fit: dict) -> list[float]:
    return [fit["theta"][n] for n in ctx.names]


def optimizer_kind(ctx: Context) -> str:
    """cfg `optimizer.kind` (spec crn_stage_b.md 5): nelder_mead (default, absent = the pre-Stage-B behaviour) or least_squares."""
    k = (ctx.cfg.get("optimizer") or {}).get("kind", "nelder_mead")
    if k not in ("nelder_mead", "least_squares"):
        raise ValueError(f"optimizer.kind must be nelder_mead or least_squares, got {k!r}")
    return k


def resid_fn(ctx: Context, runner, case_ids=None):
    """theta -> residual vector (r_nox, r_co per CAL case, sigma_fit units, Huber; failed = r_fail) for the least-squares stages."""
    if loss_kind(ctx.cfg.get("loss")) != "huber":
        raise ValueError("the least-squares fitter needs loss: {kind: huber, delta} (spec crn_stage_b.md 4)")
    obj = Objective(ctx.targets, ctx.sigma_fit, ctx.sets["CAL"] if case_ids is None else case_ids, runner, ctx.cfg["cells"]["fit"], ctx.cfg["clip"], ctx.cfg.get("loss"))
    return lambda th: lsq_fit.residual_vector(obj.residuals(th)), obj


def stage_identify(ctx: Context, runner, a) -> None:
    """A-priori identifiability (spec 3): Jacobian rank / condition number at `start` on CAL; writes identify.json and exits non-zero
    (the chain stops) if the condition number is not below identifiability.cond_max."""
    from faa_emissions_analysis.calibration.params import ParamSet

    ic = ctx.cfg.get("identifiability") or {}
    delta = float(ctx.cfg["loss"]["delta"])
    extra = list(ic.get("extra_columns") or [])  # fixed parameters kept as extra columns (spec 3: flame-zone fraction)
    ps = ParamSet.from_config({"free": [dict(p) for p in ctx.params.free] + [{k: e[k] for k in ("name", "kind", "low", "high")} for e in extra], "fixed": ctx.params.fixed})
    runner.params = ps  # the runner maps the extended theta
    f, obj = resid_fn(ctx, runner)
    names = ps.names
    th0 = list(ctx.cfg["start"]) + [float(e["value"]) for e in extra]
    t0 = time.perf_counter()
    out = lsq_fit.identify(f, lsq_fit.Box(ps.low, ps.high), names, th0, delta, float((ctx.cfg.get("optimizer") or {}).get("diff_step", 1e-2)),
                           float(ic.get("cond_max", 100.0)), float(ic.get("collinearity_max", 15.0)), len(ctx.names), ctx.out / "identify.log")
    out.update(wall_time_s=time.perf_counter() - t0, n_cal=len(ctx.sets["CAL"]), n_resid=n_resid(ctx.targets, ctx.sets["CAL"]), **ctx.params.record(), config_sha256=ctx.hashes["calibration_yaml_sha256"])
    (ctx.out / "identify.json").write_text(json.dumps(out, indent=2, default=float))
    print(f"identify: cond {out['condition_number']:.3g} (max {out['cond_max']:g}), collinearity {out['collinearity_index_max']:.3g} (max {out['collinearity_max']:g}); "
          f"weakest direction {out['weakest_singular_vector']}", flush=True)
    if not out["pass"]:
        why = [m for ok, m in ((out["pass_condition"], f"condition number {out['condition_number']:.3g} >= {out['cond_max']:g}"),
                               (out["pass_collinearity"], f"collinearity index {out['collinearity_index_max']:.3g} >= {out['collinearity_max']:g}")) if not ok]
        raise SystemExit(f"identify FAILED: {'; '.join(why)}; fix the weakest parameter (identify.json) before fitting")


def stage_fit_lsq(ctx: Context, runner, a) -> None:
    """Spec 4: multi-start trust-region least squares, parameter-tolerance stop, cliff check; fit.json / fit.log / fit_trace.csv / residuals_cal_fit.csv."""
    cfg, oc = ctx.cfg, ctx.cfg["optimizer"]
    cal = ctx.sets["CAL"]
    delta = float(cfg["loss"]["delta"])
    f, obj = resid_fn(ctx, runner)
    st = oc.get("starts", {})
    starts = lsq_fit.make_starts(ctx.box, st.get("explicit", [cfg["start"]]), int(st.get("lhs", 3)), int(st.get("seed", 0)))
    log = ctx.out / "fit.log"
    t0 = time.perf_counter()
    print(f"least-squares fit on CAL: n = {len(cal)}, {cfg['cells']['fit']} cells, {len(starts)} starts, delta {delta}; log {log}", flush=True)
    cl = oc.get("cliff", {})
    r = lsq_fit.multistart(f, ctx.box, ctx.names, starts, delta, float(oc.get("xtol_sigma", 0.1)), float(oc.get("diff_step", 1e-2)), int(oc.get("max_iter", 60)),
                           float(oc.get("j_agree", 0.005)), {"delta_unit": float(cl.get("delta", 2e-3)), "dj_max": float(cl.get("dj_max", 0.01))}, log, True, a.max_hours * 3600)
    th = [r["theta"][n] for n in ctx.names]
    res = obj.residuals(th)
    hist = r.pop("history")
    fit = {
        **r, "optimizer": "least_squares", "J_recomputed": j_value(res), "clipped_residuals": n_clipped(res), "n_cal": len(cal), "n_resid": n_resid(ctx.targets, cal), "wall_time_s": time.perf_counter() - t0,
        "cells": cfg["cells"]["fit"], "solver": runner.tolerance, "message": r["reading"], "j_change_last_window": float("nan"), "simplex_converged": False,
        "restart": {"multistart_agree": r["starts_agree"]}, "at_limit": at_limits(th, ctx.box, ctx.names), "sigma_ln": ctx.sigma, "sigma_model": ctx.sigma_model, "sigma_fit": ctx.sigma_fit,
        "loss": loss_record(ctx), "cal_phi_min": cfg.get("cal_phi_min"), "holdout_pressure": bool(cfg.get("holdout_pressure")), "optimizer_config": oc,
        **ctx.params.record(), "drops": ctx.drops, **ctx.hashes, "cal_case_ids": [float(c) for c in cal],
    }
    fit["theta"] = dict(zip(ctx.names, map(float, th)))
    (ctx.out / "fit.json").write_text(json.dumps(fit, indent=2, default=float))
    pd.DataFrame([{"eval": h["eval"], "start": h["start"], "J": h["J"], **dict(zip(ctx.names, h["theta"]))} for h in hist]).to_csv(ctx.out / "fit_trace.csv", index=False)
    res.to_csv(ctx.out / "residuals_cal_fit.csv", index=False)
    print(f"fit done: J {fit['J']:.4f}, {fit['n_eval']} evals, starts agree {fit['starts_agree']}, cliff_bounded {(fit['cliff'] or {}).get('cliff_bounded')}, cond {fit['condition_number']}", flush=True)


def stage_fit(ctx: Context, runner, a) -> None:
    if optimizer_kind(ctx) == "least_squares":
        return stage_fit_lsq(ctx, runner, a)
    cfg, fc = ctx.cfg, ctx.cfg["fit"]
    cal = ctx.sets["CAL"]
    obj = Objective(ctx.targets, ctx.sigma_fit, cal, runner, cfg["cells"]["fit"], cfg["clip"], cfg.get("loss"))
    log = ctx.out / "fit.log"
    t0 = time.perf_counter()
    print(f"fit on CAL: n = {len(cal)}, {cfg['cells']['fit']} cells, start {cfg['start']}, maxfev {fc['maxfev']}; log {log}", flush=True)
    r = nelder_mead(obj, ctx.box, cfg["start"], fc["xatol"], fc["fatol"], fc["maxfev"], fc["simplex_step"], fc["window"], log, deadline_s=a.max_hours * 3600)

    def write(restart: dict | None) -> None:
        th = r["theta"]
        res = obj.residuals(th)
        fit = {
            "theta": dict(zip(ctx.names, map(float, th))), "J": r["J"], "J_recomputed": j_value(res), "n_eval": r["n_eval"],
            "clipped_residuals": n_clipped(res), "n_cal": len(cal), "n_resid": n_resid(ctx.targets, cal), "wall_time_s": time.perf_counter() - t0, "cells": cfg["cells"]["fit"], "solver": runner.tolerance,
            "converged": r["converged"], "simplex_converged": r["simplex_converged"], "j_change_last_window": r["j_change_last_window"],
            "message": r["message"], "at_limit": at_limits(th, ctx.box, ctx.names), "sigma_ln": ctx.sigma, "sigma_model": ctx.sigma_model, "sigma_fit": ctx.sigma_fit, "loss": loss_record(ctx), "cal_phi_min": ctx.cfg.get("cal_phi_min"),
            "restart": restart, **ctx.params.record(), "drops": ctx.drops, **ctx.hashes, "cal_case_ids": [float(c) for c in cal],
        }
        (ctx.out / "fit.json").write_text(json.dumps(fit, indent=2, default=float))
        pd.DataFrame([{"eval": i + 1, "J": j, **dict(zip(ctx.names, t))} for i, (t, j) in enumerate(r["history"])]).to_csv(ctx.out / "fit_trace.csv", index=False)
        res.to_csv(ctx.out / "residuals_cal_fit.csv", index=False)

    write(None)  # theta* on disk before the (long) restart check
    print(f"fit done: J {r['J']:.4f}, {r['n_eval']} evals, converged {r['converged']} ({r['message']})", flush=True)
    if not r["converged"] and "deadline" in r["message"]:
        write({"skipped": "wall-time deadline reached before convergence; no restart check run"})
        return
    rc = restart_check(obj, ctx.box, r, fc, log)
    write(rc)
    print(f"restart: J {rc['J']:.4f} (improvement {rc['J_improvement']:.4g}), max unit shift {rc['max_unit_shift']:.4f}, agrees {rc['agrees']}", flush=True)


def parse_fit_log(log: Path) -> list[tuple[list[float], float]]:
    """``eval n J=<J> theta=[...] t=...s`` lines of the main fit (restart lines carry a trailing tag and are skipped)."""
    hist = []
    for line in log.read_text().splitlines():
        m = re.match(r"eval \d+ J=([-\d.eE+]+) theta=\[([^\]]*)\] t=[\d.]+s( start=\d+)?$", line.strip())
        if m:
            hist.append(([float(v) for v in m.group(2).split(",")], float(m.group(1))))
    return hist


def stage_recover(ctx: Context, runner, a) -> None:
    """Write fit.json from the best point of fit.log after an interrupted fit (spec invariant 4). One model evaluation
    for the residual table; converged is False and the message says the file was reconstructed."""
    cfg, fc = ctx.cfg, ctx.cfg["fit"]
    log = ctx.out / "fit.log"
    hist = parse_fit_log(log)
    if not hist:
        raise SystemExit(f"no evaluations in {log}")
    js = np.array([h[1] for h in hist])
    best = int(np.argmin(js))
    th = np.array(hist[best][0])
    best_so_far = np.minimum.accumulate(js)
    w = fc["window"]
    d_last = float(best_so_far[-w - 1] - best_so_far[-1]) if len(js) > w else float("inf")
    cal = ctx.sets["CAL"]
    obj = Objective(ctx.targets, ctx.sigma_fit, cal, runner, cfg["cells"]["fit"], cfg["clip"], cfg.get("loss"))
    t0 = time.perf_counter()
    res = obj.residuals(th)
    fit = {
        "theta": dict(zip(ctx.names, map(float, th))), "J": float(js[best]), "J_recomputed": j_value(res), "n_eval": len(hist),
        "clipped_residuals": n_clipped(res), "n_cal": len(cal), "n_resid": n_resid(ctx.targets, cal), "wall_time_s": time.perf_counter() - t0, "cells": cfg["cells"]["fit"], "solver": runner.tolerance,
        "converged": False, "simplex_converged": False, "j_change_last_window": d_last,
        "message": f"reconstructed from fit.log (best of {len(hist)} evaluations) after the fit process was interrupted; not converged",
        "at_limit": at_limits(th, ctx.box, ctx.names), "sigma_ln": ctx.sigma, "sigma_model": ctx.sigma_model, "sigma_fit": ctx.sigma_fit, "loss": loss_record(ctx), "cal_phi_min": ctx.cfg.get("cal_phi_min"), "restart": None, **ctx.params.record(), "drops": ctx.drops, **ctx.hashes, "cal_case_ids": [float(c) for c in cal],
    }
    (ctx.out / "fit.json").write_text(json.dumps(fit, indent=2, default=float))
    pd.DataFrame([{"eval": i + 1, "J": j, **dict(zip(ctx.names, t))} for i, (t, j) in enumerate(hist)]).to_csv(ctx.out / "fit_trace.csv", index=False)
    res.to_csv(ctx.out / "residuals_cal_fit.csv", index=False)
    print(f"recovered: J {js[best]:.4f} (recomputed {j_value(res):.4f}) at eval {best + 1} of {len(hist)}; theta {fit['theta']}; clipped {n_clipped(res)}", flush=True)


def stage_profiles(ctx: Context, runner, a) -> None:
    if optimizer_kind(ctx) == "least_squares" and not (ctx.out / "fit.json").exists():
        raise SystemExit(f"profiles refused: {ctx.out / 'fit.json'} is missing (run --stage fit first)")
    fit = load_fit(ctx)
    th = theta_star(ctx, fit)
    if optimizer_kind(ctx) == "least_squares":  # spec 4
        if not fit.get("converged"):
            raise SystemExit("profiles refused: fit.json is not converged (converged false: starts disagree, a cliff flag, a deadline, or a recovered fit.json). "
                             "Profiles of an unconverged least-squares fit would be quoted around the wrong point; resolve the fit first")
        oc = ctx.cfg["optimizer"]
        f, _ = resid_fn(ctx, runner)
        t0 = time.perf_counter()
        prof = lsq_fit.profile_grid_lsq(f, ctx.box, ctx.names, th, ctx.cfg["profiles"]["points"], float(ctx.cfg["loss"]["delta"]), float(oc.get("xtol_sigma", 0.1)),
                                        float(oc.get("diff_step", 1e-2)), int(oc.get("max_iter", 60)), ctx.out / "profiles.log")
        prof.to_csv(ctx.out / "profiles_full.csv", index=False)
        prof[["param", "point", "value", "J"]].to_csv(ctx.out / "profiles_conditional.csv", index=False)  # the file the chain and write_bands read
        write_bands(ctx, prof, th, fit, time.perf_counter() - t0)
        return
    obj = Objective(ctx.targets, ctx.sigma_fit, ctx.sets["CAL"], runner, ctx.cfg["cells"]["fit"], ctx.cfg["clip"], ctx.cfg.get("loss"))
    t0 = time.perf_counter()
    prof = conditional_profile(obj, th, ctx.names, ctx.box, ctx.cfg["profiles"]["points"])
    prof.to_csv(ctx.out / "profiles_conditional.csv", index=False)
    write_bands(ctx, prof, th, fit, time.perf_counter() - t0)


def write_bands(ctx: Context, prof: pd.DataFrame, th, fit: dict, dt: float = 0.0) -> None:
    j_min = min(fit["J"], float(prof.J.min()))
    rule, width = band_width(ctx.cfg["profiles"], fit.get("n_cal", len(ctx.sets["CAL"])), fit.get("n_resid"))
    bands = profile_bands(prof, th, ctx.names, fit["J"], ctx.box, width, rule)
    bands["J_profile_min"] = float(prof.J.min())
    bands.to_csv(ctx.out / "profiles_conditional_bands.csv", index=False)
    plot_profiles(prof, bands, ctx, ctx.out / "profiles_conditional.png", fit["J"])
    print(bands.to_string(index=False), f"\nprofiles: {dt:.0f} s; lowest profile J {j_min:.4f} vs fit J {fit['J']:.4f}")


def stage_bands_only(ctx: Context) -> None:
    """Re-read the band from an existing profiles_conditional.csv (no model evaluations)."""
    fit = load_fit(ctx)
    write_bands(ctx, pd.read_csv(ctx.out / "profiles_conditional.csv"), theta_star(ctx, fit), fit)


def plot_profiles(prof: pd.DataFrame, bands: pd.DataFrame, ctx: Context, path: Path, j_min: float) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, len(ctx.names), figsize=(4 * len(ctx.names), 3.6), sharey=True)
    for ax, n in zip(axes, ctx.names):
        p = prof[prof.param == n]
        ax.plot(p.value, p.J, "o-")
        ax.axhline(j_min + width, c="k", ls="--", lw=0.8)
        ax.axvline(float(bands[bands.param == n].theta_star.iloc[0]), c="tab:red", lw=0.8)
        ax.set(xlabel=n, title=bands[bands.param == n].reading.iloc[0])
    axes[0].set_ylabel("J (others at theta*)")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def stage_final(ctx: Context, runner, a) -> None:
    fit = load_fit(ctx)
    th = theta_star(ctx, fit)
    ids = ctx.targets.case.tolist()
    t0 = time.perf_counter()
    cells = ctx.cfg["cells"]["final"]
    model = runner(th, ids, cells)
    wall = time.perf_counter() - t0
    model.to_csv(ctx.out / "model_final.csv", index=False)
    res = residual_table(model, ctx.targets, ctx.sigma_fit, ctx.cfg["clip"], ctx.cfg.get("loss"))
    all_sets = {**ctx.sets, **ctx.extra_sets}  # D37 (B): H-PO is also scored as its own set (CO excluded from the loss), listed after CAL
    res["set"] = res.case.map(lambda c: ";".join(n for n, v in all_sets.items() if c in set(v)))
    res.to_csv(ctx.out / "residuals_final.csv", index=False)
    ho = holdout_table(res, all_sets, ctx.sigma, sigma_fit=ctx.sigma_fit, extra=tuple(ctx.extra_sets))
    ho.to_csv(ctx.out / "holdout.csv", index=False)
    final_figure(res, all_sets, ctx.out / "model_vs_measured_calibrated.png", ctx.sigma)
    cal = res[res.case.isin(ctx.sets["CAL"])]
    (ctx.out / "final_run.json").write_text(json.dumps({
        "cells": cells, "solver": runner.tolerance, **ctx.params.record(), "n_cases": len(ids), "wall_s": wall, "theta": dict(zip(ctx.names, th)),
        "sigma_ln": ctx.sigma, "sigma_model": ctx.sigma_model, "sigma_fit": ctx.sigma_fit, "loss": loss_record(ctx), "cal_phi_min": ctx.cfg.get("cal_phi_min"),
        "J_cal_20_cells": j_value(cal), "n_failed": int((model.error.fillna("") != "").sum()), "clipped_all": n_clipped(res),
    }, indent=2))
    print(ho.to_string(index=False))


LEVERS = ["S0", "S1", "q", "L_e", "r_p", "r_m", "r_back_main", "flame_zone_fraction_of_window", "a_pilot"]


def identifiability_lines(ps, bands: pd.DataFrame | None, morris: pd.DataFrame | None) -> list[str]:
    """One line per candidate lever: fitted (with band reading) / fixed (value) / [Guess] default, plus its Morris NOx mu* rank (spec 4b)."""
    rank = {}
    if morris is not None:
        m = morris[(morris.observable == "nox_lnratio_median") & (morris.config == "all")]
        rank = {r.input: int(r["rank"]) for _, r in m.iterrows()}
    free = {p["name"]: p for p in ps.free}
    out = []
    for n in LEVERS:
        if n in free:
            band = ""
            if bands is not None and (bands.param == n).any():
                band = f"; band: {bands[bands.param == n].reading.iloc[0]}"
            st = f"fitted ({free[n]['kind']}, {free[n]['low']:g} to {free[n]['high']:g}{band})"
        elif n in ps.fixed:
            st = f"fixed at {ps.fixed[n]:g}"
        else:
            st = "[Guess] network default, not fitted"
        out.append(f"- {n}: {st}; Morris NOx mu* rank {rank.get(n, 'n/a')} of {len(rank) or 'n/a'}")
    return out


def stage_readme(ctx: Context, a) -> None:
    o = ctx.out
    fit = load_fit(ctx) if (o / "fit.json").exists() else None
    ho = pd.read_csv(o / "holdout.csv") if (o / "holdout.csv").exists() else None
    bands = pd.read_csv(o / "profiles_conditional_bands.csv") if (o / "profiles_conditional_bands.csv").exists() else None
    morris = pd.read_csv(o / "morris.csv") if (o / "morris.csv").exists() else None
    fin = json.loads((o / "final_run.json").read_text()) if (o / "final_run.json").exists() else None
    ps = ctx.params
    L = [f"# Calibration run {o.name}", "",
         "Free parameters (theta order): " + ", ".join(f"{p['name']} [{p['kind']}, {p['low']:g} to {p['high']:g}]" for p in ps.free)
         + ("; fixed: " + ", ".join(f"{k} = {v:g}" for k, v in ps.fixed.items()) if ps.fixed else "; fixed: none") + " (spec calibration.md 4b).", "",
         "Spec `docs/specs/calibration.md`. Measured EI: U3 run `" + str(ctx.u3.get("u3_run")) + f"` (code {ctx.u3.get('u3_code_hash')}), carbon-balance basis. "
         f"Model: 10 cells per segment for screening and fitting, {ctx.cfg['cells']['final']} cells for the final reported run. "
         f"Run in the 8-worker laptop configuration; `fit.log` lines read `eval n J=... theta=[{', '.join(ctx.names)}] t=<s since start>s`.", ""]
    L += [f"sigma_ln: NOx {ctx.sigma['nox']:.4f} (pooled {ctx.sigma['nox_pooled']:.4f}, floor {ctx.cfg['sigma_floor']['nox']}), "
          f"CO {ctx.sigma['co']:.4f} (pooled {ctx.sigma['co_pooled']:.4f}, floor {ctx.cfg['sigma_floor']['co']}); {ctx.sigma['n_groups_ge2']} replicate groups with >= 2 cases. "
          f"Hold-out pass band = 2 sigma_ln = x{np.exp(2 * ctx.sigma['nox']):.3f} NOx, x{np.exp(2 * ctx.sigma['co']):.3f} CO.", ""]
    lr = fit["loss"] if fit and fit.get("loss") else loss_record(ctx)  # the loss the fit was run with (fit.json), not the current --config
    L += [f"loss: {lr['kind']}" + (f", delta {lr['delta']} (units of sigma_fit), r_fail {lr['r_fail']}." if lr["kind"] == "huber" else f", clip {lr['clip']:g}."), ""]
    L += [f"fit weights: sigma_fit = sqrt(sigma_ln^2 + sigma_model^2) with sigma_model nox {ctx.sigma_model['nox']}, co {ctx.sigma_model['co']} "
          f"(sigma_fit nox {ctx.sigma_fit['nox']:.4f}, co {ctx.sigma_fit['co']:.4f}).", ""]
    fl = fit["cal_phi_min"] if fit and "cal_phi_min" in fit else ctx.cfg.get("cal_phi_min")  # the floor the fit was run with
    if fl is not None:
        L += [f"calibration phi floor: cal_phi_min = {fl} (strict phi_metered < floor is lean, pilot_and_main only); CAL n = {len(ctx.sets['CAL'])}. "
              f"H-LEAN (n = {len(ctx.sets.get('H-LEAN', []))}) holds the lean cases of all fuels and levels: it is a prediction outside the calibration range and a model limit (crn 16), not a fit target.", ""]
    d = fit.get("drops") if fit and fit.get("drops") else ctx.drops
    if d:
        L += [f"Targets: {len(ctx.targets)} of the {len(ctx.targets) + sum(len(v) for v in d.values())} U3 cases used; "
              f"dropped: {len(d.get('u3_cases_without_has_ftir', []))} cases not flagged has_ftir in cases.csv (ids {d.get('u3_cases_without_has_ftir', [])}), "
              f"{len(d.get('has_ftir_without_t_fuel', []))} cases without fuel temperature (ids {d.get('has_ftir_without_t_fuel', [])}).", ""]
    if morris is not None:
        t = morris[morris.config == "all"].pivot(index="input", columns="observable", values="mu_star").round(4)
        L += ["## Morris (mu* per full input range, 20-case subset, all configs)", "", md_table(t, index=True), "",
              "Ranks per observable and per rig config are in `morris.csv`; mu* vs sigma in `morris.png`.", ""]
    if fit:
        L += ["## Fit", "", f"theta* = {fit['theta']}, J = {fit['J']:.4f} (CAL n = {fit['n_cal']}), {fit['n_eval']} evaluations, "
              f"{fit['wall_time_s'] / 3600:.2f} h wall, {'residuals beyond delta' if lr['kind'] == 'huber' else 'clipped residuals'} {fit['clipped_residuals']}, converged: {fit['converged']} ({fit['message']}; "
              f"best-J change over the last {ctx.cfg['fit']['window']} evals {fit['j_change_last_window']:.3g}).",
              f"Range limits: {', '.join(f'{k} {v}' for k, v in fit['at_limit'].items() if v) or 'none reached'}. "
              "A parameter flagged at_low/at_high is at the limit of its range: the optimum may lie beyond the range (D5); the profile confirms or not.", f"Restart check: {fit['restart']}", ""]
    L += ["## Identifiability: the candidate levers", "", *identifiability_lines(ctx.params, bands, morris), ""]
    if bands is not None:
        L += ["## Conditional bands (J <= J_min + 1; profile-likelihood-style, not a posterior)", "", md_table(bands[["param", "theta_star", "reading"]]), ""]
    if ho is not None:
        L += [f"## Hold-out (final run, {fin['cells'] if fin else '?'} cells, no refit)", "", md_table(ho[ho.config == "all"].round(3)), "",
              "Fraction inside the band is the share of cases with |ln(model/measured)| <= 2 sigma_ln. H-ERA is an era check on matched Jet A pairs and overlaps CAL by construction. "
              "H-PO CO is a bound only (crn 13.4)." + (" With cal_extra_sets (D37 B) the H-PO cases are in CAL for NOx only; their CO is scored in the H-PO row (excluded from the loss) and the CAL row's CO metrics cover only the cases whose CO counts. " if ctx.extra_sets else " ") + "H-LEAN (when a floor is set) is a prediction and a model limit. Per-config rows are in `holdout.csv`. "
              "`rms_r` in holdout.csv is computed on the raw residual, " + (
                  f"while J uses the Huber loss (quadratic for |r| <= {lr['delta']}, linear beyond; failed cases r = {lr['r_fail']}); `n_clipped` counts residuals beyond delta."
                  if lr["kind"] == "huber" else f"while J uses residuals clipped at |r| <= {lr['clip']:g}."), ""]
    (o / "README.md").write_text("\n".join(L) + "\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out")
    ap.add_argument("--config")
    ap.add_argument("--stage", choices=["identify", "fit", "recover", "profiles", "final", "readme"], default="fit")
    ap.add_argument("--workers", type=int)
    ap.add_argument("--max-hours", type=float, default=4.0)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--bands-only", action="store_true", help="with --stage profiles: recompute bands table + figure from the existing profiles_conditional.csv")
    a = ap.parse_args()
    if a.bands_only and a.stage != "profiles":
        ap.error("--bands-only requires --stage profiles")
    ctx = make_context(a.config, a.out)
    print(f"stage {a.stage}; CAL n = {len(ctx.sets['CAL'])}; sets { {k: len(v) for k, v in ctx.sets.items()} }; out {ctx.out}")
    if a.dry_run:
        print(params_summary(ctx.params))
        print("dry run: nothing executed")
        return
    if a.stage == "readme":
        stage_readme(ctx, a)
        return
    if a.bands_only:
        stage_bands_only(ctx)
        return
    runner = ms.ModelRunner(ctx.cases, a.workers or ctx.cfg["workers"], stage="final" if a.stage == "final" else "fit", solver=ctx.cfg.get("solver"), params=ctx.params, config_path=str(Path(__file__).resolve().parents[1] / ctx.cfg["network_config"]))
    try:
        {"identify": stage_identify, "fit": stage_fit, "recover": stage_recover, "profiles": stage_profiles, "final": stage_final}[a.stage](ctx, runner, a)
    finally:
        runner.close()


if __name__ == "__main__":
    main()
