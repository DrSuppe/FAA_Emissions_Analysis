"""Stage B phase 1 (spec docs/specs/crn_stage_b.md 1.3-1.4, 5): extinction-split quadrature and the softplus S floor.

Invariant under test: with the new config keys absent or at their defaults every Stage A number is unchanged.
The closed-form flows are compared bit for bit with values stored from the Stage A code (tests/data/...json);
the Cantera outputs carry ~1e-9 relative run-to-run noise of their own (measured: the same code run twice), so
they are compared at 1e-6.
"""

from __future__ import annotations

import dataclasses
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from faa_emissions_analysis.calibration.overrides import apply_overrides
from faa_emissions_analysis.model import network as N
from faa_emissions_analysis.model.case_inputs import build_case_inputs
from faa_emissions_analysis.model.network_config import (
    QUADRATURE_DEFAULT,
    config_to_dict,
    load_network_config,
    parse_network_config,
)
from faa_emissions_analysis.model.network_types import FreeParameters

REPO = Path(__file__).resolve().parents[1]
CASES = REPO / "data" / "processed" / "cases.csv"
needs_cases = pytest.mark.skipif(not CASES.exists(), reason="data/processed/cases.csv not present")


@pytest.fixture(scope="module")
def cfg():
    return apply_overrides(load_network_config(REPO / "configs" / "crn_stage_a.yaml"), {}, 10)


def _inputs(cfg, case: float):
    cdf = pd.read_csv(CASES)
    return build_case_inputs(cdf[cdf.case.astype(float) == case].iloc[0].to_dict(), cfg)


# ---- softplus -------------------------------------------------------------------------------------------------
def test_softplus_matches_hard_far_from_zero():
    eps = 0.01
    f = {"kind": "softplus", "eps": eps}
    for s in (-1.0, -0.2, -0.1, 0.1, 0.2, 1.0):
        tol = eps * math.exp(-abs(s) / eps) + 1e-15  # exact residual of the overflow-safe form
        assert abs(N.effective_s(s, f) - max(s, 0.0)) <= tol
    assert abs(N.effective_s(0.1, f) - 0.1) < 1e-6  # 10 eps away: error 4.5e-7
    assert N.effective_s(0.0, f) == pytest.approx(eps * math.log(2.0))
    assert N.effective_s(-1e4, f) >= 0.0 and N.effective_s(1e4, f) == pytest.approx(1e4)  # no overflow
    assert N.effective_s(-0.3, {"kind": "hard", "eps": eps}) == 0.0


def test_softplus_is_smooth_and_positive():
    f = {"kind": "softplus", "eps": 0.01}
    x = np.linspace(-0.05, 0.05, 2001)
    y = np.array([N.effective_s(v, f) for v in x])
    assert np.all(y > 0.0) and np.all(np.diff(y) > 0.0)
    assert np.max(np.abs(np.diff(y, 2))) < 1e-5  # no kink at 0 (a hard clip would give a second difference ~ dx)


# ---- split quadrature ------------------------------------------------------------------------------------------
@pytest.mark.parametrize("s", [0.0126, 0.05, 0.2, 0.4])
@pytest.mark.parametrize("phi_ext_rel", [0.7, 0.95, 1.0, 1.1])
def test_split_weights_sum_to_one_and_nodes_inside_panels(s, phi_ext_rel):
    phi_mean = 0.4
    q = N.split_quadrature(phi_mean, s, phi_ext_rel * phi_mean, 5)
    assert abs(q["w_b"].sum() + q["w_ext"] - 1.0) < 1e-14
    assert 0.0 <= q["w_ext"] <= 1.0
    assert np.all(q["z_b"] > q["z_ext"]) and q["z_e"] < q["z_ext"]
    assert np.all(np.diff(q["z_b"]) < 0.0)


def test_split_bins_conserve_air_and_fuel():
    far = 0.0677
    air, phi_mean = 0.7, 0.4
    fuel = phi_mean * air * far
    bins = N.bank_bins_split(phi_mean, 0.2, 5, fuel, air, far, 0.33)
    assert len(bins) == 6 and bins[-1]["branch"] == "extinguished"
    assert abs(sum(b["air"] for b in bins) - air) < 1e-12 * air
    assert abs(sum(b["fuel"] for b in bins) - fuel) < 1e-12 * fuel
    assert abs(sum(b["w"] for b in bins) - 1.0) < 1e-12


