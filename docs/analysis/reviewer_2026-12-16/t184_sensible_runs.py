"""T184 (A): sensible-heat-only forward run vs the baseline and the two-mode (r_m-held) fits.

Forward evaluations only (no fitting). Variants from t184_zone_budget_n2o.variants():
  StageB        baseline theta (2026-12-11_stageb), kappa_d = 0
  E1rmfix       two-mode r_m-held theta (2026-12-14_stageb_e1_rmfix)
  SensibleOnly  baseline theta with S_589 := S_366 (S frozen) and kappa_d = 0, so the only fuel-temperature effect is
                the fuel enthalpy entering the mixture (both circuits)
Cases: Jet A, pilot_and_main, p4 0.5-1.5 MPa, phi_metered 0.47-0.51 (the matched band of t181), main fuel temperature
within 10 K of the 366 K level (12 cases: near-replicates on 2026-10-15/22 thinned to 3 per day) and within 30 K of
589 K (4 cases), plus the three budget cases 244/237/245. 10 cells, fit tolerances, 2 workers.

    PYTHONPATH=src OMP_NUM_THREADS=1 .venv/bin/python docs/analysis/reviewer_2026-12-16/t184_sensible_runs.py
"""
from __future__ import annotations

import multiprocessing as mp
import sys
from pathlib import Path

import pandas as pd

OUT = Path(__file__).parent
sys.path.insert(0, str(OUT))
import t184_zone_budget_n2o as t  # noqa: E402

COLD = (28.0, 29.0, 243.0, 244.0, 429.0, 452.0, 555.0, 558.0, 561.0, 631.0, 633.0, 635.0)
HOT = (48.0, 49.0, 246.0, 471.0, 245.0)
MID = (237.0,)
TAGS = ("SensibleOnly", "StageB", "E1rmfix")

if __name__ == "__main__":
    v = t.variants()
    jobs = [(tag, c, v[tag][0], v[tag][1], v[tag][2], True) for tag in TAGS for c in COLD + HOT + MID]
    with mp.get_context("spawn").Pool(2, maxtasksperchild=4) as p:
        res = p.map(t.worker, jobs, chunksize=1)
    df = pd.DataFrame([r[1] for r in res])
    df["level"] = df.case.map({**{c: "cold" for c in COLD}, **{c: "hot" for c in HOT}, **{c: "mid" for c in MID}})
    df.to_csv(OUT / "t184_sensible_runs.csv", index=False)
    print(df.round(5).to_string())
