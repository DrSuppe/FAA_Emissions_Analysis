"""Per-case reduction driver tying the modules together (spec section 3). Not in the spec's file list: added
so that the script stays a thin CLI and the pipeline is testable."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from faa_emissions_analysis.reduction import balances as bal
from faa_emissions_analysis.reduction import emission_index as ei
from faa_emissions_analysis.reduction.flags import case_flags, snr_low_flags
from faa_emissions_analysis.reduction.fuel_props import far_stoich, get_fuel
from faa_emissions_analysis.reduction.groups import assign_line_test_groups
from faa_emissions_analysis.reduction.prn import find_prn, load_prn, sha256_file
from faa_emissions_analysis.reduction.water import rewet, water_check
from faa_emissions_analysis.reduction.windows import window_stats

INHG_PA = 3386.389
_MM = {"co": ei.LEGACY.m_co, "no": ei.LEGACY.m_no, "no2": ei.LEGACY.m_no2, "uhc": ei.LEGACY.m_ch4}


def _sheet(row, name):
    v = row.get(name, np.nan)
    return float(v) if v is not None and v == v else np.nan


def reduce_case(row: dict, prn: pd.DataFrame, prn_path: Path | None, cfg: dict, fuels: dict) -> dict:
    """Reduce one case row of cases.csv against its parsed day PRN."""
    f = get_fuel(fuels, str(row.get("fuel")), _sheet(row, "fuel_lhv_mj_kg"))
    k1, k2 = row["emissions_k1"], row["emissions_k2"]
    inverted = bool(k1 > k2)
    if inverted:  # reduce on the swapped window and flag it (ruling 12.2)
        k1, k2 = k2, k1
    out: dict = {"case": row["case"], "test_date": row["test_date"], "fuel": row["fuel"], "config": row["config"],
                 "prn_file": prn_path.name if prn_path else "", "emissions_k1": k1, "emissions_k2": k2,
                 "hc_used": f.hc, "lhv_used_mj_kg": f.lhv_mj_kg, "fuel_props_source": f.source, "lhv_source": f.lhv_source, "fuel_unmapped": f.unmapped}
    s = window_stats(prn, k1, k2)
    kmax = int(prn["nnnn"].max())
    s["n_spectra_present"] = s["n_window"]
    # computeEmissions.m: n_window = numel(k1:k2 clipped to 1..kmax), counting spectrum numbers that are absent
    s["n_window"] = int(max(0, min(k2, kmax) - max(k1, 1) + 1))
    out.update({k: v for k, v in s.items() if k.endswith(("_trend_rel", "_halfdiff_std")) or k in
                ("n_window", "n_spectra_present", "n_valid", "t_start", "t_end")})
    # condensed-water rule and legacy re-wetting (computeEmissions.m); per-day override on/off/auto from config
    wcfg = cfg["water"]
    day = str(wcfg.get("day_modes", {}).get(str(row["test_date"]), "auto")).lower()
    x_amb = cfg["ambient"]["co2_ppm"] * 1e-6
    xco2m, xh2om = s["co2_pct_mean"] / 100, s["h2o_pct_mean"] / 100
    exp_h2o, ratio, auto_cond = water_check(xco2m, xh2om, f.hc, x_amb, wcfg["ratio_limit"], wcfg["co2_min"])
    cond = True if day == "on" else False if day == "off" else auto_cond
    fac, xh_est = 1.0, np.nan
    if cond and str(wcfg["mode"]).lower() == "legacy":
        fac, xh_est, _, _ = rewet(xco2m, xh2om, f.hc, x_amb)
    out["h2o_expected_pct"], out["h2o_ratio_meas_expected"] = exp_h2o * 100, ratio
    out["water_condensing"], out["water_factor"], out["water_day_mode"] = bool(cond), fac, day
    col = {"co2_pct": "co2_pct_wet", "o2_pct": "o2_pct_wet", "co_ppm": "co_ppm_wet",
           "no_ppm": "no_ppm_wet", "no2_ppm": "no2_ppm_wet", "uhc_ppm": "uhc_ppm_wet"}
    for c, name in col.items():
        out[name] = fac * s.get(f"{c}_mean", np.nan)
        out[f"{name}_std"] = fac * s.get(f"{c}_std", np.nan)
    if fac != 1.0:
        out["h2o_pct_wet"], out["h2o_pct_wet_std"] = 100 * xh_est, 0.5 * out["co2_pct_wet_std"]
    else:
        out["h2o_pct_wet"], out["h2o_pct_wet_std"] = s.get("h2o_pct_mean", np.nan), s.get("h2o_pct_std", np.nan)
    for c in ("snr_2500", "bad_scans", "cell_t_c", "cell_p_atm"):
        out[f"{c}_mean"] = s.get(f"{c}_mean", np.nan)
    uhc, uhc_sd = out["uhc_ppm_wet"], out["uhc_ppm_wet_std"]
    out["nox_ppm_wet"] = out["no_ppm_wet"] + out["no2_ppm_wet"]
    out["nox_ppm_wet_std"] = float(np.hypot(out["no_ppm_wet_std"], out["no2_ppm_wet_std"]))
    x = {"co2": out["co2_pct_wet"] / 100, "co": out["co_ppm_wet"] * 1e-6, "uhc": uhc * 1e-6,
         "no": out["no_ppm_wet"] * 1e-6, "no2": out["no2_ppm_wet"] * 1e-6}
    sd = {"co": out["co_ppm_wet_std"] * 1e-6, "uhc": uhc_sd * 1e-6, "no": out["no_ppm_wet_std"] * 1e-6,
          "no2": out["no2_ppm_wet_std"] * 1e-6, "nox": out["nox_ppm_wet_std"] * 1e-6}
    p_amb = _sheet(row, "patm_inhg") * INHG_PA
    xw_amb = ei.humid_ambient_h2o(_sheet(row, "relhum_pct"), _sheet(row, "tamb_k"), p_amb)
    out["x_h2o_amb"] = xw_amb  # sensitivity only: the reported basis uses dry facility air (ruling 10.1)
    for k in ("ch4_ppm", "c2h6_ppm", "c2h4_ppm", "c2h2_ppm", "c3h6_ppm", "diesel_ppm", "ch2o_ppm", "n2o_ppm", "nh3_ppm"):
        out[f"{k}_mean"] = fac * s.get(f"{k}_mean", np.nan)
    out["mode"] = "pilot_only" if abs(_sheet(row, "mdot_fuel_main_kg_s")) < 1e-6 else "pilot_and_main"
    for tag, xw in (("legacy", 0.0), ("humid", xw_amb)):
        r = ei.emission_index_cb(x["co2"], x["co"], x["uhc"], x["no"], x["no2"], f.hc, f.lhv_mj_kg, x_amb, xw, stds=sd)
        sfx = "_humid" if tag == "humid" else ""
        for k in ("ei_co", "ei_no", "ei_no2", "ei_nox", "ei_uhc"):
            out[f"{k}_g_kg{sfx}"] = getattr(r, k)
            out[f"{k}_g_kg{sfx}_std"] = r.std.get(k, np.nan)
        out[f"eta_b_pct{sfx}"], out[f"z{sfx}"], out[f"p0{sfx}"], out[f"eif{sfx}"] = r.eta_b, r.z, r.p0, r.eif
    # metered basis
    m_fuel = sum(_sheet(row, k) for k in ("mdot_fuel_main_kg_s", "mdot_fuel_pilot_primary_kg_s", "mdot_fuel_pilot_secondary_kg_s"))
    m_film = _sheet(row, "mdot_film_kg_s") + _sheet(row, "mdot_film_down_kg_s")
    m_air = _sheet(row, "mdot_air_kg_s")
    rig = ei.Rig(m_air, m_fuel, m_film, xw_amb if str(cfg.get("air", {}).get("humid", False)).lower() == "true" else 0.0)  # project YAML loader keeps bools as strings
    met = ei.emission_index_metered({k: x[k] for k in _MM}, rig, f.hc, x["co2"], x["co"], x["uhc"], _MM)
    nox_met = (x["no"] + x["no2"]) * _MM["no2"] * ei.exhaust_moles(rig, f.hc, x["co2"], x["co"], x["uhc"]) / m_fuel * 1000.0
    for k, v in met.items():
        out[f"ei_{k}_g_kg_metered"] = v
    out["ei_nox_g_kg_metered"] = nox_met
    for k, cb in (("co", out["ei_co_g_kg"]), ("no", out["ei_no_g_kg"]), ("no2", out["ei_no2_g_kg"]),
                  ("nox", out["ei_nox_g_kg"]), ("uhc", out["ei_uhc_g_kg"])):
        out[f"ei_{k}_ratio_metered_cb"] = out[f"ei_{k}_g_kg_metered"] / cb if cb else np.nan
    # balances
    r_film = (m_film / ei.M_N2) / (m_air / ei.M_AIR)
    # beta with all exhaust carbon (CO2 + CO + UHC as C1, as the ARP carbon balance); CO2-only kept for F1 comparison
    out["beta_n2"] = bal.beta_n2(x["co2"] + x["co"] + x["uhc"], m_fuel, m_air, m_film, f.hc)
    out["beta_n2_co2only"] = bal.beta_n2(x["co2"], m_fuel, m_air, m_film, f.hc)
    fst = far_stoich(f.hc)
    out["far_metered"] = m_fuel / m_air
    out["far_cb"] = bal.far_carbon_balance(x["co2"], x["co"], x["uhc"], f.hc, r_film)
    out["phi_metered"] = out["far_metered"] / fst
    out["phi_cb"] = out["far_cb"] / fst
    out["phi_total_sheet"] = _sheet(row, "phi_total")
    out["phi_total_sheet_over_metered"] = out["phi_total_sheet"] / out["phi_metered"]
    out["window_inverted"] = inverted
    out["sheet_has_ei"] = bool(_sheet(row, "ei_co_g_kg") == _sheet(row, "ei_co_g_kg"))
    xo2 = out["o2_pct_wet"] / 100
    out["phi_o2_with_film"] = bal.phi_o2_balance(xo2, f.hc, r_film, fst)
    out["phi_o2_without_film"] = bal.phi_o2_balance(xo2, f.hc, 0.0, fst)
    # water + dry basis
    xh = out["h2o_pct_wet"] / 100
    wet = {"co2_pct": out["co2_pct_wet"], "o2_pct": out["o2_pct_wet"], "co_ppm": out["co_ppm_wet"],
           "no_ppm": out["no_ppm_wet"], "no2_ppm": out["no2_ppm_wet"], "nox_ppm": out["nox_ppm_wet"],
           "uhc_ppm": out["uhc_ppm_wet"]}
    for k, v in bal.dry_basis(wet, xh).items():
        out[f"{k}_dry"] = v
    out["carbon_balance_pct_sheet"] = _sheet(row, "carbon_balance_pct")
    out.update(case_flags(out, cfg))
    out["prn_sha256"] = sha256_file(prn_path) if prn_path else ""
    return out


def index_prns(prn_dir: Path, cache_dir: Path | None) -> dict:
    """{ISO date of the first data row: (path, parsed table)}; the internal date decides, file-name years can be wrong.
    Several files with one date: the largest wins (as processAll.m)."""
    out: dict = {}
    if not prn_dir.exists():
        return out
    for p in sorted(prn_dir.iterdir()):
        if p.suffix.lower() != ".prn":
            continue
        df = load_prn(p, cache_dir)
        ts = df["timestamp"].dropna()
        if ts.empty:
            continue
        day = ts.iloc[0].date().isoformat()
        if day not in out or p.stat().st_size > out[day][0].stat().st_size:
            out[day] = (p, df)
    return out


def reduce_cases(cases: pd.DataFrame, cfg: dict, fuels: dict, prn_dir: Path, cache_dir: Path | None) -> pd.DataFrame:
    """Reduce every FTIR case; cases whose PRN is not found are skipped (listed in ``attrs['missing']``)."""
    rows, missing = [], []
    index = index_prns(prn_dir, cache_dir)
    sel = cases[cases["emissions_k1"].notna() & cases["emissions_k2"].notna()]  # window present (ruling 12.2)
    for rec in sel.to_dict("records"):
        hit = index.get(str(rec["test_date"]))
        if hit is None:
            p0 = find_prn(prn_dir, str(rec["ftir_prn_file"]))
            hit = (p0, load_prn(p0, cache_dir)) if p0 is not None else None
        if hit is None:
            missing.append(rec["case"])
            continue
        rows.append(reduce_case(rec, hit[1], hit[0], cfg, fuels))
    out = pd.DataFrame(rows)
    out.attrs["missing"] = missing
    if out.empty:
        return out
    out["snr_low"] = snr_low_flags(out["snr_2500_mean"], cfg["flags"]["snr_percentile"])
    g = cfg["groups"]
    aux = sel.set_index("case")[["t_fuel_avg_k", "p4_pa", "p_venturi_up_pa"]]
    tmp = out[["case", "fuel", "config", "mode"]].assign(phi_total=out["phi_metered"]).join(aux, on="case")
    tmp = assign_line_test_groups(tmp, tuple(g["keys"]), g["phi_tol"], g["t_fuel_tol_k"], g["p4_tol_pa"], g["p_venturi_rel"])
    out["line_test_group"], out["line_test_candidate"] = tmp["line_test_group"].to_numpy(), tmp["line_test_candidate"].to_numpy()
    return out


def compare_pertest(red: pd.DataFrame, per: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """Compare this unit's (dry, legacy) columns with the kaysert PerTest frame via ``cfg['pertest_map']``.

    Numeric pairs: max relative error vs ``validation.pertest_rel_tol``; pairs listed in ``pertest_equal``
    (flags, strings, integers): number of mismatches. Key: PerTest ``caseNo`` = ``case``.
    """
    per = per.set_index(cfg["pertest_key"])
    mine = red.set_index("case")
    idx = mine.index.intersection(per.index)
    rows = []
    for pcol, ocol in cfg["pertest_map"].items():
        if pcol not in per.columns or ocol not in mine.columns:
            continue
        a, b = mine.loc[idx, ocol], per.loc[idx, pcol]
        if pcol in cfg.get("pertest_equal", []):
            an, bn_ = pd.to_numeric(a, errors="coerce"), pd.to_numeric(b, errors="coerce")
            if an.notna().all() and bn_.notna().all():
                bad = an.astype(float) != bn_.astype(float)
            else:
                bad = a.astype(str).str.lower() != b.astype(str).str.lower()
            rows.append({"reference": "PerTest", "column": ocol, "n": len(idx), "max_rel_err": float(bad.sum()),
                         "worst_case": bad.idxmax() if bad.any() else "", "tolerance": 0.0})
            continue
        bn = pd.to_numeric(b, errors="coerce")
        ok = a.notna() & bn.notna()
        if not ok.any():
            continue
        denom = bn[ok].abs().where(bn[ok] != 0, 1.0)
        err = (a[ok] - bn[ok]).abs() / denom
        rows.append({"reference": "PerTest", "column": ocol, "n": int(ok.sum()), "max_rel_err": float(err.max()),
                     "worst_case": err.idxmax(), "tolerance": cfg["validation"]["pertest_rel_tol"]})
    return pd.DataFrame(rows)
