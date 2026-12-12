"""Stage B phase 2 (spec docs/specs/crn_stage_b.md 3, 4, 5, 6): S-level mapping, least-squares fitter, multi-start flag, cliff flag,
identifiability stage, the H-P20 hold-out and the cold restart after a failed pass. Synthetic models except the one network test."""

from __future__ import annotations

import dataclasses
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest
from scipy.optimize import least_squares

from faa_emissions_analysis.calibration import lsq_fit as L
from faa_emissions_analysis.calibration.context import make_context
from faa_emissions_analysis.calibration.fit import Box
from faa_emissions_analysis.calibration.objective import huber_rho
from faa_emissions_analysis.calibration.params import ParamSet, s0_s1_to_s_levels, s_levels_to_s0_s1
from faa_emissions_analysis.calibration.targets import build_targets, load_cal_config, make_sets

REPO = Path(__file__).resolve().parents[1]
CASES = REPO / "data" / "processed" / "cases.csv"
needs_cases = pytest.mark.skipif(not CASES.exists(), reason="data/processed/cases.csv not present")
SB = str(REPO / "configs" / "calibration_stageb.yaml")
sys.path.insert(0, str(REPO / "tests"))
sys.path.insert(0, str(REPO / "scripts"))


# ---- mapping ---------------------------------------------------------------------------------------------------
def test_s_level_mapping_round_trip_and_network_law():
    s0, s1 = s_levels_to_s0_s1(0.40, 0.05)
    assert s0 == 0.40 and s1 == pytest.approx((0.05 - 0.40) / 223.0)
    assert s0_s1_to_s_levels(s0, s1) == pytest.approx((0.40, 0.05), abs=1e-15)
    # the network's S law S0 + S1 (T - t_ref), t_ref = 366, reproduces S at both levels
    assert s0 + s1 * (366.0 - 366.0) == pytest.approx(0.40) and s0 + s1 * (589.0 - 366.0) == pytest.approx(0.05)
    for a, b in ((0.02, 0.6), (0.3, 0.3), (0.6, 0.02)):
        assert s0_s1_to_s_levels(*s_levels_to_s0_s1(a, b)) == pytest.approx((a, b), abs=1e-14)


def test_paramset_s_level_split_and_validation():
    ps = ParamSet.from_config(load_cal_config(SB))
    assert ps.names == ["S_366", "S_589", "L_e", "r_m"] and ps.fixed == {"q": 2.0}
    free4, ov = ps.split([0.40, 0.05, 0.5, 0.07])
    assert free4 == {"S0": 0.40, "S1": pytest.approx(-0.35 / 223.0), "q": 2.0, "L_e": 0.5} and ov == {"r_m": 0.07}
    base = {"free": [{"name": "S_366", "kind": "s_level", "low": 0.0, "high": 1.0}, {"name": "L_e", "low": 0.1, "high": 2.0}], "fixed": {"q": 2.0}}
    with pytest.raises(ValueError, match="needs both"):
        ParamSet.from_config(base)
    both = {"free": [{"name": "S_366", "kind": "s_level", "low": 0.0, "high": 1.0}, {"name": "S_589", "kind": "s_level", "low": 0.0, "high": 1.0},
                     {"name": "S0", "low": 0.0, "high": 1.0}, {"name": "L_e", "low": 0.1, "high": 2.0}], "fixed": {"q": 2.0}}
    with pytest.raises(ValueError, match="cannot both"):
        ParamSet.from_config(both)
    with pytest.raises(ValueError, match="must be one of"):
        ParamSet.from_config({"free": [{"name": "S_400", "kind": "s_level", "low": 0.0, "high": 1.0}], "fixed": {}})


# ---- fitter ----------------------------------------------------------------------------------------------------
LO, HI = np.array([0.0, 0.1, 0.0]), np.array([1.0, 2.0, 0.3])
TRUE = np.array([0.35, 0.8, 0.12])
A = np.random.default_rng(3).normal(size=(24, 3))


