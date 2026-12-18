"""T209: one "alternatives screened" table on common footing (board r2, paper_review_2026-12-17_d45_board_r2.md).

Common footing: areafix network (configs/crn_stage_b_lowfloor_rmfix_areafix*.yaml), theta = run 2026-12-14_stageb_e1_rmfix
(S_366, S_589, L_e; kappa_d = 0 except the two-mode bin row), 10 cells, fit tolerances (rtol 1e-7, atol 1e-12).
Cases: the 11 t184 cold cases as run + the same 11 with all three fuel circuits at 589 K (paired), and the lean pair case 14
as run (366 K) and at 589 K. One element setting per row (the setting each earlier screen singled out). Forward only, 2 workers.
Rows already computed on exactly this footing (same config, theta, case, temperature) are copied from the earlier screens
(column `source`), the rest are run here.

    PYTHONPATH=src OMP_NUM_THREADS=1 <main>/.venv/bin/python docs/analysis/journal_program_2026-12-17/t209_common_footing/t209_runs.py
"""
from __future__ import annotations

import json
import math
import multiprocessing as mp
import time
from pathlib import Path

import numpy as np
import pandas as pd

WT = Path(__file__).resolve().parents[4]
MAIN = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
OUT = Path(__file__).parent
JP = OUT.parent
FIT = MAIN / "data/processed/calibration/2026-12-14_stageb_e1_rmfix/fit.json"
C = "configs/crn_stage_b_lowfloor_rmfix_areafix"
COLD = (28.0, 29.0, 244.0, 429.0, 452.0, 555.0, 558.0, 561.0, 631.0, 633.0, 635.0)  # t184 paired set (243 excluded)
LEAN = 14.0
T_HOT = 589.0
SP223 = 5.0 * math.log1p(math.exp(223.0 / 5.0))  # softplus_5K(589 - 366 K), as e6_smain_screen.py
B_REF = 0.5


def lam_b(b589: float) -> float:  # e3_screen_runs.py lam_of
    return (math.log(b589 / (1 - b589)) - math.log(B_REF / (1 - B_REF))) / (T_HOT - 366.0)


def b_of(lam: float, t_fm: float) -> float:  # e3_screen_runs.py b_of
    return 1.0 / (1.0 + math.exp(-(math.log(B_REF / (1 - B_REF)) + lam * (t_fm - 366.0))))


# tag -> (config suffix, extra FreeParameters, special)
VARIANTS = {
    "baseline": ("", {}, None),
    "two_mode_bin": ("", {"kappa_d": "fit"}, None),
    "sensible_only": ("", {}, "S_flat"),
    "E3_b589_0.3": ("", {}, ("b589", 0.3)),
    "E2_film_g0.01": ("_e2", {"g_366": 0.01}, None),
    "M3_film_g0.01": ("_m3", {"g_366": 0.01}, None),
    "M3_postflame0_g0.1": ("_m3_postflame", {"g_366": 0.1}, None),
    "E6_pilot_h0.03": ("_e6", {"kappa_h": 0.03 / SP223}, None),
    "E6_recirc_h0.03": ("_e6", {"kappa_h": 0.03 / SP223}, "recirc_feed"),
    "S_main_0.25": ("_smain", {"lambda_s": math.log(0.25) / 223.0}, None),
}
SET = [(c, None) for c in COLD] + [(c, T_HOT) for c in COLD] + [(LEAN, None), (LEAN, T_HOT)]

# reuse: (variant) -> (csv, filter) from screens run on this footing
REUSE = {
    "baseline": ("e6_smain_screen/e6_smain_screen.csv", lambda d: d[d.model == "base"]),
    "E2_film_g0.01": ("m3_screen/e2_m3_areafix_screen.csv", lambda d: d[(d.model == "E2") & np.isclose(d.g_366, 0.01)]),
    "M3_film_g0.01": ("m3_screen/e2_m3_areafix_screen.csv", lambda d: d[(d.model == "M3") & np.isclose(d.g_366, 0.01)]),
    "M3_postflame0_g0.1": ("k6_screen/k6_screen.csv", lambda d: d[(d.sink == "postflame_0") & np.isclose(d.g_366, 0.1)]),
    "E6_pilot_h0.03": ("e6_smain_screen/e6_smain_screen.csv", lambda d: d[(d.model == "E6") & np.isclose(d.label, 0.03)]),
    "E6_recirc_h0.03": ("e6_smain_screen/e6_recirc_feed.csv", lambda d: d[(d.model == "E6_recirc") & np.isclose(d.label, 0.03)]),
    "S_main_0.25": ("e6_smain_screen/e6_smain_screen.csv", lambda d: d[(d.model == "S_main") & np.isclose(d.label, 0.25)]),
}
SANITY = [("baseline", 28.0, None), ("M3_film_g0.01", LEAN, T_HOT)]  # re-run two reused rows at this tip


