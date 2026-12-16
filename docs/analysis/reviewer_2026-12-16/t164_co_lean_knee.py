"""T164: CO slope on matched band, lean-end CO/efficiency vs fuel T, knee within the two sweep days.
Run: .venv/bin/python docs/analysis/reviewer_2026-12-16/t164_co_lean_knee.py   (stored outputs only, seed 0, B=2000)"""
import json
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

R = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
OUT = R / "docs/analysis/reviewer_2026-12-16"
B, SEED = 2000, 0
BAND = {"GS190": (0.51, 0.56)}; DEF = (0.47, 0.51)
em = pd.read_csv(R / "data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv",
                 usecols=["case", "ei_nox_g_kg", "ei_co_g_kg", "ei_uhc_g_kg", "eta_b_pct", "phi_metered"])
cs = pd.read_csv(R / "data/processed/cases.csv", usecols=["case", "test_date", "fuel", "config", "t_fuel_avg_k", "p4_pa"])
mods = {}
for lab, p in (("baseline", "2026-12-11_stageb"), ("twomode", "2026-12-14_stageb_e1_rmfix")):
    mods[lab] = pd.read_csv(R / f"data/processed/calibration/{p}/model_final.csv",
                            usecols=["case", "mode", "EI_CO_model", "EI_NOx_model"]).rename(
        columns={"EI_CO_model": f"co_{lab}", "EI_NOx_model": f"nox_{lab}"})
d = cs.merge(em, on="case")
for lab, m in mods.items():
    d = d.merge(m.drop(columns="mode") if lab == "twomode" else m, on="case", how="left")
d = d[d["mode"] == "pilot_and_main"].copy()
d["test_date"] = d.test_date.astype(str)
d = d[d.p4_pa.between(0.5e6, 1.5e6)]          # 1 MPa only (drops the 2 MPa case)
T = "t_fuel_avg_k"
lo = d.fuel.map(lambda f: BAND.get(f, DEF)[0]); hi = d.fuel.map(lambda f: BAND.get(f, DEF)[1])
band = d[(d.phi_metered >= lo) & (d.phi_metered <= hi)].dropna(subset=[T, "ei_co_g_kg"]).copy()
res = {}

def slope(x, y):
    x = x - x.mean(); return float((x * (y - y.mean())).sum() / (x * x).sum()) if (x * x).sum() > 1e-9 else np.nan

def day_boot(g, ycol, log, rng):
    days = g.test_date.to_numpy(); ud = np.unique(days); out = []
    for _ in range(B):
        pick = rng.choice(ud, len(ud), replace=True)
        idx = np.concatenate([np.flatnonzero(days == p) for p in pick])
        x = g[T].to_numpy()[idx]; y = g[ycol].to_numpy()[idx]
        out.append(slope(x, np.log(y) if log else y))
    o = np.array(out); return float(np.nanstd(o, ddof=1)), np.nanpercentile(o, [2.5, 97.5])

# ---------------- (a)
rows = []
for fuel, g in band.groupby("fuel"):
    g = g.dropna(subset=["co_baseline", "co_twomode"]); g = g[(g.ei_co_g_kg > 0) & (g.co_baseline > 0) & (g.co_twomode > 0)]
    for src, col in (("measured", "ei_co_g_kg"), ("baseline", "co_baseline"), ("twomode", "co_twomode")):
        for log in (True, False):
            y = np.log(g[col].to_numpy()) if log else g[col].to_numpy()
            r = dict(fuel=fuel, source=src, metric="lnEI_CO [1/K]" if log else "EI_CO [g/kg/K]", n=len(g), n_days=g.test_date.nunique(),
                     slope=slope(g[T].to_numpy(), y), mean_EI=float(g[col].mean()))
            if src == "measured":
                sd, ci = day_boot(g, col, log, np.random.default_rng(SEED)); r.update(boot_sd=sd, ci_lo=ci[0], ci_hi=ci[1])
            rows.append(r)
sa = pd.DataFrame(rows); sa.to_csv(OUT / "t164a_co_slopes.csv", index=False)
# within-day slope (day FE) as robustness
fe = []
for fuel, g in band.dropna(subset=["co_baseline", "co_twomode"]).groupby("fuel"):
    g = g[(g.ei_co_g_kg > 0) & (g.co_baseline > 0) & (g.co_twomode > 0)]
    x = g[T] - g.groupby("test_date")[T].transform("mean")
    for src, col in (("measured", "ei_co_g_kg"), ("baseline", "co_baseline"), ("twomode", "co_twomode")):
        y = np.log(g[col]); y = y - y.groupby(g.test_date).transform("mean")
        fe.append(dict(fuel=fuel, source=src, within_day_lnslope=float((x * y).sum() / (x * x).sum())))
