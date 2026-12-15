"""Tests for the calibration package (spec docs/specs/calibration.md section 9). No Cantera: synthetic models only."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from faa_emissions_analysis.calibration import morris_setup as ms
from faa_emissions_analysis.calibration.fit import Box, at_limits, nelder_mead
from faa_emissions_analysis.calibration.objective import Objective, j_value, n_clipped, residual_table
from faa_emissions_analysis.calibration.overrides import apply_overrides
from faa_emissions_analysis.calibration.profiles import band, conditional_profile, profile_bands
from faa_emissions_analysis.calibration.targets import (
    assert_disjoint, build_targets, level_of, load_cal_config, make_folds, make_sets, sigma_ln,
)

REPO = Path(__file__).resolve().parents[1]
CFG = load_cal_config()


def toy_cases() -> tuple[pd.DataFrame, pd.DataFrame]:
    rows = []
    # replicate pair (same day, mode, phi within 0.01, T within 10 K, P4 within 0.3 bar) with known ln scatter
    spec = [  # case, date, fuel, mdot_main, t_fuel_k, p4_pa, phi, nox, co
        (1, "2026-10-15", "Jet A", 0.01, 366.0, 1.0e6, 0.45, 10.0, 2.0),
        (2, "2026-10-15", "Jet A", 0.01, 370.0, 1.0e6, 0.452, 10.0 * np.exp(0.1), 2.0 * np.exp(0.2)),
        (3, "2026-10-15", "Jet A", 0.01, 589.0, 1.0e6, 0.45, 20.0, 1.0),     # far in T: its own group
        (4, "2026-10-15", "Jet A", 0.01, 480.0, 1.0e6, 0.45, 15.0, 1.5),     # level 478
        (5, "2026-10-15", "Jet A", 0.0, 366.0, 1.0e6, 0.30, 5.0, 40.0),      # pilot only
        (6, "2026-10-15", "Jet A", 0.01, 530.0, 1.0e6, 0.45, 15.0, 1.5),     # 48 K from 478, 59 K from 589: off level
        (7, "2025-10-07", "HEFA", 0.01, 366.0, 1.0e6, 0.45, 9.0, 2.0),
        (8, "2022-08-05", "GS190", 0.01, 589.0, 1.0e6, 0.45, 9.0, 2.0),
    ]
    cases = pd.DataFrame([{
        "case": c, "test_date": d, "fuel": f, "config": 8.0, "has_ftir": True, "p4_pa": p, "t_fuel_avg_k": t,
        "mdot_fuel_main_kg_s": m, "ei_nox_g_kg": 999.0, "ei_co_g_kg": 999.0,  # sheet EI: must never be used
    } for c, d, f, m, t, p, _, _, _ in spec])
    u3 = pd.DataFrame([{"case": c, "ei_nox_g_kg": n, "ei_co_g_kg": co, "phi_metered": ph} for c, _, _, _, _, _, ph, n, co in spec])
    return cases, u3


def test_drops_accounting():
    cases, u3 = toy_cases()
    cases.loc[cases.case == 7, "has_ftir"] = False   # U3 case not flagged has_ftir
    cases.loc[cases.case == 4, "t_fuel_avg_k"] = np.nan  # has_ftir but no fuel temperature
    t = build_targets(cases, u3, CFG)
    assert t.attrs["drops"]["u3_cases_without_has_ftir"] == [7.0]
    assert t.attrs["drops"]["has_ftir_without_t_fuel"] == [4.0]
    assert t.attrs["drops"]["has_ftir_other_missing"] == []
    assert not {4.0, 7.0} & set(t.case)


def test_parse_fit_log(tmp_path):
    sys.path.insert(0, str(REPO / "scripts"))
    from run_calibration import parse_fit_log
    log = tmp_path / "fit.log"
    log.write_text("eval 1 J=12.5 theta=[1.0, 2.0, 0.5, 3.0] t=1.2s\n"
                   "eval 2 J=1.5e+01 theta=[1.1, 2.1, 0.6, 3.1] t=2.4s\n"
                   "eval 3 J=9.0 theta=[1.0, 2.0, 0.5, 3.0] t=3.6s restart\n")
    h = parse_fit_log(log)
    assert len(h) == 2 and h[0] == ([1.0, 2.0, 0.5, 3.0], 12.5) and h[1] == ([1.1, 2.1, 0.6, 3.1], 15.0)


def test_levels_modes_and_sets():
    assert level_of(366.0) == "366" and level_of(395.0) == "366" and level_of(397.0) == "off_level" and level_of(450.0) == "478" and level_of(530.0) == "off_level"
    assert level_of(float("nan")) == "off_level"
    cases, u3 = toy_cases()
    t = build_targets(cases, u3, CFG)
    assert (t.ei_nox_meas < 100).all()  # measured from the U3 table, not the sheet's 999
    assert t.set_index("case").loc[5, "mode"] == "pilot_only" and t.set_index("case").loc[1, "mode"] == "pilot_and_main"
    s = make_sets(t, CFG)
    assert list(s["CAL"]) == [1, 2, 3] and list(s["H-T"]) == [4] and list(s["H-HEFA"]) == [7] and list(s["H-GS190"]) == [8]
    assert list(s["H-PO"]) == [5]
    assert 6 not in set(np.concatenate(list(s.values())))  # off_level excluded from level-based sets
    assert_disjoint({k: v for k, v in s.items() if k != "H-ERA"})
    with pytest.raises(AssertionError):
        assert_disjoint({"a": np.array([1.0, 2.0]), "b": np.array([2.0])})
    for f in make_folds(t):
        assert not set(f.train) & set(f.test)


def test_cal_exclude_days_makes_h_day_and_never_leaks_via_extra_sets():
    cases, u3 = toy_cases()
    cases.loc[cases.case == 3, "test_date"] = "2026-10-16"  # CAL = {1, 2} on day A, {3} on day B; pilot-only case 5 is on day A
    t = build_targets(cases, u3, CFG)
    base = make_sets(t, CFG)
    s = make_sets(t, {**CFG, "cal_exclude_days": ["2026-10-16"]})
    assert list(s["H-DAY"]) == [3] and list(s["CAL"]) == [1, 2]
    assert sorted(np.concatenate([s["CAL"], s["H-DAY"]])) == sorted(base["CAL"])  # H-DAY holds exactly that day's CAL cases
    assert all(np.array_equal(s[k], base[k]) for k in ("H-T", "H-HEFA", "H-GS190", "H-PO"))  # other sets untouched
    assert_disjoint({k: v for k, v in s.items() if k != "H-ERA"})
    # edge case (T142): with cal_extra_sets=[H-PO], the excluded day's pilot-only case must not enter CAL
    x = make_sets(t, {**CFG, "cal_exclude_days": ["2026-10-15"], "cal_extra_sets": ["H-PO"]})
    assert 5 not in x["CAL"] and sorted(x["H-DAY"]) == [1, 2] and list(x["CAL"]) == [3]
    y = make_sets(t, {**CFG, "cal_exclude_days": ["2026-10-16"], "cal_extra_sets": ["H-PO"]})
    assert sorted(y["CAL"]) == [1, 2, 5] and list(y["H-DAY"]) == [3]  # a different day: H-PO still joins CAL
    assert_disjoint({k: v for k, v in y.items() if k != "H-ERA"})


def test_holdout_table_n_co_counts_cases_whose_co_counts():
    from faa_emissions_analysis.calibration.report import holdout_table
    res = pd.DataFrame({"case": [1, 2, 3], "config": 8.0, "EI_NOx_model": 1.0, "ei_nox_meas": 1.0, "EI_CO_model": 1.0, "ei_co_meas": 1.0,
                        "r_nox_raw": 0.0, "r_co_raw": 0.0, "clipped_nox": False, "clipped_co": False, "use_co": [True, False, True]})
    h = holdout_table(res, {"CAL": np.array([1, 2, 3]), "H-X": np.array([1])}, {"nox": 0.1, "co": 0.1}).set_index("set")
    assert h.loc["CAL"].iloc[0].n_co == 2 and h.loc["CAL"].iloc[0].n == 3 and h.loc["H-X"].iloc[0].n_co == 1


def test_phi_floor_moves_lean_cases_to_h_lean():
    cases, u3 = toy_cases()
    u3.loc[u3.case == 1, "phi_metered"] = 0.40   # lean CAL case
    u3.loc[u3.case == 4, "phi_metered"] = 0.40   # lean H-T case
    t = build_targets(cases, u3, CFG)            # pilot_only case 5 sits at 0.30, below the floor
    base = make_sets(t, CFG)
    assert "H-LEAN" not in base and list(base["CAL"]) == [1, 2, 3]
    cfg0 = {k: v for k, v in CFG.items() if k != "cal_phi_min"}
    s0 = make_sets(t, cfg0)
    assert s0.keys() == base.keys() and all(np.array_equal(s0[k], base[k]) for k in base)  # absent key = today
    f0, f1 = make_folds(t), make_folds(t, None)
    assert all(np.array_equal(a.train, b.train) and np.array_equal(a.test, b.test) for a, b in zip(f0, f1))
    s = make_sets(t, {**CFG, "cal_phi_min": 0.42})
    assert list(s["CAL"]) == [2, 3] and list(s["H-T"]) == [] and sorted(s["H-LEAN"]) == [1, 4]
    assert list(s["H-PO"]) == [5] and 5 not in set(s["H-LEAN"])
    assert_disjoint({k: v for k, v in s.items() if k != "H-ERA"})
    assert 1 not in make_sets(t, {**CFG, "cal_phi_min": 0.40})["H-LEAN"]  # strict: phi == floor is not lean
    for f in make_folds(t, 0.42):
        assert not {1, 4} & (set(f.train) | set(f.test))
        assert not set(f.train) & set(f.test)


def test_replicate_groups_and_sigma():
    cases, u3 = toy_cases()
    t = build_targets(cases, u3, CFG)
    g = t.set_index("case").rep_group
    assert g[1] == g[2] and len({g[1], g[3], g[4], g[5]}) == 4
    sg = sigma_ln(t, {"nox": 0.0, "co": 0.0})
    # one pair: pooled std = |d| / sqrt(2) (one degree of freedom, sum of squares d^2 / 2)
    assert sg["nox"] == pytest.approx(0.1 / np.sqrt(2)) and sg["co"] == pytest.approx(0.2 / np.sqrt(2))
    fl = sigma_ln(t, {"nox": 0.5, "co": 0.5})
    assert fl["nox"] == 0.5 and fl["co"] == 0.5  # floors apply when larger


def targets_toy(n=12, seed=0):
    rng = np.random.default_rng(seed)
    return pd.DataFrame({
        "case": np.arange(n, dtype=float), "fuel": "Jet A", "config": rng.choice([7.0, 8.0], n), "mode": "pilot_and_main",
        "level": "366", "era": "2026", "t_fuel_k": 366.0, "phi_metered": 0.45,
        "ei_nox_meas": rng.uniform(5, 20, n), "ei_co_meas": rng.uniform(1, 10, n),
    })


SIG = {"nox": 0.1, "co": 0.2}


def synthetic_model(t, theta, wn=None, wc=None):
    """ln(model/meas) = sigma * (w . (x - x0)) with a fixed unit-box optimum x0; per-case weights make theta identifiable."""
    x = Box([0, -1, 0, 0], [1, 1, 3, 2]).to_unit(theta)
    x0 = np.array([0.3, 0.6, 0.5, 0.2])
    rng = np.random.default_rng(1)
    wn = rng.normal(size=(len(t), 4)) if wn is None else wn
    wc = rng.normal(size=(len(t), 4)) if wc is None else wc
    return pd.DataFrame({
        "case": t.case, "EI_NOx_model": t.ei_nox_meas * np.exp(SIG["nox"] * wn @ (x - x0)),
        "EI_CO_model": t.ei_co_meas * np.exp(SIG["co"] * wc @ (x - x0)), "error": "",
    })


def test_objective_order_swap_and_clipping():
    t = targets_toy()
    theta = [0.4, 0.1, 1.0, 0.8]
    m = synthetic_model(t, theta)
    j = j_value(residual_table(m, t, SIG))
    perm = np.random.default_rng(3).permutation(len(t))
    assert j_value(residual_table(m.iloc[perm], t, SIG)) == pytest.approx(j, rel=1e-13)  # case order
    ts, ms_ = t.rename(columns={"ei_nox_meas": "ei_co_meas", "ei_co_meas": "ei_nox_meas"}), m.rename(columns={"EI_NOx_model": "EI_CO_model", "EI_CO_model": "EI_NOx_model"})
    assert j_value(residual_table(ms_, ts, {"nox": SIG["co"], "co": SIG["nox"]})) == pytest.approx(j, rel=1e-13)  # NOx <-> CO
    m2 = m.copy()
    m2.loc[0, "EI_NOx_model"] = t.ei_nox_meas[0] * np.exp(10 * SIG["nox"])  # r = +10 -> clipped at 4
    m2.loc[1, "EI_CO_model"] = np.nan                                      # failed -> +clip
    r = residual_table(m2, t, SIG, clip=4.0)
    assert r.r_nox.max() <= 4.0 and r.r_co.max() <= 4.0 and r.r_nox_raw[0] == pytest.approx(10.0)
    assert n_clipped(r) >= 2 and r.failed_co[1]


def test_nelder_mead_recovers_planted_optimum(tmp_path):
    t = targets_toy()
    box = Box([0, -1, 0, 0], [1, 1, 3, 2])
    obj = Objective(t, SIG, t.case, lambda th, ids, n: synthetic_model(t, th), 10, 4.0)
    log = tmp_path / "fit.log"
    r = nelder_mead(obj, box, [0.8, -0.5, 2.5, 1.5], xatol=1e-4, fatol=1e-8, maxfev=600, step=0.1, log_path=log, verbose=False)
    x0 = np.array([0.3, 0.6, 0.5, 0.2])
    assert np.max(np.abs(r["x"] - x0)) < 1e-2 and r["J"] < 1e-3
    lines = log.read_text().splitlines()
    assert lines[0].startswith("eval 1 J=") and "theta=[" in lines[0] and lines[0].split()[-1].endswith("s")
    assert len(lines) == r["n_eval"]
    assert at_limits([0.0, 0.5, 3.0, 1.0], Box([0, -1, 0, 0], [1, 1, 3, 2]), list("abcd")) == {"a": "at_low", "b": "", "c": "at_high", "d": ""}


def test_conditional_profile_band_matches_analytic():
    box = Box([0, -1, 0, 0], [1, 1, 3, 2])
    c = np.array([8.0, 5.0, 2.0, 12.0])  # curvatures per unit-free physical coordinate
    star = np.array([0.5, 0.0, 1.5, 1.0])
    jmin = 0.7
    fun = lambda th: jmin + float(np.sum(c * (th - star) ** 2))  # noqa: E731
    names = list("abcd")
    prof = conditional_profile(fun, star, names, box, 7)
    assert len(prof) == 28
    bands = profile_bands(prof, star, names, jmin, box)
    for i, n in enumerate(names):
        half = np.sqrt(1.0 / c[i])
        b = bands.iloc[i]
        inside = star[i] - half >= box.lo[i] and star[i] + half <= box.hi[i]
        if inside:
            assert b.band_lower == pytest.approx(star[i] - half, abs=(box.hi[i] - box.lo[i]) / 6) and b.band_upper == pytest.approx(star[i] + half, abs=(box.hi[i] - box.lo[i]) / 6)  # chord of convex J: within one grid spacing
        else:  # band reaches the range end: reported as at the limit, never a value
            assert (b.at_lower_limit and star[i] - half < box.lo[i]) or (b.at_upper_limit and star[i] + half > box.hi[i])
    x = band(np.linspace(0, 1, 7), [1, 1, 1, 1, 1, 1, 1], 0.5, 1.0, 0.0, 1.0)
    assert x["at_lower_limit"] and x["at_upper_limit"] and x["lower"] is None


def test_band_linear_grid_analytic_quadratic():
    x = np.linspace(-1, 1, 7)
    b = band(x, 2.0 + 4.0 * x**2, 0.0, 2.0, -1.0, 1.0)  # analytic edges +-0.5; grid spacing 1/3
    assert not b["at_lower_limit"] and not b["at_upper_limit"]
    assert b["lower"] == pytest.approx(-0.5, abs=1 / 3) and b["upper"] == pytest.approx(0.5, abs=1 / 3)


def test_band_linear_grid_s1_run_d21_no_spline_overshoot():
    s1 = np.linspace(-0.005, 0.002, 7)
    J = [1.848480336471632, 1.7593169870540843, 1.6687406791536856, 2.2592130268074153, 2.4958069769886806, 1.9415435019769167, 3.122153112205586]
    b = band(s1, J, -0.0017192786774181544, 1.580006625900539, -0.005, 0.002)
    assert b["at_lower_limit"] and b["lower"] is None and not b["at_upper_limit"]
    assert 0.00083 < b["upper"] < 0.002  # the old cubic spline gave -0.00137


def test_band_linear_grid_monotone_never_leaving_is_open():
    x = np.linspace(0, 1, 7)
    b = band(x, 1.0 + 0.5 * x, 0.0, 1.0, 0.0, 1.0)  # J rises to 1.5 < J_min + 1 everywhere
    assert b["at_upper_limit"] and b["at_lower_limit"] and b["upper"] is None
    b = band(x, 1.0 + 3.0 * x, 0.0, 1.0, 0.0, 1.0)  # leaves the band at x = 1/3 on the upper side only
    assert b["at_lower_limit"] and b["upper"] == pytest.approx(1 / 3)


def test_band_linear_grid_nearest_point_outside():
    x, J = np.arange(5.0), [1.2, 1.5, 2.5, 1.4, 1.3]
    b = band(x, J, 2.4, 1.0, 0.0, 4.0)
    assert b["lower"] == pytest.approx(2.4 - 0.4 / 1.5) and b["at_upper_limit"] and not b["at_lower_limit"]
    b = band(x, J, 1.6, 1.0, 0.0, 4.0)
    assert b["upper"] == pytest.approx(1.6 + 0.4 / 1.5) and b["at_lower_limit"] and not b["at_upper_limit"]


def test_band_linear_grid_Le_run_d21():
    Le = [0.1, 0.41666666666666663, 0.7333333333333333, 1.05, 1.3666666666666667, 1.6833333333333333, 2.0]
    J = [35.992122889547105, 4.320195221349227, 3.967950092920115, 4.7262510942321505, 4.277429990064372, 3.7643839071248504, 3.371718218621283]
    b = band(Le, J, 0.5224742957071593, 1.580006625900539, 0.1, 2.0)
    assert b["lower"] == pytest.approx(0.4839, abs=1e-3) and b["upper"] == pytest.approx(0.6108, abs=1e-3)


def test_morris_ranks_additive_function_and_is_deterministic():
    cfg = {"morris": {"trajectories": 10, "levels": 4, "seed": 42, "inputs": [{"name": f"p{i}", "kind": "free", "low": 0.0, "high": 1.0} for i in range(5)]}}
    a = np.array([5.0, 0.5, 3.0, 0.0, 1.0])

    def fn(unit):
        x = np.array([unit[f"x.p{i}"] for i in range(5)])
        return np.array([a @ x, (a * x) @ x * 0.0 + x[1]])  # output 0 additive; output 1 depends on p1 only

    from faa_emissions_analysis.sensitivity.morris import morris_screening
    from faa_emissions_analysis.sensitivity.types import MorrisConfig

    mc = MorrisConfig(n_trajectories=10, n_levels=4, random_seed=42)
    raw1 = morris_screening(fn, ms.input_specs(cfg), mc, progress=False)
    raw2 = morris_screening(fn, ms.input_specs(cfg), mc, progress=False)
    pd.testing.assert_frame_equal(raw1, raw2)  # fixed seed: identical table
    tidy = ms.tidy_morris(raw1, [f"p{i}" for i in range(5)], ["g"])
    first = tidy[tidy.observable == ms.OBSERVABLES[0]].set_index("input")
    assert first.mu_star.to_dict() == pytest.approx({f"p{i}": abs(a[i]) for i in range(5)}, rel=1e-9)  # additive: mu* = |a|
    assert list(first.sort_values("rank").index[:3]) == ["p0", "p2", "p4"] and first.sigma.max() < 1e-9
    second = tidy[tidy.observable == ms.OBSERVABLES[1]].set_index("input")
    assert second.mu_star["p1"] > 0 and second.mu_star.drop("p1").max() == 0.0


def test_overrides_apply_without_touching_defaults():
    from faa_emissions_analysis.model.network_config import load_network_config

    base = load_network_config(REPO / "configs" / "crn_stage_a.yaml")
    c = apply_overrides(base, {"r_p": 0.3, "r_m": 0.1, "r_back_main": 0.9, "flame_zone_fraction_of_window": 0.6, "R_share": 0.2, "t_wall_u": 1.0}, 10)
    assert c.defaults.recirculation_split["pilot_only"] == {"r_p": 0.3, "r_m": 0.1, "r_back_main": 0.9}
    s = c.defaults.flame_zone_split
    assert sum(s.values()) == pytest.approx(1.0) and s["R"] == 0.2 and s["PP"] <= s["M"] and s["PP"] == pytest.approx(0.8 * 0.25)
    assert c.geometry.window_wall_temperature_k == 1100.0 and all(g.wall_temperature_k == 800.0 and g.n_cells == 10 for g in c.geometry.segments)
    assert base.defaults.flame_zone_split["R"] == 0.40 and base.geometry.segments[0].n_cells == 20
    with pytest.raises(KeyError):
        apply_overrides(base, {"nope": 1.0})


def test_a_pilot_override_keeps_air_closed_and_other_fields():
    import dataclasses
    from faa_emissions_analysis.model.network_config import load_network_config

    base = load_network_config(REPO / "configs" / "crn_stage_a.yaml")
    same = apply_overrides(base)
    assert same == base and same.a_pilot == base.a_pilot and same.sections == base.sections
    c = apply_overrides(base, {"a_pilot": 0.15})
    assert c.a_pilot == 0.15
    main = [s for s in c.sections if s.name == "main"]
    assert len(main) == 1 and main[0].air_fraction == pytest.approx(0.85, abs=1e-12)
    assert all(s.air_fraction is None for s in c.sections if s.name.startswith("pilot"))
    assert c.a_pilot + sum(s.air_fraction for s in c.sections if s.air_fraction is not None) == pytest.approx(1.0, abs=1e-12)
    assert dataclasses.replace(c, a_pilot=base.a_pilot, sections=base.sections) == base


def test_job_writers_and_dry_run(tmp_path):
    out = tmp_path / "cal"
    out.mkdir()
    (out / "fit.json").write_text('{"theta": {"S0": 0.2, "S1": 0.0, "q": 1.0, "L_e": 0.35}}')
    jobs = tmp_path / "jobs"
    r = subprocess.run([sys.executable, str(REPO / "scripts" / "run_profiles.py"), "--out", str(out), "--write-jobs", str(jobs / "profiles.sh")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    lines = [ln for ln in (jobs / "profiles.sh").read_text().splitlines() if ln.strip() and not ln.startswith("#")]
    assert len(lines) == 28 and "run_profiles.py --out" in lines[0] and "--param S0 --point 0" in lines[0] and "--param L_e --point 6" in lines[-1]
    r = subprocess.run([sys.executable, str(REPO / "scripts" / "run_profiles.py"), "--out", str(out), "--param", "q", "--point", "3", "--dry-run"], capture_output=True, text=True)
    assert r.returncode == 0 and "dry run" in r.stdout and "q = 1.5" in r.stdout
    r = subprocess.run([sys.executable, str(REPO / "scripts" / "run_profiles.py"), "--out", str(out), "--param", "nope", "--point", "3", "--dry-run"], capture_output=True, text=True)
    assert r.returncode != 0
    r = subprocess.run([sys.executable, str(REPO / "scripts" / "run_folds.py"), "--out", str(out), "--write-jobs", str(jobs / "folds.sh")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    flines = [ln for ln in (jobs / "folds.sh").read_text().splitlines() if ln.strip() and not ln.startswith("#")]
    assert len(flines) == 6 and "--fold leave_out=fuel:HEFA" in flines[0]
    r = subprocess.run([sys.executable, str(REPO / "scripts" / "run_folds.py"), "--out", str(out), "--fold", "leave_out=level:366", "--dry-run"], capture_output=True, text=True)
    assert r.returncode == 0 and "dry run" in r.stdout


def test_merge_profiles(tmp_path):
    import json

    d = tmp_path / "profiles_full"
    d.mkdir()
    (tmp_path / "fit.json").write_text(json.dumps({"theta": {"S0": 0.2, "S1": 0.0, "q": 1.5, "L_e": 0.35}, "J": 1.0, "n_cal": 20, "n_resid": 40}))
    for k, v in enumerate(np.linspace(0, 3, 7)):
        (d / f"q_{k}.json").write_text(json.dumps({"param": "q", "point": k, "value": float(v), "J": 1.0 + (v - 1.5) ** 2, "theta": [0.2, 0.0, float(v), 0.35]}))
    r = subprocess.run([sys.executable, str(REPO / "scripts" / "merge_profiles.py"), "--out", str(tmp_path)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    b = pd.read_csv(tmp_path / "profiles_full_bands.csv")
    assert b.set_index("param").loc["q", "band_lower"] == pytest.approx(0.5, abs=5e-3)


def test_model_runner_passes_stage_tolerances_into_network_config():
    """T61 / calibration.md 6: the runner adds the stage's rtol/atol to the config overrides; no model run needed."""
    import yaml
    from faa_emissions_analysis.model.network_config import load_network_config

    root = Path(__file__).resolve().parents[1]
    solver = yaml.safe_load((root / "configs" / "calibration.yaml").read_text())["solver"]
    base = load_network_config(root / "configs" / "crn_stage_a.yaml")
    assert (base.defaults.solver_rtol, base.defaults.solver_atol) == (1e-9, 1e-15)
    for stage, want in (("screening", (1e-7, 1e-12)), ("fit", (1e-7, 1e-12)), ("final", (1e-9, 1e-15))):
        r = ms.ModelRunner(pd.DataFrame(), workers=1, stage=stage, solver=solver, params=ParamSet.legacy())
        cfg = apply_overrides(base, r.effective_overrides({"r_p": 0.4}), 10)
        assert (cfg.defaults.solver_rtol, cfg.defaults.solver_atol) == want
        assert r.tolerance == {"stage": stage, "rtol": want[0], "atol": want[1]}
        assert cfg.defaults.recirculation_split["pilot_and_main"]["r_p"] == 0.4  # caller's overrides kept
    plain = ms.ModelRunner(pd.DataFrame(), workers=1, params=ParamSet.legacy())
    assert plain.tolerance is None and plain.effective_overrides({"r_p": 0.4}) == {"r_p": 0.4}


