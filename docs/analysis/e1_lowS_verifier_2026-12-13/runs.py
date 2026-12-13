import sys, json, time, multiprocessing as mp
from pathlib import Path
import numpy as np, pandas as pd
REPO = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
sys.path.insert(0, str(REPO / "src"))
OUT = Path(__file__).parent
F21 = dict(S_366=0.1600375560907914, S_589=0.020951367522676064, L_e=0.7183003636801225, r_m=0.09407606177690112, kappa_d=0.0005637261534464917)
LOWS = dict(S_366=0.16006664007830085, S_589=0.013974113417224708, L_e=0.7197389812528836, r_m=0.09474859215252394, kappa_d=0.0005731133025671372)

def worker(job):
    from faa_emissions_analysis.calibration.overrides import apply_overrides
    from faa_emissions_analysis.model.case_inputs import build_case_inputs
    from faa_emissions_analysis.model.network import run_case
    from faa_emissions_analysis.model.network_config import load_network_config
    from faa_emissions_analysis.model.network_types import FreeParameters
    tag, case, netcfg, th = job
    cfg = apply_overrides(load_network_config(REPO / "configs" / netcfg), {"solver_rtol": 1e-7, "solver_atol": 1e-12, "r_m": th["r_m"]}, 10)
    row = pd.read_csv(REPO / "data/processed/cases.csv"); row = row[row.case.astype(float) == case].iloc[0].to_dict()
    ci = build_case_inputs(row, cfg)
    S0 = th["S_366"]; S1 = (th["S_589"] - th["S_366"]) / 223.0
    out = dict(tag=tag, case=case, cfg=netcfg, **th, t_fuel_main=row["t_fuel_main_k"], phi=row["phi_total"], meas_nox=row["ei_nox_g_kg"], meas_co=row["ei_co_g_kg"])
    t0 = time.perf_counter()
    try:
        r = run_case(ci, cfg, FreeParameters(S0=S0, S1=S1, q=2.0, L_e=th["L_e"], kappa_d=th["kappa_d"]))
        out.update(EI_NOx=float(r.ei["EI_NOx"]), EI_CO=float(r.ei["EI_CO"]), error=r.error)
        out.update({k: float(v) for k, v in r.closure.items() if isinstance(v, (int, float))})
        st = [dict(name=s.name, T=s.T_k, mdot=s.mdot_kg_s, XNO=float(s.X.get("NO", 0.0)), tau=s.tau_s) for s in r.states]
        out["states"] = st; out["XNO_sp"] = float(r.sampling_plane.X.get("NO", np.nan))
    except Exception as exc:
        out.update(EI_NOx=np.nan, EI_CO=np.nan, error=f"{type(exc).__name__}: {exc}"[:200])
    out["wall"] = time.perf_counter() - t0
    return out

if __name__ == "__main__":
    jobs = []
    for c in (16.0, 49.0, 52.0):
        for n in ("crn_stage_b.yaml", "crn_stage_b_lowfloor.yaml"):
            jobs.append(("floor", c, n, F21))
    for s in (0.004, 0.010, 0.014, 0.017):
        jobs.append(("slice", 49.0, "crn_stage_b_lowfloor.yaml", {**F21, "S_589": s}))
    jobs.append(("pilot", 474.0, "crn_stage_b_lowfloor.yaml", LOWS))
    jobs.append(("pilot", 474.0, "crn_stage_b_lowfloor.yaml", {**LOWS, "S_589": 0.0918669}))
    with mp.get_context("spawn").Pool(2, maxtasksperchild=1) as p:
        res = p.map(worker, jobs, chunksize=1)
    json.dump(res, open(OUT / "runs.json", "w"), indent=1, default=float)
    print("done")