def toy_resid(theta):
    u = (np.asarray(theta) - TRUE) / (HI - LO) * 6.0
    return np.concatenate([A @ u + 0.3 * np.sin(A @ u), np.full(4, 5.0)])  # 4 constant outliers beyond delta = 2: the Huber branch is active


def test_huber_cost_equals_J():
    """scipy's loss='huber', f_scale=delta cost is J * n_residuals / 2 (spec 4, algebra in lsq_fit's docstring)."""
    r = least_squares(lambda x: toy_resid(HI * x + LO * (1 - x)), np.array([0.3, 0.3, 0.3]), loss="huber", f_scale=2.0, max_nfev=3)
    assert r.cost == pytest.approx(0.5 * float(np.sum(huber_rho(r.fun, 2.0))), rel=1e-12)
    assert L.j_of(r.fun, 2.0) == pytest.approx(2.0 * r.cost / len(r.fun), rel=1e-12)


def test_lsq_recovers_planted_optimum_and_stops_on_sigma_tolerance():
    box = Box(LO, HI)
    ev = L.Evaluator(toy_resid, box, 2.0, None, verbose=False)
    out = L.fit_lsq(ev, box.to_unit([0.8, 1.7, 0.02]), 2.0)
    assert out["termination"] == "xtol_sigma" and out["converged_xtol_sigma"]
    assert np.max(np.abs(box.to_theta(out["x"]) - TRUE) / (HI - LO)) < 1e-3
    sig = L.sigma_theta(out["cov_unit"], box)
    assert np.all(sig > 0) and np.all(np.isfinite(sig))


def test_multistart_agreement_flag_true_and_false():
    box = Box(LO, HI)
    names = ["a", "b", "c"]
    starts = L.make_starts(box, [[0.8, 1.7, 0.02]], 3, seed=1)
    assert len(starts) == 4 and all(((s >= 0) & (s <= 1)).all() for s in starts)
    ok = L.multistart(toy_resid, box, names, starts, 2.0, verbose=False, cliff={"delta_unit": 2e-3, "dj_max": 0.01})
    assert ok["starts_agree"] and not ok["cliff"]["cliff_bounded"] and ok["converged"] and ok["condition_number"] < 100
    assert ok["theta"]["a"] == pytest.approx(0.35, abs=1e-3) and len(ok["ends"]) == 4

    def bimodal(theta):  # two exact zeros at u = 0.25 and 0.75 (same J), one parameter
        u = (np.asarray(theta)[0] - LO[0]) / (HI[0] - LO[0])
        return np.array([(u - 0.25) * (u - 0.75) * 10.0, (u - 0.25) * (u - 0.75) * 7.0])

    b1 = Box(LO[:1], HI[:1])
    bad = L.multistart(bimodal, b1, ["a"], [np.array([0.05]), np.array([0.95])], 2.0, verbose=False)
    assert not bad["starts_agree"] and not bad["converged"] and "multimodal" in bad["reading"]
    assert abs(bad["ends"][0]["theta"]["a"] - bad["ends"][1]["theta"]["a"]) > 0.3


def test_cliff_flag_fires_on_a_staircase():
    step = lambda th: np.array([0.0, 0.0, 1.0 * (th[0] > 0.5), 1.0 * (th[0] > 0.5)])  # noqa: E731
    box = Box(np.array([0.0]), np.array([1.0]))
    ev = L.Evaluator(step, box, 2.0, None, verbose=False)
    assert L.cliff_check(ev, np.array([0.499]))["cliff_bounded"]  # +2e-3 crosses the step: dJ = 0.5
    assert not L.cliff_check(ev, np.array([0.30]))["cliff_bounded"]
    smooth = L.Evaluator(toy_resid, Box(LO, HI), 2.0, None, verbose=False)
    assert not L.cliff_check(smooth, Box(LO, HI).to_unit(TRUE))["cliff_bounded"]


