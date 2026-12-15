"""T145 frozen-network predictions on the circuit-decoupled cases (2 workers, 20 evaluations).

Baseline: Stage B theta (data/processed/calibration/2026-12-11_stageb/fit.json) on configs/crn_stage_b.yaml, r_m from
theta as a config override, kappa_d = 0. Two-mode: theta of 2026-12-14_stageb_e1_rmfix on
configs/crn_stage_b_lowfloor_rmfix.yaml (r_m held in the config at 0.08186438), kappa_d from theta (E1 bin D, acts on
T_fuel_main only). theta -> FreeParameters as in docs/analysis/e1_lowS_verifier_2026-12-13/runs.py: S0 = S_366,
S1 = (S_589 - S_366)/223 K, q = 2.0; 10 cells, rtol 1e-7, atol 1e-12. Per-circuit fuel temperatures enter the network
(network.py: S per section from that section's T_fuel; E1 fraction from T_fuel_main).

    PYTHONPATH=src OMP_NUM_THREADS=1 .venv/bin/python docs/analysis/reviewer_2026-12-15/t145_runs.py
"""
import json, sys, time, multiprocessing as mp
from pathlib import Path
import numpy as np, pandas as pd

REPO = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
sys.path.insert(0, str(REPO / "src"))
OUT = Path(__file__).parent
CASES = (284.0, 285.0, 286.0, 287.0, 288.0, 646.0, 650.0, 651.0, 653.0, 655.0)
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
    if "r_m" in th:
        ov["r_m"] = th["r_m"]
    cfg = apply_overrides(load_network_config(REPO / "configs" / netcfg), ov, 10)
    df = pd.read_csv(REPO / "data/processed/cases.csv")
    row = df[df.case.astype(float) == case].iloc[0].to_dict()
    ci = build_case_inputs(row, cfg)
    out = dict(model=tag, case=case, t_fuel_main=ci.t_fuel_main_k, t_fuel_pp=ci.t_fuel_pilot_primary_k,
               t_fuel_ps=ci.t_fuel_pilot_secondary_k)
    t0 = time.perf_counter()
    try:
        r = run_case(ci, cfg, FreeParameters(S0=th["S_366"], S1=(th["S_589"] - th["S_366"]) / 223.0, q=2.0,
                                             L_e=th["L_e"], kappa_d=th.get("kappa_d", 0.0)))
        out.update(EI_NOx=float(r.ei["EI_NOx"]), EI_CO=float(r.ei["EI_CO"]), error=r.error,
                   e1_f=float(r.closure.get("e1_f_589K", np.nan)))
    except Exception as exc:
        out.update(EI_NOx=np.nan, EI_CO=np.nan, error=f"{type(exc).__name__}: {exc}"[:200])
    out["wall_s"] = time.perf_counter() - t0
    print(tag, case, out.get("EI_NOx"), round(out["wall_s"]), flush=True)
    return out


if __name__ == "__main__":
    jobs = []
    for tag, (net, fit) in MODELS.items():
        th = json.load(open(fit))["theta"]
        jobs += [(tag, c, net, th) for c in CASES]
    with mp.get_context("spawn").Pool(2, maxtasksperchild=1) as p:
        res = p.map(worker, jobs, chunksize=1)
    pd.DataFrame(res).to_csv(OUT / "t145_model_runs.csv", index=False)
    print("done")
