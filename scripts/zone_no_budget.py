#!/usr/bin/env python
"""Per-zone NO budget of the Stage A combustor network (task T84; docs/specs/pressure_exponent.md section 4;
insight paper docs/analysis/insight/A_mechanisms.md section 3).

For each case the network is solved once with the unmodified ``run_case``; ``build_network`` and the per-cell solver
``_cell_steady`` are wrapped (monkeypatched in the worker process only) to keep the solved reactors and the full
species vectors of every PFR cell, which ``NetworkResult`` does not carry (it keeps only 8 tracked species).

    OMP_NUM_THREADS=1 PYTHONPATH=src python scripts/zone_no_budget.py --cases-list 30,245 \
        --config configs/crn_stage_a.yaml --S0 0.4008 --S1 -0.00172 --q 3.0 --L_e 0.5225 --out <folder> --workers 4

Outputs: zone_budget.csv (case x element), zone_summary.csv (case), zone_budget.png, README.md, run.json.
"""

from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import sys
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))

ZONES = ("PP", "PS", "M", "R", "chain")
M_NO = 30.0061  # kg/kmol, used only to convert rates of progress to kg/s
PATHS = ("zeldovich_init", "zeldovich_prop", "N2O", "NNH")


# ---------------------------------------------------------------------------- pure budget arithmetic (unit-tested)
def add_budget(df: pd.DataFrame) -> pd.DataFrame:
    """NO formed = out - in; NO/NO_eq = X_NO / X_NO_eq. Columns NO_out_kg_s, NO_in_kg_s, X_NO, X_NO_eq required."""
    out = df.copy()
    out["NO_formed_kg_s"] = out["NO_out_kg_s"] - out["NO_in_kg_s"]
    out["NO_over_NOeq"] = out["X_NO"] / out["X_NO_eq"]
    return out


def case_summary(el: pd.DataFrame, no_exit_kg_s: float) -> dict:
    """Per-zone share of the total NO leaving (sum of formed / NO at the sampling plane) and flow-weighted NO/NO_eq per
    zone. ``el`` holds the budget rows of ONE case (zone column; the sampling-plane row has zone 'exit')."""
    row = {}
    body = el[el.zone != "exit"]
    for z in ZONES:
        g = body[body.zone == z]
        row[f"share_{z}"] = g.NO_formed_kg_s.sum() / no_exit_kg_s if len(g) else np.nan
    row["share_sum"] = float(np.nansum([row[f"share_{z}"] for z in ZONES]))

    def ratio(g):
        return g.NO_out_kg_s.sum() / g.NOeq_out_kg_s.sum() if len(g) and g.NOeq_out_kg_s.sum() > 0 else np.nan

    row["NO_over_NOeq_pilot"] = ratio(body[body.zone.isin(("PP", "PS"))])
    row["NO_over_NOeq_M"] = ratio(body[body.zone == "M"])
    row["NO_over_NOeq_R"] = ratio(body[body.zone == "R"])
    ex = el[el.zone == "exit"]
    row["NO_over_NOeq_exit"] = float(ex.NO_over_NOeq.iloc[0]) if len(ex) else np.nan
    row["T_exit_K"] = float(ex.T_K.iloc[0]) if len(ex) else np.nan
    return row


# ---------------------------------------------------------------------------- worker
def _classify(gas):
    """Reactions per NO path by species content (mechanism-agnostic): path -> [(index, dNO)], dNO = net NO produced per
    forward event. Also returns the list for all reactions with dNO != 0."""
    out = {p: [] for p in PATHS}
    allr = []
    for i, rxn in enumerate(gas.reactions()):
        r, p = rxn.reactants, rxn.products
        d = p.get("NO", 0.0) - r.get("NO", 0.0)
        if d == 0:
            continue
        allr.append((i, d))
        s0, s1 = set(r), set(p)
        both = s0 | s1
        if ({"N2", "O"} <= s0 and {"N", "NO"} <= s1) or ({"N2", "O"} <= s1 and {"N", "NO"} <= s0):
            out["zeldovich_init"].append((i, d))
        elif "N" in both and "NO" in both and both <= {"N", "NO", "O2", "O", "OH", "H"}:
            out["zeldovich_prop"].append((i, d))
        if "N2O" in both:
            out["N2O"].append((i, d))
        if "NNH" in both:
            out["NNH"].append((i, d))
    return out, allr


