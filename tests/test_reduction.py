from __future__ import annotations

import shutil
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from faa_emissions_analysis.reduction import balances as bal
from faa_emissions_analysis.reduction import emission_index as ei
from faa_emissions_analysis.reduction.fuel_props import far_stoich, get_fuel, load_fuels
from faa_emissions_analysis.reduction.groups import assign_line_test_groups
from faa_emissions_analysis.reduction.pipeline import reduce_cases
from faa_emissions_analysis.reduction.prn import canonical_channel, parse_prn
from faa_emissions_analysis.reduction.water import water_check
from faa_emissions_analysis.reduction.windows import window_stats

ROOT = Path(__file__).resolve().parents[1]
HC = 1.8995216248761346

CHANNELS = [  # (header, default value)
    ("CO2% 191C", 3.0), ("CO ppm 191C (1of2)", 50.0), ("H2O% 191C", 2.8), ("O2 (%)", 15.0), ("NO 191C", 40.0),
    ("NO2 Low 191C (1of2)", 4.0), ("CH4 191C", 2.0), ("Ethane 191C", 1.0), ("Ethylene 191C", 0.5),
    ("Acetylene 191c", 0.1), ("Propylene 191C", 0.2), ("Diesel 191c", 0.3), ("Formaldehyde 191c", 0.4),
    ("N2O 191C", 0.5), ("NH3 191C", 0.1), ("Temp (C)", 191.0), ("Pressure (Atm)", 0.95), ("SNR 2500", 900.0),
    ("Bad Scan counter", 0.0),
]


def write_prn(path: Path, nnnn: list[int], overrides: dict | None = None) -> None:
    """Synthetic PRN with the real layout: tab-separated, label, Date, Time, then value/average/stdev per channel."""
    head = ["Spectrum", "Date", "Time"]
    for name, _ in CHANNELS:
        head += [name, f"{name} average", f"{name} stdev"]
    lines = ["\t".join(head)]
    for i, n in enumerate(nnnn):
        sec = i * 2
        row = [f"20201113_{n:04d}.LAB", "11/13/2020", f"10:{sec // 60:02d}:{sec % 60:02d}.000"]
        for name, v in CHANNELS:
            v = (overrides or {}).get(name, v)
            val = v(i) if callable(v) else v
            row += [f"{val:.6f}", f"{val:.6f}", "0.1"]
        lines.append("\t".join(row))
    path.write_text("\n".join(lines) + "\n")


# ---------------------------------------------------------------- parser and windows
def test_parser_duplicate_and_missing_nnnn(tmp_path: Path) -> None:
    nn = [1, 2, 3, 3, 5, 6, 0]  # 3 duplicated (second value differs), 4 skipped, 0 discarded
    write_prn(tmp_path / "a.PRN", nn, {"CO2% 191C": lambda i: 3.0 + i})
    df = parse_prn(tmp_path / "a.PRN")
    assert list(df["nnnn"]) == [1, 2, 3, 5, 6]
    assert df.loc[df.nnnn == 3, "co2_pct"].iloc[0] == 5.0  # first occurrence (row index 2) kept, not row 3
    assert {"co2_pct", "co_ppm", "no2_ppm", "c2h6_ppm", "diesel_ppm", "ch2o_ppm", "snr_2500", "bad_scans",
            "cell_t_c", "cell_p_atm"} <= set(df.columns)
    assert not any("average" in c or "stdev" in c for c in df.columns)
    assert df["timestamp"].iloc[0].year == 2020
    s = window_stats(df, 2, 5)  # NNNN window, not row window: 2, 3, 5
    assert s["n_window"] == 3 and s["n_valid"] == 3
    assert s["co2_pct_mean"] == pytest.approx(np.mean([4.0, 5.0, 7.0]))
    assert s["co2_pct_std"] == pytest.approx(np.std([4.0, 5.0, 7.0], ddof=1))


def test_channel_names() -> None:
    assert canonical_channel("NO 191C") == "no_ppm"
    assert canonical_channel("NO2 Low 191C (1of2)") == "no2_ppm"
    assert canonical_channel("NO2 High 191C") == "no2_high_ppm"
    assert canonical_channel("CO2% 191C average") is None
    assert canonical_channel("CO ppm 191C (2of2)") == "co_ppm_2of2"