def tkey(t):
    return -1.0 if t is None or (isinstance(t, float) and np.isnan(t)) else float(t)


def worker(job):
    from faa_emissions_analysis.calibration.overrides import apply_overrides
    import faa_emissions_analysis.model.network as nm
    from faa_emissions_analysis.model.case_inputs import build_case_inputs
    from faa_emissions_analysis.model.network_config import config_to_dict, load_network_config, parse_network_config
    from faa_emissions_analysis.model.network_types import FreeParameters

    tag, case, t_over, src = job
    suffix, extra, special = VARIANTS[tag]
    th = dict(json.load(open(FIT))["theta"])
    df = pd.read_csv(MAIN / "data/processed/cases.csv")
    row = df[df.case.astype(float) == case].iloc[0].to_dict()
    if t_over is not None:
        for c_ in ("t_fuel_main_k", "t_fuel_pilot_primary_k", "t_fuel_pilot_secondary_k"):
            row[c_] = float(t_over)
    ov = {"solver_rtol": 1e-7, "solver_atol": 1e-12}
    if isinstance(special, tuple):
        ov["r_back_main"] = b_of(lam_b(special[1]), float(row["t_fuel_main_k"]))
    base_cfg = load_network_config(WT / f"{C}{suffix}.yaml")
    if special == "recirc_feed":
        d = config_to_dict(base_cfg)
        d["defaults"]["e6_interface"]["feed"] = "recirc_outflow"  # as e6_recirc_feed.py
        base_cfg = parse_network_config(d)
    cfg = apply_overrides(base_cfg, ov, 10)
    ci = build_case_inputs(row, cfg)
    ex = {k: (th["kappa_d"] if v == "fit" else v) for k, v in extra.items()}
    ex.setdefault("kappa_d", 0.0)
    s1 = 0.0 if special == "S_flat" else (th["S_589"] - th["S_366"]) / 223.0
    params = FreeParameters(S0=th["S_366"], S1=s1, q=2.0, L_e=th["L_e"], **ex)
    t0 = time.perf_counter()
    try:
        res = nm.run_case(ci, cfg, params)
        out = dict(EI_NOx=float(res.ei["EI_NOx"]), EI_CO=float(res.ei["EI_CO"]),
                   elemC=float(res.closure.get("element_C_rel", np.nan)), error=res.error)
    except Exception as e:  # keep the row, flag the failure
        out = dict(EI_NOx=np.nan, EI_CO=np.nan, elemC=np.nan, error=repr(e))
    return dict(variant=tag, case=case, t_fuel_main=float(row["t_fuel_main_k"]), t_override=t_over, **out,
                source=src, wall=time.perf_counter() - t0)


if __name__ == "__main__":
    csv = OUT / "t209_runs.csv"
    if csv.exists():
        done = pd.read_csv(csv)
    else:  # seed with reused rows
        rows = []
        for tag, (f, filt) in REUSE.items():
            d = filt(pd.read_csv(JP / f))
            for r in d.itertuples():
                if (float(r.case), None if np.isnan(r.t_override) else float(r.t_override)) in SET:
                    rows.append(dict(variant=tag, case=float(r.case), t_fuel_main=r.t_fuel_main, t_override=r.t_override,
                                     EI_NOx=r.EI_NOx, EI_CO=r.EI_CO, elemC=r.elemC, error=r.error, source=f, wall=r.wall))
        done = pd.DataFrame(rows)
        done.to_csv(csv, index=False)
    have = {(r.variant, float(r.case), tkey(r.t_override), r.source == "run") for r in done.itertuples()}
    have_any = {(v, c, t) for v, c, t, _ in have}
    jobs = [(tag, c, t, "run") for tag in VARIANTS for c, t in SET if (tag, c, tkey(t)) not in have_any]
    jobs += [(tag, c, t, "run") for tag, c, t in SANITY if (tag, c, tkey(t), True) not in have]
    print(f"{len(done)} reused/done rows, {len(jobs)} jobs", flush=True)
    rows = done.to_dict("records")
    with mp.get_context("spawn").Pool(2, maxtasksperchild=4) as p:
        for i, r in enumerate(p.imap(worker, jobs, chunksize=1)):
            rows.append(r)
            pd.DataFrame(rows).to_csv(csv, index=False)
            print(i, r["variant"], r["case"], r["t_override"], round(r["EI_NOx"], 3), round(r["EI_CO"], 3), r["error"],
                  round(r["wall"], 1), flush=True)