def _element(gas, eq, paths, allr, case, name, zone, stream, T, P, Y, V, tau, m_out, m_in, no_in):
    """One budget row. gas/eq: scratch Solutions (rates / equilibrium)."""
    gas.TPY = T, P, np.clip(np.asarray(Y, float), 0.0, None)
    ino = gas.species_index("NO")
    X = gas.X
    row = dict(case=case, element=name, zone=zone, stream=stream, T_K=float(T), P_Pa=float(P), V_m3=float(V), tau_s=float(tau),
               mdot_out_kg_s=float(m_out), mdot_in_kg_s=float(m_in))
    for sp in ("NO", "NO2", "N2O", "HCN"):
        row[f"X_{sp}"] = float(X[gas.species_index(sp)]) if sp in gas.species_names else np.nan
    row["NO_out_kg_s"] = float(m_out * gas.Y[ino])
    row["NO_in_kg_s"] = float(no_in)
    if V > 0:
        rop = gas.net_rates_of_progress  # kmol/m3/s
        for pth in PATHS:
            row[f"rate_{pth}_kg_s"] = float(sum(rop[i] * d for i, d in paths[pth]) * V * M_NO) if paths[pth] else np.nan
        row["rate_total_kinetic_kg_s"] = float(sum(rop[i] * d for i, d in allr) * V * M_NO)
    eq.TPY = T, P, gas.Y
    try:
        eq.equilibrate("TP")
        row["X_NO_eq"] = float(eq.X[ino])
        row["NOeq_out_kg_s"] = float(m_out * eq.Y[ino])
    except Exception:  # noqa: BLE001
        row["X_NO_eq"] = row["NOeq_out_kg_s"] = np.nan
    return row


def _worker(job):
    row, config_path, params = job
    import faa_emissions_analysis.model.network as nm
    from faa_emissions_analysis.model.case_inputs import build_case_inputs
    from faa_emissions_analysis.model.network_config import load_network_config
    from faa_emissions_analysis.model.network_types import FreeParameters

    cfg = load_network_config(Path(config_path))
    ci = build_case_inputs(row, cfg, tol=1e-6)
    cap: dict = {"reg": None, "cells": []}
    orig_build, orig_cell = nm.build_network, nm._cell_steady

    def build(*a, **k):
        net, reg = orig_build(*a, **k)
        cap["reg"] = reg
        return net, reg

    def cell(*a, **k):
        ret = orig_cell(*a, **k)
        cap["cells"].append((a[3], ret))  # (inflow stream (m, T, Y), ((m, T, Y), ReactorState, closure))
        return ret

    nm.build_network, nm._cell_steady = build, cell
    try:
        res = nm.run_case(ci, cfg, FreeParameters(**params))
    finally:
        nm.build_network, nm._cell_steady = orig_build, orig_cell
    reg = cap["reg"]
    gas = nm.get_gas(cfg.mechanism, slot="budget_rates")
    eq = nm.get_gas(cfg.mechanism, slot="budget_eq")
    paths, allr = _classify(gas)
    ino = gas.species_index("NO")
    rows = []
    # flame-zone reactors (banks, R): inflow NO from the upstream phase of every inlet flow device
    for name, reac in reg["reactors"].items():
        no_in = m_in = m_out = 0.0
        for dev in reac.inlets:
            no_in += dev.mass_flow_rate * float(dev.upstream.phase.Y[ino])
            m_in += dev.mass_flow_rate
        for dev in reac.outlets:
            m_out += dev.mass_flow_rate
        zone = "R" if name == "R" else name.rstrip("0123456789")
        ph = reac.phase
        rows.append(_element(gas, eq, paths, allr, ci.case, name, zone, "", ph.T, ph.P, ph.Y, reac.volume,
                             reac.mass / m_out if m_out > 0 else np.nan, m_out, m_in, no_in))
    # PFR chain cells (two-stream: <cell>_C core and <cell>_F film)
    last: dict = {}
    for stream, ((m, T, Y), st, _) in cap["cells"]:
        no_in = stream[0] * float(np.clip(stream[2], 0, None)[ino])
        rows.append(_element(gas, eq, paths, allr, ci.case, st.name, "chain", st.name[-1], T, st.p_pa, Y,
                             st.volume_m3, st.tau_s, m, stream[0], no_in))
        last[st.name] = (m, T, Y)
    # sampling plane: merge of the streams leaving the final cell (same _mix_hp as march_two_stream)
    final_cell = cap["cells"][-1][1][1].name.rsplit("_", 1)[0]
    parts = [v for k, v in last.items() if k.rsplit("_", 1)[0] == final_cell]
    mg = nm.get_gas(cfg.mechanism, slot="budget_mix")
    nm._mix_hp(mg, ci.p4_pa, parts)
    m_tot = sum(p[0] for p in parts)
    no_parts = sum(p[0] * float(np.clip(p[2], 0, None)[ino]) for p in parts)
    sp = _element(gas, eq, paths, allr, ci.case, "sampling_plane", "exit", "", mg.T, mg.P, mg.Y, 0.0, np.nan, m_tot, m_tot, no_parts)
    rows.append(sp)
    df = add_budget(pd.DataFrame(rows))
    summ = case_summary(df, float(sp["NO_out_kg_s"]))
    meta = dict(case=ci.case, fuel=ci.fuel, mode=ci.mode, p4_bar=ci.p4_pa / 1e5, t3_k=ci.t3_k, t_fuel_main_k=ci.t_fuel_main_k,
                phi_global=(ci.mdot_fuel_main_kg_s + ci.mdot_fuel_pilot_primary_kg_s + ci.mdot_fuel_pilot_secondary_kg_s)
                / ci.mdot_air_kg_s / ci.far_stoich,
                X_NO_exit_run_case=float(res.sampling_plane.X["NO"]), X_NO_exit_budget=sp["X_NO"],
                closure_budget_rel=summ["share_sum"] - 1.0, wall_clock_s=res.wall_clock_s)
    return df, {**meta, **summ}


