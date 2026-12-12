"""Skeptic: O2-free re-inference of the T51 era step (reads the metering specialist's per-case table)."""
import numpy as np, pandas as pd, warnings; warnings.filterwarnings("ignore")
d = pd.read_csv("/Users/timkayser/.claude/jobs/c4ca384d/tmp/t51/metering/metering_cases.csv", parse_dates=["test_date"])
d = d[d.co2_ratio.notna()].copy()
X, MA, MN2, MC, MH = 0.2095, 28.965, 28.0134, 12.0107, 1.00797
hc = d.hc_used; mfu = MC + hc*MH; xw = d.x_h2o_amb.fillna(0)
nc = d.m_fuel/mfu; nh = hc*nc; na = d.m_air/MA; nn = d.m_film/MN2; nw = na*xw/(1-xw)
N = nc + nh/2 + (X*na - nc - nh/4) + (1-X)*na + nn + nw
xc, xh = nc/N, (nh/2+nw)/N                       # humid-air wet prediction
c = d.co2_pct_wet/100 + d.co_ppm_wet.fillna(0)/1e6 + d.uhc_ppm_wet.fillna(0)/1e6
h = d.h2o_pct_wet/100
d["C_wet"] = c/xc
d["C_dry"] = (c/(1-h)) / (xc/(1-xh))             # condensation-immune carbon ratio (dry/dry)
d["H_wet"] = h/xh
d["H_over_C"] = (h/c)/(xh/xc)                     # meas/pred H2O-to-carbon; ~1 under fuel/air/film/sampling errors
# sensitivity of predicted H2O/C to a 5 % fuel gain (humidity share): 
nc2 = 0.95*nc; nh2 = hc*nc2; d["HC_sens_kf095"] = ((nh2/2+nw)/nc2)/((nh/2+nw)/nc) - 1
d["hum_share"] = nw/(nh/2+nw)
d["main_frac"] = d.mdot_fuel_main_kg_s.fillna(0)/d.m_fuel
d["cond"] = d.water_condensing.astype(str).str.lower().eq("true") | (d.h2o_ratio_meas_expected < 0.9)
d["era3"] = np.where(d.test_date.dt.year < 2022, "2020-21", np.where(d.test_date.dt.year < 2025, "2022", "2025-26"))
d["pilot_only"] = d.main_frac < 0.02
pd.set_option("display.width", 220)
day = d.groupby(["test_date","fuel"]).agg(n=("case","size"), cond=("cond","mean"), C_wet=("C_wet","median"), C_dry=("C_dry","median"),
      H_wet=("H_wet","median"), HoC=("H_over_C","median"), phx=("phi_ex_ratio","median"), main=("main_frac","median"),
      phi=("phi_met","median")).round(3)
print(day.to_string())
print("\nhumidity share of H2O (median, range):", d.hum_share.median().round(3), d.hum_share.quantile([.05,.95]).round(3).tolist())
print("H2O/C pred change for kf=0.95:", d.HC_sens_kf095.median().round(4))
nc_ = d[~d.cond]
print("\nEra medians, non-condensing cases (and C_dry on ALL cases):")
print(nc_.groupby(["era3","fuel"])[["C_wet","C_dry","H_wet","H_over_C","phi_ex_ratio"]].median().round(3).to_string())
print(d.groupby(["era3","cond"])["C_dry"].agg(["median","std","size"]).round(3).to_string())
# day-level medians -> era step with day-to-day sd (days are the independent unit)
dd = d.groupby(["test_date","era3"]).agg(C_dry=("C_dry","median"), HoC=("H_over_C", lambda s: s[~d.loc[s.index,"cond"]].median()),
      H_wet=("H_wet", lambda s: s[~d.loc[s.index,"cond"]].median())).reset_index()
print("\nDay-level era stats:"); print(dd.groupby("era3")[["C_dry","HoC","H_wet"]].agg(["median","std","count"]).round(3).to_string())
# within 2025-26: early (09-30..10-22) vs later, trend
C = d[d.era3=="2025-26"].copy(); C["early"] = C.test_date < "2025-10-29"
print("\n2025-26 early vs later C_dry:", C.groupby("early").C_dry.median().round(3).to_dict(), " phi_ex:", C.groupby("early").phi_ex_ratio.median().round(3).to_dict())
dd25 = dd[dd.era3=="2025-26"]; t = (dd25.test_date-dd25.test_date.min()).dt.days
print("2025-26 day-median slope C_dry per yr: %+.4f" % (np.polyfit(t, dd25.C_dry,1)[0]*365))
# pilot-only vs P+M; main-meter gain model C_dry/ref = 1 + g*main_frac vs constant
ref = d[d.era3=="2022"].C_dry.median(); C["r"] = C.C_dry/ref
print("\n2025-26 C_dry/ref by mode:", C.groupby("pilot_only").r.agg(["median","size"]).round(3).to_dict())
print("2022 C_dry by mode:", d[d.era3=="2022"].groupby("pilot_only").C_dry.agg(["median","size"]).round(3).to_dict())
for name, x in [("main_frac", C.main_frac), ("phi_met", C.phi_met)]:
    A = np.vstack([np.ones(len(C)), x]).T; b, res, *_ = np.linalg.lstsq(A, C.r, rcond=None)
    rms = np.sqrt(np.mean((C.r - A@b)**2)); print(f"fit r = a + b*{name}: a={b[0]:.3f} b={b[1]:+.3f} rms={rms:.4f}  corr={np.corrcoef(x,C.r)[0,1]:+.2f}")
print("rms constant:", np.sqrt(np.mean((C.r-C.r.mean())**2)).round(4), " corr(main_frac,phi)=%.2f" % np.corrcoef(C.main_frac, C.phi_met)[0,1])
# partial: within P+M only
PM = C[~C.pilot_only]; print("P+M only corr r~main_frac %.2f, r~phi %.2f, main_frac~phi %.2f" % (np.corrcoef(PM.main_frac,PM.r)[0,1], np.corrcoef(PM.phi_met,PM.r)[0,1], np.corrcoef(PM.main_frac,PM.phi_met)[0,1]))
# same for 2022 (reference: should be flat if the 2025 dependence is a main-meter gain)
B = d[d.era3=="2022"]; print("2022 corr C_dry~main_frac %.2f ~phi %.2f" % (np.corrcoef(B.main_frac,B.C_dry)[0,1], np.corrcoef(B.phi_met,B.C_dry)[0,1]))
# condensing-day EI check: carbon-balance EI vs metered-basis ratio on the three 2025 days vs neighbours
cols = ["ei_nox_g_kg","ei_co_g_kg","ei_nox_ratio_metered_cb","beta_n2","water_condensing","water_factor","h2o_ratio_meas_expected"]
print("\nCondensing-day check:"); print(d[d.era3=="2025-26"].groupby("test_date")[cols].agg(lambda s: s.iloc[:].astype(float).median() if s.dtype!=object else s.astype(str).mode()[0]).round(3).to_string())
d.to_csv("/Users/timkayser/.claude/jobs/c4ca384d/tmp/t51/skeptic/skeptic_cases.csv", index=False)
day.to_csv("/Users/timkayser/.claude/jobs/c4ca384d/tmp/t51/skeptic/skeptic_per_day.csv")
