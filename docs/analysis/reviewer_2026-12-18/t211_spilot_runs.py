"""T211 (a): forward runs of the separate-pilot network (D39, pilot_unmixedness separate) at its fitted theta on the 89 Jet A
matched-band cases of the baseline slope comparison (scripts/slope_bootstrap.py selection on
data/processed/calibration/2026-12-11_stageb/model_final.csv: pilot_and_main, phi_metered 0.47-0.51, Jet A).
Network config configs/crn_stage_b_lowfloor_spilot.yaml (the one the 2026-12-15_stageb_e1_spilot chain used), theta from
its fit.json: S0 = S_366, S1 = (S_589 - S_366)/223 K, q = 2.0 fixed, L_e, kappa_d, S_pilot as FreeParameters, r_m as a config
override; 10 cells, fit tolerances (rtol 1e-7, atol 1e-12), the same settings as the fit stage. 2 workers.

    PYTHONPATH=src OMP_NUM_THREADS=1 .venv/bin/python docs/analysis/reviewer_2026-12-18/t211_spilot_runs.py
Output: t211_spilot_model.csv (case, EI_NOx_model, EI_CO_model, error, wall).
"""
from __future__ import annotations

import json
import multiprocessing as mp
import sys
import time
from pathlib import Path

import pandas as pd

REPO = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
OUT = Path(__file__).parent
FIT = REPO / "data/processed/calibration/2026-12-15_stageb_e1_spilot/fit.json"
NETCFG = REPO / "configs/crn_stage_b_lowfloor_spilot.yaml"


def case_list():
    sys.path.insert(0, str(REPO / "scripts"))
    import slope_bootstrap as sb
    d = sb.load(REPO / "data/processed/calibration/2026-12-11_stageb")
    return sorted(d[d.fuel == "Jet A"].case.astype(float).tolist())


def worker(case):
    from faa_emissions_analysis.calibration.overrides import apply_overrides
    import faa_emissions_analysis.model.network as nm
    from faa_emissions_analysis.model.case_inputs import build_case_inputs
    from faa_emissions_analysis.model.network_config import load_network_config
    from faa_emissions_analysis.model.network_types import FreeParameters

    th = json.load(open(FIT))["theta"]
    cfg = apply_overrides(load_network_config(NETCFG), {"solver_rtol": 1e-7, "solver_atol": 1e-12, "r_m": th["r_m"]}, 10)
    df = pd.read_csv(REPO / "data/processed/cases.csv")
    row = df[df.case.astype(float) == case].iloc[0].to_dict()
    ci = build_case_inputs(row, cfg)
    params = FreeParameters(S0=th["S_366"], S1=(th["S_589"] - th["S_366"]) / 223.0, q=2.0, L_e=th["L_e"],
                            kappa_d=th["kappa_d"], S_pilot=th["S_pilot"])
    t0 = time.perf_counter()
    try:
        res = nm.run_case(ci, cfg, params)
        return dict(case=case, EI_NOx_model=float(res.ei["EI_NOx"]), EI_CO_model=float(res.ei["EI_CO"]),
                    error=res.error, wall=time.perf_counter() - t0)
    except Exception as e:  # noqa: BLE001
        return dict(case=case, EI_NOx_model=float("nan"), EI_CO_model=float("nan"), error=repr(e), wall=time.perf_counter() - t0)


if __name__ == "__main__":
    cases = case_list()
    print(len(cases), "cases", flush=True)
    with mp.get_context("spawn").Pool(2, maxtasksperchild=4) as p:
        res = []
        for r in p.imap_unordered(worker, cases, chunksize=1):
            res.append(r)
            print(len(res), r["case"], round(r["EI_NOx_model"], 4), r["error"], round(r["wall"], 1), flush=True)
    pd.DataFrame(res).sort_values("case").to_csv(OUT / "t211_spilot_model.csv", index=False)