def test_split_quadrature_is_continuous_across_the_cut():
    """41-step scan of S0 through the point where phi_ext crosses the bank mean (z_ext = 0 at S -> the cut moves
    through the whole distribution). A weighted observable whose value differs sharply between the panels (a toy
    'EI' that is 1 above the cut and 5 below) must move by <= 3x the median step: no staircase. The legacy
    Gauss-Hermite rule on the same scan is a staircase."""
    phi_mean, phi_ext = 0.40, 0.36

    def toy(phi):  # burning above phi_ext, extinguished below
        return np.where(phi >= phi_ext, 1.0, 5.0)

    s_scan = np.linspace(0.05, 0.25, 41)
    obs, w_ext = [], []
    for s in s_scan:
        q = N.split_quadrature(phi_mean, s, phi_ext, 5)
        obs.append((q["w_b"] * 1.0).sum() + q["w_ext"] * 5.0)
        w_ext.append(q["w_ext"])
    d = np.abs(np.diff(obs))
    assert d.max() <= 3.0 * np.median(d)
    assert np.all(np.diff(w_ext) > 0.0)  # more spread -> more mass below the fixed cut, smoothly
    gh = []
    for s in s_scan:
        z, w = N.gauss_hermite(3)
        gh.append(float((w * toy(phi_mean * (1 + s * z))).sum()))
    dg = np.abs(np.diff(gh))
    assert dg.max() > 10.0 * np.median(dg[dg > 0]) or dg.max() > 3.0 * np.median(dg)  # legacy: jumps


def test_split_continuous_in_phi_ext_through_the_tail():
    """The extinguished weight stays positive and smooth even for z_ext < -4 (kept, never dropped)."""
    for phi_ext in np.linspace(0.06, 0.38, 33):
        q = N.split_quadrature(0.4, 0.05, phi_ext, 5)
        assert q["w_ext"] >= 0.0 and np.isfinite(q["phi_e"]) and np.all(np.isfinite(q["phi_b"]))


# ---- config -----------------------------------------------------------------------------------------------------
def test_defaults_are_stage_a_and_round_trip_clean(cfg):
    assert dict(cfg.defaults.quadrature) == QUADRATURE_DEFAULT and cfg.defaults.s_floor["kind"] == "hard"
    dumped = config_to_dict(cfg)
    assert "quadrature" not in dumped["defaults"] and "s_floor" not in dumped["defaults"]


def test_keys_round_trip_when_set(cfg):
    d = config_to_dict(cfg)
    d["defaults"]["quadrature"] = {"scheme": "extinction_split", "n_burning": 3, "sections": ["main"]}
    d["defaults"]["s_floor"] = {"kind": "softplus"}
    c2 = parse_network_config(d)
    assert c2.defaults.quadrature["scheme"] == "extinction_split" and c2.defaults.quadrature["n_burning"] == 3
    assert c2.defaults.quadrature["passes"] == 2 and c2.defaults.s_floor == {"kind": "softplus", "eps": 0.01}
    assert config_to_dict(c2)["defaults"]["s_floor"]["kind"] == "softplus"
    with pytest.raises(ValueError):
        parse_network_config({**d, "defaults": {**d["defaults"], "quadrature": {"scheme": "nope"}}})


# ---- bit identity with the keys off ----------------------------------------------------------------------------
@needs_cases
def test_flows_bit_identical_to_stage_a_with_keys_off(cfg):
    ref = json.loads((REPO / "tests" / "data" / "stageb_phase1_stagea_flows_reference.json").read_text())
    explicit = dataclasses.replace(
        cfg, defaults=dataclasses.replace(cfg.defaults, quadrature=dict(QUADRATURE_DEFAULT), s_floor={"kind": "hard", "eps": 0.01})
    )
    for key, exp in ref.items():
        case, s0, s1 = key.split("|")
        for c in (cfg, explicit):
            f = N.solve_mass_flows(_inputs(c, float(case)), c, None, FreeParameters(S0=float(s0), S1=float(s1), q=3.0, L_e=0.5))
            assert f["m_R"] == exp["m_R"]
            for sn, es in exp.items():
                if sn == "m_R":
                    continue
                assert f["sections"][sn]["S"] == es["S"] and f["sections"][sn]["phi_mean"] == es["phi_mean"]
                assert len(f["sections"][sn]["bins"]) == len(es["bins"])
                for b, eb in zip(f["sections"][sn]["bins"], es["bins"]):
                    assert all(b[k] == eb[k] for k in eb)  # exact float equality


@needs_cases
def test_run_case_unchanged_with_keys_off(cfg):
    r = N.run_case(_inputs(cfg, 62.0), cfg, FreeParameters(S0=0.39, S1=-0.0017, q=3.0, L_e=0.5))
    # Stage A reference (this code before phase 1); Cantera run-to-run noise is ~1e-9 relative
    assert r.ei["EI_NOx"] == pytest.approx(21.813767413575555, rel=1e-6)
    assert r.ei["EI_CO"] == pytest.approx(2.67705453235453, rel=1e-6)