pd.DataFrame(fe).to_csv(OUT / "t164a_co_slopes_withinday.csv", index=False)

fig, ax = plt.subplots(1, 3, figsize=(13, 4), sharey=True)
for a, (fuel, g) in zip(ax, band.groupby("fuel")):
    g = g[(g.ei_co_g_kg > 0)]
    a.semilogy(g[T], g.ei_co_g_kg, "ko", ms=4, label="measured")
    a.semilogy(g[T], g.co_baseline, "s", mfc="none", c="tab:blue", ms=4, label="baseline")
    a.semilogy(g[T], g.co_twomode, "^", mfc="none", c="tab:red", ms=4, label="two-mode")
    a.set_title(f"{fuel} matched band"); a.set_xlabel("fuel T [K]")
ax[0].set_ylabel("EI_CO [g/kg]"); ax[0].legend(); fig.tight_layout(); fig.savefig(OUT / "t164a_co_matched.png", dpi=130); plt.close(fig)

# ---------------- (b) lean end Jet A
lean = d[(d.fuel == "Jet A") & (d.phi_metered < 0.42)].dropna(subset=[T, "ei_co_g_kg", "eta_b_pct"]).copy()
lean["day"] = lean.test_date
lean.to_csv(OUT / "t164b_lean_cases.csv", index=False)
ja = band[band.fuel == "Jet A"]
def levels(g, cols):
    r = {}
    for nm, c0 in (("cold", 366.0), ("hot", 589.0)):
        s = g[(g[T] - c0).abs() <= 25]; r[nm] = (len(s), s[T].mean(), s.phi_metered.mean(), {c: s[c].mean() for c in cols})
    return r
cols = ["ei_co_g_kg", "ei_uhc_g_kg", "eta_b_pct", "co_baseline", "co_twomode"]
lv = {"lean": levels(lean, cols), "phi0.49": levels(ja, cols)}
brow = []
for k, v in lv.items():
    for c in cols:
        a, b = v["cold"][3][c], v["hot"][3][c]
        brow.append(dict(set=k, quantity=c, n_cold=v["cold"][0], n_hot=v["hot"][0], T_cold=v["cold"][1], T_hot=v["hot"][1],
                         phi_cold=v["cold"][2], phi_hot=v["hot"][2], cold=a, hot=b, rel_change_pct=100 * (b / a - 1), abs_change=b - a))
pd.DataFrame(brow).to_csv(OUT / "t164b_levels.csv", index=False)
# ln CO slopes, lean vs matched, plain and with phi covariate; day bootstrap of the ratio
def lnco_slope(g, col="ei_co_g_kg", phi=False):
    g = g[g[col] > 0]; X = [np.ones(len(g)), g[T].to_numpy()] + ([g.phi_metered.to_numpy()] if phi else [])
    return float(np.linalg.lstsq(np.column_stack(X), np.log(g[col].to_numpy()), rcond=None)[0][1])
lean_c = lean[(lean.co_baseline > 0) & (lean.co_twomode > 0)]
rng = np.random.default_rng(SEED); ud_l, ud_m = lean.day.unique(), ja.test_date.unique(); bl, bm, br, bl2 = [], [], [], []
for _ in range(B):
    pl, pm = rng.choice(ud_l, len(ud_l)), rng.choice(ud_m, len(ud_m))
    gl = pd.concat([lean[lean.day == p] for p in pl]); gm = pd.concat([ja[ja.test_date == p] for p in pm])
    try:
        s1, s2 = lnco_slope(gl), lnco_slope(gm); bl.append(s1); bm.append(s2); br.append(s1 / s2); bl2.append(lnco_slope(gl, phi=True))
    except Exception: pass
br = np.array(br)
sl = dict(n_lean=len(lean), days_lean=int(lean.day.nunique()), T_range=[float(lean[T].min()), float(lean[T].max())],
          phi_range=[float(lean.phi_metered.min()), float(lean.phi_metered.max())],
          lean_lnco_slope=lnco_slope(lean), lean_lnco_slope_phi=lnco_slope(lean, phi=True),
          lean_lnco_boot_sd=float(np.std(bl)), lean_lnco_phi_boot_sd=float(np.std(bl2)),
          matched_lnco_slope=lnco_slope(ja), matched_lnco_boot_sd=float(np.std(bm)),
          ratio=lnco_slope(lean) / lnco_slope(ja), ratio_ci95=np.percentile(br, [2.5, 97.5]).tolist(), ratio_ci68=np.percentile(br, [16, 84]).tolist(),
          model_lean_lnco_baseline=lnco_slope(lean_c, "co_baseline"), model_lean_lnco_twomode=lnco_slope(lean_c, "co_twomode"),
          model_matched_lnco_baseline=lnco_slope(ja[(ja.co_baseline > 0)], "co_baseline"), model_matched_lnco_twomode=lnco_slope(ja[(ja.co_twomode > 0)], "co_twomode"),
          lean_nan_model=int(lean.co_baseline.isna().sum()))
