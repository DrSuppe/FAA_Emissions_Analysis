"""T184 (A, paired): each 366 K-level case of t184_sensible_runs.py re-run with all three fuel temperatures set to 589 K,
everything else held (same air, fuel flows, p4, T3). The 589 - as-run difference is the model's pure fuel-temperature
response, free of the case-mix difference between the cold and hot measured sets. Variants as in t184_sensible_runs.py.

    PYTHONPATH=src OMP_NUM_THREADS=1 .venv/bin/python docs/analysis/reviewer_2026-12-16/t184_counterfactual_runs.py
"""
from __future__ import annotations

import multiprocessing as mp
import sys
from pathlib import Path

import pandas as pd

OUT = Path(__file__).parent
sys.path.insert(0, str(OUT))
import t184_zone_budget_n2o as t  # noqa: E402
from t184_sensible_runs import COLD, TAGS  # noqa: E402

if __name__ == "__main__":
    v = t.variants()
    jobs = [(tag, c, v[tag][0], v[tag][1], v[tag][2], True, 589.0) for tag in TAGS for c in COLD if c != 243.0]
    with mp.get_context("spawn").Pool(2, maxtasksperchild=4) as p:
        res = p.map(t.worker, jobs, chunksize=1)
    df = pd.DataFrame([r[1] for r in res])
    df.to_csv(OUT / "t184_counterfactual_runs.csv", index=False)
    print(df.round(5).to_string())
