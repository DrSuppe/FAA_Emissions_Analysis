"""T145: circuit-decoupled fuel-heating cases (data part).

(1) GS190 2022-08-12 main-only heating series (cases 284-288, pilots 320-350 K) vs the GS190 both-heated cases at the
    same phi/P3 (266, 272, 295 on 2022-08-05/16): EI_NOx, EI_CO vs T_main, two-point and OLS slopes.
(2) Partially decoupled days: within-day OLS  ln EI_NOx = a + b_m T_main + b_p T_pilot [+ c phi]  with classical SEs,
    corr(T_main, T_pilot) and the variance inflation factor. T_pilot = fuel-mass-weighted mean of the two pilot circuits
    (primary-only as a sensitivity). Main-on cases only, T_main <= 585 K (pre-knee; above ~590 K EI_NOx collapses on
    several days, a separate effect). Pooled Jet A fit with day fixed effects as well.

    PYTHONPATH=src .venv/bin/python docs/analysis/reviewer_2026-12-15/t145_circuit_decoupled.py
Measured EI from data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv (joined on case).
"""
from pathlib import Path
import numpy as np, pandas as pd

REPO = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
OUT = Path(__file__).parent
EM = REPO / "data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv"
COLS = ["case", "test_date", "fuel", "config", "phi_total", "t_fuel_main_k", "t_fuel_pilot_primary_k",
        "t_fuel_pilot_secondary_k", "mdot_fuel_main_kg_s", "mdot_fuel_pilot_primary_kg_s",
        "mdot_fuel_pilot_secondary_kg_s", "t3_degf", "p3_psia"]


def load():
    c = pd.read_csv(REPO / "data/processed/cases.csv")[COLS]
    e = pd.read_csv(EM)[["case", "ei_nox_g_kg", "ei_nox_g_kg_std", "ei_co_g_kg", "drift_flag"]]
    d = c.merge(e, on="case")
    mp, ms = d.mdot_fuel_pilot_primary_kg_s, d.mdot_fuel_pilot_secondary_kg_s
    d["t_pilot_k"] = (mp * d.t_fuel_pilot_primary_k + ms * d.t_fuel_pilot_secondary_k) / (mp + ms)
    d["t3_k"] = (d.t3_degf - 32) * 5 / 9 + 273.15
    return d


def ols(X, y):
    X = np.column_stack([np.ones(len(y))] + list(X))
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    r = y - X @ b
    dof = len(y) - X.shape[1]
    s2 = r @ r / dof if dof > 0 else np.nan
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    return b, se, dof, np.sqrt(s2)


def gs190(d):
    g = d[d.fuel == "GS190"].copy()
    mo = g[g.case.between(284, 288)].sort_values("t_fuel_main_k")
    bh = g[g.case.isin([266, 272, 295])].sort_values("t_fuel_main_k")  # phi 0.52, P3 ~143 psia, both circuits heated
    rows = []
    for lab, s in (("main_only_2022-08-12", mo), ("both_heated_2022-08-05/16", bh)):
        for _, r in s.iterrows():
            rows.append(dict(series=lab, case=int(r.case), test_date=r.test_date, phi=r.phi_total,
                             t_main_k=r.t_fuel_main_k, t_pilot_k=r.t_pilot_k, t3_k=r.t3_k, p3_psia=r.p3_psia,
                             ei_nox=r.ei_nox_g_kg, ei_nox_std=r.ei_nox_g_kg_std, ei_co=r.ei_co_g_kg, drift=r.drift_flag))
    tab = pd.DataFrame(rows)
    tab.to_csv(OUT / "t145_gs190_series.csv", index=False)
    summ = {}
    for lab, s in (("main_only", mo), ("both_heated", bh)):
        x, y = s.t_fuel_main_k.values, s.ei_nox_g_kg.values
        b, se, *_ = ols([x], y)
        summ[lab] = dict(rise=y[-1] - y[0], dT=x[-1] - x[0], two_pt=(y[-1] - y[0]) / (x[-1] - x[0]), ols=b[1], ols_se=se[1],
                         ln_ols=ols([x], np.log(y))[0][1])
    s = mo[mo.case >= 285]  # T3 constant (921-924 F) from 285 on; 284 is 27 F (15 K) colder
    b, se, *_ = ols([s.t_fuel_main_k.values], s.ei_nox_g_kg.values)
    summ["main_only_285_288"] = dict(ols=b[1], ols_se=se[1], rise=s.ei_nox_g_kg.values[-1] - s.ei_nox_g_kg.values[0],
                                     dT=s.t_fuel_main_k.values[-1] - s.t_fuel_main_k.values[0])
    s = bh[bh.case != 266]
    summ["both_heated_272_295"] = dict(two_pt=(s.ei_nox_g_kg.values[-1] - s.ei_nox_g_kg.values[0]) /
                                       (s.t_fuel_main_k.values[-1] - s.t_fuel_main_k.values[0]))
    return tab, summ


