"""T136 verifier checks (read-only). Run: PYTHONPATH=src .venv/bin/python docs/analysis/reviewer_2026-12-15/t136_checks.py
(1) regression baseline re-derived from emissions_cases.csv + cases.csv; reproduces and isolates the placeholders.py bug.
(2) per-day medians of beta_n2 by fuel and era.
(3) richest main-node phi across the 52 calibration cases (Stage B theta)."""
import json, sys
import numpy as np, pandas as pd
pd.options.mode.chained_assignment = None
D = "data/processed/calibration/2026-12-11_stageb/"
SETS = ["CAL", "H-T", "H-HEFA", "H-GS190", "H-PO", "H-LEAN", "H-P20"]
ec = pd.read_csv("data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv", low_memory=False)
cs = pd.read_csv("data/processed/cases.csv", low_memory=False)
res = pd.read_csv(D + "residuals_final.csv")
cal_ids = set(json.load(open(D + "fit.json"))["cal_case_ids"])

# ---------- (1) regression ----------
cs["t_fuel_avg_k"] = (cs.t_fuel_avg_degf - 32) * 5 / 9 + 273.15          # degF -> K
df = (cs[["case", "test_date", "fuel", "t_fuel_avg_k"]]
      .merge(ec[["case", "mode", "phi_metered", "ei_co_g_kg", "ei_nox_g_kg", "beta_n2"]], on="case")
      .merge(res[["case", "set", "EI_CO_model", "EI_NOx_model", "t_fuel_k"]], on="case"))   # network + set labels
assert np.allclose(df.t_fuel_k, df.t_fuel_avg_k)
df["sets"] = df.set.fillna("").str.split(";")
cal = df[df.case.isin(cal_ids)]
assert len(cal) == 52 and (cal.fuel == "Jet A").all() and (cal["mode"] == "pilot_and_main").all()

def design(d, jet_dummy=False):
    cols = [np.ones(len(d)), d.phi_metered, d.t_fuel_avg_k]
    if jet_dummy:                     # replicates placeholders.py: fuels[1:] = [HEFA, Jet A]; 'present' in cal = [Jet A]
        cols.append((d.fuel == "Jet A").astype(float))
    return np.column_stack(cols)

def score(tag, jet_dummy):
    print(f"\n### regression {tag}")
    print("| set | obs | n | bias reg / net | RMS reg / net | median ratio reg / net |")
    for key, meas, mod in [("NOx", "ei_nox_g_kg", "EI_NOx_model"), ("CO", "ei_co_g_kg", "EI_CO_model")]:
        b, *_ = np.linalg.lstsq(design(cal, jet_dummy), np.log(cal[meas]), rcond=None)
        print(f"  coef {key}: {np.round(b, 5)}")
        pred = design(df, jet_dummy) @ b
        for s in SETS:
            m = df.sets.map(lambda x: s in x)
            lr = pred[m] - np.log(df.loc[m, meas]); ln = np.log(df.loc[m, mod] / df.loc[m, meas])
            print(f"| {s} | {key} | {m.sum()} | {lr.mean():+.3f} / {ln.mean():+.3f} | {np.sqrt((lr**2).mean()):.3f} / {np.sqrt((ln**2).mean()):.3f} | {np.exp(np.median(lr)):.3f} / {np.exp(np.median(ln)):.3f} |")
score("CORRECT (const, phi, T_fuel)", False)
score("BUGGY replica (const, phi, T_fuel, Jet-A dummy collinear with const)", True)
# H-LEAN split by fuel for the correct variant, CO
b, *_ = np.linalg.lstsq(design(cal), np.log(cal.ei_co_g_kg), rcond=None)
L = df[df.sets.map(lambda x: "H-LEAN" in x)]
for f, g in L.groupby("fuel"):
    lr = design(g) @ b - np.log(g.ei_co_g_kg); ln = np.log(g.EI_CO_model / g.ei_co_g_kg)
    print(f"H-LEAN CO {f} n={len(g)} reg bias {lr.mean():+.3f} rms {np.sqrt((lr**2).mean()):.3f} | net bias {ln.mean():+.3f} rms {np.sqrt((ln**2).mean()):.3f}")

# ---------- (2) beta ----------
print("\n### beta_n2 per-day medians")
e = ec.copy(); e["date"] = pd.to_datetime(e.test_date); e = e[e.beta_n2.notna()]
def era(d):
    if d.year <= 2021: return "2020-21"
    if d.year == 2022: return "2022"
    if d.year == 2025: return "2025"
    return str(d.year)
e["era"] = e.date.map(era)
day = e.groupby(["era", "test_date", "fuel"]).beta_n2.agg(["count", "median", "min", "max"]).reset_index()
print(day.round(3).to_string(index=False))
print("\nper era: range of daily medians (all fuels) and by fuel")
for k, g in day.groupby("era"):
    print(k, f"{g['median'].min():.3f}-{g['median'].max():.3f}", {f: f"{h['median'].min():.3f}-{h['median'].max():.3f}" for f, h in g.groupby('fuel')}, "cases", g['count'].sum())
pre = day[pd.to_datetime(day.test_date) < "2025-10-01"]; post = day[pd.to_datetime(day.test_date) >= "2025-10-01"]
print("before 2025-10:", f"{pre['median'].min():.3f}-{pre['median'].max():.3f}", " from 2025-10:", f"{post['median'].min():.3f}-{post['median'].max():.3f}")
print("by mode, from 2025-10 daily medians:", e[e.date >= "2025-10-01"].groupby(["test_date", "mode"]).beta_n2.median().round(3).to_dict())
if len(sys.argv) > 1 and sys.argv[1] == "nophi": sys.exit()