def test_sigma_model_zero_is_identical_and_positive_shrinks_residuals():
    from faa_emissions_analysis.calibration.targets import sigma_fit
    t = targets_toy()
    m = synthetic_model(t, [0.4, 0.1, 1.0, 0.8])
    m.loc[0, "EI_NOx_model"] = t.ei_nox_meas[0] * np.exp(10 * SIG["nox"])  # one clipped residual
    base = residual_table(m, t, SIG)
    zero = residual_table(m, t, sigma_fit(SIG, {"nox": 0.0, "co": 0.0}))
    assert j_value(zero) == j_value(base)  # exactly, not approx
    sf = sigma_fit(SIG, {"nox": 0.2, "co": 0.2})
    assert sf["nox"] == pytest.approx(np.sqrt(SIG["nox"] ** 2 + 0.04))
    big = residual_table(m, t, sf)
    for k in ("nox", "co"):
        fac = SIG[k] / np.sqrt(SIG[k] ** 2 + 0.04)
        np.testing.assert_allclose(big[f"r_{k}_raw"], base[f"r_{k}_raw"] * fac, rtol=1e-12)
    assert n_clipped(big) <= n_clipped(base) and n_clipped(base) >= 1
    assert j_value(big) < j_value(base)


def test_holdout_frac_inside_factor2_hand_count():
    from faa_emissions_analysis.calibration.report import holdout_table
    ratios = [1.5, 0.4, 2.5, 1.0]  # model/meas; factor 2 holds for 1.5 and 1.0 (0.4 < 0.5, 2.5 > 2)
    res = pd.DataFrame({"case": [0.0, 1.0, 2.0, 3.0], "config": 7.0, "ei_nox_meas": 10.0, "ei_co_meas": 5.0,
                        "EI_NOx_model": [10.0 * r for r in ratios], "EI_CO_model": [5.0 * r for r in ratios[::-1]]})
    for k in ("nox", "co"):
        res[f"r_{k}_raw"], res[f"clipped_{k}"] = 0.0, False
    ho = holdout_table(res, {"S": np.array([0.0, 1.0, 2.0, 3.0])}, SIG, sigma_fit={"nox": 0.3, "co": 0.4})
    row = ho[ho.config == "all"].iloc[0]
    assert row.frac_inside_factor2_nox == 0.5 and row.frac_inside_factor2_co == 0.5
    assert row.sigma_fit_nox == 0.3 and row.sigma_fit_co == 0.4
    assert row.frac_inside_nox == 0.25  # 2 sigma_ln band unchanged: |ln r| <= 0.2 -> only ratio 1.0


