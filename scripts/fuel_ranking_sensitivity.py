"""T227: fuel-ranking sensitivity (sponsor review). Read-only, pandas only.

Reproduces the paper's same-era fuel ratios (Supplement Sec. S2; method of
docs/analysis/reviewer_2026-12-16/t166_uncertainty_budget.py, section 3) and the Sec. 5.1 NOx fuel-temperature
slopes (manifest slope_set: 92 Jet A / 20 HEFA / 9 GS190), then re-computes them under
  all Jet A partners (both eras), flagged cases removed, same-day partners only, and H/C bounds.

Ratio method (t166 verbatim): pilot-and-main (mode contains 'main'), p4 < 1.3 MPa; each alternative-fuel case is
matched to every Jet A case with |dphi_metered| <= 0.02 and |dT_fuel| <= 15 K; ln ratio corrected for the residual
dphi with dlnNOx/dphi = 4.9 and dlnCO/dphi = -21.8; mean over partners per case; ratio = exp(median over cases).
Standard error (days as the unit): day medians of the per-case ln ratios, SE = sd(day medians)/sqrt(n_days).
Slope: pooled OLS of EI_NOx [g/kg] on t_fuel_avg_k; SE = sd of a test-day bootstrap (B = 2000, seed 0).

H/C: Supplement Eq. (EIf): EI_i = ppm_i M_i EI_f, EI_f ~ 1/(M_C + (H/C) M_H) * (1 + x_CO2,a P0). With
x_CO2,a P0 ~ 1e-2 and dP0/d(H/C) = -1/(4(1+h-...)), the second factor moves by ~1e-4 per unit H/C (neglected), so
EI scales with the fuel carbon mass fraction w_C = M_C/(M_C + (H/C) M_H):
    EI_new/EI_used = (M_C + HC_used M_H)/(M_C + HC_new M_H)      (d ln EI / d(H/C) = -0.072)
H/C also enters phi_metered through the stoichiometric fuel/air ratio, FAR_st ~ (M_C + HC M_H)/(1 + HC/4):
    phi_new/phi_used = FAR_st(HC_used)/FAR_st(HC_new)              (d ln phi / d(H/C) = +0.097)
Both are applied and the matching is re-run.

Usage: .venv/bin/python scripts/fuel_ranking_sensitivity.py
"""
from __future__ import annotations

import numpy as np
import pandas as pd

MAN = "docs/analysis/reviewer_2026-12-15/case_manifest.csv"
EMI = "data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv"
MC, MH = 12.0107, 1.00797
S_NOX, S_CO = 4.9, -21.8  # t166 sensitivities dlnEI/dphi (Jet A, day x T-level FE)
ALT = ["HEFA", "GS190"]
SAME_ERA = {"HEFA": "2025-26", "GS190": "2020-22"}


def hc_from_h(wh):  # H/C atom ratio from hydrogen mass fraction
    return (wh / MH) / ((1 - wh) / MC)


# certificate H/C (main.tex Table 1 / supplement Table S1): Jet A D3343 estimate 1.89; HEFA 15.36 wt% H; GS190 15.3 wt% H
HC_CERT = {"Jet A": 1.89, "HEFA": hc_from_h(0.1536), "GS190": hc_from_h(0.153)}
HC_USED = {"Jet A": 1.8995216248761346, "HEFA": 2.162376641141448, "GS190": 2.152788586251621}  # configs/fuels.yaml


def ei_factor(f, hc):
    return (MC + HC_USED[f] * MH) / (MC + hc * MH)


def phi_factor(f, hc):
    far = lambda h: (MC + h * MH) / (1 + h / 4)
    return far(HC_USED[f]) / far(hc)


def load():
    m = pd.read_csv(MAN)
    e = pd.read_csv(EMI, usecols=["case", "drift_flag", "n_valid", "beta_n2", "snr_low", "water_condensing"])
    d = m.drop(columns=["drift_flag"]).merge(e, on="case", how="left")
    d["yr"] = d.test_date.astype(str).str[:4].astype(int)
    d["era"] = np.where(d.yr <= 2022, "2020-22", "2025-26")
    b = d.beta_n2
    short = d.n_valid < 30  # identical to manifest short_window
    other = (d.drift_flag.astype(bool) | (b < 0.85) | (b > 1.15) | d.snr_low.astype(bool)
             | d.water_condensing.astype(bool))
    d["flagged"] = short | other                       # all five Supplement S1 flags (brief)
    d["flag_ds"] = short | d.drift_flag.astype(bool)   # drift + short window: the paper's Sec. 5.1 / S4 set (62 Jet A)
    d["flag_noshort"] = other                          # all flags except the short window (GS190 has 18-21 spectra)
    return d