DAYS = ["2021-05-12", "2025-09-30", "2025-10-22", "2025-10-29", "2025-11-10", "2025-11-12", "2026-10-15", "2026-10-22"]


def per_day(d, tpcol="t_pilot_k", tmax=585.0):
    out = []
    for day in DAYS:
        g = d[(d.test_date == day) & (d.mdot_fuel_main_kg_s > 0) & (d.t_fuel_main_k <= tmax)].dropna(subset=["ei_nox_g_kg"])
        tm, tp, ph, y = g.t_fuel_main_k.values, g[tpcol].values, g.phi_total.values, np.log(g.ei_nox_g_kg.values)
        X = [tm, tp]
        use_phi = ph.max() - ph.min() > 0.03
        if use_phi:
            X.append(ph)
        b, se, dof, sres = ols(X, y)
        rho = np.corrcoef(tm, tp)[0, 1]
        if use_phi:  # VIF of T_main given the other regressors
            Z = np.column_stack([np.ones(len(y)), tp, ph]); r = tm - Z @ np.linalg.lstsq(Z, tm, rcond=None)[0]
            vif = np.var(tm) / np.var(r)
        else:
            vif = 1 / (1 - rho ** 2)
        out.append(dict(day=day, fuel=g.fuel.iloc[0], n=len(g), n_plateaus=int(np.unique(np.round(tm / 15.0)).size), dof=dof, phi_cov=use_phi, tm_range=f"{tm.min():.0f}-{tm.max():.0f}",
                        tp_range=f"{tp.min():.0f}-{tp.max():.0f}", corr_tm_tp=rho, vif_tm=vif,
                        b_main_per_K=b[1], se_main=se[1], b_pilot_per_K=b[2], se_pilot=se[2],
                        b_sum=b[1] + b[2], resid_sd=sres))
    return pd.DataFrame(out)


def pooled(d, days, tpcol="t_pilot_k", tmax=585.0):
    g = d[d.test_date.isin(days) & (d.mdot_fuel_main_kg_s > 0) & (d.t_fuel_main_k <= tmax)].dropna(subset=["ei_nox_g_kg"])
    dummies = [(g.test_date == k).astype(float).values for k in days[1:]]
    b, se, dof, _ = ols([g.t_fuel_main_k.values, g[tpcol].values, g.phi_total.values] + dummies, np.log(g.ei_nox_g_kg.values))
    # correlation of T_main and T_pilot after removing day means
    tm = g.t_fuel_main_k - g.groupby("test_date").t_fuel_main_k.transform("mean")
    tp = g[tpcol] - g.groupby("test_date")[tpcol].transform("mean")
    return dict(days=";".join(days), n=len(g), dof=dof, corr_within=np.corrcoef(tm, tp)[0, 1], b_main=b[1], se_main=se[1],
                b_pilot=b[2], se_pilot=se[2])


