"""T211: three checks from the final Codex audit (paper_review_2026-12-18_final_codex.md 4.1, 4.3, 5.4).
(a) separate-pilot slope recovery on the 89 Jet A matched-band cases (model EI from t211_spilot_runs.py), scripts/slope_bootstrap.py
    definition (pilot_and_main, phi 0.47-0.51, x = t_fuel_avg_k, OLS of EI_NOx on T, model slope / measured slope, day bootstrap
    B 2000 seed 0, measured and model held per case), plus paired-day-bootstrap differences vs baseline and two-mode networks.
(b) day-bootstrap 95 % intervals of the fitted 366 -> 589 K rise as % of the 366 K level, exponential and quadratic day-offset fits
    (t169 fit functions, 89 cases, B 2000 seed 0, same day draws for both forms).
(c) model vs reduction stoichiometric fuel-air ratio (surrogate POSF10325 vs per-fuel H/C).
Run: PYTHONPATH=src .venv/bin/python docs/analysis/reviewer_2026-12-18/t211_codex_checks.py   -> t211_codex_checks.csv
"""
from pathlib import Path
import sys
import numpy as np, pandas as pd

R = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
OUT = R / "docs/analysis/reviewer_2026-12-18"
CAL = R / "data/processed/calibration"
sys.path.insert(0, str(R / "scripts")); sys.path.insert(0, str(R / "src"))
import slope_bootstrap as sb  # noqa: E402
rows = []

# ---------------- (a)
base = sb.load(CAL / "2026-12-11_stageb"); base = base[base.fuel == "Jet A"].copy()
two = sb.load(CAL / "2026-12-14_stageb_e1_rmfix"); two_all = two[two.fuel == "Jet A"].copy()
sp_csv = OUT / "t211_spilot_model.csv"
if sp_csv.exists():
    sp = pd.read_csv(sp_csv)
    assert sp.error.fillna("").eq("").all() and sp.EI_NOx_model.notna().all(), sp[sp.error.fillna("") != ""]
    spl = base.drop(columns="EI_NOx_model").merge(sp[["case", "EI_NOx_model"]], on="case", how="inner")
    two89 = two_all[two_all.case.isin(base.case)]
    for lab, d in (("baseline", base), ("two-mode (89 common)", two89), ("two-mode (own 92, as in paper)", two_all), ("separate pilot", spl)):
        g = sb.group_stats(d, False, 2000, np.random.default_rng(0))
        rows.append(dict(part="a", item=f"slope recovery {lab}", n=g["n_cases"], days=g["n_days"], value=float(g["ratio"]),
                         lo=g["p2.5"], hi=g["p97.5"], p16=g["p16"], p84=g["p84"], within_day=g["ratio_within_day"],
                         slope_model=float(g["slope_model"]), slope_meas=float(g["slope_meas"])))
    for lab, a, b in (("separate pilot - baseline", spl, base), ("separate pilot - two-mode", spl, two89), ("two-mode - baseline", two89, base)):
        p = sb.paired(a, b, 2000, 0).query("fuel == 'Jet A' and era == 'all' and metric == 'EI_NOx'").iloc[0]
        rows.append(dict(part="a", item=f"paired diff {lab}", n=p.n_cases, days=p.n_days, value=p["diff"], lo=p["d_p2.5"], hi=p["d_p97.5"],
                         p16=p.d_p16, p84=p.d_p84, P_diff_le_0=p.P_diff_le_0))
    # share of the two-mode gain kept by the separate pilot, same day draws
    G = None
    Ss, SmB, SmT, SmS = (sb._daysums(x, c, False) for x, c in ((base, "ei_nox_g_kg"), (base, "EI_NOx_model"), (two89, "EI_NOx_model"), (spl, "EI_NOx_model")))
    G = len(Ss); idx = np.random.default_rng(0).integers(0, G, size=(2000, G))
    cnt = np.stack([np.bincount(r, minlength=G) for r in idx]).astype(float)
    with np.errstate(divide="ignore", invalid="ignore"):
        bs = sb._slopes(cnt @ Ss); rB, rT, rS = (sb._slopes(cnt @ S) / bs for S in (SmB, SmT, SmS))
        kept = (rS - rB) / (rT - rB)
    k0 = (sb._slopes(SmS.sum(0)) - sb._slopes(SmB.sum(0))) / (sb._slopes(SmT.sum(0)) - sb._slopes(SmB.sum(0)))
    rows.append(dict(part="a", item="share of two-mode gain kept by separate pilot", n=len(base), days=G, value=float(k0),
                     lo=np.nanpercentile(kept, 2.5), hi=np.nanpercentile(kept, 97.5)))
    # check against the fit's own residual file (CAL cases in the 89)
    rc = pd.read_csv(CAL / "2026-12-15_stageb_e1_spilot/residuals_cal_fit.csv")[["case", "EI_NOx_model"]].merge(sp, on="case", suffixes=("_fit", "_t211"))
    rows.append(dict(part="a", item="max |rel diff| vs fit residual file (CAL cases)", n=len(rc),
                     value=float((rc.EI_NOx_model_t211 / rc.EI_NOx_model_fit - 1).abs().max()) if len(rc) else np.nan))

