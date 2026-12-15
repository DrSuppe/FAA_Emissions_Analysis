"""Stage B phase 3 (spec docs/specs/crn_stage_b.md 2.4, 5, 6): E1 two-mode main bank (stoichiometric bin D)."""

from __future__ import annotations

import dataclasses
import math
from pathlib import Path

import pandas as pd
import pytest

from faa_emissions_analysis.calibration.overrides import apply_overrides
from faa_emissions_analysis.calibration.params import ParamSet
from faa_emissions_analysis.calibration.targets import load_cal_config
from faa_emissions_analysis.model import network as N
from faa_emissions_analysis.model.case_inputs import build_case_inputs
from faa_emissions_analysis.model.network_config import config_to_dict, load_network_config, parse_network_config
from faa_emissions_analysis.model.network_types import FreeParameters

REPO = Path(__file__).resolve().parents[1]
CASES = REPO / "data" / "processed" / "cases.csv"
needs_cases = pytest.mark.skipif(not CASES.exists(), reason="data/processed/cases.csv not present")
SM = {"enabled": True, "phi_d": 1.0, "t_ref_k": 366.0, "eps_k": 5.0}
P = dict(S0=0.40, S1=-0.0017, q=2.0, L_e=0.52)


@pytest.fixture(scope="module")
def cfg():
    return apply_overrides(load_network_config(REPO / "configs" / "crn_stage_b.yaml"), {}, 10)


def _inputs(cfg, case: float):
    cdf = pd.read_csv(CASES)
    return build_case_inputs(cdf[cdf.case.astype(float) == case].iloc[0].to_dict(), cfg)


# ---- f(T) --------------------------------------------------------------------------------------------------------
def test_f_values_and_cap_and_off_switches():
    k = 2.0e-3
    sp = lambda x: 5.0 * math.log1p(math.exp(x / 5.0))  # softplus_5K, direct form
    for t in (366.0, 478.0, 589.0):
        assert N.stoich_fraction(k, t, SM) == pytest.approx(k * sp(t - 366.0), rel=1e-12)
    assert N.stoich_fraction(k, 366.0, SM) == pytest.approx(k * 5.0 * math.log(2.0))  # 6.9e-3: "about 0" at the cold level
    assert N.stoich_fraction(k, 478.0, SM) == pytest.approx(k * 112.0, rel=1e-9)
    assert N.stoich_fraction(k, 589.0, SM) == pytest.approx(k * 223.0, rel=1e-9)
    assert N.stoich_fraction(k, 300.0, SM) < 1e-4 * k  # below T_ref: about 0
    assert N.stoich_fraction(0.0, 589.0, SM) == 0.0
    assert N.stoich_fraction(k, 589.0, {**SM, "enabled": False}) == 0.0
    assert N.stoich_fraction(1.0, 589.0, SM) == 1.0  # physical cap only


def test_falsification_flag_f589_above_0p6():
    assert not N.e1_falsified(2.0e-3, SM)  # 0.446
    assert not N.e1_falsified(2.69e-3, SM)  # 0.600
    assert N.e1_falsified(2.7e-3, SM)  # 0.602
    assert N.e1_falsified(3.0e-3, SM)  # 0.669: the upper end of the spec box is in the falsified zone
    assert not N.e1_falsified(0.0, SM)


# ---- config / ParamSet ---------------------------------------------------------------------------------------
def test_config_key_round_trip_and_default_dump_unchanged(cfg):
    assert cfg.defaults.stoich_main == SM
    assert config_to_dict(cfg)["defaults"]["stoich_main"] == SM
    a = load_network_config(REPO / "configs" / "crn_stage_a.yaml")
    assert "stoich_main" not in config_to_dict(a)["defaults"] and a.defaults.stoich_main["enabled"] is False
    assert parse_network_config(config_to_dict(cfg)).defaults.stoich_main == SM


