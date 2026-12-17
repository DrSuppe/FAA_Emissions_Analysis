"""T184 post-processing: tables for t184_forward_runs.md from t184_sensible_runs.csv and t184_zone_*.csv (no model runs).

A: rise from the 366 K level to the 589 K level (mean over the hot cases minus mean over the cold cases, same cases for
model and measurement) for EI_NOx, EI_CO, N2O [ppm, wet plane] and NO2/NOx; plus the same-day pair 244 (363 K) -> 245 (588 K).
B: per-zone N2O formed (out - in) as a share of plane N2O; net N2O production by reaction group per zone; N-fixation
pathway split of the 244 -> 245 increment (sum over every element of fix_g(245) - fix_g(244), / increment of exit NOx moles).
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).parent
R = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
em = pd.read_csv(R / "data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv",
                 usecols=["case", "n2o_ppm_mean", "no_ppm_wet", "no2_ppm_wet", "ei_nox_g_kg", "ei_co_g_kg"])
cs = pd.read_csv(R / "data/processed/cases.csv", usecols=["case", "test_date", "t_fuel_main_k", "phi_total", "p4_pa"])
meas = cs.merge(em, on="case").set_index("case")
meas["no2_nox"] = meas.no2_ppm_wet / (meas.no_ppm_wet + meas.no2_ppm_wet)

pd.set_option("display.width", 250)
if (OUT / "t184_sensible_runs.csv").exists():
    a = pd.read_csv(OUT / "t184_sensible_runs.csv")
    a["N2O_ppm"] = a.X_N2O * 1e6
    a["no2_nox"] = a.X_NO2 / (a.X_NO + a.X_NO2)
    print("A per case\n", a[["tag", "case", "level", "t_fuel_main", "EI_NOx", "EI_CO", "N2O_ppm", "no2_nox", "f_D", "error", "wall"]].round(4).to_string())
    m = meas.loc[a.case.unique()]
    mm = m.rename(columns={"ei_nox_g_kg": "EI_NOx", "ei_co_g_kg": "EI_CO", "n2o_ppm_mean": "N2O_ppm"})
    mm["tag"] = "Measured"; mm["case"] = mm.index
    mm["level"] = a.drop_duplicates("case").set_index("case").level.reindex(mm.index).values
    allr = pd.concat([a[["tag", "case", "level", "EI_NOx", "EI_CO", "N2O_ppm", "no2_nox"]],
                      mm[["tag", "case", "level", "EI_NOx", "EI_CO", "N2O_ppm", "no2_nox"]]], ignore_index=True)
    allr = allr[allr.case != 243.0]  # 243: outlier against its day neighbours (zone_no_budget.md); excluded from the means
    rows = []
    for tag, g in allr.groupby("tag", sort=False):
        c, h = g[g.level == "cold"].mean(numeric_only=True), g[g.level == "hot"].mean(numeric_only=True)
        p0, p1 = g[g.case == 244.0].iloc[0], g[g.case == 245.0].iloc[0]
        r = dict(tag=tag, n_cold=int((g.level == "cold").sum()), n_hot=int((g.level == "hot").sum()))
        for q in ("EI_NOx", "EI_CO", "N2O_ppm", "no2_nox"):
            r[f"{q}_cold"], r[f"{q}_hot"], r[f"d_{q}"] = c[q], h[q], h[q] - c[q]
            r[f"pair_d_{q}"] = p1[q] - p0[q]
        r["rel_NOx"] = h.EI_NOx / c.EI_NOx - 1
        r["rel_CO"] = h.EI_CO / c.EI_CO - 1
        r["dlnCO_dlnNOx"] = np.log(h.EI_CO / c.EI_CO) / np.log(h.EI_NOx / c.EI_NOx)
        r["pair_rel_NOx"] = p1.EI_NOx / p0.EI_NOx - 1
        r["pair_rel_CO"] = p1.EI_CO / p0.EI_CO - 1
        r["pair_dlnCO_dlnNOx"] = np.log(p1.EI_CO / p0.EI_CO) / np.log(p1.EI_NOx / p0.EI_NOx)
        rows.append(r)
    rise = pd.DataFrame(rows)
    me = rise.set_index("tag").loc["Measured"]
    for q in ("EI_CO", "N2O_ppm", "no2_nox", "EI_NOx"):
        rise[f"frac_of_meas_d_{q}"] = rise[f"d_{q}"] / me[f"d_{q}"]
        rise[f"frac_of_meas_pair_d_{q}"] = rise[f"pair_d_{q}"] / me[f"pair_d_{q}"]
    rise.to_csv(OUT / "t184_rise_table.csv", index=False)
    print("\nA rise table\n", rise.round(4).T.to_string())

if (OUT / "t184_zone_elements.csv").exists():
    e = pd.read_csv(OUT / "t184_zone_elements.csv")
    k = pd.read_csv(OUT / "t184_zone_cases.csv")
    k["N2O_ppm"] = k.X_N2O_exit_run * 1e6
    print("\nB cases\n", k[["tag", "case", "t_fuel_main", "EI_NOx", "EI_CO", "N2O_ppm", "f_D", "share_sum", "share_N2O_sum", "error", "wall"]].round(4).to_string())
    n2g = [c for c in e.columns if c.startswith("n2o_")]
    z = e.groupby(["tag", "case", "zone"])[["share_NO", "share_N2O", "N2O_formed"] + n2g].sum().reset_index()
    exitn = k.set_index(["tag", "case"]).N2O_exit
    for c in n2g:
        z[c] = z[c] / [exitn[(t_, c_)] for t_, c_ in zip(z.tag, z.case)]  # as multiple of plane N2O
    z.to_csv(OUT / "t184_zone_n2o.csv", index=False)
    print("\nB zone N2O (shares of plane N2O; n2o_* = net production per group / plane N2O)\n", z.round(3).to_string())
    xz = e.groupby(["tag", "case", "zone"]).apply(lambda g: np.average(g.X_N2O, weights=g.mdot_out) * 1e6).rename("X_N2O_ppm_mflow_avg")
    xz.reset_index().to_csv(OUT / "t184_zone_xn2o.csv", index=False)
    print(xz.unstack("case").round(3).to_string())
    fix = [c for c in e.columns if c.startswith("fix_")]
    rows = []
    for tag, g in e.groupby("tag", sort=False):
        kk = k[k.tag == tag].set_index("case")
        nox = kk.NO_exit + kk.NO2_exit
        d = g[g.case == 245.0][fix].sum() - g[g.case == 244.0][fix].sum()
        dz = g[g.case == 245.0].groupby("zone")[["NO_formed", "NO2_formed"]].sum().sum(axis=1) - g[g.case == 244.0].groupby("zone")[["NO_formed", "NO2_formed"]].sum().sum(axis=1)
        r = dict(tag=tag, dNOx_rel=nox[245.0] / nox[244.0] - 1, dEI_NOx=kk.EI_NOx[245.0] - kk.EI_NOx[244.0],
                 dEI_CO=kk.EI_CO[245.0] - kk.EI_CO[244.0], N2O_ppm_244=kk.X_N2O_exit_run[244.0] * 1e6,
                 N2O_ppm_237=kk.X_N2O_exit_run[237.0] * 1e6, N2O_ppm_245=kk.X_N2O_exit_run[245.0] * 1e6)
        dn = nox[245.0] - nox[244.0]
        for f in fix:
            r[f"incr_{f}"] = d[f] / dn
        for zz, v in dz.items():
            r[f"incr_zone_{zz}"] = v / dn
        rows.append(r)
    sp = pd.DataFrame(rows)
    sp.to_csv(OUT / "t184_pathway_split.csv", index=False)
    print("\nB increment split (fractions of the exit-NOx molar increment 244 -> 245)\n", sp.round(3).T.to_string())

# ---- A, paired counterfactual: each cold case as run vs the same case with all fuel temperatures at 589 K
if (OUT / "t184_counterfactual_runs.csv").exists():
    a = pd.read_csv(OUT / "t184_sensible_runs.csv")
    cf = pd.read_csv(OUT / "t184_counterfactual_runs.csv")
    for df in (a, cf):
        df["N2O_ppm"] = df.X_N2O * 1e6
        df["no2_nox"] = df.X_NO2 / (df.X_NO + df.X_NO2)
    j = cf.merge(a[a.level == "cold"], on=["tag", "case"], suffixes=("_589", "_366"))
    rows = []
    for tag, g in j.groupby("tag", sort=False):
        r = dict(tag=tag, n=len(g), dT_mean=(589.0 - g.t_fuel_main_366).mean())
        for q in ("EI_NOx", "EI_CO", "N2O_ppm", "no2_nox"):
            r[f"d_{q}"] = (g[f"{q}_589"] - g[f"{q}_366"]).mean()
        r["rel_NOx"] = (g.EI_NOx_589 / g.EI_NOx_366).mean() - 1
        r["rel_CO"] = (g.EI_CO_589 / g.EI_CO_366).mean() - 1
        r["rel_N2O"] = (g.N2O_ppm_589 / g.N2O_ppm_366).mean() - 1
        r["dlnCO_dlnNOx"] = np.mean(np.log(g.EI_CO_589 / g.EI_CO_366) / np.log(g.EI_NOx_589 / g.EI_NOx_366))
        r["f_D_589"] = g.f_D_589.mean()
        rows.append(r)
    # measured: t181 Jet A matched within-day slopes per 100 K scaled to the mean dT (linear extrapolation, see md)
    dT = rows[0]["dT_mean"] / 100.0
    rows.append(dict(tag="Measured (t181 slope x dT)", n=89, dT_mean=dT * 100, d_N2O_ppm=-0.084 * dT, d_no2_nox=-0.012 * dT,
                     rel_NOx=np.exp(0.30 * dT) - 1, rel_CO=np.exp(-0.23 * dT) - 1, dlnCO_dlnNOx=-0.79))
    pr = pd.DataFrame(rows)
    m = pr.iloc[-1]
    for q in ("d_N2O_ppm", "d_no2_nox", "rel_NOx", "rel_CO"):
        pr[f"frac_meas_{q}"] = pr[q] / m[q]
    pr.to_csv(OUT / "t184_paired_rise.csv", index=False)
    print("\nA paired counterfactual (cold cases as run -> 589 K)\n", pr.round(4).T.to_string())
