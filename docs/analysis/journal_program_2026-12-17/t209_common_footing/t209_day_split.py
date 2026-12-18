"""T209 (11): day split of the paper's delta chi2 on its 20-cell grid (baseline 2026-12-11_stageb vs E1-rmfix 2026-12-14_stageb_e1_rmfix).

chi2 = sum over CAL residual elements of Huber rho (src/faa_emissions_analysis/calibration/objective.py huber_rho, delta 2, sigma_fit =
sqrt(sigma_ln^2 + sigma_model^2), sigma_model 0.2), so chi2 = n_resid * J with n_resid = 104 (52 CAL cases x NOx, CO); J_cal_20_cells
in each run's final_run.json. Per-case rho is recomputed from model_final.csv (EI_NOx_model, EI_CO_model at 20 cells, final tolerances)
against the measured EI in residuals_final.csv, checked against the stored rho, and summed by test day (cases.csv test_date).

    PYTHONPATH=src <main>/.venv/bin/python docs/analysis/journal_program_2026-12-17/t209_common_footing/t209_day_split.py
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from faa_emissions_analysis.calibration.objective import huber_rho

MAIN = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
CAL = MAIN / "data/processed/calibration"
OUT = Path(__file__).parent
RUNS = {"baseline": "2026-12-11_stageb", "e1_rmfix": "2026-12-14_stageb_e1_rmfix"}


def per_case(run: str) -> pd.DataFrame:
    fr = json.load(open(CAL / run / "final_run.json"))
    sf, delta = fr["sigma_fit"], fr["loss"]["delta"]
    res = pd.read_csv(CAL / run / "residuals_final.csv")
    res = res[res.set.astype(str).str.startswith("CAL")].copy()
    mf = pd.read_csv(CAL / run / "model_final.csv")[["case", "EI_NOx_model", "EI_CO_model"]]
    d = res[["case", "ei_nox_meas", "ei_co_meas", "rho_nox", "rho_co"]].merge(mf, on="case", how="left")
    d["rho_nox_re"] = huber_rho(np.log(d.EI_NOx_model / d.ei_nox_meas) / sf["nox"], delta)
    d["rho_co_re"] = huber_rho(np.log(d.EI_CO_model / d.ei_co_meas) / sf["co"], delta)
    chk = max(np.abs(d.rho_nox_re - d.rho_nox).max(), np.abs(d.rho_co_re - d.rho_co).max())
    j = (d.rho_nox_re + d.rho_co_re).sum() / (2 * len(d))
    print(f"{run}: n_cal {len(d)}, J recomputed {j:.6f} vs final_run J_cal_20_cells {fr['J_cal_20_cells']:.6f}; max |rho - stored| {chk:.2e}")
    d["chi2"] = d.rho_nox_re + d.rho_co_re
    return d[["case", "chi2"]]


if __name__ == "__main__":
    b, e = per_case(RUNS["baseline"]), per_case(RUNS["e1_rmfix"])
    d = b.merge(e, on="case", suffixes=("_base", "_e1"))
    assert len(d) == 52
    days = pd.read_csv(MAIN / "data/processed/cases.csv")[["case", "test_date"]]
    days["case"] = days.case.astype(float)
    d = d.merge(days, on="case", how="left")
    d["dchi2"] = d.chi2_base - d.chi2_e1
    d.to_csv(OUT / "t209_day_split_cases.csv", index=False)
    g = d.groupby("test_date").agg(n=("case", "size"), dchi2=("dchi2", "sum")).reset_index()
    tot = g.dchi2.sum()
    g["share"] = g.dchi2 / tot
    g.to_csv(OUT / "t209_day_split.csv", index=False)
    n = len(g)
    m, s = g.dchi2.mean(), g.dchi2.std(ddof=1)
    t = m / (s / np.sqrt(n))
    p = 2 * stats.t.sf(abs(t), n - 1)
    top = g.loc[g.dchi2.idxmax()]
    print(g.to_string(index=False))
    print(f"total delta chi2 {tot:.3f} (= 104 x dJ {tot / 104:.5f}); days {n}; per-day mean {m:.3f}, sd {s:.3f}, t({n - 1}) = {t:.2f}, p = {p:.3f}; "
          f"largest day {top.test_date} {top.dchi2:.3f} = {100 * top.share:.0f} % of the total")
    drop = g.drop(index=g.dchi2.idxmax())
    print(f"without the largest day: total {drop.dchi2.sum():.3f}, mean {drop.dchi2.mean():.3f}, t({len(drop) - 1}) = "
          f"{drop.dchi2.mean() / (drop.dchi2.std(ddof=1) / np.sqrt(len(drop))):.2f}")