def test_paramset_kappa_mapping():
    ps = ParamSet.from_config(load_cal_config(str(REPO / "configs" / "calibration_stageb_e1.yaml")))
    assert ps.names == ["S_366", "S_589", "L_e", "r_m", "kappa_d"] and ps.fixed == {"q": 2.0}
    assert ps.low[-1] == 0.0 and ps.high[-1] == 3.0e-3
    free, ov = ps.split([0.40, 0.05, 0.5, 0.07, 1.5e-3])
    assert free["kappa_d"] == 1.5e-3 and free["S0"] == 0.40 and ov == {"r_m": 0.07}
    FreeParameters(**free)
    # phase-2 config (no kappa_d anywhere) still maps, kappa_d held at 0
    ps2 = ParamSet.from_config(load_cal_config(str(REPO / "configs" / "calibration_stageb.yaml")))
    assert "kappa_d" not in ps2.split([0.40, 0.05, 0.5, 0.07])[0] and FreeParameters(**ps2.split([0.40, 0.05, 0.5, 0.07])[0]).kappa_d == 0.0
    with pytest.raises(ValueError, match="both free and fixed"):
        ParamSet.from_config({"free": [{"name": "kappa_d", "low": 0.0, "high": 1e-3}, {"name": "L_e", "low": 0.1, "high": 2.0},
                                       {"name": "S0", "low": 0.0, "high": 1.0}, {"name": "S1", "low": -0.01, "high": 0.01}],
                              "fixed": {"q": 2.0, "kappa_d": 0.0}})


# ---- bin D and conservation ----------------------------------------------------------------------------------
@needs_cases
def test_kappa_zero_flows_identical_to_e1_off(cfg):
    off = dataclasses.replace(cfg, defaults=dataclasses.replace(cfg.defaults, stoich_main={**SM, "enabled": False}))
    for case in (30.0, 245.0):
        a = N.solve_mass_flows(_inputs(cfg, case), cfg, None, FreeParameters(**P, kappa_d=0.0))
        b = N.solve_mass_flows(_inputs(off, case), off, None, FreeParameters(**P, kappa_d=1.0e-3))
        c = N.solve_mass_flows(_inputs(off, case), off, None, FreeParameters(**P))
        assert a["m_R"] == c["m_R"] == b["m_R"]
        for sn in a["sections"]:
            assert a["sections"][sn]["bins"] == c["sections"][sn]["bins"] == b["sections"][sn]["bins"]  # exact


@needs_cases
@pytest.mark.parametrize("case", [30.0, 245.0])
def test_bin_d_flows_conserve_section_fuel_and_air(cfg, case):
    ci = _inputs(cfg, case)
    kap = 2.0e-3
    f = N.solve_mass_flows(ci, cfg, None, FreeParameters(**P, kappa_d=kap))
    base = N.solve_mass_flows(ci, cfg, None, FreeParameters(**P))
    m, m0 = f["sections"]["main"], base["sections"]["main"]
    fexp = N.stoich_fraction(kap, ci.t_fuel_main_k, SM)
    assert fexp > 0 and m["f_stoich"] == fexp
    d = m["bins"][-1]
    assert d["stoich"] and d["phi"] == 1.0 and d["fuel"] == pytest.approx(fexp * m["fuel"], rel=1e-14)
    assert d["fuel"] / d["air"] == pytest.approx(ci.far_stoich, rel=1e-12)  # phi_D = 1 exactly
    assert sum(b["fuel"] for b in m["bins"]) == pytest.approx(m["fuel"], rel=1e-12)
    assert sum(b["air"] for b in m["bins"]) == pytest.approx(m["air"], rel=1e-12)
    assert m["fuel"] == m0["fuel"] and m["air"] == m0["air"]
    rest = m["bins"][:-1]
    phi_rest = sum(b["fuel"] for b in rest) / sum(b["air"] for b in rest) / ci.far_stoich
    assert phi_rest < m["phi_mean"]  # the leaner remainder
    # volume by fresh flow, recycle by fresh share (same convention as a main bin)
    vsec = sum(b["volume"] for b in m["bins"])
    assert vsec == pytest.approx(m["volume"], rel=1e-12)
    assert d["volume"] / vsec == pytest.approx(d["fresh"] / sum(b["fresh"] for b in m["bins"]), rel=1e-12)
    assert d["to_R"] == pytest.approx(f["r_m"] * d["out"], rel=1e-14)
    assert f["mdot_total"] == pytest.approx(f["mdot_expected"], rel=1e-12)  # network mass closure (flows)
    for sn in ("pilot_primary", "pilot_secondary"):  # pilot sections untouched
        if sn in f["sections"]:
            assert [b["fuel"] for b in f["sections"][sn]["bins"]] == [b["fuel"] for b in base["sections"][sn]["bins"]]