# ---------------------------------------------------------------- emission index
def test_eif_against_literal_matlab_formula() -> None:
    x_co2, x_co, x_uhc, x_no, x_no2 = 0.0300, 100e-6, 10e-6, 40e-6, 5e-6
    xa, xw = 412e-6, 0.01
    # literal evaluation, constants spelled out (legacy MATLAB values)
    Z = (2 - x_co - (2 - 4 / 2) * x_uhc + x_no2) / (x_co2 + x_co + x_uhc)
    P0 = (2 * Z - HC) / (4 * (1 + xw - xa * Z / 2))
    EIf = 1e-6 / (x_co2 + x_co + x_uhc) * 1000 / (12.0107 + HC * 1.00797) * (1 + xa * P0)
    r = ei.emission_index_cb(x_co2, x_co, x_uhc, x_no, x_no2, HC, 43.18, xa, xw)
    assert r.z == pytest.approx(Z, rel=1e-13) and r.p0 == pytest.approx(P0, rel=1e-13)
    assert r.eif == pytest.approx(EIf, rel=1e-13)
    assert r.ei_co == pytest.approx(100 * 28.01 * EIf, rel=1e-13)
    assert r.ei_no == pytest.approx(40 * 30.006 * EIf, rel=1e-13)
    assert r.ei_nox == pytest.approx(45 * 46.0055 * EIf, rel=1e-13)
    assert r.ei_uhc == pytest.approx(10 * 16.04 * EIf, rel=1e-13)
    assert r.eta_b == pytest.approx((1 - 10.109 * r.ei_co / (1000 * 43.18) - r.ei_uhc / 1000) * 100, rel=1e-13)
    assert ei.uhc_fid_equivalent({"ch4_ppm": 1, "c2h6_ppm": 1, "c2h4_ppm": 1, "c2h2_ppm": 1, "c3h6_ppm": 1,
                                  "diesel_ppm": 1}) == pytest.approx(1.1 + 2.0 + 1.9 + 2.4 + 2.85 + 1.35)


def test_humid_ambient_water() -> None:
    xw = ei.humid_ambient_h2o(50.0, 293.15, 101325.0)  # 20 C, 50 % RH: es ~ 23.3 hPa -> ~1.15 %
    assert 0.0112 < xw < 0.0118


def test_std_legacy_convention() -> None:
    r = ei.emission_index_cb(0.03, 1e-4, 1e-5, 4e-5, 5e-6, HC, 43.18, stds={"co": 1e-5, "nox": 2e-6})
    assert r.std["ei_co"] == pytest.approx(10 * 28.01 * r.eif, rel=1e-13)
    assert r.std["ei_nox"] == pytest.approx(2 * 46.0055 * r.eif, rel=1e-13)


def test_rewet_matches_matlab_fixed_point() -> None:
    from faa_emissions_analysis.reduction.water import rewet
    fac, xh, xc, n = rewet(0.035, 0.003, HC)
    assert xc == pytest.approx(fac * 0.035, rel=1e-14) and n > 1
    assert xh == pytest.approx((xc - 412e-6) / 2 * HC, rel=1e-9)  # converged: eq (1) holds at the fixed point
    assert 0.9 < fac < 1.0


# ---------------------------------------------------------------- synthetic fully mixed sample
def mixed_sample(rig: ei.Rig, hc: float, no_ppm: float = 50.0, dilution_n2: float = 0.0) -> dict:
    """Complete-combustion, dry-air (x_H2O,amb = 0) mole fractions for the metered flows, plus extra N2 [kmol/s]."""
    n_c = rig.mdot_fuel / (ei.LEGACY.m_c + hc * ei.LEGACY.m_h)
    n_h2o = hc * n_c / 2
    n_air = rig.mdot_air / ei.M_AIR
    n_o2 = ei.X_O2_AIR * n_air - n_c - hc * n_c / 4
    n_n2 = (1 - ei.X_O2_AIR) * n_air + rig.mdot_film / ei.M_N2 + dilution_n2
    tot = n_c + n_h2o + n_o2 + n_n2
    return {"co2": n_c / tot, "h2o": n_h2o / tot, "o2": n_o2 / tot, "no": no_ppm * 1e-6 * 1.0, "tot": tot}


RIG = ei.Rig(mdot_air=0.40, mdot_fuel=0.0057, mdot_film=0.186, x_h2o_amb=0.0)


