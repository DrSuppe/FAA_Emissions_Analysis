"""T230 (b): Table 4 / Supplement S8 NOx bias/RMS of ln(EI_model/EI_meas) per hold-out set, baseline vs two-mode,
on each run's own cases and on the common cases. Read-only; pandas only.
Usage: .venv/bin/python scripts/checks/t230_table4_common.py
"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RUNS = {"baseline": "2026-12-11_stageb", "two_mode": "2026-12-14_stageb_e1_rmfix"}


def load(run):
    d = pd.read_csv(ROOT / "data/processed/calibration" / run / "residuals_final.csv")
    d["ln"] = np.log(d.EI_NOx_model / d.ei_nox_meas)
    d = d[np.isfinite(d.ln)]
    return d.assign(sets=d["set"].fillna("").str.split(";")).explode("sets")


def stats(x):
    return pd.Series({"n": len(x), "bias": x.mean(), "rms": np.sqrt((x ** 2).mean())})


b, t = load(RUNS["baseline"]), load(RUNS["two_mode"])
rows = []
for s in sorted(set(b.sets) | set(t.sets)):
    if not s:
        continue
    cb, ct = set(b[b.sets == s].case), set(t[t.sets == s].case)
    com = cb & ct
    for lab, d, cs in (("baseline_own", b, cb), ("two_mode_own", t, ct), ("baseline_common", b, com), ("two_mode_common", t, com)):
        r = stats(d[(d.sets == s) & d.case.isin(cs)].drop_duplicates("case").ln)
        rows.append({"set": s, "variant": lab, **r.to_dict()})
    extra = sorted(ct - cb), sorted(cb - ct)
    print(s, "two-mode only:", extra[0], "baseline only:", extra[1])
out = pd.DataFrame(rows)
print(out.pivot(index="set", columns="variant", values=["n", "bias", "rms"]).round(3).to_string())