def test_d21_config_differs_in_six_keys_only():
    a, b = load_cal_config(), load_cal_config(Path(__file__).resolve().parents[1] / "configs" / "calibration_d21.yaml")
    assert a["sigma_model"] == {"nox": 0.0, "co": 0.0} and b["sigma_model"] == {"nox": 0.2, "co": 0.2}
    assert {k for k in set(a) | set(b) if a.get(k) != b.get(k)} == {"sigma_model", "free", "start", "loss", "cal_phi_min", "morris"} and set(b) - set(a) == {"loss", "cal_phi_min"}  # base config has no loss key = clip
    assert [p for p in a["free"] if p["name"] != "S1"] == [p for p in b["free"] if p["name"] != "S1"]
    assert next(p for p in b["free"] if p["name"] == "S1") == {"name": "S1", "low": -5.0e-3, "high": 2.0e-3}
    assert b["start"] == [0.353, -0.002, 2.289, 0.524]
    assert "loss" not in a and "cal_phi_min" not in a and b["cal_phi_min"] == 0.42 and b["loss"] == {"kind": "huber", "delta": 2.0, "r_fail": 4.0}


def _loss_toy():
    t = targets_toy()
    m = synthetic_model(t, [0.4, 0.1, 1.0, 0.8])
    m.loc[0, "EI_NOx_model"] = t.ei_nox_meas[0] * np.exp(10 * SIG["nox"])  # r = +10
    m.loc[1, "EI_CO_model"] = np.nan                                      # failed
    return t, m


