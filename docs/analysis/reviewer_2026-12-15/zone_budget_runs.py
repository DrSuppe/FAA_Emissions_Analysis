"""Per-zone NO budget of the Stage B and E1 networks at their fitted theta (reviewer response WP7).

Adapts scripts/zone_no_budget.py (written for Stage A) to Stage B: theta -> FreeParameters via the s_level mapping
(S0 = S_366, S1 = (S_589 - S_366)/223 K, q = 2.0 fixed), r_m as a config override, 10 cells, fit tolerances
(rtol 1e-7, atol 1e-12) exactly as docs/analysis/e1_lowS_verifier_2026-12-13/runs.py.
Nothing in src/ is modified: build_network and _cell_steady are wrapped in the worker process to keep the solved
reactors and full species vectors.

NO formed per element = NO molar flow out - NO molar flow in (kmol/s); shares are of the NO molar flow at the
sampling plane. Pathways = net N2 fixation per initiation route (2 x net N2 consumption rate x V), at the element state:
thermal (N + NO <=> N2 + O), prompt (CH/CH2/C/NCN/CN/H2CN + N2 routes), N2O (all reactions linking N2 and N2O),
sink (NO/NHi/NCO/CN -> N2 reburn steps, negative = N returned to N2). NNH is absent from the mechanism.

    PYTHONPATH=src OMP_NUM_THREADS=1 .venv/bin/python docs/analysis/reviewer_2026-12-15/zone_budget_runs.py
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
CASES = (244.0, 237.0, 245.0, 478.0)  # Jet A config 3 phi ~0.47 at 363/478/588 K; pilot-only config 7 at 363 K
MODELS = {
    "StageB": ("crn_stage_b.yaml", REPO / "data/processed/calibration/2026-12-11_stageb/fit.json"),
    "E1": ("crn_stage_b_lowfloor.yaml", REPO / "data/processed/calibration/2026-12-13_stageb_e1_lowS/fit.json"),
}
PROMPT_PARTNERS = {"CH", "CH2", "C", "NCN", "CN", "H2CN", "HNCN"}


def classify(gas):
    groups = {"thermal": [], "prompt": [], "N2O": [], "sink": []}
    for i, rx in enumerate(gas.reactions()):
        d = rx.products.get("N2", 0.0) - rx.reactants.get("N2", 0.0)  # N2 produced per forward event
        if d == 0:
            continue
        sp = set(rx.reactants) | set(rx.products)
        if sp == {"N", "NO", "N2", "O"}:
            groups["thermal"].append((i, d))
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

    tag, case, netcfg, th = job
    cfg = apply_overrides(load_network_config(REPO / "configs" / netcfg),
                          {"solver_rtol": 1e-7, "solver_atol": 1e-12, "r_m": th["r_m"]}, 10)
    df = pd.read_csv(REPO / "data/processed/cases.csv")
    row = df[df.case.astype(float) == case].iloc[0].to_dict()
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

    nm.build_network, nm._cell_steady = build, cell
    t0 = time.perf_counter()
    try:
        res = nm.run_case(ci, cfg, params)
    finally:
        nm.build_network, nm._cell_steady = ob, oc
    reg = cap["reg"]
    gas = nm.get_gas(cfg.mechanism, slot="budget_rates")
    groups = classify(gas)
    W = gas.molecular_weights
    ino, ino2 = gas.species_index("NO"), gas.species_index("NO2")
    binfo = {}
    for sname, sec in reg["flows"]["sections"].items():
        key = nm.SECTION_KEYS[sname]
        for k, b in enumerate(sec["bins"]):
            binfo[f"{key}{k + 1}"] = dict(phi_bin=b["phi"], w_bin=b["w"], fuel_bin=b["fuel"], branch=b.get("branch", ""),
                                          stoich=bool(b.get("stoich", False)), phi_ext=sec.get("phi_ext", np.nan))
    rows = []

    def element(name, zone, T, P, Y, V, tau, m_out, no_in, no2_in):
        Y = np.clip(np.asarray(Y, float), 0, None)
        gas.TPY = T, P, Y
        r = dict(tag=tag, case=case, element=name, zone=zone, T_K=float(T), V_m3=float(V), tau_s=float(tau),
                 mdot_out=float(m_out), X_NO=float(gas.X[ino]), X_NO2=float(gas.X[ino2]))
        try:
            r["phi_local"] = float(gas.equivalence_ratio())
        except Exception:  # noqa: BLE001
            r["phi_local"] = np.nan
        r["NO_out"] = m_out * Y[ino] / W[ino]
        r["NO_in"] = no_in
        r["NO2_out"] = m_out * Y[ino2] / W[ino2]
        r["NO2_in"] = no2_in
        if V > 0:
            rop = gas.net_rates_of_progress
            for g, lst in groups.items():
                r[f"fix_{g}"] = float(-2.0 * sum(rop[i] * d for i, d in lst) * V)  # kmol N /s fixed (net)
        r.update(binfo.get(name, {}))
        rows.append(r)

    for name, reac in reg["reactors"].items():
        no_in = no2_in = m_out = 0.0
        for dev in reac.inlets:
            Yu = dev.upstream.phase.Y
            no_in += dev.mass_flow_rate * Yu[ino] / W[ino]
            no2_in += dev.mass_flow_rate * Yu[ino2] / W[ino2]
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
        element(name, zone, ph.T, ph.P, ph.Y, reac.volume, reac.mass / m_out if m_out > 0 else np.nan, m_out, no_in, no2_in)
    last = {}
    for stream, ((m, T, Y), st, _) in cap["cells"]:
        yin = np.clip(stream[2], 0, None)
        zone = "film_stream" if st.name.endswith("_F") else "post_flame_core"
        element(st.name, zone, T, st.p_pa, Y, st.volume_m3, st.tau_s, m, stream[0] * yin[ino] / W[ino], stream[0] * yin[ino2] / W[ino2])
        last[st.name] = (m, T, Y)
    final = cap["cells"][-1][1][1].name.rsplit("_", 1)[0]
    parts = [v for k, v in last.items() if k.rsplit("_", 1)[0] == final]
    mg = nm.get_gas(cfg.mechanism, slot="budget_mix")
    nm._mix_hp(mg, ci.p4_pa, parts)
    m_tot = sum(p[0] for p in parts)
    no_exit = m_tot * mg.Y[ino] / W[ino]
    no2_exit = m_tot * mg.Y[ino2] / W[ino2]
    out = pd.DataFrame(rows)
    out["NO_formed"] = out.NO_out - out.NO_in
    out["NO2_formed"] = out.NO2_out - out.NO2_in
    out["share_NO"] = out.NO_formed / no_exit
    meta = dict(tag=tag, case=case, t_fuel_main=row["t_fuel_main_k"], phi=row["phi_total"], phi_pilot=row["phi_pilot"],
                phi_main=row["phi_main"], meas_nox=row["ei_nox_g_kg"], meas_co=row["ei_co_g_kg"],
                EI_NOx=float(res.ei["EI_NOx"]), EI_CO=float(res.ei["EI_CO"]), error=res.error,
                X_NO_exit_run=float(res.sampling_plane.X.get("NO", np.nan)), X_NO_exit_budget=float(mg.X[ino]),
                NO_exit=no_exit, NO2_exit=no2_exit, share_sum=float(out.share_NO.sum()),
                f_D=float(nm.stoich_fraction(params.kappa_d, ci.t_fuel_main_k, cfg.defaults.stoich_main)) if row["mdot_fuel_main_kg_s"] > 0 else 0.0,
                S_eff=float(nm.effective_s(params.S0 + params.S1 * (ci.t_fuel_main_k - 366.0), cfg.defaults.s_floor)),
                wall=time.perf_counter() - t0)
    return out, meta


if __name__ == "__main__":
    jobs = []
    for tag, (netcfg, fit) in MODELS.items():
        th = json.load(open(fit))["theta"]
        for c in CASES:
            jobs.append((tag, c, netcfg, th))
    with mp.get_context("spawn").Pool(2, maxtasksperchild=1) as p:
        res = p.map(worker, jobs, chunksize=1)
    pd.concat([r[0] for r in res], ignore_index=True).to_csv(OUT / "zone_budget_elements.csv", index=False)
    pd.DataFrame([r[1] for r in res]).to_csv(OUT / "zone_budget_cases.csv", index=False)
    print(pd.DataFrame([r[1] for r in res]).round(4).to_string())
