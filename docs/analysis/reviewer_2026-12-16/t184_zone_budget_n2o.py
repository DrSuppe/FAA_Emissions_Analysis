"""T184 (B): per-zone NO *and N2O* budget, with the N-fixation pathway split, for the baseline, the two-mode r_m-held fit,
its phi_D 0.9 / 0.85 sensitivity, and the sensible-heat-only variant. Copy of docs/analysis/reviewer_2026-12-15/
zone_budget_runs.py (original untouched); additions: VARIANTS (config edits per variant), per-element N2O flows and the
net N2O production per reaction group (formation via N2+O+M, NHi+NOx, NCO/CN/NCN+NOx; consumption via H, O, OH, other),
an NNH fixation group (empty for this mechanism: no NNH species), N2O at the sampling plane, and a light mode
(run_case only) used by t184_sensible_runs.py.

--- original docstring ---
Per-zone NO budget of the Stage B and E1 networks at their fitted theta (reviewer response WP7).

Adapts scripts/zone_no_budget.py (written for Stage A) to Stage B: theta -> FreeParameters via the s_level mapping
(S0 = S_366, S1 = (S_589 - S_366)/223 K, q = 2.0 fixed), r_m as a config override, 10 cells, fit tolerances
(rtol 1e-7, atol 1e-12) exactly as docs/analysis/e1_lowS_verifier_2026-12-13/runs.py.
Nothing in src/ is modified: build_network and _cell_steady are wrapped in the worker process to keep the solved
reactors and full species vectors.

NO formed per element = NO molar flow out - NO molar flow in (kmol/s); shares are of the NO molar flow at the
sampling plane. Pathways = net N2 fixation per initiation route (2 x net N2 consumption rate x V), at the element state:
thermal (N + NO <=> N2 + O), prompt (CH/CH2/C/NCN/CN/H2CN + N2 routes), N2O (all reactions linking N2 and N2O),
sink (NO/NHi/NCO/CN -> N2 reburn steps, negative = N returned to N2). NNH is absent from the mechanism.

    PYTHONPATH=src OMP_NUM_THREADS=1 .venv/bin/python docs/analysis/reviewer_2026-12-16/t184_zone_budget_n2o.py
"""
from __future__ import annotations

import json
import multiprocessing as mp
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
sys.path.insert(0, str(REPO / "src"))
OUT = Path(__file__).parent
CASES = (244.0, 237.0, 245.0)  # Jet A config 3 phi ~0.47 at 363/478/588 K (same three budget cases as 2026-12-15)
FIT_B = REPO / "data/processed/calibration/2026-12-11_stageb/fit.json"
FIT_E1 = REPO / "data/processed/calibration/2026-12-14_stageb_e1_rmfix/fit.json"
R_M_STAGEB = 0.08186438  # Stage B theta* r_m; the rmfix config holds the same value (D37)


def variants():
    """tag -> (network config, theta dict, phi_d override or None). theta keys: S_366, S_589, L_e, r_m (optional), kappa_d."""
    tb = dict(json.load(open(FIT_B))["theta"])
    te = dict(json.load(open(FIT_E1))["theta"])
    sens = dict(tb, S_589=tb["S_366"], kappa_d=0.0)  # sensible heat only: S frozen at S_366, no bin D
    return {
        "StageB": ("crn_stage_b.yaml", tb, None),
        "E1rmfix": ("crn_stage_b_lowfloor_rmfix.yaml", te, None),
        "E1rmfix_phiD0.90": ("crn_stage_b_lowfloor_rmfix.yaml", te, 0.90),
        "E1rmfix_phiD0.85": ("crn_stage_b_lowfloor_rmfix.yaml", te, 0.85),
        "SensibleOnly": ("crn_stage_b.yaml", sens, None),
    }


N2O_GROUPS = ("N2+O+M", "NHi+NOx", "NCO/CN+NOx", "H+N2O", "O+N2O", "OH+N2O", "other")


