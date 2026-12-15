"""T115 (WP3 of docs/specs/reviewer_response_2026-12-15.md): knee test, superheat collapse,
circuit attribution and sensible-heat arithmetic for the fuel-temperature NOx effect.

Run:  .venv/bin/python docs/analysis/reviewer_2026-12-15/t115_superheat.py
Writes t115_results.json and t115_*.png next to this file. No reactor-network runs; Cantera is
used for HP equilibrium only.

Case selection = F13 slope definition (docs/findings.md F13, F25): mode pilot_and_main,
phi_metered 0.47-0.51 (Jet A, HEFA), 0.51-0.56 (GS190), x = t_fuel_avg_k, measured EI from
data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv joined to data/processed/cases.csv.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
RNG = np.random.default_rng(0)
B = 2000

BANDS = {"Jet A": (0.47, 0.51), "HEFA": (0.47, 0.51), "GS190": (0.51, 0.56)}
COLORS = {"Jet A": "#1f5fa8", "HEFA": "#c4561d", "GS190": "#2e8b57"}

# ---------------------------------------------------------------- data
def load() -> pd.DataFrame:
    c = pd.read_csv(ROOT / "data/processed/cases.csv")
    e = pd.read_csv(ROOT / "data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv")
    cols = ["case", "t_fuel_avg_k", "t_fuel_main_k", "t_fuel_pilot_primary_k",
            "t_fuel_pilot_secondary_k", "mdot_fuel_main_kg_s", "mdot_fuel_pilot_primary_kg_s",
            "mdot_fuel_pilot_secondary_kg_s", "p4_pa", "t3_k"]
    d = e.merge(c[cols], on="case")
    d = d[d["mode"] == "pilot_and_main"]
    parts = [d[(d.fuel == f) & d.phi_metered.between(lo, hi)] for f, (lo, hi) in BANDS.items()]
    return pd.concat(parts, ignore_index=True)


# ---------------------------------------------------------------- least squares helpers
def day_dummies(days: np.ndarray) -> np.ndarray:
    days = np.asarray(days, dtype=object)
    u = np.unique(days)
    return (days[:, None] == u[None, :]).astype(float)


def ols(X: np.ndarray, y: np.ndarray):
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    r = y - X @ beta
    return beta, float(r @ r)


def aic(rss: float, n: int, k: int) -> float:
    """Gaussian AIC, k counts all fitted parameters incl. sigma; AICc correction added."""
    a = n * np.log(rss / n) + 2 * k
    return float(a + 2 * k * (k + 1) / max(n - k - 1, 1))


def base(days, fe):
    return day_dummies(days) if fe else np.ones((len(days), 1))


def fit_linear(T, y, days, fe):
    X = np.column_stack([base(days, fe), T])
    beta, rss = ols(X, y)
    return dict(rss=rss, k=X.shape[1] + 1, slope=float(beta[-1]))


def fit_hinge(T, y, days, fe, grid, min_side=4):
    """Continuous two-segment line, breakpoint profiled on a 1 K grid."""
    best = None
    for tb in grid:
        if (T < tb).sum() < min_side or (T >= tb).sum() < min_side:
            continue
        X = np.column_stack([base(days, fe), np.minimum(T - tb, 0), np.maximum(T - tb, 0)])
        beta, rss = ols(X, y)
        if best is None or rss < best["rss"]:
            best = dict(rss=rss, k=X.shape[1] + 2, tb=float(tb), s1=float(beta[-2]), s2=float(beta[-1]))
    return best


def fit_sat(T, y, days, fe, taus):
    """y = a_day + b (1 - exp(-(T - Tmin)/tau)); tau profiled on a log grid (T0 is absorbed by a, b)."""
    best = None
    t0 = T.min()
    for tau in taus:
        X = np.column_stack([base(days, fe), 1 - np.exp(-(T - t0) / tau)])
        beta, rss = ols(X, y)
        if best is None or rss < best["rss"]:
            best = dict(rss=rss, k=X.shape[1] + 2, tau=float(tau), b=float(beta[-1]))
    return best


GRID = np.arange(330.0, 571.0, 1.0)
TAUS = np.geomspace(10, 3000, 120)


def knee_block(s: pd.DataFrame, ycol: str, fe: bool, boot: bool):
    T = s.t_fuel_avg_k.to_numpy(float)
    y = s[ycol].to_numpy(float)
    days = s.test_date.to_numpy()
    n = len(y)
    L, H, S = fit_linear(T, y, days, fe), fit_hinge(T, y, days, fe, GRID), fit_sat(T, y, days, fe, TAUS)
    res = dict(n=n, n_days=int(len(np.unique(days))),
               aic_lin=aic(L["rss"], n, L["k"]), aic_hinge=aic(H["rss"], n, H["k"]), aic_sat=aic(S["rss"], n, S["k"]),
               slope_lin=L["slope"], tb=H["tb"], s1=H["s1"], s2=H["s2"], tau=S["tau"], b_sat=S["b"],
               rmse_lin=float(np.sqrt(L["rss"] / n)), rmse_hinge=float(np.sqrt(H["rss"] / n)))
    if boot:
        ud = np.unique(days)
        tbs, dA, s1s, s2s = [], [], [], []
        for _ in range(B):
            pick = RNG.choice(ud, size=len(ud), replace=True)
            idx = np.concatenate([np.flatnonzero(days == d_) for d_ in pick])
            lab = np.concatenate([np.full((days == d_).sum(), i) for i, d_ in enumerate(pick)])
            Tb, yb = T[idx], y[idx]
            if len(np.unique(np.round(Tb, -1))) < 3:
                continue
            Hb = fit_hinge(Tb, yb, lab, fe, GRID)
            Lb = fit_linear(Tb, yb, lab, fe)
            if Hb is None:
                continue
            tbs.append(Hb["tb"]); s1s.append(Hb["s1"]); s2s.append(Hb["s2"])
            dA.append(aic(Lb["rss"], len(yb), Lb["k"]) - aic(Hb["rss"], len(yb), Hb["k"]))
        tbs, dA = np.array(tbs), np.array(dA)
        res.update(boot_n=int(len(tbs)), tb_p16=float(np.percentile(tbs, 16)), tb_p50=float(np.median(tbs)),
                   tb_p84=float(np.percentile(tbs, 84)), tb_p2_5=float(np.percentile(tbs, 2.5)),
                   tb_p97_5=float(np.percentile(tbs, 97.5)),
                   frac_dAIC_gt2=float((dA > 2).mean()),
                   s2_over_s1_p50=float(np.median(np.array(s2s) / np.array(s1s))),
                   frac_s2_lt_half_s1=float((np.array(s2s) < 0.5 * np.array(s1s)).mean()))
        res["_tbs"] = tbs.tolist()
    return res


# ---------------------------------------------------------------- saturation temperatures
R = 8.314462618
P0 = 101325.0
# Atmospheric D86 points [K]. Jet A: mean of the two AmSpec COAs (docs/data/fuel_purchases.md Table 2):
#   T10 176.0/179.6 C, T50 214.1/220.3 C. HEFA: SwRI letter report 2024-02-26 (references/fuel/
#   Letter Report_Rolls-Royce_24-023_02262024.pdf, Table 2): T10 158.9 C, T50 194.4 C. GS190: Shell datasheet
#   (references/fuel/Shell_GTL_GS190_Properties.pdf): IBP 187 C, FBP 205 C only; T10/T50 interpolated linearly
#   (10 % and 50 % of the IBP-FBP span) [Low]; its Antoine constants give a direct cross-check.
D86 = {"Jet A": {"T10": 273.15 + (176.0 + 179.6) / 2, "T50": 273.15 + (214.1 + 220.3) / 2},
       "HEFA": {"T10": 273.15 + 158.9, "T50": 273.15 + 194.4},
       "GS190": {"T10": 273.15 + 187 + 0.1 * 18, "T50": 273.15 + 187 + 0.5 * 18}}
MW = {"Jet A": 158.6, "HEFA": 161.3, "GS190": 164.0}  # paper Table 2 (main.tex tab:fuels)
HV_RANGE = (250e3, 300e3)  # J/kg, latent heat near the boiling range [Medium]; see md for the source check


def t_sat_cc(tb_atm: float, p: float, hv: float, mw: float) -> float:
    """Clausius-Clapeyron with constant hv (J/kg): 1/T = 1/Tb - R ln(p/p0) / (hv M)."""
    return 1.0 / (1.0 / tb_atm - R * np.log(p / P0) / (hv * mw * 1e-3))


def t_sat_gs190_antoine(p: float) -> float:
    """Shell datasheet Antoine: log10(P/kPa) = A - B/(T/C + C); valid 50-200 C, extrapolated here."""
    A, Bc, C = 6.05658, 1574.4, 189.198
    return Bc / (A - np.log10(p / 1e3)) - C + 273.15


def tsat_table():
    rows = {}
    for f in D86:
        for lvl in ("T10", "T50"):
            for p in (1.0e6, 2.0e6):
                lo = t_sat_cc(D86[f][lvl], p, HV_RANGE[1], MW[f])  # larger hv -> lower T_sat
                hi = t_sat_cc(D86[f][lvl], p, HV_RANGE[0], MW[f])
                rows[f"{f}|{lvl}|{p/1e6:.0f}MPa"] = (float(lo), float(hi))
    rows["GS190|Antoine Tb(1 atm)"] = float(t_sat_gs190_antoine(P0))
    rows["GS190|Antoine|1MPa"] = float(t_sat_gs190_antoine(1e6))
    rows["GS190|Antoine|2MPa"] = float(t_sat_gs190_antoine(2e6))
    rows["GS190|CC from Antoine Tb, hv mid|1MPa"] = float(t_sat_cc(t_sat_gs190_antoine(P0), 1e6, 275e3, MW["GS190"]))
    return rows


def t_sat50_case(fuel: str, p: float) -> float:
    return t_sat_cc(D86[fuel]["T50"], p, 275e3, MW[fuel])


# ---------------------------------------------------------------- collapse test
def collapse(d: pd.DataFrame):
    d = d.copy()
    d["sh"] = d.t_fuel_avg_k - np.array([t_sat50_case(f, p) for f, p in zip(d.fuel, d.p4_pa)])
    y = d.ei_nox_g_kg.to_numpy(float)
    n = len(y)
    out = {}
    fuel_d = day_dummies(d.fuel.to_numpy())
    for xname in ("t_fuel_avg_k", "sh"):
        x = d[xname].to_numpy(float)
        # (A) one common line, no fuel terms: does the x-shift alone line the fuels up?
        _, rss = ols(np.column_stack([np.ones(n), x]), y)
        out[f"common_line|{xname}"] = dict(rmse=float(np.sqrt(rss / n)), aic=aic(rss, n, 3))
        # (B) common hinge, no fuel terms
        best = None
        for tb in np.arange(np.percentile(x, 10), np.percentile(x, 90), 1.0):
            _, r_ = ols(np.column_stack([np.ones(n), np.minimum(x - tb, 0), np.maximum(x - tb, 0)]), y)
            best = r_ if best is None or r_ < best else best
        out[f"common_hinge|{xname}"] = dict(rmse=float(np.sqrt(best / n)), aic=aic(best, n, 5))
        # (C) fuel offsets + common hinge: does the knee sit at a common superheat?
        best = None
        for tb in np.arange(np.percentile(x, 10), np.percentile(x, 90), 1.0):
            _, r_ = ols(np.column_stack([fuel_d, np.minimum(x - tb, 0), np.maximum(x - tb, 0)]), y)
            best = r_ if best is None or r_ < best else best
        out[f"offset_hinge|{xname}"] = dict(rmse=float(np.sqrt(best / n)), aic=aic(best, n, 3 + 2 + 2))
    # (D) per-fuel lines (floor): 6 params
    rss = 0.0
    for f, g in d.groupby("fuel"):
        _, r_ = ols(np.column_stack([np.ones(len(g)), g.t_fuel_avg_k]), g.ei_nox_g_kg.to_numpy(float))
        rss += r_
    out["per_fuel_line"] = dict(rmse=float(np.sqrt(rss / n)), aic=aic(rss, n, 7))
    out["sh_range_by_fuel"] = {f: [float(g.sh.min()), float(g.sh.max())] for f, g in d.groupby("fuel")}
    return out, d


# ---------------------------------------------------------------- circuit attribution
def circuits(s: pd.DataFrame):
    xs = ["t_fuel_main_k", "t_fuel_pilot_primary_k", "t_fuel_pilot_secondary_k"]
    s = s.dropna(subset=xs + ["ei_nox_g_kg"]).copy()
    days = s.test_date.to_numpy()
    D = day_dummies(days)
    X = s[xs].to_numpy(float)
    y = s.ei_nox_g_kg.to_numpy(float)
    # within-day (demeaned) design: what the FE regression actually sees
    Xw = X - D @ np.linalg.lstsq(D, X, rcond=None)[0]
    corr = np.corrcoef(Xw.T)
    sv = np.linalg.svd((Xw - Xw.mean(0)) / Xw.std(0), compute_uv=False)
    vif = [1 / (1 - np.corrcoef(Xw[:, j], Xw[:, [k for k in range(3) if k != j]] @ np.linalg.lstsq(
        Xw[:, [k for k in range(3) if k != j]], Xw[:, j], rcond=None)[0])[0, 1] ** 2) for j in range(3)]
    beta, _ = ols(np.column_stack([D, X]), y)
    ud = np.unique(days)
    bb = []
    for _ in range(B):
        pick = RNG.choice(ud, size=len(ud), replace=True)
        idx = np.concatenate([np.flatnonzero(days == d_) for d_ in pick])
        lab = np.concatenate([np.full((days == d_).sum(), i) for i, d_ in enumerate(pick)])
        bb.append(ols(np.column_stack([day_dummies(lab), X[idx]]), y[idx])[0][-3:])
    bb = np.array(bb)
    # differences main - pilot per case (how far apart the circuits ever run)
    dmp = s.t_fuel_main_k - s.t_fuel_pilot_primary_k
    dms = s.t_fuel_main_k - s.t_fuel_pilot_secondary_k
    return dict(n=len(s), n_days=int(len(ud)), coef=dict(zip(xs, beta[-3:].tolist())),
                ci95={x: [float(np.percentile(bb[:, j], 2.5)), float(np.percentile(bb[:, j], 97.5))] for j, x in enumerate(xs)},
                sum_coef=float(beta[-3:].sum()),
                sum_ci95=[float(np.percentile(bb.sum(1), 2.5)), float(np.percentile(bb.sum(1), 97.5))],
                within_day_corr=corr.round(4).tolist(), cond_number=float(sv[0] / sv[-1]), vif=[float(v) for v in vif],
                main_minus_pp_K=[float(dmp.min()), float(dmp.median()), float(dmp.max())],
                main_minus_ps_K=[float(dms.min()), float(dms.median()), float(dms.max())],
                within_day_sd_K=Xw.std(0).round(2).tolist()), s


# ---------------------------------------------------------------- sensible heat (Cantera HP equilibrium)
def sensible_heat():
    import cantera as ct

    gas = ct.Solution("gri30.yaml")
    air = {"O2": 0.2095, "N2": 0.7808, "AR": 0.0093}
    p4, t3 = 1.0e6, 758.0
    hc, lhv = 1.900, 43.18e6  # Jet A, paper Table 2
    mC, mH = 12.011, 1.008
    m_unit = mC + hc * mH  # g per CH_y unit
    # formation enthalpies at 298.15 K from gri30, J/kmol
    gas.TPX = 298.15, ct.one_atm, "CO2:1"
    h_co2 = gas.enthalpy_mole
    gas.TPX = 298.15, ct.one_atm, "H2O:1"
    h_h2o = gas.enthalpy_mole
    # liquid fuel enthalpy at 298 K per kg from LHV (water as vapour): h_f = LHV + h_products/m
    h_fuel298 = lhv + (h_co2 + hc / 2 * h_h2o) / m_unit  # J/kg (m_unit in kg/kmol)
    gas.TPX = t3, p4, air
    h_air = gas.enthalpy_mass
    mw_air = gas.mean_molecular_weight
    far_st = m_unit / ((1 + hc / 4) / air["O2"] * mw_air)

    def flame(phi, tf, cp):
        f = phi * far_st
        h = (h_air + f * (h_fuel298 + cp * (tf - 298.15))) / (1 + f)
        n_unit = f / m_unit  # kmol units per kg air
        n_air = 1 / mw_air
        X = {"C": n_unit, "H": hc * n_unit, **{k: v * n_air for k, v in air.items()}}
        gas.TPX = 2000.0, p4, X
        gas.equilibrate("TP")  # start from an equilibrium mixture: same elements, sane enthalpy
        gas.HP = h, p4
        gas.equilibrate("HP")
        T = gas.T
        cO = gas.concentrations[gas.species_index("O")]
        cN2 = gas.concentrations[gas.species_index("N2")]
        k1 = 1.8e11 * np.exp(-38370.0 / T)  # m3/kmol/s; O + N2 -> NO + N (Hanson & Salimian via Turns) [unverified]
        return T, 2 * k1 * cO * cN2

    res = {"far_st": far_st, "h_fuel298_MJkg": h_fuel298 / 1e6, "cases": []}
    for phi in (1.0, 0.5):
        for (tc, th) in ((300.0, 480.0), (366.0, 589.0), (300.0, 589.0)):
            for cp in (2.0e3, 2.6e3):
                Tc, wc = flame(phi, tc, cp)
                Th, wh = flame(phi, th, cp)
                dT = Th - Tc
                zel = np.exp(38000.0 * dT / Tc / Th)  # rate ratio from the 38 000 K activation alone
                res["cases"].append(dict(phi=phi, tf_cold=tc, tf_hot=th, cp=cp, T_ad_cold=Tc, T_ad_hot=Th, dT_ad=dT,
                                         ratio_E38000=float(zel), ratio_k1_Oeq=float(wh / wc),
                                         dlnNO_dT_E38000=38000.0 / Tc ** 2))
    return res


# ---------------------------------------------------------------- main
def main():
    d = load()
    results = {"n_by_fuel": d.groupby("fuel").size().to_dict()}

    # 1. knee test
    knee = {}
    for f in BANDS:
        s = d[d.fuel == f]
        for ycol in ("ei_nox_g_kg", "ei_co_g_kg"):
            for fe in (False, True):
                if fe and s.test_date.nunique() < 2:
                    continue
                key = f"{f}|{ycol}|{'dayFE' if fe else 'pooled'}"
                knee[key] = knee_block(s, ycol, fe, boot=(s.test_date.nunique() >= 3))
    results["knee"] = {k: {kk: vv for kk, vv in v.items() if not kk.startswith("_")} for k, v in knee.items()}

    # measured NOx ratios from the Jet A day-FE fits (for the sensible-heat comparison)
    s = d[d.fuel == "Jet A"]
    T, y, days = s.t_fuel_avg_k.to_numpy(float), s.ei_nox_g_kg.to_numpy(float), s.test_date.to_numpy()
    X = np.column_stack([day_dummies(days), T])
    beta, _ = ols(X, y)
    ref = float(np.mean(day_dummies(days) @ beta[:-1]))  # day-averaged intercept
    lin = lambda t: ref + beta[-1] * t
    results["jetA_measured_ratio_dayFE_linear"] = {"480/300": lin(480) / lin(300), "589/366": lin(589) / lin(366)}
    H = knee["Jet A|ei_nox_g_kg|dayFE"]
    Xh = np.column_stack([day_dummies(days), np.minimum(T - H["tb"], 0), np.maximum(T - H["tb"], 0)])
    bh, _ = ols(Xh, y)
    refh = float(np.mean(day_dummies(days) @ bh[:-2]))
    hin = lambda t: refh + bh[-2] * min(t - H["tb"], 0) + bh[-1] * max(t - H["tb"], 0)
    results["jetA_measured_ratio_dayFE_hinge"] = {"480/300": hin(480) / hin(300), "589/366": hin(589) / hin(366)}
    # 2026-10-22 alone (one day, widest within-day span)
    s22 = s[s.test_date == "2026-10-22"]
    b22 = np.polyfit(s22.t_fuel_avg_k, s22.ei_nox_g_kg, 1)
    results["jetA_2026-10-22_ratio"] = {"480/300": float(np.polyval(b22, 480) / np.polyval(b22, 300)),
                                        "589/366": float(np.polyval(b22, 589) / np.polyval(b22, 366))}

    # 2. superheat
    results["t_sat"] = tsat_table()
    col, dsh = collapse(d)
    results["collapse"] = col

    # 3. circuits
    results["circuits"], sc = circuits(d[d.fuel == "Jet A"])
    hefa_c, _ = circuits(d[d.fuel == "HEFA"])
    results["circuits_HEFA"] = hefa_c

    # 4. sensible heat
    results["sensible"] = sensible_heat()

    (OUT / "t115_results.json").write_text(json.dumps(results, indent=1, default=float))

    # ------------------------------------------------ figures
    # Fig 1: Jet A knee (NOx, CO), day-demeaned to remove day offsets
    fig, axs = plt.subplots(1, 3, figsize=(13, 4.0))
    for ax, ycol, lab in ((axs[0], "ei_nox_g_kg", "EI NOx, day-demeaned + grand mean [g/kg]"),
                          (axs[1], "ei_co_g_kg", "EI CO, day-demeaned + grand mean [g/kg]")):
        k = knee[f"Jet A|{ycol}|dayFE"]
        yv = s[ycol].to_numpy(float)
        Dd = day_dummies(days)
        Xh = np.column_stack([Dd, np.minimum(T - k["tb"], 0), np.maximum(T - k["tb"], 0)])
        bh_, _ = ols(Xh, yv)
        off = Dd @ bh_[:-2]
        ydm = yv - off + off.mean()
        for dday in np.unique(days):
            m = days == dday
            ax.plot(T[m], ydm[m], "o", ms=4, alpha=0.75, label=dday)
        tt = np.linspace(T.min(), T.max(), 200)
        ax.plot(tt, off.mean() + bh_[-2] * np.minimum(tt - k["tb"], 0) + bh_[-1] * np.maximum(tt - k["tb"], 0),
                "k-", lw=1.8, label=f"two-segment, break {k['tb']:.0f} K")
        bl, _ = ols(np.column_stack([Dd, T]), yv)
        offl = Dd @ bl[:-1]
        ax.plot(tt, offl.mean() + bl[-1] * tt, "k--", lw=1.2, label="linear")
        ax.set_xlabel("mass-weighted fuel temperature t_fuel_avg [K]")
        ax.set_ylabel(lab)
        ax.set_title(f"Jet A, phi 0.47-0.51, day FE (n={k['n']}, {k['n_days']} days)\n"
                     f"AICc lin {k['aic_lin']:.1f} / 2-seg {k['aic_hinge']:.1f} / sat {k['aic_sat']:.1f}", fontsize=9)
    axs[0].legend(fontsize=6, ncol=2, loc="upper left")
    tbs = np.array(knee["Jet A|ei_nox_g_kg|dayFE"]["_tbs"])
    tbc = np.array(knee["Jet A|ei_co_g_kg|dayFE"]["_tbs"])
    axs[2].hist(tbs, bins=np.arange(330, 572, 8), alpha=0.6, label="NOx", color="#1f5fa8")
    axs[2].hist(tbc, bins=np.arange(330, 572, 8), alpha=0.5, label="CO", color="#c4561d")
    axs[2].set_xlabel("breakpoint [K]")
    axs[2].set_ylabel("day-bootstrap draws (B=2000)")
    axs[2].set_title("Jet A breakpoint, day bootstrap (day FE)", fontsize=9)
    axs[2].legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "t115_knee_jetA.png", dpi=150)
    plt.close(fig)

    # Fig 2: collapse, T_fuel vs superheat
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
    for f, g in dsh.groupby("fuel"):
        for ax, xcol in ((axs[0], "t_fuel_avg_k"), (axs[1], "sh")):
            ax.plot(g[xcol], g.ei_nox_g_kg, "o", ms=4, alpha=0.75, color=COLORS[f],
                    label=f"{f} (phi {BANDS[f][0]}-{BANDS[f][1]}, n={len(g)})")
    for f in BANDS:
        for lvl, ls in (("T10", ":"), ("T50", "--")):
            lo, hi = results["t_sat"][f"{f}|{lvl}|1MPa"]
            axs[0].axvspan(lo, hi, color=COLORS[f], alpha=0.08)
            axs[0].axvline((lo + hi) / 2, color=COLORS[f], ls=ls, lw=1)
    axs[1].axvline(0, color="k", lw=0.8)
    axs[0].set_xlabel("t_fuel_avg [K]  (lines: T_sat at 1 MPa from D86 T10 dotted, T50 dashed)")
    axs[1].set_xlabel("superheat t_fuel_avg - T_sat,50(p4) [K]  (negative = subcooled)")
    axs[0].set_ylabel("EI NOx [g/kg]")
    c_ = results["collapse"]
    axs[0].set_title(f"vs fuel temperature: common-line RMSE {c_['common_line|t_fuel_avg_k']['rmse']:.2f}", fontsize=9)
    axs[1].set_title(f"vs superheat: common-line RMSE {c_['common_line|sh']['rmse']:.2f}"
                     f"  (per-fuel lines {c_['per_fuel_line']['rmse']:.2f})", fontsize=9)
    axs[0].legend(fontsize=8, loc="upper left")
    fig.tight_layout()
    fig.savefig(OUT / "t115_superheat_collapse.png", dpi=150)
    plt.close(fig)

    # Fig 3: circuit temperatures
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.0))
    for dday, g in sc.groupby("test_date"):
        axs[0].plot(g.t_fuel_main_k, g.t_fuel_pilot_primary_k, "o", ms=4, label=dday)
        axs[1].plot(g.t_fuel_main_k, g.t_fuel_pilot_secondary_k, "o", ms=4)
    for ax, lab in ((axs[0], "pilot primary"), (axs[1], "pilot secondary")):
        lim = [280, 610]
        ax.plot(lim, lim, "k-", lw=0.6)
        ax.set_xlim(lim); ax.set_ylim(lim)
        ax.set_xlabel("main circuit fuel temperature [K]")
        ax.set_ylabel(f"{lab} fuel temperature [K]")
    axs[0].legend(fontsize=6, ncol=2)
    axs[0].set_title(f"Jet A matched-phi cases: within-day corr main/pp {results['circuits']['within_day_corr'][0][1]:.3f}", fontsize=9)
    axs[1].set_title(f"main/ps {results['circuits']['within_day_corr'][0][2]:.3f}, cond. no. {results['circuits']['cond_number']:.0f}", fontsize=9)
    fig.tight_layout()
    fig.savefig(OUT / "t115_circuits.png", dpi=150)
    plt.close(fig)

    print(json.dumps({k: v for k, v in results.items()}, indent=1, default=float))


if __name__ == "__main__":
    main()
