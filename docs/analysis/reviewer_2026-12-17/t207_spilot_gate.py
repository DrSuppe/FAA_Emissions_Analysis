"""T207: gate metrics and CAL-table matched-band comparison for 2026-12-15_stageb_e1_spilot vs rmfix (paper) and baseline.
Matched band as t188/t140: Jet A, pilot_and_main, phi 0.47-0.51, nearest of 366/589 K within 25 K, plain case means (as run)."""
import json, numpy as np, pandas as pd
R = "/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/data/processed/calibration/"
F = {"spilot": "2026-12-15_stageb_e1_spilot", "two": "2026-12-14_stageb_e1_rmfix", "base": "2026-12-11_stageb"}
d = json.load(open(R + F["spilot"] + "/fit.json")); band = 1 / (2 * d["n_resid"])
print("band", band, "J", d["J"])
best = d["theta"]; sig = d["sigma_theta"]
for e in d["ends"]:
    dev = {k: (e["theta"][k] - best[k]) / sig[k] for k in best}
    print("start", e["start"], "dJ %.5f" % e["dJ_vs_best"], "max |dtheta|/sigma %.3f" % max(abs(v) for v in dev.values()), {k: round(v, 3) for k, v in dev.items()})
for f in d["free"]:
    x = best[f["name"]]; u = (x - f["low"]) / (f["high"] - f["low"]); print(f["name"], x, "+/-", sig[f["name"]], "box", f["low"], f["high"], "unit %.4f" % u)
t = pd.read_csv(R + F["spilot"] + "/fit_trace.csv")
for s, g in t.groupby("start"):
    j = np.sort(g.J.values); dj = np.diff(j[:12]); print("start", s, "12 lowest J diffs", np.round(dj, 5))
X = {k: pd.read_csv(R + v + "/residuals_cal_fit.csv") for k, v in F.items()}
print(X["spilot"].columns.tolist())
m = X["spilot"].merge(X["two"][["case", "EI_NOx_model", "EI_CO_model"]], on="case", suffixes=("_sp", "_two")).merge(
    X["base"][["case", "EI_NOx_model", "EI_CO_model"]].rename(columns={"EI_NOx_model": "EI_NOx_model_base", "EI_CO_model": "EI_CO_model_base"}), on="case")
m = m[(m.fuel == "Jet A") & (m["mode"] == "pilot_and_main")]
g = m[(m.phi_metered >= 0.47) & (m.phi_metered <= 0.51)]
cols = ["ei_nox_meas", "EI_NOx_model_base", "EI_NOx_model_two", "EI_NOx_model_sp", "ei_co_meas", "EI_CO_model_base", "EI_CO_model_two", "EI_CO_model_sp"]
lv = {}
for L, O in ((366, 589), (589, 366)):
    h = g[(abs(g.t_fuel_k - L) <= 25) & (abs(g.t_fuel_k - L) <= abs(g.t_fuel_k - O))]
    lv[L] = h[cols].mean(); print(L, "n", len(h), h.case.tolist()); print(lv[L].round(3).to_string())
r = lv[589] - lv[366]
print("rise", r.round(3).to_string())
for k in ("base", "two", "sp"):
    print(k, "NOx rise recovery %.3f" % (r["EI_NOx_model_" + k] / r.ei_nox_meas), "CO fall recovery %.3f" % (r["EI_CO_model_" + k] / r.ei_co_meas),
          "ln-ratio NOx recovery %.3f" % (np.log(lv[589]["EI_NOx_model_" + k] / lv[366]["EI_NOx_model_" + k]) / np.log(lv[589].ei_nox_meas / lv[366].ei_nox_meas)))
for k in ("base", "two", "sp"):
    rr = np.log(m["EI_NOx_model_" + k] / m.ei_nox_meas); rc = np.log(m["EI_CO_model_" + k] / m.ei_co_meas)
    print(k, "CAL rms ln NOx %.3f CO %.3f" % (np.sqrt((rr ** 2).mean()), np.sqrt((rc ** 2).mean())))
# OLS slope ratio (model slope / measured slope of EI_NOx vs fuel temperature), CAL Jet A pilot_and_main phi 0.47-0.51, all levels,
# fit grid (10 cells). Same metric as scripts/slope_bootstrap.py but on the CAL subset only (model_final.csv absent for spilot).
# Day bootstrap as slope_bootstrap.py (days from cases.csv test_date).
cs = pd.read_csv("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/data/processed/cases.csv", usecols=["case", "test_date", "t_fuel_avg_k"])
gg = g.merge(cs, on="case")
print("slope-ratio cases", len(gg), "days", gg.test_date.nunique())
def ratios(h):
    sm = np.polyfit(h.t_fuel_avg_k, h.ei_nox_meas, 1)[0]
    return {k: np.polyfit(h.t_fuel_avg_k, h["EI_NOx_model_" + k], 1)[0] / sm for k in ("base", "two", "sp")}
pt = ratios(gg); print("point", {k: round(v, 3) for k, v in pt.items()})
rng = np.random.default_rng(0); days = gg.test_date.unique(); B = []
for _ in range(2000):
    dd = rng.choice(days, len(days)); h = pd.concat([gg[gg.test_date == x] for x in dd])
    if h.t_fuel_avg_k.std() < 20: continue
    B.append(ratios(h))
B = pd.DataFrame(B); print("n boot", len(B)); print(B.quantile([0.025, 0.5, 0.975]).round(3).to_string())
B["gain_sp_over_base_frac_of_two"] = (B.sp - B.base) / (B.two - B.base)
print("share of the two-mode gain kept by spilot: point %.3f" % ((pt["sp"] - pt["base"]) / (pt["two"] - pt["base"])),
      B.gain_sp_over_base_frac_of_two.quantile([0.025, 0.5, 0.975]).round(3).to_dict())