# ---- extinction limit -------------------------------------------------------------------------------------------
@needs_cases
def test_phi_ext_falls_with_t3_and_tau(cfg):
    ci = _inputs(cfg, 62.0)
    gas = N.get_gas(cfg.mechanism)
    p4 = ci.p4_pa
    from faa_emissions_analysis.model.case_inputs import air_composition

    gas.TPX = 300.0, p4, dict(air_composition(ci.x_water))
    y_air = gas.Y.copy()
    y_fuel = np.zeros(gas.n_species)
    y_fuel[gas.species_index(cfg.fuel_species)] = 1.0
    gas.TPY = 2200.0, p4, y_air
    rs = (2200.0, y_air.copy())
    ctx = dict(p4=p4, y_air=y_air, y_fuel=y_fuel, t3=ci.t3_k, t_fuel=ci.t_fuel_main_k, far=ci.far_stoich, v=2.0e-4, c=0.05,
               r_state=rs, wall=(0.0, 900.0, 0.0), rtol=1e-9, atol=1e-15)
    a = N.extinction_limit(gas, ctx, 0.8, 1e-3)
    assert 0.05 < a < 0.8
    assert N.extinction_limit(gas, {**ctx, "t3": ci.t3_k + 60.0}, 0.8, 1e-3) <= a  # hotter air, wider burning range
    assert N.extinction_limit(gas, {**ctx, "v": 4.0e-4}, 0.8, 1e-3) <= a  # longer residence time


@needs_cases
def test_case62_s0_scan_has_no_jump_and_no_lost_nodes(cfg):
    """Spec 5 test 3 / 1.6: 12-point network scan of S0 across the former jump (0.3895 -> 0.390 gave EI_CO 2.82 -> 9.06
    with the cold-start split). |d ln EI_CO| per 2e-3 unit-box step (D27 box, S0 range 0.5) stays below 0.02 and no
    node started on the burning branch ends extinguished."""
    ci = _inputs(cfg, 62.0)
    c2 = dataclasses.replace(cfg, defaults=dataclasses.replace(
        cfg.defaults, quadrature={**cfg.defaults.quadrature, "scheme": "extinction_split"}, s_floor={"kind": "softplus", "eps": 0.01}))
    s0s = np.linspace(0.385, 0.395, 12)
    co = []
    for s0 in s0s:
        r = N.run_case(ci, c2, FreeParameters(S0=float(s0), S1=-0.001674, q=4.55619, L_e=0.50543))
        assert r.closure["n_burning_started_extinguished"] == 0.0
        co.append(r.ei["EI_CO"])
    dln = np.abs(np.diff(np.log(co))) * (2.0e-3 / (np.diff(s0s) / 0.5))
    assert dln.max() <= 0.02, dln


def test_every_node_weight_is_floored_and_sums_to_one():
    """Case-65 regression: with the whole bank far below the cut (z_ext = 12.9) the burning nodes carried 1e-39 of the air
    and Cantera's march produced negative reactor mass. Every node now has at least W_EXT_FLOOR."""
    for phi_ext in (0.2, 0.354, 0.6):
        q = N.split_quadrature(0.27, 0.024, phi_ext, 5)
        w = np.concatenate([q["w_b"], [q["w_ext"]]])
        assert w.min() >= N.W_EXT_FLOOR and abs(w.sum() - 1.0) < 1e-14


@needs_cases
def test_case65_split_matches_legacy_when_bank_is_below_the_cut(cfg):
    """Case 65 at the D21 theta: main-bank mean phi 0.27 is below phi_ext (all legacy main bins sit at ~860 K, unburnt).
    Before the floor/pressure-edge fix the split gave EI_NOx 53 and EI_CO 139 (legacy 3.6 / 98)."""
    ci = _inputs(cfg, 65.0)
    prm = FreeParameters(S0=0.4008, S1=-0.00172, q=3.0, L_e=0.5225)
    leg = N.run_case(ci, cfg, prm)
    c2 = dataclasses.replace(cfg, defaults=dataclasses.replace(
        cfg.defaults, quadrature={**cfg.defaults.quadrature, "scheme": "extinction_split"}, s_floor={"kind": "softplus", "eps": 0.01}))
    sp = N.run_case(ci, c2, prm)
    assert sp.closure["converged"] == 1.0 and sp.closure["n_burning_started_extinguished"] == 0.0
    assert sp.ei["EI_NOx"] <= 1.2 * leg.ei["EI_NOx"]
    assert sp.ei["EI_NOx"] == pytest.approx(leg.ei["EI_NOx"], rel=0.05)
    assert sp.ei["EI_CO"] == pytest.approx(leg.ei["EI_CO"], rel=0.05)


@needs_cases
@pytest.mark.parametrize("mode", ["legacy", "split"])
def test_unconverged_solve_returns_error_and_nan(cfg, monkeypatch, mode):
    """An unconverged network solve must not yield a result: error set, EI NaN (both quadrature modes)."""
    real = N.build_network

    class _FailingNet:
        def advance_to_steady_state(self, **kw):
            raise RuntimeError("forced non-convergence")

    def fake(*a, **k):
        _, reg = real(*a, **k)
        return _FailingNet(), reg

    monkeypatch.setattr(N, "build_network", fake)
    c = cfg
    if mode == "split":
        c = dataclasses.replace(cfg, defaults=dataclasses.replace(cfg.defaults, quadrature={**cfg.defaults.quadrature, "scheme": "extinction_split"}))
    r = N.run_case(_inputs(c, 62.0), c, FreeParameters(S0=0.39, S1=-0.0017, q=3.0, L_e=0.5))
    assert r.error.startswith("not converged") and "in pass" in r.error
    assert math.isnan(r.ei["EI_NOx"]) and math.isnan(r.ei["EI_CO"])