def test_fit_log_format_has_start_index_and_parses(tmp_path):
    import run_calibration as rc

    box = Box(LO, HI)
    log = tmp_path / "fit.log"
    L.multistart(toy_resid, box, ["a", "b", "c"], L.make_starts(box, [[0.8, 1.7, 0.02]], 1, 2), 2.0, log_path=log, verbose=False)
    lines = log.read_text().splitlines()
    import re
    assert all(re.match(r"eval \d+ J=[-\d.eE+]+ theta=\[[^\]]*\] t=[\d.]+s start=[01]$", ln) for ln in lines) and any(ln.endswith("start=1") for ln in lines)
    assert len(rc.parse_fit_log(log)) == len(lines)  # the recover stage reads the new lines
    (tmp_path / "old.log").write_text("eval 1 J=1.5 theta=[1, 2] t=0.1s\neval 2 J=1.0 theta=[1, 3] t=0.2s restart\n")
    assert len(rc.parse_fit_log(tmp_path / "old.log")) == 1  # old format unchanged, restart lines skipped


# ---- identifiability -------------------------------------------------------------------------------------------
def test_identify_threshold_and_collinearity():
    box = Box(np.zeros(3), np.ones(3))
    G = np.random.default_rng(0).normal(size=(30, 3))
    good = L.identify(lambda th: G @ th, box, ["a", "b", "c"], [0.5, 0.5, 0.5], 2.0)
    assert good["pass"] and good["condition_number"] < 100
    G2 = G.copy()
    G2[:, 2] = G2[:, 1] + 1e-3 * G[:, 0]
    bad = L.identify(lambda th: G2 @ th, box, ["a", "b", "c"], [0.5, 0.5, 0.5], 2.0)
    assert not bad["pass_condition"] and not bad["pass_collinearity"] and bad["condition_number"] > 100
    assert max(bad["weakest_singular_vector"], key=lambda k: abs(bad["weakest_singular_vector"][k])) in ("b", "c")


def _fake_runner(ctx, weights):
    def runner(theta, ids, cells):
        t = ctx.targets[ctx.targets.case.isin(ids)]
        th = np.asarray(theta, float)
        w = weights(len(th), len(t))
        s = np.einsum("ij,j->i", w, th)
        return pd.DataFrame({"case": t.case, "EI_NOx_model": t.ei_nox_meas * np.exp(0.2 * s), "EI_CO_model": t.ei_co_meas * np.exp(0.1 * s), "error": ""})

    runner.tolerance = None
    runner.params = ctx.params
    return runner


@needs_cases
def test_identify_stage_stops_on_high_condition_number(tmp_path):
    import run_calibration as rc

    ctx = make_context(SB, str(tmp_path))
    a = SimpleNamespace(max_hours=1.0)
    # well-posed: every case responds differently to every parameter
    W = {}
    def good(n, m):
        return W.setdefault((n, m), np.random.default_rng(5).normal(size=(m, n)))
    rc.stage_identify(ctx, _fake_runner(ctx, good), a)
    out = json.loads((tmp_path / "identify.json").read_text())
    assert out["pass_condition"] and out["names"] == ctx.names and "extended" in out and len(out["extended"]["names"]) == 5
    # rank deficient: the model sees only S_366 + S_589
    def bad(n, m):
        w = np.zeros((m, n))
        w[:, 0] = 1.0
        w[:, 1] = 1.0
        return w + 1e-6 * np.random.default_rng(2).normal(size=(m, n))
    with pytest.raises(SystemExit, match="identify FAILED"):
        rc.stage_identify(ctx, _fake_runner(ctx, bad), a)
    out = json.loads((tmp_path / "identify.json").read_text())
    assert not out["pass_condition"] and out["condition_number"] > 100