@needs_cases
def test_run_case_kappa_zero_identity_and_conservation_with_kappa(cfg):
    ci = _inputs(cfg, 245.0)
    r0 = N.run_case(ci, cfg, FreeParameters(**P, kappa_d=0.0))
    off = dataclasses.replace(cfg, defaults=dataclasses.replace(cfg.defaults, stoich_main={**SM, "enabled": False}))
    r_off = N.run_case(ci, off, FreeParameters(**P))
    for k in ("EI_NOx", "EI_CO"):
        assert r0.ei[k] == pytest.approx(r_off.ei[k], rel=1e-6)
    assert "e1_f_main" not in r0.closure
    r = N.run_case(ci, cfg, FreeParameters(**P, kappa_d=2.0e-3))
    c = r.closure
    assert c["converged"] == 1.0 and c["mass_sampling_rel"] < 1e-10 and c["mass_reactor_worst_rel"] < 1e-8
    assert c["element_N_rel"] < 1e-7 and c["element_O_rel"] < 1e-7 and c["element_C_rel"] < 1e-6 and c["element_H_rel"] < 1e-6  # C, H sit at 3.6e-7, 3.4e-7 at kappa 0 too (Stage B baseline)
    assert c["e1_f_main"] > 0.4 and c["e1_f_589K"] == pytest.approx(2.0e-3 * 223.0, rel=1e-6) and c["e1_falsified"] == 0.0
    assert c["n_burning_started_extinguished"] == 0.0
    assert r.ei["EI_NOx"] > r0.ei["EI_NOx"]  # spec 2.3: E1 raises NOx


# ---- D39 / D37 (B) switches (T127): off by default, regression and shape checks --------------------------------------
def test_d39_saturating_share_and_defaults():
    sat = lambda t, fm=0.13, tau=120.0: N.stoich_fraction(0.0, t, SM, "saturating", fm, tau)
    sp = lambda x: 5.0 * math.log1p(math.exp(x / 5.0))
    assert sat(589.0) == pytest.approx(0.13 * -math.expm1(-sp(223.0) / 120.0), rel=1e-12)
    assert sat(300.0) < 1e-6 and sat(366.0) == pytest.approx(0.13 * -math.expm1(-5.0 * math.log(2.0) / 120.0))
    assert sat(2000.0) == pytest.approx(0.13, rel=1e-4)  # plateau f_max
    assert N.stoich_fraction(2.0e-3, 589.0, SM) == pytest.approx(2.0e-3 * 223.0, rel=1e-9)  # default shape = linear, unchanged
    assert N.stoich_fraction(2.0e-3, 589.0, SM, "saturating", 0.0, 120.0) == 0.0  # kappa_d is not used by the saturating form


def test_d39_config_keys_default_and_round_trip(cfg):
    assert cfg.defaults.e1_shape == "linear" and cfg.defaults.pilot_unmixedness == "shared"
    assert "e1_shape" not in config_to_dict(cfg)["defaults"] and "pilot_unmixedness" not in config_to_dict(cfg)["defaults"]
    for name, key, val in (("crn_stage_b_lowfloor_sat.yaml", "e1_shape", "saturating"), ("crn_stage_b_lowfloor_spilot.yaml", "pilot_unmixedness", "separate")):
        c = load_network_config(REPO / "configs" / name)
        assert getattr(c.defaults, key) == val and parse_network_config(config_to_dict(c)).defaults == c.defaults
    ps = ParamSet.from_config({"free": [{"name": "f_max", "low": 0.0, "high": 0.6}, {"name": "tau_d", "low": 20.0, "high": 600.0},
                                        {"name": "S_pilot", "low": 0.02, "high": 0.6}, {"name": "S0", "low": 0.0, "high": 1.0},
                                        {"name": "S1", "low": -0.01, "high": 0.0}, {"name": "L_e", "low": 0.1, "high": 2.0}], "fixed": {"q": 2.0}})
    free, _ = ps.split([0.13, 120.0, 0.1, 0.4, -0.0017, 0.5])
    assert FreeParameters(**free).S_pilot == 0.1 and FreeParameters(**free).f_max == 0.13