def apply_hc(d, hc):
    """hc: {fuel: H/C}; rescale EI (carbon fraction) and phi_metered (stoichiometry)."""
    d = d.copy()
    for f, h in hc.items():
        k = d.fuel == f
        d.loc[k, ["ei_nox_g_kg", "ei_co_g_kg"]] *= ei_factor(f, h)
        d.loc[k, "phi_metered"] *= phi_factor(f, h)
    return d


def pm(d):
    return d[d["mode"].astype(str).str.contains("main") & (d.p4_pa < 1.3e6)]


def ratios(d, fuel, jera="same", same_day=False, drop_flag=False):
    """t166 section-3 matched ratio; returns dict with ratio, ln, SE (day medians), n cases, n days."""
    p = pm(d)
    if drop_flag:
        p = p[~p[drop_flag]]
    F, J = p[p.fuel == fuel], p[p.fuel == "Jet A"]
    if jera == "same":
        J = J[J.era == SAME_ERA[fuel]]
    rows = []
    for _, r in F.iterrows():
        c = J[(abs(J.phi_metered - r.phi_metered) <= 0.02) & (abs(J.t_fuel_avg_k - r.t_fuel_avg_k) <= 15)]
        if same_day:
            c = c[c.test_date == r.test_date]
        for _, q in c.iterrows():
            dphi = r.phi_metered - q.phi_metered
            rows.append(dict(case=r.case, day=r.test_date,
                             lnox=np.log(r.ei_nox_g_kg / q.ei_nox_g_kg) - S_NOX * dphi,
                             lco=np.log(r.ei_co_g_kg / q.ei_co_g_kg) - S_CO * dphi))
    if not rows:
        return None
    g = pd.DataFrame(rows).groupby(["case", "day"])[["lnox", "lco"]].mean().reset_index()
    dm = g.groupby("day")[["lnox", "lco"]].median()
    out = dict(n=len(g), days=len(dm))
    for k in ("lnox", "lco"):
        out[k] = g[k].median()
        out[k + "_se"] = dm[k].std(ddof=1) / np.sqrt(len(dm)) if len(dm) > 1 else np.nan
        out[k + "_days"] = dm[k].round(3).tolist()
    return out


def _slope(x, y):
    x = x - x.mean()
    return (x * (y - y.mean())).sum() / (x * x).sum()


def slope(d, fuel, era=None, days=None, drop_flag=False, B=2000, seed=0):
    s = d[(d.fuel == fuel) & (d.slope_set == True)]
    if drop_flag:
        s = s[~s[drop_flag]]
    if era is not None:
        s = s[s.era == era]
    if days is not None:
        s = s[s.test_date.isin(days)]
    if len(s) < 3 or s.test_date.nunique() < 1:
        return None
    b0 = _slope(s.t_fuel_avg_k, s.ei_nox_g_kg)
    dd = list(s.groupby("test_date"))
    G = len(dd)
    rng = np.random.default_rng(seed)
    bs = []
    for _ in range(B):
        g = pd.concat([dd[i][1] for i in rng.integers(0, G, G)])
        if g.t_fuel_avg_k.var() > 1e-6:
            bs.append(_slope(g.t_fuel_avg_k, g.ei_nox_g_kg))
    return dict(slope=b0, se=np.std(bs, ddof=1) if G >= 3 else np.nan, n=len(s), days=G)