@needs_cases
def test_fit_stage_least_squares_wiring_writes_fit_json_and_log(tmp_path):
    import run_calibration as rc

    ctx = make_context(SB, str(tmp_path))
    ctx.cfg["optimizer"] = {**ctx.cfg["optimizer"], "max_iter": 8, "starts": {"explicit": [ctx.cfg["start"]], "lhs": 1, "seed": 1}}
    W = np.random.default_rng(5).normal(size=(len(ctx.targets), 4)) / (ctx.box.hi - ctx.box.lo)

    def runner(theta, ids, cells):
        t = ctx.targets[ctx.targets.case.isin(ids)]
        s = W[: len(t)] @ (np.asarray(theta) - np.array([0.3, 0.2, 0.9, 0.1]))
        return pd.DataFrame({"case": t.case, "EI_NOx_model": t.ei_nox_meas * np.exp(0.2 * s), "EI_CO_model": t.ei_co_meas * np.exp(0.1 * s), "error": ""})

    runner.tolerance = None
    rc.stage_fit(ctx, runner, SimpleNamespace(max_hours=1.0))
    fit = json.loads((tmp_path / "fit.json").read_text())
    for k in ("theta", "J", "ends", "covariance", "sigma_theta", "condition_number", "starts_agree", "cliff", "best_start", "free", "fixed"):
        assert k in fit
    assert len(fit["ends"]) == 2 and fit["fixed"] == {"q": 2.0} and list(fit["theta"]) == ctx.names
    assert all(ln.endswith(("start=0", "start=1")) for ln in (tmp_path / "fit.log").read_text().splitlines())
    assert (tmp_path / "fit_trace.csv").exists() and (tmp_path / "residuals_cal_fit.csv").exists()
    assert fit["J"] < 0.1  # the toy optimum is reachable


# ---- hold-out and keys-off -------------------------------------------------------------------------------------
def test_holdout_pressure_builds_h_p20_and_keys_off_is_unchanged():
    from test_calibration import toy_cases  # noqa: E402

    cases, u3 = toy_cases()
    cases.loc[cases.case == 3, "p4_pa"] = 2.0e6  # the 589 K case at 20 bar
    cases.loc[cases.case == 8, "p4_pa"] = 2.0e6  # a GS190 case at 20 bar stays in its own set (only CAL members move)
    cfg = load_cal_config()
    t = build_targets(cases, u3, cfg)
    base = make_sets(t, cfg)
    assert list(base["CAL"]) == [1, 2, 3] and "H-P20" not in base
    on = make_sets(t, {**cfg, "holdout_pressure": True})
    assert list(on["CAL"]) == [1, 2] and list(on["H-P20"]) == [3] and list(on["H-GS190"]) == [8]
    for k in base:
        if k != "CAL":
            assert list(on[k]) == list(base[k])
    assert not (set(on["CAL"]) & set(on["H-P20"]))
    off = make_sets(t, {**cfg, "holdout_pressure": False})
    assert list(off["CAL"]) == [1, 2, 3] and "H-P20" not in off


@needs_cases
def test_stageb_config_sets_and_old_configs_untouched(tmp_path):
    ctx = make_context(SB, str(tmp_path))
    assert "H-P20" in ctx.sets and not set(ctx.sets["CAL"]) & set(ctx.sets["H-P20"])
    t = ctx.targets.set_index("case")
    assert (t.loc[ctx.sets["CAL"], "p4_pa"] <= 15.0e5).all() and (t.loc[ctx.sets["H-P20"], "p4_pa"] > 15.0e5).all()
    u9 = make_context(str(REPO / "configs" / "calibration_u9.yaml"), str(tmp_path / "u9"))
    import run_calibration as rc

    assert "H-P20" not in u9.sets and rc.optimizer_kind(u9) == "nelder_mead" and rc.optimizer_kind(ctx) == "least_squares"
    assert u9.params.split([0.4, 0.5, 0.05, 0.4]) == ({"S0": 0.4, "S1": -0.00172, "q": 3.0, "L_e": 0.5}, {"r_m": 0.05, "flame_zone_fraction_of_window": 0.4})