def model_compare(d):
    """Measured vs frozen networks (t145_runs.py output): per case, the rise over each series and the slope ratio."""
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    m = pd.read_csv(OUT / "t145_model_runs.csv").pivot(index="case", columns="model", values="EI_NOx")
    t = d.set_index("case").loc[m.index, ["test_date", "t_fuel_main_k", "t_pilot_k", "ei_nox_g_kg"]].join(m)
    t.index = t.index.astype(int)
    t.round(3).to_csv(OUT / "t145_model_vs_measured.csv")
    print(); print(t.round(3).to_string())
    rows = []
    for lab, cs in (("GS190 main-only 284-288", [284, 285, 286, 287, 288]), ("GS190 main-only 285-288", [285, 286, 287, 288]),
                    ("Jet A 2026-10-22 646-655", [646, 650, 651, 653, 655])):
        s = t.loc[cs].sort_values("t_fuel_main_k")
        r = dict(series=lab, dT_main=s.t_fuel_main_k.iloc[-1] - s.t_fuel_main_k.iloc[0])
        for col in ("ei_nox_g_kg", "baseline", "two_mode"):
            r[f"rise_{col}"] = s[col].iloc[-1] - s[col].iloc[0]
            r[f"slope_{col}"] = np.polyfit(s.t_fuel_main_k, s[col], 1)[0]
        for col in ("baseline", "two_mode"):
            r[f"slope_ratio_{col}"] = r[f"slope_{col}"] / r["slope_ei_nox_g_kg"]
        rows.append(r)
    rr = pd.DataFrame(rows); rr.to_csv(OUT / "t145_model_rise.csv", index=False)
    print(); print(rr.round(4).T.to_string())
    g = pd.read_csv(OUT / "t145_gs190_series.csv")
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    mo, bh = g[g.series.str.startswith("main")], g[g.series.str.startswith("both")]
    ax.errorbar(mo.t_main_k, mo.ei_nox, yerr=mo.ei_nox_std, fmt="o-", color="k", label="measured, main only (pilots 310-345 K)")
    ax.plot(bh.t_main_k, bh.ei_nox, "s--", color="0.55", mfc="white", label="measured, both circuits heated (other days)")
    s = t.loc[[284, 285, 286, 287, 288]].sort_values("t_fuel_main_k")
    ax.plot(s.t_fuel_main_k, s.baseline, "^-", color="#1f77b4", label="baseline network (frozen)")
    ax.plot(s.t_fuel_main_k, s.two_mode, "v-", color="#d62728", label="two-mode network, r_m held (frozen)")
    ax.set_xlabel("main-circuit fuel temperature [K]"); ax.set_ylabel("EI NOx [g/kg]")
    ax.set_title("GS190, phi 0.52, P3 142 psia: main-only fuel heating", fontsize=10)
    ax.grid(alpha=0.3); ax.legend(fontsize=8, loc="lower right")
    fig.tight_layout(); fig.savefig(OUT / "t145_gs190_main_only.png", dpi=160)


def curvature_check(d, days=("2025-10-22", "2026-10-15", "2026-10-22", "2025-11-10")):
    """Sensitivity: add a quadratic in T_main ((T_main - 450 K)/100 K)^2. The pilot temperature lags the main at the
    hot end, so a linear T_pilot term can stand in for the concavity of EI_NOx(T_main); this shows how far it does."""
    out = []
    for day in days:
        g = d[(d.test_date == day) & (d.mdot_fuel_main_kg_s > 0) & (d.t_fuel_main_k <= 585)].dropna(subset=["ei_nox_g_kg"])
        tm, tp, y = g.t_fuel_main_k.values, g.t_pilot_k.values, np.log(g.ei_nox_g_kg.values)
        b, se, dof, sres = ols([tm, tp, ((tm - 450) / 100) ** 2], y)
        out.append(dict(day=day, n=len(g), b_main=b[1], se_main=se[1], b_pilot=b[2], se_pilot=se[2], b_quad=b[3],
                        se_quad=se[3], resid_sd=sres, resid_sd_main_quad_only=ols([tm, ((tm - 450) / 100) ** 2], y)[3]))
    return pd.DataFrame(out)


def main():
    pd.set_option("display.width", 250)
    d = load()
    tab, summ = gs190(d)
    print(tab.round(3).to_string()); print()
    for k, v in summ.items():
        print(k, {a: round(float(x), 4) for a, x in v.items()})
    res = per_day(d); res["pilot_def"] = "mass-weighted"
    res2 = per_day(d, "t_fuel_pilot_primary_k"); res2["pilot_def"] = "primary"
    allr = pd.concat([res, res2]); allr.to_csv(OUT / "t145_per_day_regression.csv", index=False)
    print(); print(allr.round(5).to_string())
    jetA = ["2025-09-30", "2025-10-22", "2026-10-15", "2026-10-22"]
    pr = [pooled(d, jetA), pooled(d, jetA, "t_fuel_pilot_primary_k"), pooled(d, ["2025-11-10", "2025-11-12"])]
    pd.DataFrame(pr).to_csv(OUT / "t145_pooled_regression.csv", index=False)
    print(); print(pd.DataFrame(pr).round(5).to_string())
    cc = curvature_check(d); cc.to_csv(OUT / "t145_per_day_curvature.csv", index=False)
    print(); print(cc.round(5).to_string())
    if (OUT / "t145_model_runs.csv").exists():
        model_compare(d)


if __name__ == "__main__":
    main()