def test_dilution_invariance_and_metered_scaling() -> None:
    base = mixed_sample(RIG, HC)
    extra = 0.5 * base["tot"]
    dil = mixed_sample(RIG, HC, dilution_n2=extra)  # same species moles, 50 % more N2 in the sample
    f = base["tot"] / dil["tot"]
    kw = dict(hc=HC, lhv=43.18, x_co2_amb=0.0, x_h2o_amb=0.0)
    a = ei.emission_index_cb(base["co2"], 0, 0, 50e-6, 0, **kw)
    # dilute every species fraction (including the NO tracer) by the same factor
    b = ei.emission_index_cb(dil["co2"], 0, 0, 50e-6 * f, 0, **kw)
    assert b.ei_no == pytest.approx(a.ei_no, rel=1e-12)
    mm = {"no": 30.006}
    ma = ei.emission_index_metered({"no": 50e-6}, RIG, HC, base["co2"], 0, 0, mm)["no"]
    mb = ei.emission_index_metered({"no": 50e-6 * f}, RIG, HC, dil["co2"], 0, 0, mm)["no"]
    # metered basis keeps the metered N_exh, so it scales with the diluted fraction x_NO: factor f
    assert mb == pytest.approx(ma * f, rel=1e-12)


def test_metered_equals_cb_for_fully_mixed_sample() -> None:
    s = mixed_sample(RIG, HC)
    cb = ei.emission_index_cb(s["co2"], 0, 0, 50e-6, 0, HC, 43.18, 0.0, 0.0)
    met = ei.emission_index_metered({"no": 50e-6}, RIG, HC, s["co2"], 0, 0, {"no": 30.006})["no"]
    assert met / cb.ei_no == pytest.approx(1.0, abs=1e-10)


def test_balances_close_on_fully_mixed_sample() -> None:
    s = mixed_sample(RIG, HC)
    far = RIG.mdot_fuel / RIG.mdot_air
    r_film = (RIG.mdot_film / ei.M_N2) / (RIG.mdot_air / ei.M_AIR)
    assert bal.far_carbon_balance(s["co2"], 0, 0, HC, r_film) == pytest.approx(far, rel=1e-10)
    fst = far_stoich(HC)
    assert bal.phi_o2_balance(s["o2"], HC, r_film, fst) == pytest.approx(far / fst, rel=1e-10)
    assert bal.phi_o2_balance(s["o2"], HC, 0.0, fst) != pytest.approx(far / fst, rel=1e-3)  # air-only formula is off
    # beta uses the film_balance_check constants (12.011 / 1.008), hence close to but not exactly 1
    n_c = RIG.mdot_fuel / (12.011 + HC * 1.008)
    tot = n_c + HC * n_c / 2 + (ei.X_O2_AIR * RIG.mdot_air / ei.M_AIR - n_c - HC * n_c / 4) \
        + (1 - ei.X_O2_AIR) * RIG.mdot_air / ei.M_AIR + RIG.mdot_film / ei.M_N2
    assert bal.beta_n2(n_c / tot, RIG.mdot_fuel, RIG.mdot_air, RIG.mdot_film, HC) == pytest.approx(1.0, rel=1e-12)


def test_dry_wet_round_trip() -> None:
    wet = {"co2_pct": 3.0, "co_ppm": 50.0, "no_ppm": 40.0}
    xh = 0.028
    dry = bal.dry_basis(wet, xh)
    for k, v in wet.items():
        assert dry[k] * (1 - xh) == pytest.approx(v, rel=1e-14)


# ---------------------------------------------------------------- water rule
def test_water_rule_flag_on_and_off() -> None:
    exp, ratio, flag = water_check(0.03, 0.017, HC)  # expected ~ 0.95*(0.03-0.000412) = 2.8 %: measured 1.7 %
    assert exp == pytest.approx(HC / 2 * (0.03 - 412e-6))
    assert ratio > 0.25 and not flag
    _, ratio, flag = water_check(0.045, 0.005, HC)  # ~12 % of expected: condensing
    assert ratio < 0.25 and flag
    _, _, flag = water_check(0.004, 0.0001, HC)  # CO2 below 0.5 %: rule not applied
    assert not flag
    _, _, flag = water_check(0.045, 0.005, HC, ratio_limit=0.0)  # rule effectively off
    assert not flag


# ---------------------------------------------------------------- groups
def test_group_assignment_toy_table() -> None:
    df = pd.DataFrame({
        "fuel": ["Jet A", "Jet A", "Jet A", "HEFA"], "config": [1, 1, 1, 1],
        "phi_total": [0.40, 0.405, 0.60, 0.40], "t_fuel_avg_k": [300.0, 305.0, 300.0, 300.0],
        "p4_pa": [4.0e5, 4.1e5, 4.0e5, 4.0e5], "p_venturi_up_pa": [1.0e5, 1.2e5, 1.0e5, 1.0e5],
    })
    out = assign_line_test_groups(df)
    assert list(out["line_test_group"]) == [1, 1, -1, -1]
    assert list(out["line_test_candidate"]) == [True, True, False, False]
    df.loc[1, "p_venturi_up_pa"] = 1.03e5  # within 5 %
    assert not assign_line_test_groups(df)["line_test_candidate"].any()