# ---- network: cold restart after a failed pass -----------------------------------------------------------------
@needs_cases
def test_failed_later_pass_returns_last_converged_pass_and_is_recorded(monkeypatch):
    from faa_emissions_analysis.calibration.overrides import apply_overrides
    from faa_emissions_analysis.model import network as N
    from faa_emissions_analysis.model.case_inputs import build_case_inputs
    from faa_emissions_analysis.model.network_config import load_network_config
    from faa_emissions_analysis.model.network_types import FreeParameters

    cfg = apply_overrides(load_network_config(REPO / "configs" / "crn_stage_b.yaml"), {}, 10)
    cdf = pd.read_csv(CASES)
    ci = build_case_inputs(cdf[cdf.case.astype(float) == 62.0].iloc[0].to_dict(), cfg)
    prm = FreeParameters(S0=0.39, S1=-0.0017, q=3.0, L_e=0.5)
    real = N.build_network
    calls = []

    class _Failing:
        def advance_to_steady_state(self, **kw):
            raise RuntimeError("forced non-convergence")

    def fake(*a, **k):
        calls.append(dict(k))
        net, reg = real(*a, **k)
        return (_Failing() if len(calls) == 2 else net), reg  # pass 1 converges, pass 2 fails

    monkeypatch.setattr(N, "build_network", fake)
    res = N.run_case(ci, cfg, prm)
    assert len(calls) == 2 and res.error == "" and res.closure["converged"] == 1.0 and res.closure["recovered_from_pass"] == 1.0 and res.closure["passes_used"] == 1.0
    calls.clear()
    monkeypatch.setattr(N, "build_network", lambda *a, **k: (calls.append(dict(k)), real(*a, **k))[1])
    ok = N.run_case(ci, cfg, prm)
    assert ok.closure["recovered_from_pass"] == 0.0 and calls[1].get("r_state") is not None  # no failure: the normal warm continuation


# ---- profiles with the least-squares fitter; network config and final-stage tolerances ------------------------------
def test_lsq_profile_minimum_equals_fit_and_band_matches_analytic():
    from faa_emissions_analysis.calibration.profiles import band

    box = Box(np.zeros(3), np.ones(3))
    Am = np.random.default_rng(7).normal(size=(30, 3))
    ts = np.array([0.4, 0.55, 0.3])
    resid = lambda th: Am @ (np.asarray(th) - ts) * 0.5  # noqa: E731  (delta huge: pure quadratic, J = mean r^2)
    delta = 1.0e6
    fit = L.multistart(resid, box, ["a", "b", "c"], [np.array([0.8, 0.2, 0.7])], delta, verbose=False)
    assert fit["J"] == pytest.approx(0.0, abs=1e-4)
    prof = L.profile_grid_lsq(resid, box, ["a", "b", "c"], list(fit["theta"].values()), 11, delta)
    assert len(prof) == 33 and prof.converged.all()
    for i, n in enumerate("abc"):
        p = prof[prof.param == n]
        others = [j for j in range(3) if j != i]
        Q, _ = np.linalg.qr(Am[:, others])
        perp = Am[:, i] - Q @ (Q.T @ Am[:, i])
        c = 0.25 * float(perp @ perp) / len(Am)  # J_profile(v) = c (v - ts_i)^2
        assert np.allclose(p.J.to_numpy(), c * (p.value.to_numpy() - ts[i]) ** 2, atol=1e-4)
        b = band(p.value.to_numpy(), p.J.to_numpy(), ts[i], 0.0, 0.0, 1.0, 1.0)  # J <= J_min + 1
        for got, an, lim in ((b["lower"], ts[i] - 1 / np.sqrt(c), b["at_lower_limit"]), (b["upper"], ts[i] + 1 / np.sqrt(c), b["at_upper_limit"])):
            if an < 0 or an > 1:
                assert lim  # analytic band beyond the range: reported at the limit
            else:
                assert abs(got - an) <= 0.1 + 1e-9  # one grid spacing (linear interpolation of a parabola)
    assert prof.J.min() <= 1e-4 and prof.J.min() == pytest.approx(fit["J"], abs=1e-4)