def test_loss_clip_explicit_is_bit_identical_to_absent():
    t, m = _loss_toy()
    a, b = residual_table(m, t, SIG), residual_table(m, t, SIG, 4.0, {"kind": "clip"})
    for c in a.columns:
        np.testing.assert_array_equal(a[c].to_numpy(), b[c].to_numpy())
    assert j_value(a) == j_value(b) and n_clipped(a) == n_clipped(b)
    assert j_value(a) == float(np.mean((a.r_nox**2 + a.r_co**2) / 2.0))  # the pre-2c formula


def test_loss_huber_shape_and_bookkeeping():
    from faa_emissions_analysis.calibration.objective import huber_rho
    d = 2.0
    r = np.array([-3.0, -1.5, 0.0, 0.7, 1.9, 2.0])
    np.testing.assert_allclose(huber_rho(r, d)[1:5], r[1:5] ** 2, rtol=1e-15)  # quadratic inside delta
    np.testing.assert_allclose(huber_rho(np.array([3.0, 5.0]), d), [2 * d * 3 - d**2, 2 * d * 5 - d**2])  # linear outside
    h = 1e-6
    lo, hi = huber_rho(np.array([d - h, d + h]), d)
    assert lo == pytest.approx(d**2, abs=1e-5) and hi == pytest.approx(d**2, abs=1e-5)  # continuous
    sl_lo = (huber_rho(np.array([d]), d) - huber_rho(np.array([d - h]), d)) / h
    sl_hi = (huber_rho(np.array([d + h]), d) - huber_rho(np.array([d]), d)) / h
    assert sl_lo[0] == pytest.approx(2 * d, abs=1e-4) and sl_hi[0] == pytest.approx(2 * d, abs=1e-4)  # continuous derivative

    t, m = _loss_toy()
    loss = {"kind": "huber", "delta": d, "r_fail": 4.0}
    hub, clp = residual_table(m, t, SIG, 4.0, loss), residual_table(m, t, SIG)
    for k in ("nox", "co"):
        np.testing.assert_array_equal(hub[f"r_{k}"], hub[f"r_{k}_raw"])
        np.testing.assert_array_equal(hub[f"clipped_{k}"], (hub[f"r_{k}_raw"].abs() > d) | hub[f"failed_{k}"])
        inside = hub[f"r_{k}_raw"].abs() <= d
        np.testing.assert_array_equal(hub.loc[inside, f"rho_{k}"], clp.loc[inside, f"rho_{k}"])  # same as clip inside delta
    assert hub.r_nox_raw[0] == pytest.approx(10.0) and hub.rho_nox[0] == pytest.approx(2 * d * 10.0 - d**2)
    assert hub.failed_co[1] and hub.r_co_raw[1] == 4.0 and hub.clipped_co[1]
    assert j_value(hub) == float(np.mean((hub.rho_nox + hub.rho_co) / 2.0)) and j_value(hub) > j_value(clp)
    with pytest.raises(ValueError):
        residual_table(m, t, SIG, 4.0, {"kind": "l2"})