# ---------------------------------------------------------------- fuels and pipeline
def test_fuels_yaml() -> None:
    fuels = load_fuels(ROOT / "configs" / "fuels.yaml")
    jet = get_fuel(fuels, "Jet A")
    assert jet.hc == pytest.approx(1.899522, abs=1e-6) and jet.lhv_mj_kg == 43.18 and not jet.unmapped
    hefa = get_fuel(fuels, "HEFA", sheet_lhv=44.1)
    assert hefa.lhv_mj_kg == 44.1 and hefa.lhv_source == "sheet"
    un = get_fuel(fuels, "UNMAPPED")
    assert un.unmapped and un.hc == pytest.approx(jet.hc)


def _toy_cases() -> pd.DataFrame:
    s = mixed_sample(RIG, HC)
    base = {
        "case": 1, "test_date": "2020-11-13", "fuel": "Jet A", "config": 1.0, "has_ftir": True, "ftir_prn_file": "20201113",
        "emissions_k1": 2, "emissions_k2": 9, "patm_inhg": 30.0, "tamb_k": 293.15, "relhum_pct": 40.0,
        "fuel_lhv_mj_kg": 43.18, "mdot_air_kg_s": RIG.mdot_air, "mdot_fuel_main_kg_s": RIG.mdot_fuel,
        "mdot_fuel_pilot_primary_kg_s": 0.0, "mdot_fuel_pilot_secondary_kg_s": 0.0, "mdot_film_kg_s": 0.12,
        "mdot_film_down_kg_s": RIG.mdot_film - 0.12, "phi_total": 0.4, "t_fuel_avg_k": 300.0, "p4_pa": 4e5,
        "p_venturi_up_pa": 1e5, "carbon_balance_pct": 100.0,
    }
    assert s["co2"] > 0
    return pd.DataFrame([base, {**base, "case": 2, "emissions_k1": 12, "emissions_k2": 18}])


def _cfg() -> dict:
    from faa_emissions_analysis._yaml import load_yaml
    return load_yaml(ROOT / "configs" / "reduction.yaml")


def test_pipeline_end_to_end_deterministic_and_cache_neutral(tmp_path: Path) -> None:
    s = mixed_sample(RIG, HC)
    nn = list(range(1, 11)) + [10] + list(range(12, 20))  # duplicate 10, skipped 11
    write_prn(tmp_path / "20201113.PRN", nn, {"CO2% 191C": s["co2"] * 100, "O2 (%)": s["o2"] * 100,
                                              "H2O% 191C": s["h2o"] * 100})
    cases, cfg = _toy_cases(), _cfg()
    fuels = load_fuels(ROOT / "configs" / "fuels.yaml")
    cache = tmp_path / "cache"
    a = reduce_cases(cases, cfg, fuels, tmp_path, cache)
    b = reduce_cases(cases, cfg, fuels, tmp_path, cache)  # from cache
    shutil.rmtree(cache)
    c = reduce_cases(cases, cfg, fuels, tmp_path, cache)  # cache cleared
    pd.testing.assert_frame_equal(a, b)
    pd.testing.assert_frame_equal(a, c)
    assert a.to_csv(index=False) == c.to_csv(index=False)
    assert len(a) == 2 and a["n_window"].tolist() == [8, 7]
    r = a.iloc[0]
    assert r["beta_n2_co2only"] == pytest.approx(1.0, abs=2e-3)
    assert r["beta_n2"] == pytest.approx(1.0, abs=2e-2)  # PRN carries 50 ppm CO + UHC the mixed sample does not  # film_balance_check constants differ in the 4th digit
    assert r["phi_cb"] == pytest.approx(r["phi_metered"], rel=5e-3)  # 3 % of flow is CO2 here; small residual from 412 ppm etc.
    assert not r["water_condensing"] and not r["fuel_unmapped"]
    assert r["co2_pct_dry"] * (1 - r["h2o_pct_wet"] / 100) == pytest.approx(r["co2_pct_wet"], rel=1e-12)
    assert a.attrs["missing"] == []
    assert (a["line_test_group"] == 1).all()
    # raw/other cases: missing PRN is reported, not fatal
    miss = reduce_cases(cases.assign(ftir_prn_file="19990101", test_date="1999-01-01"), cfg, fuels, tmp_path, None)
    assert miss.empty and miss.attrs["missing"] == [1, 2]