res["b"] = sl
# within-day lean slope
x = lean[T] - lean.groupby("day")[T].transform("mean"); y = np.log(lean.ei_co_g_kg); y = y - y.groupby(lean.day).transform("mean")
res["b"]["lean_withinday_lnslope"] = float((x * y).sum() / (x * x).sum())
res["b"]["lean_days"] = lean.groupby("day").agg(n=(T, "size"), Tmin=(T, "min"), Tmax=(T, "max")).round(0).reset_index().to_dict("records")

days = sorted(lean.day.unique()); cmap = plt.get_cmap("tab10"); col = {dd: cmap(i % 10) for i, dd in enumerate(days)}
fig, ax = plt.subplots(1, 4, figsize=(17, 4))
for dd in days:
    s = lean[lean.day == dd]
    ax[0].plot(s[T], s.eta_b_pct, "o", c=col[dd], label=dd); ax[1].semilogy(s[T], s.ei_co_g_kg, "o", c=col[dd])
    ax[2].plot(s[T], s.ei_uhc_g_kg, "o", c=col[dd])
    ax[3].semilogy(s[T], s.ei_co_g_kg, "o", c=col[dd])
ax[3].semilogy(lean[T], lean.co_baseline, "s", mfc="none", c="tab:blue", ms=5, label="baseline")
ax[3].semilogy(lean[T], lean.co_twomode, "^", mfc="none", c="tab:red", ms=5, label="two-mode")
for a, t, yl in zip(ax, ["combustion efficiency", "EI_CO measured", "EI_UHC measured", "EI_CO: measured (days) vs model"], ["eta_b [%]", "g/kg", "g/kg", "g/kg"]):
    a.set_title(t, fontsize=9); a.set_ylabel(yl); a.set_xlabel("fuel T [K]")
ax[0].legend(fontsize=7); ax[3].legend(fontsize=7); fig.suptitle("Jet A, 1 MPa, phi_metered < 0.42 (colour = test day)"); fig.tight_layout()
fig.savefig(OUT / "t164b_lean_end.png", dpi=130); plt.close(fig)

# ---------------- (c) knee on the two sweep days
def ols(X, y):
    b = np.linalg.lstsq(X, y, rcond=None)[0]; r = y - X @ b; return b, float(r @ r)
def aicc(rss, n, k):
    return n * np.log(rss / n) + 2 * k + 2 * k * (k + 1) / max(n - k - 1, 1)
GRID = np.arange(330., 571., 1.)
def dd_(days): u = np.unique(days); return (np.asarray(days)[:, None] == u[None, :]).astype(float)
def hinge(Tv, y, days, fe, ms=4):
    best = None; B0 = dd_(days) if fe else np.ones((len(y), 1))
    for tb in GRID:
        if (Tv < tb).sum() < ms or (Tv >= tb).sum() < ms: continue
        X = np.column_stack([B0, np.minimum(Tv - tb, 0), np.maximum(Tv - tb, 0)]); b, rss = ols(X, y)
        if best is None or rss < best["rss"]: best = dict(rss=rss, k=X.shape[1] + 2, tb=float(tb), s1=float(b[-2]), s2=float(b[-1]))
    return best
def lin(Tv, y, days, fe):
    X = np.column_stack([dd_(days) if fe else np.ones((len(y), 1)), Tv]); b, rss = ols(X, y); return dict(rss=rss, k=X.shape[1] + 1, s=float(b[-1]))
