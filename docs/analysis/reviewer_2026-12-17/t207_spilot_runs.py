"""T207: forward runs of the separate-pilot-unmixedness fit (2026-12-15_stageb_e1_spilot, best start theta). No fitting.
Network crn_stage_b_lowfloor_spilot.yaml (pilot_unmixedness separate), r_m override = fitted r_m, 10 cells, fit tolerances.
Jobs (16 case-runs, 2 workers):
  as-run light: 28, 429, 237           | paired 589 K counterfactual (all three fuel circuits): 28, 429, 244
  zone budget (full t184 worker): 244, 245
  GS190 main-only 285-288, pilots as run (cold) and pilots set to the main fuel temperature (heated), as t148.
Reuses docs/analysis/reviewer_2026-12-16/t184_zone_budget_n2o.worker; S_pilot is injected by patching FreeParameters in the child.
    PYTHONPATH=src OMP_NUM_THREADS=1 .venv/bin/python docs/analysis/reviewer_2026-12-17/t207_spilot_runs.py
"""
from __future__ import annotations
import functools, json, multiprocessing as mp, sys
from pathlib import Path
import numpy as np, pandas as pd

REPO = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
OUT = Path(__file__).parent
R16 = REPO / "docs/analysis/reviewer_2026-12-16"
NET = "crn_stage_b_lowfloor_spilot.yaml"
TH = dict(json.load(open(REPO / "data/processed/calibration/2026-12-15_stageb_e1_spilot/fit.json"))["theta"])


def _patch():
    sys.path.insert(0, str(REPO / "src")); sys.path.insert(0, str(R16))
    import faa_emissions_analysis.model.network_types as nt
    if not isinstance(nt.FreeParameters, functools.partial):
        nt.FreeParameters = functools.partial(nt.FreeParameters, S_pilot=TH["S_pilot"])


def job(j):
    _patch()
    import t184_zone_budget_n2o as t
    kind, case, arg = j
    if kind in ("asrun", "cf589"):
        _, meta = t.worker(("spilot", case, NET, TH, None, True, arg))
        return kind, None, dict(meta, kind=kind)
    if kind == "budget":
        el, meta = t.worker(("spilot", case, NET, TH, None, False))
        return kind, el, dict(meta, kind=kind)
    # t148 main-only: pilots cold (as run) or heated (= main)
    from faa_emissions_analysis.calibration.overrides import apply_overrides
    from faa_emissions_analysis.model.case_inputs import build_case_inputs
    from faa_emissions_analysis.model.network import run_case
    from faa_emissions_analysis.model.network_config import load_network_config
    import faa_emissions_analysis.model.network_types as nt
    cfg = apply_overrides(load_network_config(REPO / "configs" / NET), {"solver_rtol": 1e-7, "solver_atol": 1e-12, "r_m": TH["r_m"]}, 10)
    df = pd.read_csv(REPO / "data/processed/cases.csv")
    row = df[df.case.astype(float) == case].iloc[0].to_dict()
    if arg == "heated":
        row["t_fuel_pilot_primary_k"] = row["t_fuel_main_k"]; row["t_fuel_pilot_secondary_k"] = row["t_fuel_main_k"]
    ci = build_case_inputs(row, cfg)
    r = run_case(ci, cfg, nt.FreeParameters(S0=TH["S_366"], S1=(TH["S_589"] - TH["S_366"]) / 223.0, q=2.0, L_e=TH["L_e"], kappa_d=TH["kappa_d"]))
    return kind, None, dict(kind=f"mainonly_{arg}", case=case, t_fuel_main=ci.t_fuel_main_k, t_fuel_pp=ci.t_fuel_pilot_primary_k,
                            EI_NOx=float(r.ei["EI_NOx"]), EI_CO=float(r.ei["EI_CO"]), error=r.error)


if __name__ == "__main__":
    jobs = [("budget", 244.0, None), ("budget", 245.0, None)]
    jobs += [("asrun", c, None) for c in (28.0, 429.0, 237.0)] + [("cf589", c, 589.0) for c in (28.0, 429.0, 244.0)]
    jobs += [("mainonly", c, a) for a in ("cold", "heated") for c in (285.0, 286.0, 287.0, 288.0)]
    with mp.get_context("spawn").Pool(2, maxtasksperchild=2) as p:
        res = p.map(job, jobs, chunksize=1)
    pd.concat([r[1] for r in res if r[1] is not None], ignore_index=True).to_csv(OUT / "t207_zone_elements.csv", index=False)
    m = pd.DataFrame([r[2] for r in res]); m.to_csv(OUT / "t207_spilot_runs.csv", index=False)
    print(m[[c for c in ("kind", "case", "t_fuel_main", "EI_NOx", "EI_CO", "f_D", "S_eff", "error", "wall") if c in m]].round(4).to_string())