def test_reported_basis_dry_and_humid_is_sensitivity(tmp_path: Path) -> None:
    sm = mixed_sample(RIG, HC)
    write_prn(tmp_path / "20201113.PRN", list(range(1, 20)), {"CO2% 191C": sm["co2"] * 100})
    cfg = _cfg()
    out = reduce_cases(_toy_cases(), cfg, load_fuels(ROOT / "configs" / "fuels.yaml"), tmp_path, None)
    assert str(cfg["air"]["humid"]).lower() == "false"
    r = out.iloc[0]
    assert r["p0"] != r["p0_humid"] and r["ei_nox_g_kg"] != r["ei_nox_g_kg_humid"]
    legacy = ei.emission_index_cb(r["co2_pct_wet"] / 100, r["co_ppm_wet"] * 1e-6, r["uhc_ppm_wet"] * 1e-6,
                                  r["no_ppm_wet"] * 1e-6, r["no2_ppm_wet"] * 1e-6, HC, 43.18, 412e-6, 0.0)
    assert r["ei_nox_g_kg"] == pytest.approx(legacy.ei_nox, rel=1e-12)
    assert set(out["mode"]) == {"pilot_and_main"}


def test_pertest_mapping_synthetic_frame(tmp_path: Path) -> None:
    from faa_emissions_analysis.reduction.pipeline import compare_pertest
    sm = mixed_sample(RIG, HC)
    write_prn(tmp_path / "20201113.PRN", list(range(1, 20)), {"CO2% 191C": sm["co2"] * 100})
    cfg = _cfg()
    red = reduce_cases(_toy_cases(), cfg, load_fuels(ROOT / "configs" / "fuels.yaml"), tmp_path, None)
    per = pd.DataFrame({"caseNo": red["case"], "CO2_pct": red["co2_pct_wet"] * (1 + 1e-9), "EI_NOx": red["ei_nox_g_kg"],
                        "etaB_pct": red["eta_b_pct"], "Z": red["z"], "waterCondensing": red["water_condensing"],
                        "Fuel": red["fuel"], "k1": red["emissions_k1"]})
    res = compare_pertest(red, per, cfg).set_index("column")
    assert res.loc["co2_pct_wet", "max_rel_err"] < 1e-6 and res.loc["ei_nox_g_kg", "max_rel_err"] == 0
    assert res.loc["water_condensing", "max_rel_err"] == 0 and "p0" not in res.index
    per.loc[0, "EI_NOx"] *= 1.01
    assert compare_pertest(red, per, cfg).set_index("column").loc["ei_nox_g_kg", "max_rel_err"] > 1e-3
    assert set(cfg["pertest_map"].values()) <= set(red.columns)


def test_groups_split_by_mode() -> None:
    df = pd.DataFrame({"fuel": ["Jet A"] * 2, "config": [1, 1], "mode": ["pilot_only", "pilot_and_main"],
                       "phi_total": [0.4, 0.4], "t_fuel_avg_k": [300.0] * 2, "p4_pa": [4e5] * 2,
                       "p_venturi_up_pa": [1e5, 1.2e5]})
    assert (assign_line_test_groups(df, ("fuel", "config", "mode"))["line_test_group"] == -1).all()


def test_inverted_window_phi_metered_and_selection(tmp_path: Path) -> None:
    sm = mixed_sample(RIG, HC)
    write_prn(tmp_path / "20201113.PRN", list(range(1, 20)), {"CO2% 191C": sm["co2"] * 100})
    cases, cfg = _toy_cases(), _cfg()
    cases.loc[1, ["emissions_k1", "emissions_k2"]] = [18, 12]  # inverted
    cases["has_ftir"] = False  # selection is by window present, not has_ftir (ruling 12.2)
    cases["ei_co_g_kg"] = [5.0, np.nan]
    out = reduce_cases(cases, cfg, load_fuels(ROOT / "configs" / "fuels.yaml"), tmp_path, None)
    assert len(out) == 2
    assert out["window_inverted"].tolist() == [False, True] and out["sheet_has_ei"].tolist() == [True, False]
    assert out.loc[1, "emissions_k1"] == 12 and out.loc[1, "n_window"] == 7
    r = out.iloc[0]
    assert r["phi_metered"] == pytest.approx(RIG.mdot_fuel / RIG.mdot_air / far_stoich(HC), rel=1e-14)
    assert r["phi_total_sheet_over_metered"] == pytest.approx(0.4 / r["phi_metered"], rel=1e-14)
