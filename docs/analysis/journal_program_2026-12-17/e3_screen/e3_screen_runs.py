"""T193: forward screen of competing element E3 (flame position, docs/specs/competing_elements.md sec. 2 E3).

b(T_fm) = sigmoid(logit(0.5) + lambda_b (T_fm - 366 K)) is the share of the recirculation PSR outflow returned to the main
bank (r_back_main, crn_stage_b.md 14.1); r_m is unchanged. No src/ change is needed: r_back_main is already a per-config
override key (calibration/overrides.py OVERRIDE_KEYS) and the worker builds the config per case, so b is set per case from
that case's main fuel temperature (as run, or the 589 K counterfactual).

Base: baseline Stage B network (configs/crn_stage_b.yaml) at the 2026-12-11_stageb theta, kappa_d = 0, 10 cells, fit tolerances,
exactly the t184 'StageB' variant (docs/analysis/reviewer_2026-12-16/t184_zone_budget_n2o.py). lambda_b = 0 is that variant,
so its rows are reused from t184_sensible_runs.csv / t184_counterfactual_runs.csv (one sanity re-run, case 28 as run).

Cases (t184): 11 cold (~366 K) as run + the same 11 at 589 K (all three circuits), 5 hot as run (48, 49, 246, 471, 245),
budget cases 244 (cold set), 237 (478 K), 245 (hot set). Forward evaluations only, 2 workers.

    PYTHONPATH=src OMP_NUM_THREADS=1 .venv/bin/python docs/analysis/journal_program_2026-12-17/e3_screen/e3_screen_runs.py
"""
from __future__ import annotations

import json
import math
import multiprocessing as mp
import time
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
OUT = Path(__file__).parent
FIT_B = REPO / "data/processed/calibration/2026-12-11_stageb/fit.json"
COLD = (28.0, 29.0, 244.0, 429.0, 452.0, 555.0, 558.0, 561.0, 631.0, 633.0, 635.0)  # t184 COLD minus 243 (as t184 paired)
HOT = (48.0, 49.0, 246.0, 471.0, 245.0)
MID = (237.0,)
T_REF, T_HOT, B_REF = 366.0, 589.0, 0.5
B589 = (0.6, 0.7, 0.8, 0.3)  # target b(589 K); 0.3 = opposite sign (NOx sign of E3 is open, spec E3 falsifier note)


def lam_of(b589: float) -> float:
    """lambda_b [1/K] that maps b(366 K) = 0.5 to b(589 K) = b589."""
    return (math.log(b589 / (1 - b589)) - math.log(B_REF / (1 - B_REF))) / (T_HOT - T_REF)


def b_of(lam: float, t_fm: float) -> float:
    z = math.log(B_REF / (1 - B_REF)) + lam * (t_fm - T_REF)
    return 1.0 / (1.0 + math.exp(-z))


def worker(job):
    from faa_emissions_analysis.calibration.overrides import apply_overrides
    import faa_emissions_analysis.model.network as nm
    from faa_emissions_analysis.model.case_inputs import build_case_inputs
    from faa_emissions_analysis.model.network_config import load_network_config
    from faa_emissions_analysis.model.network_types import FreeParameters

    lam, case, t_over = job
    th = dict(json.load(open(FIT_B))["theta"])
    df = pd.read_csv(REPO / "data/processed/cases.csv")
    row = df[df.case.astype(float) == case].iloc[0].to_dict()
    if t_over is not None:
        for c_ in ("t_fuel_main_k", "t_fuel_pilot_primary_k", "t_fuel_pilot_secondary_k"):
            row[c_] = float(t_over)
    b = b_of(lam, float(row["t_fuel_main_k"]))
    ov = {"solver_rtol": 1e-7, "solver_atol": 1e-12, "r_back_main": b}
    if "r_m" in th:
        ov["r_m"] = th["r_m"]
    cfg = apply_overrides(load_network_config(REPO / "configs/crn_stage_b.yaml"), ov, 10)
    ci = build_case_inputs(row, cfg)
    params = FreeParameters(S0=th["S_366"], S1=(th["S_589"] - th["S_366"]) / 223.0, q=2.0, L_e=th["L_e"], kappa_d=0.0)
    t0 = time.perf_counter()
    try:
        res = nm.run_case(ci, cfg, params)
        X = res.sampling_plane.X
        out = dict(EI_NOx=float(res.ei["EI_NOx"]), EI_CO=float(res.ei["EI_CO"]), X_NO=float(X.get("NO", np.nan)),
                   X_NO2=float(X.get("NO2", np.nan)), X_CO=float(X.get("CO", np.nan)), error=res.error)
    except Exception as e:  # keep the row, flag the failure
        out = dict(EI_NOx=np.nan, EI_CO=np.nan, X_NO=np.nan, X_NO2=np.nan, X_CO=np.nan, error=repr(e))
    return dict(lambda_b=lam, case=case, t_fuel_main=float(row["t_fuel_main_k"]), t_override=t_over, b=b, **out,
                wall=time.perf_counter() - t0)


if __name__ == "__main__":
    csv = OUT / "e3_screen_runs.csv"
    done = pd.read_csv(csv) if csv.exists() else pd.DataFrame(columns=["lambda_b", "case", "t_override"])
    key = lambda l, c, t: (round(l, 9), c, -1.0 if t is None or (isinstance(t, float) and np.isnan(t)) else t)
    have = {key(r.lambda_b, r.case, r.t_override) for r in done.itertuples()}
    jobs = [(0.0, 28.0, None)]  # sanity: must reproduce t184 StageB case 28
    for b589 in B589:
        lam = lam_of(b589)
        jobs += [(lam, c, None) for c in COLD + HOT + MID] + [(lam, c, T_HOT) for c in COLD]
    jobs = [j for j in jobs if key(*j) not in have]
    print(f"{len(jobs)} jobs", flush=True)
    rows = done.to_dict("records")
    with mp.get_context("spawn").Pool(2, maxtasksperchild=4) as p:
        for i, r in enumerate(p.imap(worker, jobs, chunksize=1)):
            rows.append(r)
            pd.DataFrame(rows).to_csv(csv, index=False)
            print(i, round(r["lambda_b"], 5), r["case"], r["t_override"], round(r["b"], 3), round(r["EI_NOx"], 4),
                  round(r["EI_CO"], 4), r["error"], round(r["wall"], 1), flush=True)