def n2o_group(rx):
    sp = set(rx.reactants) | set(rx.products)
    if sp == {"N2O", "N2", "O"}:
        return "N2+O+M"
    if sp & {"NH", "NH2", "HNO"}:
        return "NHi+NOx"
    if sp & {"NCO", "CN", "NCN"}:
        return "NCO/CN+NOx"
    if "H" in rx.reactants and "N2O" in rx.reactants:
        return "H+N2O"
    if "O" in rx.reactants and "N2O" in rx.reactants:
        return "O+N2O"
    if "OH" in rx.reactants and "N2O" in rx.reactants:
        return "OH+N2O"
    return "other"
PROMPT_PARTNERS = {"CH", "CH2", "C", "NCN", "CN", "H2CN", "HNCN"}


def classify(gas):
    groups = {"thermal": [], "prompt": [], "N2O": [], "NNH": [], "sink": []}
    for i, rx in enumerate(gas.reactions()):
        d = rx.products.get("N2", 0.0) - rx.reactants.get("N2", 0.0)  # N2 produced per forward event
        if d == 0:
            continue
        sp = set(rx.reactants) | set(rx.products)
        if sp == {"N", "NO", "N2", "O"}:
            groups["thermal"].append((i, d))
        elif "NNH" in sp:
            groups["NNH"].append((i, d))
        elif "N2O" in sp:
            groups["N2O"].append((i, d))
        elif sp & PROMPT_PARTNERS and ({"CH", "CH2", "C", "NCN"} & sp or {"H2CN", "N"} <= sp or {"CN", "N"} <= sp):
            groups["prompt"].append((i, d))
        else:
            groups["sink"].append((i, d))
    return groups