def test_restart_check_record_is_json_serialisable():
    """The restart record goes into fit.json via json.dumps(default=float); a numpy array there raised TypeError (D21 run)."""
    import json
    from faa_emissions_analysis.calibration.fit import Box, nelder_mead, restart_check
    box = Box(np.array([0.0, 0.0]), np.array([1.0, 1.0]))
    f = lambda th: float((th[0] - 0.3) ** 2 + (th[1] - 0.6) ** 2)
    best = nelder_mead(f, box, [0.5, 0.5], 1e-4, 1e-6, 200, 0.1, 20)
    rc = restart_check(f, box, best, {"xatol": 1e-4, "fatol": 1e-6, "restart_maxfev": 80, "restart_step": 0.05, "window": 20})
    json.dumps(rc, default=float)
    assert rc["agrees"] and isinstance(rc["theta"], list)


# ---- free-parameter set v2 (spec calibration.md 4b; task U9 / T81) ----

from faa_emissions_analysis.calibration.params import ParamSet  # noqa: E402
from faa_emissions_analysis.calibration.folds import run_fold  # noqa: E402
from faa_emissions_analysis.calibration.targets import Fold  # noqa: E402

U9_FREE = [{"name": "S0", "kind": "free", "low": 0.0, "high": 0.5}, {"name": "L_e", "kind": "free", "low": 0.1, "high": 2.0},
           {"name": "r_m", "kind": "override", "low": 0.0, "high": 0.3}, {"name": "flame_zone_fraction_of_window", "kind": "override", "low": 0.2, "high": 0.8}]