sw = band[(band.fuel == "Jet A") & band.test_date.isin(["2026-10-15", "2026-10-22"])].dropna(subset=["ei_nox_g_kg"]).copy()
krow, kres = [], {}
rng = np.random.default_rng(SEED)
def block(g, name, fe):
    Tv, y, dy = g[T].to_numpy(), g.ei_nox_g_kg.to_numpy(), g.test_date.to_numpy(); n = len(y)
    L, H = lin(Tv, y, dy, fe), hinge(Tv, y, dy, fe)
    r = dict(set=name, n=n, T_min=Tv.min(), T_max=Tv.max(), aicc_lin=aicc(L["rss"], n, L["k"]), aicc_hinge=aicc(H["rss"], n, H["k"]),
             dAICc=aicc(L["rss"], n, L["k"]) - aicc(H["rss"], n, H["k"]), slope_lin=L["s"], tb=H["tb"], s_below=H["s1"], s_above=H["s2"])
    tbs, s1s, s2s, dA = [], [], [], []
    for _ in range(B):
        if fe:  # resample cases within each day
            idx = np.concatenate([rng.choice(np.flatnonzero(dy == u), (dy == u).sum()) for u in np.unique(dy)])
        else: idx = rng.integers(0, n, n)
        Hb = hinge(Tv[idx], y[idx], dy[idx], fe); Lb = lin(Tv[idx], y[idx], dy[idx], fe)
        if Hb is None: continue
        tbs.append(Hb["tb"]); s1s.append(Hb["s1"]); s2s.append(Hb["s2"]); dA.append(aicc(Lb["rss"], n, Lb["k"]) - aicc(Hb["rss"], n, Hb["k"]))
    tbs = np.array(tbs); s1s, s2s = np.array(s1s), np.array(s2s)
    r.update(tb_p16=np.percentile(tbs, 16), tb_p84=np.percentile(tbs, 84), tb_p2_5=np.percentile(tbs, 2.5), tb_p97_5=np.percentile(tbs, 97.5),
             s1_p2_5=np.percentile(s1s, 2.5), s1_p97_5=np.percentile(s1s, 97.5), s2_p2_5=np.percentile(s2s, 2.5), s2_p97_5=np.percentile(s2s, 97.5),
             frac_dAICc_gt2=float((np.array(dA) > 2).mean()), frac_s2_lt_s1=float((s2s < s1s).mean()), frac_tb_at_edge=float(((tbs <= 335) | (tbs >= 565)).mean()))
    kres[name] = tbs; krow.append(r)
for dd in ["2026-10-15", "2026-10-22"]:
    block(sw[sw.test_date == dd], dd, False)
block(sw, "pooled_dayFE", True)
pd.DataFrame(krow).to_csv(OUT / "t164c_knee_sweepdays.csv", index=False)
fig, ax = plt.subplots(1, 3, figsize=(15, 4))
for a, nm in zip(ax[:2], ["2026-10-15", "2026-10-22"]):
    g = sw[sw.test_date == nm]; r = [q for q in krow if q["set"] == nm][0]
    a.plot(g[T], g.ei_nox_g_kg, "ko", ms=4)
    xs = np.linspace(g[T].min(), g[T].max(), 200); Xl = np.column_stack([np.ones(len(g)), g[T]]); bl_ = np.linalg.lstsq(Xl, g.ei_nox_g_kg, rcond=None)[0]
    a.plot(xs, bl_[0] + bl_[1] * xs, "b--", label="linear")
    tb = r["tb"]; Xh = np.column_stack([np.ones(len(g)), np.minimum(g[T] - tb, 0), np.maximum(g[T] - tb, 0)]); bh = np.linalg.lstsq(Xh, g.ei_nox_g_kg, rcond=None)[0]
    a.plot(xs, bh[0] + bh[1] * np.minimum(xs - tb, 0) + bh[2] * np.maximum(xs - tb, 0), "r-", label=f"2-seg, break {tb:.0f} K")
    a.axvspan(r["tb_p16"], r["tb_p84"], color="r", alpha=.15); a.set_title(f"{nm}  (shaded: 68 % bootstrap of break)"); a.set_xlabel("fuel T [K]"); a.set_ylabel("EI_NOx [g/kg]"); a.legend()
for nm, tbs in kres.items(): ax[2].hist(tbs, bins=np.arange(330, 575, 8), histtype="step", density=True, label=nm)
ax[2].set_xlabel("bootstrap break [K]"); ax[2].legend(); ax[2].set_title("break distribution (within-day case bootstrap)")
fig.tight_layout(); fig.savefig(OUT / "t164c_knee.png", dpi=130); plt.close(fig)
res["c_n"] = {k: int((sw.test_date == k).sum()) for k in ["2026-10-15", "2026-10-22"]}
(OUT / "t164_results.json").write_text(json.dumps(res, indent=1, default=float))
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
print(sa.round(5).to_string()); print(pd.read_csv(OUT / "t164a_co_slopes_withinday.csv").round(4).to_string())
print(pd.DataFrame(brow).round(3).to_string()); print(json.dumps(res["b"], indent=1, default=float)); print(pd.DataFrame(krow).round(3).T.to_string())