def worker(job):
    from faa_emissions_analysis.calibration.overrides import apply_overrides
    import faa_emissions_analysis.model.network as nm
    from faa_emissions_analysis.model.case_inputs import build_case_inputs
    from faa_emissions_analysis.model.network_config import load_network_config
    from faa_emissions_analysis.model.network_types import FreeParameters

    import dataclasses

    tag, case, netcfg, th, phi_d, light = job[:6]
    t_over = job[6] if len(job) > 6 else None  # counterfactual fuel temperature [K] for all three circuits (A paired runs)
    ov = {"solver_rtol": 1e-7, "solver_atol": 1e-12}
    if "r_m" in th:
        ov["r_m"] = th["r_m"]
    cfg = apply_overrides(load_network_config(REPO / "configs" / netcfg), ov, 10)
    if phi_d is not None:
        cfg = dataclasses.replace(cfg, defaults=dataclasses.replace(
            cfg.defaults, stoich_main={**dict(cfg.defaults.stoich_main), "phi_d": float(phi_d)}))
    df = pd.read_csv(REPO / "data/processed/cases.csv")
    row = df[df.case.astype(float) == case].iloc[0].to_dict()
    if t_over is not None:
        for c_ in ("t_fuel_main_k", "t_fuel_pilot_primary_k", "t_fuel_pilot_secondary_k"):
            row[c_] = float(t_over)
    ci = build_case_inputs(row, cfg)
    params = FreeParameters(S0=th["S_366"], S1=(th["S_589"] - th["S_366"]) / 223.0, q=2.0, L_e=th["L_e"],
                            kappa_d=th.get("kappa_d", 0.0))
    cap = {"reg": None, "cells": []}
    ob, oc = nm.build_network, nm._cell_steady

    def build(*a, **k):
        net, reg = ob(*a, **k)
        cap["reg"] = reg
        return net, reg

    def cell(*a, **k):
        ret = oc(*a, **k)
        cap["cells"].append((a[3], ret))
        return ret

    t0 = time.perf_counter()
    if light:
        res = nm.run_case(ci, cfg, params)
        X = res.sampling_plane.X
        return None, dict(tag=tag, case=case, t_fuel_main=row["t_fuel_main_k"], t_override=t_over, EI_NOx=float(res.ei["EI_NOx"]),
                          EI_CO=float(res.ei["EI_CO"]), X_NO=float(X.get("NO", np.nan)), X_NO2=float(X.get("NO2", np.nan)),
                          X_N2O=float(X.get("N2O", np.nan)), X_CO=float(X.get("CO", np.nan)), error=res.error,
                          T_plane=float(res.sampling_plane.T) if hasattr(res.sampling_plane, "T") else np.nan,
                          f_D=float(nm.stoich_fraction(params.kappa_d, ci.t_fuel_main_k, cfg.defaults.stoich_main))
                          if row["mdot_fuel_main_kg_s"] > 0 else 0.0, wall=time.perf_counter() - t0)
    nm.build_network, nm._cell_steady = build, cell
    try:
        res = nm.run_case(ci, cfg, params)
    finally:
        nm.build_network, nm._cell_steady = ob, oc
    reg = cap["reg"]
    gas = nm.get_gas(cfg.mechanism, slot="budget_rates")
    groups = classify(gas)
    W = gas.molecular_weights
    ino, ino2 = gas.species_index("NO"), gas.species_index("NO2")
    in2o = gas.species_index("N2O")
    n2o_rx = [(i, rx.products.get("N2O", 0.0) - rx.reactants.get("N2O", 0.0), n2o_group(rx))
              for i, rx in enumerate(gas.reactions()) if "N2O" in rx.reactants or "N2O" in rx.products]
    binfo = {}
    for sname, sec in reg["flows"]["sections"].items():
        key = nm.SECTION_KEYS[sname]
        for k, b in enumerate(sec["bins"]):
            binfo[f"{key}{k + 1}"] = dict(phi_bin=b["phi"], w_bin=b["w"], fuel_bin=b["fuel"], branch=b.get("branch", ""),
                                          stoich=bool(b.get("stoich", False)), phi_ext=sec.get("phi_ext", np.nan))
    rows = []

    def element(name, zone, T, P, Y, V, tau, m_out, no_in, no2_in, n2o_in):
        Y = np.clip(np.asarray(Y, float), 0, None)
        gas.TPY = T, P, Y
        r = dict(tag=tag, case=case, element=name, zone=zone, T_K=float(T), V_m3=float(V), tau_s=float(tau),
                 mdot_out=float(m_out), X_NO=float(gas.X[ino]), X_NO2=float(gas.X[ino2]), X_N2O=float(gas.X[in2o]))
        try:
            r["phi_local"] = float(gas.equivalence_ratio())
        except Exception:  # noqa: BLE001
            r["phi_local"] = np.nan
        r["NO_out"] = m_out * Y[ino] / W[ino]
        r["NO_in"] = no_in
        r["NO2_out"] = m_out * Y[ino2] / W[ino2]
        r["NO2_in"] = no2_in
        r["N2O_out"] = m_out * Y[in2o] / W[in2o]
        r["N2O_in"] = n2o_in
        if V > 0:
            rop = gas.net_rates_of_progress
            for g, lst in groups.items():
                r[f"fix_{g}"] = float(-2.0 * sum(rop[i] * d for i, d in lst) * V)  # kmol N /s fixed (net)
            for g in N2O_GROUPS:  # net N2O production per reaction group [kmol N2O/s], + = formed
                r[f"n2o_{g}"] = float(sum(rop[i] * d for i, d, gg in n2o_rx if gg == g) * V)
        r.update(binfo.get(name, {}))
        rows.append(r)

    for name, reac in reg["reactors"].items():
        no_in = no2_in = n2o_in = m_out = 0.0
        for dev in reac.inlets:
            Yu = dev.upstream.phase.Y
            no_in += dev.mass_flow_rate * Yu[ino] / W[ino]
            no2_in += dev.mass_flow_rate * Yu[ino2] / W[ino2]
            n2o_in += dev.mass_flow_rate * Yu[in2o] / W[in2o]
        for dev in reac.outlets:
            m_out += dev.mass_flow_rate
        if name == "R":
            zone = "recirculation"
        elif name.startswith(("PP", "PS")):
            zone = "pilot"
        else:
            bi = binfo[name]
            zone = "main_D" if bi["stoich"] else ("main_burning" if bi["branch"] != "extinguished" and reac.phase.T > 1300 else "main_unburnt")
        ph = reac.phase
        element(name, zone, ph.T, ph.P, ph.Y, reac.volume, reac.mass / m_out if m_out > 0 else np.nan, m_out, no_in, no2_in, n2o_in)
    last = {}
    for stream, ((m, T, Y), st, _) in cap["cells"]:
        yin = np.clip(stream[2], 0, None)
        zone = "film_stream" if st.name.endswith("_F") else "post_flame_core"
        element(st.name, zone, T, st.p_pa, Y, st.volume_m3, st.tau_s, m, stream[0] * yin[ino] / W[ino], stream[0] * yin[ino2] / W[ino2],
                stream[0] * yin[in2o] / W[in2o])
        last[st.name] = (m, T, Y)
    final = cap["cells"][-1][1][1].name.rsplit("_", 1)[0]
    parts = [v for k, v in last.items() if k.rsplit("_", 1)[0] == final]
    mg = nm.get_gas(cfg.mechanism, slot="budget_mix")
    nm._mix_hp(mg, ci.p4_pa, parts)
    m_tot = sum(p[0] for p in parts)
    no_exit = m_tot * mg.Y[ino] / W[ino]
    no2_exit = m_tot * mg.Y[ino2] / W[ino2]
    n2o_exit = m_tot * mg.Y[in2o] / W[in2o]
    out = pd.DataFrame(rows)
    out["NO_formed"] = out.NO_out - out.NO_in
    out["NO2_formed"] = out.NO2_out - out.NO2_in
    out["share_NO"] = out.NO_formed / no_exit
    out["N2O_formed"] = out.N2O_out - out.N2O_in
    out["share_N2O"] = out.N2O_formed / n2o_exit
    meta = dict(tag=tag, case=case, t_fuel_main=row["t_fuel_main_k"], phi=row["phi_total"], phi_pilot=row["phi_pilot"],
                phi_main=row["phi_main"], meas_nox=row["ei_nox_g_kg"], meas_co=row["ei_co_g_kg"],
                EI_NOx=float(res.ei["EI_NOx"]), EI_CO=float(res.ei["EI_CO"]), error=res.error,
                X_NO_exit_run=float(res.sampling_plane.X.get("NO", np.nan)), X_NO_exit_budget=float(mg.X[ino]),
                NO_exit=no_exit, NO2_exit=no2_exit, N2O_exit=n2o_exit, X_N2O_exit_run=float(res.sampling_plane.X.get("N2O", np.nan)),
                X_N2O_exit_budget=float(mg.X[in2o]), X_NO2_exit_run=float(res.sampling_plane.X.get("NO2", np.nan)),
                share_sum=float(out.share_NO.sum()), share_N2O_sum=float(out.share_N2O.sum()),
                f_D=float(nm.stoich_fraction(params.kappa_d, ci.t_fuel_main_k, cfg.defaults.stoich_main)) if row["mdot_fuel_main_kg_s"] > 0 else 0.0,
                S_eff=float(nm.effective_s(params.S0 + params.S1 * (ci.t_fuel_main_k - 366.0), cfg.defaults.s_floor)),
                wall=time.perf_counter() - t0)
    return out, meta


if __name__ == "__main__":
    jobs = [(tag, c, netcfg, th, phi_d, False) for tag, (netcfg, th, phi_d) in variants().items() for c in CASES]
    with mp.get_context("spawn").Pool(2, maxtasksperchild=1) as p:
        res = p.map(worker, jobs, chunksize=1)
    pd.concat([r[0] for r in res], ignore_index=True).to_csv(OUT / "t184_zone_elements.csv", index=False)
    pd.DataFrame([r[1] for r in res]).to_csv(OUT / "t184_zone_cases.csv", index=False)
    print(pd.DataFrame([r[1] for r in res]).round(4).to_string())