@needs_cases
def test_runner_gets_network_config_and_final_stage_tolerances(monkeypatch, tmp_path):
    import run_calibration as rc
    from faa_emissions_analysis.calibration import morris_setup as ms
    from faa_emissions_analysis.model.network_config import load_network_config

    seen = []

    class R:
        def __init__(self, cases, workers, **kw):
            seen.append(kw)
            raise RuntimeError("stop")

    (tmp_path / "fit.json").write_text(json.dumps({"theta": dict(zip(["S_366", "S_589", "L_e", "r_m"], [0.3, 0.1, 0.5, 0.05])), "J": 1.0}))
    monkeypatch.setattr(ms, "ModelRunner", R)
    for stage in ("final", "profiles"):
        monkeypatch.setattr(sys, "argv", ["x", "--config", SB, "--out", str(tmp_path), "--stage", stage])
        with pytest.raises(RuntimeError):
            rc.main()
    assert all(k["config_path"].endswith("configs/crn_stage_b.yaml") for k in seen)
    assert seen[0]["stage"] == "final" and seen[0]["solver"]["final"] == {"rtol": 1.0e-9, "atol": 1.0e-15} and seen[1]["stage"] == "fit"
    nc = load_network_config(REPO / "configs" / "crn_stage_b.yaml")
    assert nc.defaults.quadrature["scheme"] == "extinction_split" and nc.defaults.s_floor["kind"] == "softplus"


# ---- verifier findings ---------------------------------------------------------------------------------------------
def test_best_is_an_accepted_iterate_not_a_probe():
    """A finite-difference probe with a lower J than anything reachable must not be reported (accepted iterates only)."""
    box = Box(np.zeros(1), np.ones(1))

    def f(th):
        if abs(th[0] - 0.81) < 1e-9:  # the forward probe from x0 = 0.8
            return np.array([0.0, 0.0])  # J = 0, below the true floor 0.5
        return np.array([th[0] - 0.5, 1.0])

    ev = L.Evaluator(f, box, 2.0, None, verbose=False)
    out = L.fit_lsq(ev, np.array([0.8]), 2.0)
    assert out["J"] >= 0.5 - 1e-9 and abs(out["x"][0] - 0.81) > 1e-9


def test_deadline_records_finished_starts_and_never_converges_on_one():
    import time

    box = Box(LO, HI)
    names = ["a", "b", "c"]
    cl = {"delta_unit": 2e-3, "dj_max": 0.01}
    starts = L.make_starts(box, [[0.8, 1.7, 0.02]], 3, seed=1)
    one = L.multistart(toy_resid, box, names, starts[:1], 2.0, verbose=False, cliff=cl)
    assert one["n_starts_finished"] == 1 and not one["starts_agree"] and not one["converged"]  # fewer than 2 finished
    full = L.multistart(toy_resid, box, names, starts, 2.0, verbose=False, cliff=cl)
    assert full["n_starts_finished"] == 4 and full["finished_starts"] == [0, 1, 2, 3] and full["converged"] and not full["deadline_reached"]

    def slow(th):
        time.sleep(0.01)
        return toy_resid(th)

    cut = L.multistart(slow, box, names, starts, 2.0, verbose=False, cliff=cl, deadline_s=0.3)
    assert cut["deadline_reached"] and cut["n_starts_finished"] < 4 and not cut["converged"]
    assert all(e["finished"] == (e["start"] in cut["finished_starts"]) for e in cut["ends"])


