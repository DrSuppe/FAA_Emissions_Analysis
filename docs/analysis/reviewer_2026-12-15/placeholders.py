"""WP11 placeholders: OLS regression baseline vs network, and NO2/NOx at the sampling plane. Read-only."""
import json
import numpy as np, pandas as pd
D = "data/processed/calibration/2026-12-11_stageb/"
SETS = ["CAL", "H-T", "H-HEFA", "H-GS190", "H-PO", "H-LEAN", "H-P20"]
res = pd.read_csv(D + "residuals_final.csv")
cal_ids = set(json.load(open(D + "fit.json"))["cal_case_ids"])
cs = pd.read_csv("data/processed/cases.csv")[["case", "p4_pa", "t3_k"]]
df = res.merge(cs, on="case", how="left")
assert df.p4_pa.notna().all() and df.t3_k.notna().all()
fuels = sorted(df.fuel.unique())
def X(d):
    return np.column_stack([np.ones(len(d)), d.phi_metered, d.t_fuel_k, np.log(d.p4_pa), d.t3_k])
cal = df[df.case.isin(cal_ids)]
print("n cal", len(cal), "fuels in cal", cal.fuel.value_counts().to_dict(), "all fuels", fuels)
# No fuel dummies (corrected 2026-12-15, T136): the calibration set is all Jet A, so any fuel dummy is either
# collinear with the intercept (Jet A) or unidentified (other fuels). The earlier version kept a Jet A dummy and
# lstsq split the intercept in half, which made every non-Jet-A prediction wrong by exp(-intercept/2).
VARIANT = "full"
def X(d):
    cols = [np.ones(len(d)), d.phi_metered, d.t_fuel_k]
    if VARIANT == "full":
        cols += [np.log(d.p4_pa), d.t3_k]
    return np.column_stack(cols)
import sys
VARIANT = sys.argv[1] if len(sys.argv) > 1 else "full"
print("VARIANT", VARIANT)
out = {}
for key, meas, mod in [("NOx", "ei_nox_meas", "EI_NOx_model"), ("CO", "ei_co_meas", "EI_CO_model")]:
    b, *_ = np.linalg.lstsq(X(cal), np.log(cal[meas]), rcond=None)
    pred = X(df) @ b
    df["reg_" + key] = pred
    for s in SETS:
        g = df[df.set.fillna("").str.split(";").map(lambda m: s in m)]
        for name, ln in [("reg", g["reg_" + key] - np.log(g[meas])), ("net", np.log(g[mod] / g[meas]))]:
            out[(s, key, name)] = (len(g), (ln.abs() <= np.log(2)).mean(), np.exp(ln.median()), ln.mean(), np.sqrt((ln**2).mean()))
rows = []
for s in SETS:
    for key in ["NOx", "CO"]:
        r, n = out[(s, key, "reg")], out[(s, key, "net")]
        rows.append(f"| {s} | {key} | {r[0]} | {r[1]:.3f} / {n[1]:.3f} | {r[2]:.3f} / {n[2]:.3f} | {r[3]:+.3f} / {n[3]:+.3f} | {r[4]:.3f} / {n[4]:.3f} |")
print("\n".join(rows))
# NO2/NOx
m = pd.read_csv(D + "model_final.csv")
ec = pd.read_csv("data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv")
m["f_mod"] = m.X_NO2 / (m.X_NO + m.X_NO2)
e = ec.drop(columns=["mode"], errors="ignore").merge(res[["case", "mode", "set"]], on="case", how="inner")
e["f_meas"] = e.no2_ppm_wet / (e.no2_ppm_wet + e.no_ppm_wet)
print("model NO2/(NO+NO2) by mode:", m.groupby("mode").f_mod.describe()[["count", "25%", "50%", "75%"]].to_string())
print("meas by mode:", e.groupby("mode").f_meas.describe()[["count", "25%", "50%", "75%"]].to_string())
e["f_meas_set"]=e.set
print("meas nox def check: nox col?", [c for c in ec.columns if "nox" in c.lower()][:6])
print("T_sample range", m.T_sample_k.describe()[["min", "50%", "max"]].to_dict(), "closure_mass_sampling max", m.closure_mass_sampling_rel.max())
for s in ["CAL", "H-LEAN"]:
    mm = m.merge(res[["case", "set"]], on="case")
    g = mm[mm.set.fillna("").str.split(";").map(lambda x: s in x)]
    print("model set", s, g.f_mod.median())

mm = m.merge(res[["case", "set"]], on="case")
for s_ in SETS:
    gm = mm[mm.set.fillna("").str.split(";").map(lambda x: s_ in x)]
    ge = e[e.set.fillna("").str.split(";").map(lambda x: s_ in x)]
    print("set", s_, "model median", round(gm.f_mod.median(), 3), "meas median", round(ge.f_meas.median(), 3), "n", len(gm), len(ge))