class _FakeModule:
    """Stands in for scripts/run_crn_cases.py: records run_many calls and returns a smooth synthetic model table."""

    def __init__(self):
        self.calls = []

    def run_many(self, case_ids, free, overrides, n_cells, workers, cases=None, config_path=None, pool=None):
        self.calls.append((list(case_ids), dict(free), dict(overrides), n_cells))
        x = np.array(list(free.values()) + [overrides.get("r_m", 0.0), overrides.get("flame_zone_fraction_of_window", 0.0)])
        f = float(np.sum((x - 0.3) ** 2))
        t = targets_toy()
        t = t[t.case.isin(case_ids)]
        return pd.DataFrame({"case": t.case, "EI_NOx_model": t.ei_nox_meas * np.exp(f), "EI_CO_model": t.ei_co_meas * np.exp(-f), "error": ""})


def _runner(monkeypatch, params=None, **kw):
    fake = _FakeModule()
    monkeypatch.setattr(ms, "runner_module", lambda: fake)
    return ms.ModelRunner(pd.DataFrame(), workers=1, params=params, **kw), fake


def test_paramset_four_network_parameters_gives_todays_calls(monkeypatch):
    cfg = {"free": [{"name": n, "low": 0.0, "high": 1.0} for n in ("S0", "S1", "q", "L_e")]}  # no kind, no fixed: a pre-4b config
    theta = [0.4, -0.002, 3.0, 0.5]
    new, fa = _runner(monkeypatch, ParamSet.from_config(cfg))
    new(theta, [1.0, 2.0], 10)
    old, fb = _runner(monkeypatch, ParamSet.legacy())  # the explicit legacy four-parameter mapping
    old(theta, [1.0, 2.0], 10)
    want = [([1.0, 2.0], {"S0": 0.4, "S1": -0.002, "q": 3.0, "L_e": 0.5}, {}, 10)]  # no overrides, as before U9
    assert fa.calls == fb.calls == want and list(fa.calls[0][1]) == ["S0", "S1", "q", "L_e"]