# ---------- (3) richest main node phi, Stage B theta*, all 52 CAL cases ----------
# Node phi = phi_main * (1 + S z_1), z_1 the top burning node of the extinction-split rule (N_b = 3,
# network.split_quadrature), S = effective_s(S0 + S1 (T_fuel_main - 366)), phi_ext from the final run's
# closure_phi_ext_main (no reactor run here). phi_main = section fuel/air / far_stoich as network.py builds it.
from pathlib import Path
from faa_emissions_analysis.model.network_config import load_network_config
from faa_emissions_analysis.model.case_inputs import build_case_inputs, section_air_flows
from faa_emissions_analysis.model.network import split_quadrature, effective_s
from faa_emissions_analysis.calibration.params import s_levels_to_s0_s1
print("\n### richest main node (Stage B theta*)")
cfg = load_network_config(Path("configs/crn_stage_b.yaml"))
d = cfg.defaults
th = json.load(open(D + "fit.json"))["theta"]
S0, S1 = s_levels_to_s0_s1(th["S_366"], th["S_589"])
mf = pd.read_csv(D + "model_final.csv", usecols=["case", "closure_phi_ext_main"])
rows = []
for _, r in cs[cs.case.isin(cal_ids)].iterrows():
    ci = build_case_inputs(r.to_dict(), cfg)
    fuel = {"pilot_primary": ci.mdot_fuel_pilot_primary_kg_s, "pilot_secondary": ci.mdot_fuel_pilot_secondary_kg_s, "main": ci.mdot_fuel_main_kg_s}
    air = section_air_flows(cfg, ci.mdot_air_kg_s, fuel)
    phi_m = fuel["main"] / air["main"] / ci.far_stoich
    s = effective_s(S0 + S1 * (ci.t_fuel_main_k - d.t_ref_k), d.s_floor)
    pe = float(mf.loc[mf.case == r.case, "closure_phi_ext_main"].iloc[0])
    q = split_quadrature(phi_m, s, pe, int(d.quadrature["n_burning"]))
    q0 = split_quadrature(phi_m, s, 1e-6, int(d.quadrature["n_burning"]))   # no extinction cut (z_1 = 1.21)
    rows.append(dict(case=r.case, phi_total=df.loc[df.case == r.case, "phi_metered"].iloc[0], phi_main_sheet=r.phi_main,
                     phi_main=phi_m, t_fuel_main=ci.t_fuel_main_k, S=s, phi_ext=pe, z1=q["z_b"][0], w_ext=q["w_ext"],
                     phi_rich=q["phi_b"][0], phi_rich_nocut=q0["phi_b"][0]))
R = pd.DataFrame(rows)
print(R.describe().loc[["min", "50%", "max"]].round(3).to_string())
i = R.phi_rich.idxmax(); print("max richest node:", R.loc[i].round(4).to_dict())
print("by T_fuel level (<420 K, >=420 K): max phi_rich", R[R.t_fuel_main < 420].phi_rich.max().round(3), R[R.t_fuel_main >= 420].phi_rich.max().round(3))
print("naive comment formula max(phi_main_sheet)*(1+S_366*1.21):", round(R.phi_main_sheet.max() * (1 + th["S_366"] * 1.2117), 3))
# cross-check against the zone budget's M1 (0.457 / 0.443 / 0.425 for cases 244 / 237 / 245)
mf2 = pd.read_csv(D + "model_final.csv", usecols=["case", "closure_phi_ext_main"])
for c in [244, 237, 245]:
    r = cs[cs.case == c].iloc[0]; ci = build_case_inputs(r.to_dict(), cfg)
    fuel = {"pilot_primary": ci.mdot_fuel_pilot_primary_kg_s, "pilot_secondary": ci.mdot_fuel_pilot_secondary_kg_s, "main": ci.mdot_fuel_main_kg_s}
    air = section_air_flows(cfg, ci.mdot_air_kg_s, fuel); phi_m = fuel["main"] / air["main"] / ci.far_stoich
    s = effective_s(S0 + S1 * (ci.t_fuel_main_k - d.t_ref_k), d.s_floor)
    q = split_quadrature(phi_m, s, float(mf2.loc[mf2.case == c, "closure_phi_ext_main"].iloc[0]), 3)
    print(f"case {c} in CAL={c in cal_ids} phi_main {phi_m:.3f} S {s:.3f} w_ext {q['w_ext']:.3f} M1 {q['phi_b'][0]:.3f}")
# "full" variant (adds ln p4, t3) without the collinear Jet A dummy
cf = df.merge(cs[["case", "p4_pa", "t3_k"]], on="case"); calf = cf[cf.case.isin(cal_ids)]
Xf = lambda d: np.column_stack([np.ones(len(d)), d.phi_metered, d.t_fuel_avg_k, np.log(d.p4_pa), d.t3_k])
print("\n### full variant, correct (bias / RMS reg)")
for key, meas in [("NOx", "ei_nox_g_kg"), ("CO", "ei_co_g_kg")]:
    b, *_ = np.linalg.lstsq(Xf(calf), np.log(calf[meas]), rcond=None); p = Xf(cf) @ b
    print(key, {s: f"{(p[m] - np.log(cf.loc[m, meas])).mean():+.2f}/{np.sqrt(((p[m] - np.log(cf.loc[m, meas]))**2).mean()):.2f}" for s in SETS for m in [cf.sets.map(lambda x: s in x).values]})