# ---------------------------------------------------------------------------- output
def plot(summ: pd.DataFrame, path: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    col = {"PP": "#0072B2", "PS": "#56B4E9", "M": "#E69F00", "R": "#009E73", "chain": "#999999"}  # Okabe-Ito
    n = len(summ)
    x = np.arange(n)
    labels = [f"{int(float(r.case))}\nphi {r.phi_global:.2f}\n{r.p4_bar:.1f} bar\n{r.t_fuel_main_k:.0f} K" for r in summ.itertuples()]
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(max(8, 0.6 * n + 3), 8), sharex=True)
    for key, lab, mk, c in (("pilot", "pilot (PP+PS)", "o", col["PP"]), ("M", "main", "s", col["M"]),
                            ("R", "recirculation R", "^", col["R"]), ("exit", "exit", "D", "k")):
        a1.plot(x, summ[f"NO_over_NOeq_{key}"], mk, color=c, label=lab, ms=6)
    a1.set_yscale("log")
    a1.axhline(1.0, color="0.6", lw=0.8)
    a1.set_ylabel("NO / NO_eq (flow-weighted, TP equilibrium)")
    a1.legend(ncol=4, fontsize=8)
    pos, neg = np.zeros(n), np.zeros(n)  # signed shares: positives stack up, negatives (NO destroyed) stack down
    for z in ZONES:
        v = summ[f"share_{z}"].fillna(0).to_numpy()
        bot = np.where(v >= 0, pos, neg)
        a2.bar(x, v, bottom=bot, color=col[z], label=z, width=0.7)
        pos += np.clip(v, 0, None)
        neg += np.clip(v, None, 0)
    a2.axhline(0.0, color="k", lw=0.6)
    a2.set_ylabel("share of NO leaving formed in zone")
    a2.legend(ncol=5, fontsize=8)
    a2.set_xticks(x)
    a2.set_xticklabels(labels, fontsize=7)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