@needs_cases
def test_identify_stage_also_enforces_collinearity(tmp_path, monkeypatch):
    import run_calibration as rc

    ctx = make_context(SB, str(tmp_path))
    stub = {"names": ctx.names, "condition_number": 5.0, "cond_max": 100.0, "collinearity_index_max": 20.0, "collinearity_max": 15.0,
            "pass_condition": True, "pass_collinearity": False, "pass": False, "weakest_singular_vector": {}}
    monkeypatch.setattr(L, "identify", lambda *a, **k: dict(stub))
    runner = SimpleNamespace(params=ctx.params, tolerance=None)
    with pytest.raises(SystemExit, match="collinearity index"):
        rc.stage_identify(ctx, runner, SimpleNamespace(max_hours=1.0))
    assert json.loads((tmp_path / "identify.json").read_text())["pass"] is False


@needs_cases
def test_profiles_refuse_without_converged_fit(tmp_path):
    import run_calibration as rc

    ctx = make_context(SB, str(tmp_path))
    with pytest.raises(SystemExit, match="missing"):
        rc.stage_profiles(ctx, None, None)
    (tmp_path / "fit.json").write_text(json.dumps({"theta": dict(zip(ctx.names, [0.3, 0.1, 0.5, 0.05])), "J": 1.0, "converged": False}))
    with pytest.raises(SystemExit, match="not converged"):
        rc.stage_profiles(ctx, None, None)


# ---- D33 = A: one s_level free, the other held in `fixed` -------------------------------------------------------
def _lv(name):
    return {"name": name, "kind": "s_level", "low": 0.0, "high": 1.0}


def test_one_s_level_fixed_mapping_validation_and_bit_identity():
    for free_name, fixed_name, fixed_val in (("S_366", "S_589", 0.092), ("S_589", "S_366", 0.16)):
        ps = ParamSet.from_config({"free": [_lv(free_name), {"name": "L_e", "low": 0.1, "high": 2.0}], "fixed": {"q": 2.0, fixed_name: fixed_val}})
        free4, ov = ps.split([0.3, 0.5])
        lv = {free_name: 0.3, fixed_name: fixed_val}
        s0, s1 = s_levels_to_s0_s1(lv["S_366"], lv["S_589"])
        assert free4 == {"S0": s0, "S1": s1, "q": 2.0, "L_e": 0.5} and ov == {}
        assert s0_s1_to_s_levels(free4["S0"], free4["S1"]) == pytest.approx((lv["S_366"], lv["S_589"]))  # round trip at 366 and 589 K
        assert ps.record()["fixed"][fixed_name] == fixed_val
    with pytest.raises(ValueError, match="not a FreeParameters field"):  # both levels fixed
        ParamSet.from_config({"free": [{"name": "L_e", "low": 0.1, "high": 2.0}], "fixed": {"q": 2.0, "S_366": 0.1, "S_589": 0.1}})
    with pytest.raises(ValueError, match="not a FreeParameters field"):  # a fixed level without the other free
        ParamSet.from_config({"free": [{"name": "L_e", "low": 0.1, "high": 2.0}], "fixed": {"q": 2.0, "S_589": 0.1}})
    with pytest.raises(ValueError, match="not a FreeParameters field"):  # both levels free and one also fixed
        ParamSet.from_config({"free": [_lv("S_366"), _lv("S_589"), {"name": "L_e", "low": 0.1, "high": 2.0}], "fixed": {"q": 2.0, "S_589": 0.1}})
    for cfg_name, theta in (("calibration_stageb.yaml", [0.40, 0.05, 0.5, 0.07]), ("calibration_stageb_e1.yaml", [0.40, 0.05, 0.5, 0.07, 1e-3])):
        ps = ParamSet.from_config(load_cal_config(str(REPO / "configs" / cfg_name)))
        free4, _ = ps.split(theta)
        assert free4["S0"] == 0.40 and free4["S1"] == (0.05 - 0.40) / 223.0 and "S_589" not in ps.fixed  # unchanged mapping
    e1fix = ParamSet.from_config(load_cal_config(str(REPO / "configs" / "calibration_stageb_e1_fixs589.yaml")))
    assert e1fix.names == ["S_366", "L_e", "r_m", "kappa_d"] and e1fix.fixed == {"q": 2.0, "S_589": 0.092}
