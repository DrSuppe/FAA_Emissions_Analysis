"""T138: one manifest of every case and its population memberships (read-only on data).
Usage: PYTHONPATH=src .venv/bin/python docs/analysis/reviewer_2026-12-15/case_manifest.py
Writes case_manifest.csv and case_manifest_counts.txt next to this file.
Sources: emissions_cases.csv (flags excluded: flags come from the model_final.csv 'flags' column of the Stage B run, which is the
column the calibration reads; emissions_cases.csv has drift_flag/short_window instead), cases.csv (conditions, fuel flows),
stageb fit.json (cal_case_ids), stageb residuals_final.csv (set column = what fig_model_meas.py colours),
pexp pairs_nox_all.csv (pressure pairs).
"""
import json
from pathlib import Path
import pandas as pd

R = Path(__file__).resolve().parents[3]
EM = R / "data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv"
CAL = R / "data/processed/calibration/2026-12-11_stageb"
E1 = R / "data/processed/calibration/2026-12-13_stageb_e1_lowS/model_final.csv"
PX = R / "data/processed/analysis/2026-12-09_pexp/pairs_nox_all.csv"
OUT = Path(__file__).resolve().parent
PHI_PILOT_AIR = 0.1362  # pilot air share used in the task brief: phi_pilot = phi * s_p / 0.1362

em = pd.read_csv(EM)
cs = pd.read_csv(R / "data/processed/cases.csv")
mf = pd.read_csv(CAL / "model_final.csv", usecols=["case", "flags", "mode", "EI_NOx_model"])
me = pd.read_csv(E1, usecols=["case", "EI_NOx_model"])
res = pd.read_csv(CAL / "residuals_final.csv", usecols=["case", "set"])
cal_ids = set(json.loads((CAL / "fit.json").read_text())["cal_case_ids"])

d = em[["case", "test_date", "config", "fuel", "mode", "ei_nox_g_kg", "ei_co_g_kg", "phi_metered", "phi_cb", "drift_flag", "short_window"]].copy()
c = cs[["case", "p4_pa", "t3_k", "t_fuel_avg_k", "t_fuel_main_k", "phi_pilot", "phi_main", "mdot_fuel_main_kg_s",
        "mdot_fuel_pilot_primary_kg_s", "mdot_fuel_pilot_secondary_kg_s"]]
d = d.merge(c, on="case", how="left").merge(mf[["case", "flags"]], on="case", how="left").merge(res, on="case", how="left")
d["in_cal"] = d.case.isin(cal_ids)
d["set_all"] = d["set"].fillna("")


def plot_label(s):  # identical to fig_model_meas.plot_label
    m = sorted(x for x in str(s).split(";") if x and x != "H-ERA")
    return m[0] if m else ("H-ERA" if "H-ERA" in str(s) else "none")


d["holdout_set"] = d["set"].map(lambda s: "none" if pd.isna(s) else plot_label(s))
pil = d.mdot_fuel_pilot_primary_kg_s.fillna(0) + d.mdot_fuel_pilot_secondary_kg_s.fillna(0)
tot = pil + d.mdot_fuel_main_kg_s.fillna(0)
d["s_p"] = pil / tot
d["phi_pilot_calc"] = d.phi_metered * d.s_p / PHI_PILOT_AIR
d["phi_main_calc"] = d.phi_metered * (1 - d.s_p) / (1 - PHI_PILOT_AIR)
band = d.fuel.map(lambda f: (0.51, 0.56) if f == "GS190" else (0.47, 0.51))
ok = (d["mode"] == "pilot_and_main") & d.t_fuel_avg_k.notna() & (d.ei_nox_g_kg > 0) & d.phi_metered.notna()
d["slope_set"] = ok & pd.Series([lo <= p <= hi for p, (lo, hi) in zip(d.phi_metered, band)], index=d.index)
# paired day bootstrap (scripts/slope_bootstrap.py paired()): slope-set cases with a valid (>0) model EI_NOx in BOTH runs
vB = set(mf.case[mf.EI_NOx_model > 0]); vE = set(me.case[me.EI_NOx_model > 0])
d["paired_set"] = d.slope_set & d.case.isin(vB & vE)
# pressure pairs: case_hi (21 bar) with partner list case_lo ("53;250")
px = pd.read_csv(PX)
pp = {}
for _, r in px.iterrows():
    hi = r.case_hi
    los = [] if pd.isna(r.case_lo) else [float(x) for x in str(r.case_lo).split(";")]
    pp[hi] = (bool(r.matched), los)
d["pressure_pair"] = "no"
partner = {}
for hi, (m, los) in pp.items():
    for lo in los:
        partner.setdefault(lo, []).append(hi)
for i, r in d.iterrows():
    if r.case in pp:
        m, los = pp[r.case]
        d.at[i, "pressure_pair"] = ("high_P_matched:" if m else "high_P_unmatched") + ";".join(str(int(x)) for x in los)
    elif r.case in partner and any(pp[h][0] for h in partner[r.case]):
        d.at[i, "pressure_pair"] = "low_P_partner_of:" + ";".join(str(int(x)) for x in partner[r.case])
d["t_fuel_k_used"] = d.t_fuel_avg_k
cols = ["case", "test_date", "config", "fuel", "mode", "p4_pa", "t3_k", "t_fuel_avg_k", "t_fuel_main_k", "phi_metered", "phi_cb", "flags",
        "drift_flag", "short_window", "in_cal", "holdout_set", "set_all", "slope_set", "paired_set", "pressure_pair",
        "s_p", "phi_pilot", "phi_pilot_calc", "phi_main", "phi_main_calc", "ei_nox_g_kg", "ei_co_g_kg"]
d[cols].to_csv(OUT / "case_manifest.csv", index=False)
print(d.shape)
