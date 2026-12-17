"""T193: score the E3 forward screen (e3_screen_runs.csv) per lambda_b; lambda_b = 0 = t184 StageB rows.
    .venv/bin/python docs/analysis/journal_program_2026-12-17/e3_screen/e3_screen_analysis.py
Definitions (paired = each cold case as run vs the same case with all fuel temperatures at 589 K, t184 'A paired'):
  slope      mean over pairs of ln(EI_NOx_589/EI_NOx_cold) / (589 - T_cold) x 100 K; recovery = slope / 0.30 (measured, t181
             within-day ln NOx slope per 100 K, F-table t184 'Measured (t181 slope x dT)')
  CO/NOx     mean over pairs of ln(EI_CO ratio)/ln(EI_NOx ratio) (t184 def) -- 'fuel temperature alone' (F65); measured -0.79
             [-1.45, -0.61] is as-run within-day and is compared only with the as-run proxy below
  as-run     proxy: (mean ln X over 5 hot as-run cases - mean over 11 cold as-run) ratio CO/NOx; small set, no day structure [Low]
  NO2/NOx    mean paired change of X_NO2/(X_NO+X_NO2); measured falls (-0.012 per 100 K, t181)
"""
from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).parent
T184 = OUT.parents[1] / "reviewer_2026-12-16"
COLD = (28.0, 29.0, 244.0, 429.0, 452.0, 555.0, 558.0, 561.0, 631.0, 633.0, 635.0)
HOT = (48.0, 49.0, 246.0, 471.0, 245.0)
BUDGET = (244.0, 237.0, 245.0)

e3 = pd.read_csv(OUT / "e3_screen_runs.csv")
sens = pd.read_csv(T184 / "t184_sensible_runs.csv").query("tag == 'StageB'")
cf = pd.read_csv(T184 / "t184_counterfactual_runs.csv").query("tag == 'StageB'")
base = pd.concat([sens, cf], ignore_index=True).assign(lambda_b=0.0, b=0.5)
san = e3[(e3.lambda_b == 0) & (e3.case == 28.0)]
if len(san):
    ref = sens[sens.case == 28.0].iloc[0]
    print("sanity case 28 lambda 0: rel diff NOx %.2e CO %.2e" % (san.EI_NOx.iloc[0] / ref.EI_NOx - 1, san.EI_CO.iloc[0] / ref.EI_CO - 1))
allr = pd.concat([base, e3[e3.lambda_b != 0]], ignore_index=True)
allr["cf"] = allr.t_override.notna()
allr["no2_nox"] = allr.X_NO2 / (allr.X_NO + allr.X_NO2)

rows, bud = [], []
for lam, g in allr.groupby("lambda_b"):
    a, c = g[~g.cf].set_index("case"), g[g.cf].set_index("case")
    pc = [k for k in COLD if k in a.index and k in c.index]
    hc = [k for k in HOT if k in a.index]
    if not pc:
        continue
    dT = 589.0 - a.loc[pc, "t_fuel_main"]
    dn = np.log(c.loc[pc, "EI_NOx"] / a.loc[pc, "EI_NOx"])
    dc = np.log(c.loc[pc, "EI_CO"] / a.loc[pc, "EI_CO"])
    slope = float((dn / dT * 100).mean())
    r = dict(lambda_b=lam, b_589=float(1 / (1 + np.exp(-lam * 223))), n_pairs=len(pc), n_hot=len(hc),
             slope_per100K=slope, recovery=slope / 0.30, rel_NOx_paired=float(np.exp(dn).mean() - 1),
             dlnCO_per100K=float((dc / dT * 100).mean()), CO_falls=bool(dc.mean() < 0),
             co_nox_paired=float((dc / dn).mean()), co_nox_paired_ratio_of_means=float(dc.mean() / dn.mean()),
             d_no2_nox_per100K=float(((c.loc[pc, "no2_nox"] - a.loc[pc, "no2_nox"]) / dT * 100).mean()))
    if len(hc) == len(HOT):
        lc, lh = a.loc[list(COLD)], a.loc[hc]
        r["co_nox_asrun_proxy"] = float((np.log(lh.EI_CO).mean() - np.log(lc.EI_CO).mean())
                                         / (np.log(lh.EI_NOx).mean() - np.log(lc.EI_NOx).mean()))
        r["slope_asrun_proxy"] = float((np.log(lh.EI_NOx).mean() - np.log(lc.EI_NOx).mean())
                                       / (lh.t_fuel_main.mean() - lc.t_fuel_main.mean()) * 100)
    r["rule1_slope_and_CO"] = bool(r["recovery"] >= 0.5 and r["CO_falls"])
    rows.append(r)
    for k in BUDGET:
        if k in a.index:
            bud.append(dict(lambda_b=lam, case=k, t_fuel_main=a.loc[k, "t_fuel_main"], b=a.loc[k, "b"], EI_NOx=a.loc[k, "EI_NOx"],
                            EI_CO=a.loc[k, "EI_CO"], no2_nox=a.loc[k, "no2_nox"]))
sc = pd.DataFrame(rows)
sc.to_csv(OUT / "e3_screen_scores.csv", index=False)
bd = pd.DataFrame(bud)
bd.to_csv(OUT / "e3_screen_budget.csv", index=False)
pd.set_option("display.width", 250)
print(sc.round(4).T.to_string())
print(bd.round(4).to_string())
print("errors:", allr.error.dropna().unique()[:5])