def test_paramset_u9_passes_overrides_and_fixed(monkeypatch):
    ps = ParamSet.from_config({"free": U9_FREE, "fixed": {"q": 3.0, "S1": -0.00172}})
    assert ps.names == ["S0", "L_e", "r_m", "flame_zone_fraction_of_window"]
    free4, ov = ps.split([0.4, 0.52, 0.05, 0.4])
    assert free4 == {"S0": 0.4, "S1": -0.00172, "q": 3.0, "L_e": 0.52} and list(free4) == ["S0", "S1", "q", "L_e"]
    assert ov == {"r_m": 0.05, "flame_zone_fraction_of_window": 0.4}
    r, fake = _runner(monkeypatch, ps, stage="fit", solver={"fit": {"rtol": 1e-7, "atol": 1e-12}})
    r([0.4, 0.52, 0.05, 0.4], [1.0], 10)
    assert fake.calls == [([1.0], free4, {**ov, "solver_rtol": 1e-7, "solver_atol": 1e-12}, 10)]
    assert ps.record()["fixed"] == {"q": 3.0, "S1": -0.00172} and [p["name"] for p in ps.record()["free"]] == ps.names


def test_paramset_validation_errors():
    with pytest.raises(ValueError, match="'q'"):
        ParamSet.from_config({"free": U9_FREE, "fixed": {"S1": 0.0}})  # q missing
    with pytest.raises(ValueError, match="'S1'"):
        ParamSet.from_config({"free": U9_FREE})  # no fixed block
    with pytest.raises(ValueError, match="both free and fixed"):
        ParamSet.from_config({"free": U9_FREE, "fixed": {"q": 1.0, "S1": 0.0, "S0": 0.2}})
    with pytest.raises(ValueError, match="not an accepted override"):
        ParamSet.from_config({"free": U9_FREE[:2] + [{"name": "bogus", "kind": "override", "low": 0, "high": 1}], "fixed": {"q": 1.0, "S1": 0.0}})
    cfg = load_cal_config(REPO / "configs" / "calibration_u9.yaml")
    ps = ParamSet.from_config(cfg)
    assert ps.names == ["S0", "L_e", "r_m", "flame_zone_fraction_of_window"] and len(cfg["start"]) == 4 and ps.fixed == {"q": 3.0, "S1": -0.00172}
    assert cfg["profiles"]["points"] == 9 and cfg["loss"]["kind"] == "huber" and cfg["cal_phi_min"] == 0.42


def test_folds_and_profiles_go_through_the_mapping(monkeypatch):
    """The fold refit, the conditional profile and the final-run call all reach the runner through the same mapping: every recorded call carries the overrides and the fixed values."""
    ps = ParamSet.from_config({"free": U9_FREE, "fixed": {"q": 3.0, "S1": -0.00172}})
    runner, fake = _runner(monkeypatch, ps)
    t = targets_toy()
    box = Box(ps.low, ps.high)
    fold = Fold("leave_out=toy", t.case.to_numpy()[:8], t.case.to_numpy()[8:])
    df = run_fold(fold, t, SIG, runner, box, [0.4, 0.52, 0.05, 0.4], {"xatol": 1e-3, "fatol": 1e-3, "maxfev": 8, "simplex_step": 0.1, "window": 20}, 10, 4.0, None, None, ps.names)
    assert "theta_r_m" in df.columns and "theta_flame_zone_fraction_of_window" in df.columns and "theta_q" not in df.columns
    obj = Objective(t, SIG, t.case.tolist(), runner, 10)
    prof = conditional_profile(obj, [0.4, 0.52, 0.05, 0.4], ps.names, box, 3)
    assert set(prof.param) == set(ps.names) and len(fake.calls) > 20
    runner([0.4, 0.52, 0.05, 0.4], t.case.tolist(), 20)  # final-run path: runner(theta, ids, cells)
    for _, free, ov, _n in fake.calls:
        assert free["q"] == 3.0 and free["S1"] == -0.00172 and set(ov) == {"r_m", "flame_zone_fraction_of_window"}
    assert fake.calls[-1][3] == 20


