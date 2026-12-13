"""T93 item 4 (docs/specs/t93_uncertainty.md): attribution of the pilot-only NOx rise (F23b (4): 1.54x -> 2.38x).
On the 38 pilot-only hold-out cases, evaluate the E1 theta* with one shared parameter at a time replaced by its
Stage B value (no refit); 'all' replaces all four (should land near Stage B's 1.54x, since f_main = 0 in pilot-only).
Run from the repo root after the profile has finished (the model pool competes for the 8 cores):
    .venv/bin/python docs/analysis/t93_2026-12-13/rm_attribution.py [--workers 4]
Writes rm_attribution.csv / .md next to this file. Worker copied from docs/analysis/e1_lowS_verifier_2026-12-13/runs.py.
"""
import argparse, json, sys, time, multiprocessing as mp
from pathlib import Path
import numpy as np, pandas as pd

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "src"))
OUT = Path(__file__).parent
E1 = json.loads((REPO / "data/processed/calibration/2026-12-13_stageb_e1_lowS/fit.json").read_text())["theta"]
SB = json.loads((REPO / "data/processed/calibration/2026-12-11_stageb/fit.json").read_text())["theta"]   # no kappa_d
VARIANTS = {"E1": E1, **{f"{k}->StageB": {**E1, k: SB[k]} for k in ("r_m", "S_366", "L_e", "S_589")}, "all->StageB": {**E1, **SB},
            "all->StageB,kappa_d=0": {**E1, **SB, "kappa_d": 0.0}}   # verifier: the all-StageB variant kept E1's kappa_d; f_main = 0 in pilot-only, so this must match


def worker(job):
    from faa_emissions_analysis.calibration.overrides import apply_overrides
    from faa_emissions_analysis.model.case_inputs import build_case_inputs
    from faa_emissions_analysis.model.network import run_case
    from faa_emissions_analysis.model.network_config import load_network_config
    from faa_emissions_analysis.model.network_types import FreeParameters
    tag, case, netcfg, th = job
    cfg = apply_overrides(load_network_config(REPO / "configs" / netcfg), {"solver_rtol": 1e-7, "solver_atol": 1e-12, "r_m": th["r_m"]}, 10)
    row = pd.read_csv(REPO / "data/processed/cases.csv"); row = row[row.case.astype(float) == case].iloc[0].to_dict()
    u3 = pd.read_csv(REPO / "data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv"); u3 = u3[u3.case.astype(float) == case]   # the U3 measured EI the fit used (verifier)
    if len(u3): row["ei_nox_g_kg"], row["ei_co_g_kg"] = float(u3.ei_nox_g_kg.iloc[0]), float(u3.ei_co_g_kg.iloc[0])
    S0 = th["S_366"]; S1 = (th["S_589"] - th["S_366"]) / 223.0
    out = dict(variant=tag, case=case, t_fuel_main=row["t_fuel_main_k"], phi=row["phi_total"], fuel=row["fuel"], test_date=row["test_date"],
               meas_nox=row["ei_nox_g_kg"], meas_co=row["ei_co_g_kg"])
    t0 = time.perf_counter()
    try:
        r = run_case(build_case_inputs(row, cfg), cfg, FreeParameters(S0=S0, S1=S1, q=2.0, L_e=th["L_e"], kappa_d=th["kappa_d"]))
        out.update(EI_NOx=float(r.ei["EI_NOx"]), EI_CO=float(r.ei["EI_CO"]), error=r.error)
    except Exception as exc:
        out.update(EI_NOx=np.nan, EI_CO=np.nan, error=f"{type(exc).__name__}: {exc}"[:200])
    out["wall"] = time.perf_counter() - t0
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--workers", type=int, default=4); a = ap.parse_args()
    mf = pd.read_csv(REPO / "data/processed/calibration/2026-12-13_stageb_e1_lowS/model_final.csv")
    cases = sorted(mf.loc[mf["mode"] == "pilot_only", "case"].astype(float).unique())
    jobs = [(tag, c, "crn_stage_b_lowfloor.yaml", th) for tag, th in VARIANTS.items() for c in cases]
    print(f"{len(cases)} pilot-only cases x {len(VARIANTS)} variants = {len(jobs)} runs on {a.workers} workers", flush=True)
    with mp.get_context("spawn").Pool(a.workers, maxtasksperchild=1) as p:
        res = pd.DataFrame(p.map(worker, jobs, chunksize=1))
    res.to_csv(OUT / "rm_attribution.csv", index=False)
    res["ratio_nox"] = res.EI_NOx / res.meas_nox; res["ratio_co"] = res.EI_CO / res.meas_co
    res["hpo"] = res.fuel.eq("Jet A")   # H-PO = Jet A pilot-only (targets.py SET_NAMES); the other pilot-only cases are HEFA/other-fuel days
    def summary(r):
        return r.groupby("variant", sort=False).agg(n=("case", "size"), failed=("error", lambda s: int(s.notna().sum() if s.dtype == object else 0)),
                                                 median_nox=("ratio_nox", "median"), gm_nox=("ratio_nox", lambda s: float(np.exp(np.log(s).median()))),
                                                 median_co=("ratio_co", "median"), wall_s=("wall", "sum"))
    tables = {}
    for name, r in (("all 38 pilot-only cases", res), (f"H-PO set (Jet A pilot-only, n = {int(res.hpo.sum() / len(VARIANTS))})", res[res.hpo])):
        g = summary(r); e1 = g.loc["E1", "median_nox"]; g["share_of_rise"] = (e1 - g["median_nox"]) / (e1 - g.loc["all->StageB", "median_nox"]); tables[name] = g
    lines = ["# r_m attribution of the pilot-only NOx rise (T93 item 4)", "", f"Cases: {len(cases)} pilot-only hold-out cases; network configs/crn_stage_b_lowfloor.yaml, 10 cells; no refit.",
             f"E1 theta* = {E1}; Stage B theta = {SB}.", "", "share_of_rise = (median E1 ratio - median variant ratio) / (median E1 ratio - median all->StageB ratio): the fraction of the",
             "pilot-only over-prediction removed by returning that one parameter to its Stage B value. Measured EI from the U3 run (emissions_cases.csv).",
             "Stage B's own final stage (20 cells, network crn_stage_b.yaml, eps 0.01) reported H-PO median 1.538 (holdout.csv); the difference to the all->StageB",
             "row here (10 cells, lowfloor eps 0.002) is at most ~2.6 % (verifier 2026-12-13)."]
    for name, g in tables.items():
        lines += ["", f"## {name}", "", g.round(3).to_string()]
        print(name); print(g.round(3).to_string())
    (OUT / "rm_attribution.md").write_text("\n".join(lines) + "\n")