def main():
    pd.set_option("display.width", 220)
    d = load()
    print("H/C cert:", {k: round(v, 4) for k, v in HC_CERT.items()}, "used:", {k: round(v, 4) for k, v in HC_USED.items()})
    print("EI factor cert/used:", {f: round(ei_factor(f, HC_CERT[f]), 5) for f in HC_CERT},
          " dlnEI/dHC Jet A:", round(np.log(ei_factor("Jet A", HC_USED["Jet A"] + 1e-3)) / 1e-3, 4),
          " dlnphi/dHC Jet A:", round(np.log(phi_factor("Jet A", HC_USED["Jet A"] + 1e-3)) / 1e-3, 4))
    pmd = pm(d)
    print("flagged (all 262):", int(d.flagged.sum()), " flagged in P+M <1.3 MPa by fuel:",
          pmd.groupby("fuel").flagged.agg(["sum", "size"]).to_dict("index"))
    # H/C bounds around the certificate value: low = ratio minimised (alt +0.02, Jet A -0.02), high = reverse
    lo = {f: {f: HC_CERT[f] + 0.02, "Jet A": HC_CERT["Jet A"] - 0.02} for f in ALT}
    hi = {f: {f: HC_CERT[f] - 0.02, "Jet A": HC_CERT["Jet A"] + 0.02} for f in ALT}
    cert = {f: {f: HC_CERT[f], "Jet A": HC_CERT["Jet A"]} for f in ALT}
    res = []
    for f in ALT:
        variants = {
            "baseline same era": ratios(d, f),
            "all Jet A (both eras)": ratios(d, f, jera="all"),
            "flagged removed (5 flags)": ratios(d, f, drop_flag="flagged"),
            "drift+short removed": ratios(d, f, drop_flag="flag_ds"),
            "flagged removed except short": ratios(d, f, drop_flag="flag_noshort"),
            "same day": ratios(d, f, same_day=True),
            "H/C certificate": ratios(apply_hc(d, cert[f]), f),
            "H/C bound low": ratios(apply_hc(d, lo[f]), f),
            "H/C bound high": ratios(apply_hc(d, hi[f]), f),
        }
        for v, r in variants.items():
            if r is None:
                res.append(dict(fuel=f, variant=v)); continue
            res.append(dict(fuel=f, variant=v, n=r["n"], days=r["days"],
                            nox=np.exp(r["lnox"]), lnox=r["lnox"], lnox_se=r["lnox_se"],
                            co=np.exp(r["lco"]), lco=r["lco"], lco_se=r["lco_se"],
                            co_z=r["lco"] / r["lco_se"], nox_z=r["lnox"] / r["lnox_se"],
                            nox_days=r["lnox_days"], co_days=r["lco_days"]))
    R = pd.DataFrame(res)
    print("\n=== matched ratios (fuel / Jet A) ===")
    print(R.round(4).to_string())
    # slopes
    sl = []
    for f in ["Jet A"] + ALT:
        fdays = d[(d.fuel == f) & (d.slope_set == True)].test_date.unique()
        sl.append(dict(fuel=f, variant="baseline", **(slope(d, f) or {})))
        for fl in ("flagged", "flag_ds", "flag_noshort"):
            sl.append(dict(fuel=f, variant=f"removed {fl}", **(slope(d, f, drop_flag=fl) or {})))
        for era in ("2020-22", "2025-26"):
            sl.append(dict(fuel=f, variant=f"era {era}", **(slope(d, f, era=era) or {})))
        if f != "Jet A":
            r = slope(d, "Jet A", days=fdays)
            sl.append(dict(fuel="Jet A", variant=f"on {f} days", **(r or {})))
    S = pd.DataFrame(sl)
    for f in HC_USED:  # H/C scales a fuel's EI and hence its slope by the same factor
        S.loc[S.fuel == f, "f_cert"] = ei_factor(f, HC_CERT[f])
        S.loc[S.fuel == f, "f_plus002"] = ei_factor(f, HC_CERT[f] + 0.02)
        S.loc[S.fuel == f, "f_minus002"] = ei_factor(f, HC_CERT[f] - 0.02)
    print("\n=== NOx fuel-temperature slopes, g/kg/K (slope_set, pooled OLS, day-bootstrap SE) ===")
    print(S.round(4).to_string())
    print("\n=== slope difference alt - Jet A (SE = root-sum-square of day-bootstrap SEs) ===")
    g = lambda f, v: S[(S.fuel == f) & (S.variant == v)].iloc[0]
    for f, v_j in (("HEFA", "baseline"), ("HEFA", "era 2025-26"), ("GS190", "baseline"), ("GS190", "era 2020-22")):
        a, j = g(f, "baseline"), g("Jet A", v_j)
        print(f"{f} - Jet A[{v_j}]: {a.slope - j.slope:+.4f} +- {np.hypot(a.se, j.se):.4f}")
    print("\nper-day slopes, slope_set (g/kg/K, n, flagged n):")
    for f in ALT:
        for day, q in d[(d.fuel == f) & (d.slope_set == True)].groupby("test_date"):
            print(f, day, round(_slope(q.t_fuel_avg_k, q.ei_nox_g_kg), 4) if q.t_fuel_avg_k.var() > 1e-6 else "n/a",
                  len(q), int(q.flagged.sum()), int(q.flag_ds.sum()))
    print("\nflagged slope-set days by fuel:", d[(d.slope_set == True)].groupby("fuel").flagged.sum().to_dict())
    R.to_csv("/tmp/t227_ratios.csv", index=False); S.to_csv("/tmp/t227_slopes.csv", index=False)


if __name__ == "__main__":
    main()