# ---------------- (b)
src = (R / "docs/analysis/reviewer_2026-12-16/t169_saturating_fit.py").read_text()
ns = {}; exec(src[: src.index("FORMS=")], ns)  # data join (89 cases) + fit functions, unchanged
full, run = ns["full"], ns["run"]
def rise(r): return (r["f"](589.) - r["f"](366.)) / r["f"](366.) * 100.
pt = {f: run(full, f) for f in ("exp", "quad", "linear")}
rng = np.random.default_rng(0); days = sorted(full.test_date.unique()); parts = {d: full[full.test_date == d] for d in days}
bt = {f: [] for f in pt}
for _ in range(2000):
    pick = rng.integers(0, len(days), len(days)); gs = []
    for j, i in enumerate(pick):
        p = parts[days[i]].copy(); p["test_date"] = f"d{j:02d}"; gs.append(p)
    g = pd.concat(gs)
    if g["T"].nunique() < 5:
        continue
    for f in bt:
        bt[f].append(rise(run(g, f)))
for f in pt:
    x = np.array(bt[f])
    rows.append(dict(part="b", item=f"rise 366->589 K as % of 366 K level, {f} day-offset fit", n=len(full), days=len(days),
                     value=rise(pt[f]), lo=np.percentile(x, 2.5), hi=np.percentile(x, 97.5), p16=np.percentile(x, 16), p84=np.percentile(x, 84),
                     f366=pt[f]["f"](366.), f589=pt[f]["f"](589.), B=len(x)))
d = ns["d"]
lv = {366: d[(d["T"] - 366).abs() <= 15], 589: d[(d["T"] - 589).abs() <= 25]}
rows.append(dict(part="b", item=f"raw level-mean rise pct (366 K n={len(lv[366])}, 589 K n={len(lv[589])})",
                 value=(lv[589].y.mean() / lv[366].y.mean() - 1) * 100, f366=lv[366].y.mean(), f589=lv[589].y.mean(),
                 days=lv[589].test_date.nunique()))

# ---------------- (c)
from faa_emissions_analysis.model.case_inputs import stoich_far  # noqa: E402
from faa_emissions_analysis.reduction.fuel_props import far_stoich  # noqa: E402
import cantera as ct  # noqa: E402
mech = "mechanisms/A2NOx_skeletal.yaml"
fs = stoich_far(str(R / mech), "POSF10325")
gas = ct.Solution(str(R / mech)); i = gas.species_index("POSF10325")
nC, nH, MW = gas.n_atoms("POSF10325", "C"), gas.n_atoms("POSF10325", "H"), gas.molecular_weights[i]
for fuel, hc in (("Jet A", 1.89), ("HEFA-SPK", 2.16), ("GS190", 2.15)):
    fr = far_stoich(hc)
    dphi = fr / fs - 1  # model phi / reported phi - 1 (same metered flows)
    rows.append(dict(part="c", item=f"model phi vs reported phi, {fuel} (H/C {hc}; surrogate C{nC:.0f}H{nH:.0f}, H/C {nH/nC:.2f})",
                     value=100 * dphi, far_model=fs, far_reduction=fr,
                     dEI_nox_pct_at_phi049=100 * 55.0 * 0.49 * dphi / 16.3,  # 5.5 g/kg per 0.1 phi, median 16.3 g/kg (paper)
                     carbon_per_kg_model_vs_fuel_pct=100 * ((nC / MW) / (1 / (12.0107 + hc * 1.00797)) - 1)))

out = pd.DataFrame(rows); out.to_csv(OUT / "t211_codex_checks.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30); pd.set_option("display.max_colwidth", 90)
print(out.to_string())