README = """# Zone NO budget (T84)

Cases: {cases}. Parameters: S0 = {S0}, S1 = {S1}, q = {q}, L_e = {L_e}; config {config}; workers {workers}.
Command: `{cmd}`

## How computed
- Each case is solved once with `network.run_case` (staged: flame-zone network of banks PP/PS/M plus R, then the two-stream
  PFR march). Nothing in `src/` is modified; the script wraps `build_network` and `_cell_steady` in the worker process to keep
  the solved reactors and the full species vectors (`NetworkResult.states` holds only CO2, H2O, O2, N2, CO, NO, NO2, N2O).
- Elements: each bank bin (PP1.., PS1.., M1..), R, each chain cell in each stream (`<cell>_C` core, `<cell>_F` film), and the
  sampling plane (adiabatic merge of the streams leaving the last cell, same `_mix_hp` as the march).
- NO out = mdot_out x Y_NO (mass fraction). NO in = sum over inlet flow devices of mdot x Y_NO of the upstream phase
  (flame zone), or the mass flow x Y_NO of the cell's inflow stream (chain). NO formed = out - in, so entrainment and
  recirculation only move NO between elements; the sum of NO formed over all elements equals the NO leaving
  (`share_sum` = 1; `closure_budget_rel` = share_sum - 1 is the numerical residual).
- Zone share = sum of NO formed in the zone / NO mass flow at the sampling plane.
- tau = reactor mass / mass flow out (banks, R) or the cell tau reported by the march (chain).

## Equilibrium reference
X_NO_eq = NO mole fraction after `equilibrate('TP')` of a copy of the element's gas at the element's own T and P, with all
species of the mechanism (the full elemental composition, including unburnt fuel and film N2 mixed in). It is a local
fixed-T, fixed-P reference, not a global adiabatic flame equilibrium; NO/NO_eq > 1 can occur (e.g. NO carried in from hotter
upstream gas, or a cooled element). Zone NO/NO_eq = NO mass flow out / equilibrium-NO mass flow out, summed over the zone's
elements (flow-weighted; flame-zone flows include recirculation exchange).

## Rate columns (kg NO / s, net, = volume x rate of progress x NO stoichiometry x W_NO, at the element state)
- `rate_zeldovich_init`: reaction with N2 + O on one side and N + NO on the other (in the mechanism N + NO <=> N2 + O, sign-corrected).
- `rate_zeldovich_prop`: N + O2 <=> NO + O, N + OH <=> H + NO and similar N-radical reactions.
- `rate_N2O`: net NO production of all reactions containing N2O.
- `rate_NNH`: NaN, the skeletal mechanism has no NNH species.
- `rate_total_kinetic`: net NO production of all reactions; equals `NO_formed` where the element is at steady state (cross-check).
  Prompt NO, HCN/NCO and other routes are inside `rate_total_kinetic` but not split out.

## Limits
- A zone or element with NO/NO_eq > 1 is a cold element where the local equilibrium reference is small, not a zone making excess NO.
- Shares are signed: negative = NO destroyed in that zone (cold film cells, cold main bins); the figure stacks them below zero.
- NO formed is local per element; elements exchange NO through recirculation, so a zone's NO formed is not "NO that left the zone".
- The sampling-plane row has no volume (formed = 0 by construction, no rates).
- Equilibrium reference is TP at the element's own state; see above.
"""


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cases", default=str(REPO / "data" / "processed" / "cases.csv"))
    ap.add_argument("--cases-list", required=True, help="comma-separated case numbers")
    ap.add_argument("--config", default=str(REPO / "configs" / "crn_stage_a.yaml"))
    ap.add_argument("--S0", type=float, required=True)
    ap.add_argument("--S1", type=float, required=True)
    ap.add_argument("--q", type=float, required=True)
    ap.add_argument("--L_e", type=float, default=None)
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    ids = [float(c) for c in a.cases_list.split(",")]
    df = pd.read_csv(a.cases)
    sub = df.set_index(df.case.astype(float)).loc[ids].reset_index(drop=True)
    params = {"S0": a.S0, "S1": a.S1, "q": a.q, "L_e": a.L_e}
    jobs = [(r.to_dict(), a.config, params) for _, r in sub.iterrows()]
    with mp.get_context("spawn").Pool(a.workers, maxtasksperchild=1) as pool:
        outs = pool.map(_worker, jobs, chunksize=1)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    budget = pd.concat([o[0] for o in outs], ignore_index=True)
    summ = pd.DataFrame([o[1] for o in outs])
    budget.to_csv(out / "zone_budget.csv", index=False)
    summ.to_csv(out / "zone_summary.csv", index=False)
    plot(summ, out / "zone_budget.png")
    cmd = "python scripts/zone_no_budget.py " + " ".join(sys.argv[1:])
    (out / "README.md").write_text(README.format(cases=a.cases_list, S0=a.S0, S1=a.S1, q=a.q, L_e=a.L_e, config=a.config,
                                                 workers=a.workers, cmd=cmd), encoding="utf-8")
    (out / "run.json").write_text(json.dumps({"args": vars(a)}, indent=2, default=str), encoding="utf-8")
    print(f"wrote {out} ({len(summ)} cases)")
    print(summ.round(4).to_string())


if __name__ == "__main__":
    main()