def test_runner_requires_explicit_paramset():
    with pytest.raises(ValueError, match="explicit ParamSet"):
        ms.ModelRunner(pd.DataFrame(), workers=1)


def test_paramset_rejects_bad_ranges_and_null_fixed():
    bad = [{"name": "S0", "low": 0.5, "high": 0.5}, {"name": "S1", "low": -1, "high": 1}, {"name": "L_e", "low": 0.1, "high": 2}]
    with pytest.raises(ValueError, match="low < high"):
        ParamSet.from_config({"free": bad, "fixed": {"q": 1.0}})
    with pytest.raises(ValueError, match="'q'"):
        ParamSet.from_config({"free": U9_FREE, "fixed": {"q": None, "S1": 0.0}})


class _Stop(Exception):
    pass


def _recording_runner(sink):
    class R:
        def __init__(self, *a, **kw):
            sink.append(kw.get("params"))
            raise _Stop
    return R


def test_scripts_build_the_runner_with_ctx_params(monkeypatch, tmp_path):
    """run_calibration, run_profiles and run_folds hand ctx.params (the u9 ParamSet) to ModelRunner."""
    import json

    monkeypatch.syspath_prepend(str(REPO / "scripts"))
    import run_calibration, run_folds, run_profiles  # noqa: E402

    u9 = str(REPO / "configs" / "calibration_u9.yaml")
    (tmp_path / "fit.json").write_text(json.dumps({"theta": dict(zip(["S0", "L_e", "r_m", "flame_zone_fraction_of_window"], [0.4, 0.5, 0.05, 0.4]))}))
    seen = []
    monkeypatch.setattr(ms, "ModelRunner", _recording_runner(seen))
    for mod, argv in ((run_calibration, ["--config", u9, "--out", str(tmp_path), "--stage", "fit"]),
                      (run_profiles, ["--config", u9, "--out", str(tmp_path), "--param", "r_m", "--point", "2"]),
                      (run_folds, ["--config", u9, "--out", str(tmp_path), "--fold", "leave_out=level:366"])):
        monkeypatch.setattr(sys, "argv", [mod.__name__] + argv)
        with pytest.raises(_Stop):
            mod.main()
    assert len(seen) == 3 and all(isinstance(ps, ParamSet) and ps.names == ["S0", "L_e", "r_m", "flame_zone_fraction_of_window"] and ps.fixed == {"q": 3.0, "S1": -0.00172} for ps in seen)


def test_fit_and_final_json_carry_free_and_fixed(monkeypatch, tmp_path):
    import json
    from types import SimpleNamespace

    from faa_emissions_analysis.calibration.context import make_context

    monkeypatch.syspath_prepend(str(REPO / "scripts"))
    import run_calibration  # noqa: E402

    ctx = make_context(str(REPO / "configs" / "calibration_u9.yaml"), str(tmp_path))
    ctx.cfg["fit"] = {**ctx.cfg["fit"], "maxfev": 6, "restart_maxfev": 4, "window": 3}

    def runner(theta, ids, cells):
        t = ctx.targets[ctx.targets.case.isin(ids)]
        f = float(np.sum((np.asarray(theta) - 0.3) ** 2))
        return pd.DataFrame({"case": t.case, "EI_NOx_model": t.ei_nox_meas * np.exp(0.1 * f), "EI_CO_model": t.ei_co_meas * np.exp(-0.1 * f), "error": ""})

    runner.tolerance = None
    a = SimpleNamespace(max_hours=1.0)
    run_calibration.stage_fit(ctx, runner, a)
    fit = json.loads((tmp_path / "fit.json").read_text())
    want_free = [dict(p) for p in ctx.params.free]
    assert fit["free"] == want_free and fit["fixed"] == {"q": 3.0, "S1": -0.00172} and list(fit["theta"]) == ctx.names
    run_calibration.stage_final(ctx, runner, a)
    fin = json.loads((tmp_path / "final_run.json").read_text())
    assert fin["free"] == want_free and fin["fixed"] == fit["fixed"]
    run_calibration.stage_readme(ctx, a)
    txt = (tmp_path / "README.md").read_text()
    assert "Identifiability" in txt and "- q: fixed at 3" in txt and "- r_m: fitted (override" in txt and "- a_pilot: [Guess]" in txt


def test_merge_profiles_handles_u9_names(tmp_path):
    import json

    names = ["S0", "L_e", "r_m", "flame_zone_fraction_of_window"]
    d = tmp_path / "profiles_full"
    d.mkdir()
    (tmp_path / "fit.json").write_text(json.dumps({"theta": dict(zip(names, [0.4, 0.5, 0.15, 0.5])), "J": 1.0, "n_cal": 20, "n_resid": 40}))
    for k, v in enumerate(np.linspace(0, 0.3, 7)):
        (d / f"r_m_{k}.json").write_text(json.dumps({"param": "r_m", "point": k, "value": float(v), "J": 1.0 + ((v - 0.15) / 0.1) ** 2, "theta": [0.4, 0.5, float(v), 0.5]}))
    r = subprocess.run([sys.executable, str(REPO / "scripts" / "merge_profiles.py"), "--out", str(tmp_path), "--config", str(REPO / "configs" / "calibration_u9.yaml")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert "theta_r_m" in pd.read_csv(tmp_path / "profiles_full.csv").columns
    assert pd.read_csv(tmp_path / "profiles_full_bands.csv").set_index("param").loc["r_m", "band_lower"] == pytest.approx(0.05, abs=5e-3)