@needs_cases
def test_d39_regression_two_cases_two_mode_e1_unchanged_with_switches_off():
    """Same theta, E1 two-mode config: explicit 'linear'/'shared' defaults give residuals identical to the pre-T127 path; new params inert."""
    base = apply_overrides(load_network_config(REPO / "configs" / "crn_stage_b_lowfloor.yaml"), {"r_m": 0.095}, 10)
    cdf = pd.read_csv(CASES)
    for case in (62.0, 63.0):
        ci = _inputs(base, case) if not cdf[cdf.case.astype(float) == case].empty else None
        if ci is None:
            continue
        a = N.run_case(ci, base, FreeParameters(**P, kappa_d=5.7e-4))
        b = N.run_case(ci, base, FreeParameters(**P, kappa_d=5.7e-4, f_max=0.3, tau_d=50.0, S_pilot=0.5))  # inert while switches are off
        assert a.closure["e1_f_589K"] == pytest.approx(5.7e-4 * 223.0, rel=1e-9)
        assert a.ei["EI_NOx"] > 0.0 and all(a.ei[k] == pytest.approx(b.ei[k], rel=1e-6) for k in a.ei)  # solver noise is ~1e-9 relative


def test_cal_extra_sets_species_drops_co_rows():
    """D37 (B): a case with use_co False loses its CO entry in the residual vector and in J (3 cases, one pilot-only)."""
    import numpy as np
    from faa_emissions_analysis.calibration.lsq_fit import residual_vector
    from faa_emissions_analysis.calibration.objective import j_value, n_clipped, residual_table
    t = pd.DataFrame({"case": [1.0, 2.0, 3.0], "ei_nox_meas": [10.0] * 3, "ei_co_meas": [10.0] * 3})
    m = pd.DataFrame({"case": [1.0, 2.0, 3.0], "EI_NOx_model": [10.0, 12.0, 8.0], "EI_CO_model": [11.0, 9.0, 70.0]})  # case 3: 7x CO
    sig, loss = {"nox": 0.2, "co": 0.2}, {"kind": "huber", "delta": 2.0}
    a = residual_table(m, t, sig, 4.0, loss)
    b = residual_table(m, t.assign(use_co=[True, True, False]), sig, 4.0, loss)
    assert len(residual_vector(a)) == 6 and len(residual_vector(b)) == 5
    assert b.use_co.tolist() == [True, True, False] and n_clipped(b) == n_clipped(a) - 1
    exp = (a.rho_nox.sum() + a.rho_co.iloc[:2].sum()) / 5
    assert j_value(b) == pytest.approx(exp) and j_value(b) < j_value(a)
    assert j_value(a) == pytest.approx(np.mean((a.rho_nox + a.rho_co) / 2))  # default unchanged


# ---- T127 verifier fixes: downstream consumers of use_co, band width, switch guard, switch runs ----------------------
def test_band_width_uses_n_resid_and_falls_back():
    from faa_emissions_analysis.calibration.profiles import band_width
    pc = {"band": "chi2", "band_delta_chi2": 1.0}
    assert band_width(pc, 68, 120) == ("chi2", 1.0 / 120)
    assert band_width(pc, 52) == ("chi2", 1.0 / 104)  # old fit.json without n_resid
    assert band_width({"band": 0.5}, 52, 120) == ("deltaJ", 0.5)


