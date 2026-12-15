"""T148: pilot-channel counterfactual on GS190 main-only cases 285-288 (pilot T_fuel set = main T_fuel). 2 workers, 8 evaluations.
PYTHONPATH=src OMP_NUM_THREADS=1 .venv/bin/python docs/analysis/reviewer_2026-12-15/t148_pilot_channel.py"""
import json, sys, time, multiprocessing as mp
from pathlib import Path
import numpy as np, pandas as pd
REPO = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
sys.path.insert(0, str(REPO / "src"))
OUT = Path(__file__).parent
CASES = (285.0, 286.0, 287.0, 288.0)
CAL = REPO / "data/processed/calibration"
MODELS = {"baseline": ("crn_stage_b.yaml", CAL / "2026-12-11_stageb/fit.json"),
          "two_mode": ("crn_stage_b_lowfloor_rmfix.yaml", CAL / "2026-12-14_stageb_e1_rmfix/fit.json")}

def worker(job):
    from faa_emissions_analysis.calibration.overrides import apply_overrides
    from faa_emissions_analysis.model.case_inputs import build_case_inputs
    from faa_emissions_analysis.model.network import run_case
    from faa_emissions_analysis.model.network_config import load_network_config
    from faa_emissions_analysis.model.network_types import FreeParameters
    tag, case, netcfg, th = job
    ov = {"solver_rtol": 1e-7, "solver_atol": 1e-12}
    if "r_m" in th: ov["r_m"] = th["r_m"]
    cfg = apply_overrides(load_network_config(REPO / "configs" / netcfg), ov, 10)
    df = pd.read_csv(REPO / "data/processed/cases.csv")
    row = df[df.case.astype(float) == case].iloc[0].to_dict()
    row["t_fuel_pilot_primary_k"] = row["t_fuel_main_k"]
    row["t_fuel_pilot_secondary_k"] = row["t_fuel_main_k"]
    ci = build_case_inputs(row, cfg)
    out = dict(model=tag, case=case, t_fuel_main=ci.t_fuel_main_k, t_fuel_pp=ci.t_fuel_pilot_primary_k, t_fuel_ps=ci.t_fuel_pilot_secondary_k)
    try:
        r = run_case(ci, cfg, FreeParameters(S0=th["S_366"], S1=(th["S_589"] - th["S_366"]) / 223.0, q=2.0,
                                             L_e=th["L_e"], kappa_d=th.get("kappa_d", 0.0)))
        out.update(EI_NOx=float(r.ei["EI_NOx"]), EI_CO=float(r.ei["EI_CO"]), error=r.error)
    except Exception as exc:
        out.update(EI_NOx=np.nan, EI_CO=np.nan, error=f"{type(exc).__name__}: {exc}"[:200])
    print(out, flush=True)
    return out

if __name__ == "__main__":
    jobs = []
    for tag, (net, fit) in MODELS.items():
        th = json.load(open(fit))["theta"]
        jobs += [(tag, c, net, th) for c in CASES]
    with mp.get_context("spawn").Pool(2, maxtasksperchild=1) as p:
        res = p.map(worker, jobs, chunksize=1)
    pd.DataFrame(res).to_csv(OUT / "t148_heated_runs.csv", index=False)
    print("done")