def test_n_resid_and_jacobian_row_labels_and_holdout_rows():
    import numpy as np, sys
    from faa_emissions_analysis.calibration.objective import n_resid, residual_table
    from faa_emissions_analysis.calibration.report import holdout_table
    sys.path.insert(0, str(REPO / "scripts"))
    from day_cluster_covariance import row_labels
    t = pd.DataFrame({"case": [1.0, 2.0, 3.0], "ei_nox_meas": [10.0] * 3, "ei_co_meas": [10.0] * 3, "config": [1, 1, 1], "use_co": [True, True, False]})
    assert n_resid(t, [1.0, 2.0, 3.0]) == 5 and n_resid(t.drop(columns="use_co"), [1.0, 2.0, 3.0]) == 6
    case, sp = row_labels(t, [1.0, 2.0, 3.0])
    assert list(sp) == ["NOx", "CO", "NOx", "CO", "NOx"] and list(case) == [1, 1, 2, 2, 3]
    m = pd.DataFrame({"case": [1.0, 2.0, 3.0], "EI_NOx_model": [10.0, 12.0, 8.0], "EI_CO_model": [11.0, 9.0, 70.0]})
    res = residual_table(m, t, {"nox": 0.2, "co": 0.2}, 4.0, {"kind": "huber", "delta": 2.0})
    sets = {"CAL": np.array([1.0, 2.0, 3.0]), "H-PO": np.array([3.0])}
    ho = holdout_table(res, sets, {"nox": 0.2, "co": 0.2}, extra=("H-PO",))
    cal, po = ho[(ho.set == "CAL") & (ho.config == "all")].iloc[0], ho[(ho.set == "H-PO") & (ho.config == "all")].iloc[0]
    assert cal.n_clipped_co == 0 and po.n_clipped_co == 1 and po.median_ratio_co == pytest.approx(7.0) and "D37 B" in po.note
    assert cal.median_ratio_co == pytest.approx(math.sqrt(1.1 * 0.9))  # CAL CO metrics over cases 1, 2 only


def test_check_switches_guard():
    from faa_emissions_analysis.calibration.params import check_switches
    from faa_emissions_analysis.model.network_types import NetworkDefaults
    lin, sat = load_network_config(REPO / "configs" / "crn_stage_b_lowfloor.yaml").defaults, load_network_config(REPO / "configs" / "crn_stage_b_lowfloor_sat.yaml").defaults
    sp = load_network_config(REPO / "configs" / "crn_stage_b_lowfloor_spilot.yaml").defaults
    check_switches(["kappa_d", "L_e"], lin), check_switches(["f_max", "tau_d"], sat), check_switches(["S_pilot"], sp)
    for names, d in ((["f_max"], lin), (["tau_d"], lin), (["kappa_d"], sat), (["S_pilot"], lin)):
        with pytest.raises(ValueError):
            check_switches(names, d)


@needs_cases
def test_switch_runs_conserve_mass_and_report_closure():
    P2 = dict(S0=0.16, S1=-0.00064, q=2.0, L_e=0.72)
    for name, prm in (("crn_stage_b_lowfloor_sat.yaml", dict(f_max=0.13, tau_d=120.0)), ("crn_stage_b_lowfloor_spilot.yaml", dict(kappa_d=5.7e-4, S_pilot=0.1))):
        c = apply_overrides(load_network_config(REPO / "configs" / name), {"r_m": 0.095}, 10)
        ci = _inputs(c, 62.0)
        r = N.run_case(ci, c, FreeParameters(**P2, **prm))
        assert not r.error and r.ei["EI_NOx"] > 0.0
        assert "e1_f_589K" in r.closure
        if "sat" in name:
            assert r.closure["e1_f_589K"] == pytest.approx(0.13 * -math.expm1(-(223.0 + 5.0 * math.log1p(math.exp(-223.0 / 5.0))) / 120.0), rel=1e-9)
        fl = N.solve_mass_flows(ci, c, None, FreeParameters(**P2, **prm))
        for sec in fl["sections"].values():  # the bins carry exactly the section's fuel and air (mass conservation)
            assert sum(b["fuel"] for b in sec["bins"]) == pytest.approx(sec["fuel"], rel=1e-9)
            assert sum(b["air"] for b in sec["bins"]) == pytest.approx(sec["air"], rel=1e-9)
        if "spilot" in name:
            assert fl["sections"]["pilot_primary"]["S"] == 0.1 and fl["sections"]["main"]["S"] != 0.1
        else:
            assert fl["sections"]["main"]["f_stoich"] > 0.0
