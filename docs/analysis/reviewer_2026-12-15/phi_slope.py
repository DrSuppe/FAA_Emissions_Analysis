"""Model vs measured phi response of EI_NOx and EI_CO, Jet A pilot_and_main, ~9.5 bar, at T_fuel ~366 K and ~589 K.
No model runs: reads the Stage B and E1 model_final.csv. Slope = d ln EI / d phi_metered from a pooled OLS with one
intercept per test day (within-day slope, removes day-to-day offsets); also split at phi_pilot = 1 (pilot crosses
stoichiometric). Output: phi_slope.csv, phi_slope.png."""
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
OUT = Path(__file__).parent
cases = pd.read_csv(REPO / "data/processed/cases.csv")[["case", "phi_total", "phi_pilot", "ei_nox_g_kg", "ei_co_g_kg", "p4_psia"]]
mods = {"Stage B": "2026-12-11_stageb", "E1": "2026-12-13_stageb_e1_lowS"}
frames = []
for lab, d in mods.items():
    m = pd.read_csv(REPO / "data/processed/calibration" / d / "model_final.csv")
    m = m[(m.fuel == "Jet A") & (m["mode"] == "pilot_and_main")].merge(cases, on="case")
    m["model"] = lab
    frames.append(m[["case", "test_date", "config", "t_fuel_main_k", "p4_psia", "phi_total", "phi_pilot", "ei_nox_g_kg", "ei_co_g_kg", "EI_NOx_model", "EI_CO_model", "model"]])
x = pd.concat(frames)
x = x[(x.p4_psia < 200) & x.ei_nox_g_kg.notna()]
x["Tlev"] = np.where((x.t_fuel_main_k - 366).abs() < 15, 366, np.where((x.t_fuel_main_k - 589).abs() < 15, 589, 0))
x = x[x.Tlev > 0]


def within_slope(df, ycol):
    df = df[df[ycol] > 0]
    days = df.test_date.unique()
    if len(df) < 3:
        return np.nan, np.nan, len(df)
    X = np.column_stack([df.phi_total] + [(df.test_date == d).astype(float) for d in days])
    y = np.log(df[ycol].to_numpy())
    b, res, rk, _ = np.linalg.lstsq(X, y, rcond=None)
    dof = len(y) - X.shape[1]
    if dof > 0:
        s2 = float(np.sum((y - X @ b) ** 2)) / dof
        se = float(np.sqrt(s2 * np.linalg.pinv(X.T @ X)[0, 0]))
    else:
        se = np.nan
    return float(b[0]), se, len(df)


rows = []
for T in (366, 589):
    for sub, cond in (("all", lambda d: d.phi_total > 0), ("pilot lean (phi_p<1)", lambda d: d.phi_pilot < 1.0),
                      ("pilot rich (phi_p>=1)", lambda d: d.phi_pilot >= 1.0)):
        for sp, meas, modc in (("NOx", "ei_nox_g_kg", "EI_NOx_model"), ("CO", "ei_co_g_kg", "EI_CO_model")):
            base = x[(x.Tlev == T) & (x.model == "Stage B")]
            base = base[cond(base)]
            s, se, n = within_slope(base, meas)
            r = dict(T_level=T, subset=sub, species=sp, n=n, n_days=base.test_date.nunique(), meas=s, meas_se=se,
                     phi_min=base.phi_total.min(), phi_max=base.phi_total.max())
            for lab in mods:
                dm = x[(x.Tlev == T) & (x.model == lab)]
                dm = dm[cond(dm)]
                r[lab], r[lab + "_se"], _ = within_slope(dm, modc)
            rows.append(r)
tab = pd.DataFrame(rows)
tab.to_csv(OUT / "phi_slope.csv", index=False)
print(tab.round(3).to_string())

fig, ax = plt.subplots(2, 2, figsize=(10, 7.5), sharex=True)
col = {"meas": "#222222", "Stage B": "#0072B2", "E1": "#D55E00"}
for j, T in enumerate((366, 589)):
    d0 = x[(x.Tlev == T) & (x.model == "Stage B")]
    for i, (sp, meas, modc) in enumerate((("EI NOx", "ei_nox_g_kg", "EI_NOx_model"), ("EI CO", "ei_co_g_kg", "EI_CO_model"))):
        a = ax[i, j]
        a.scatter(d0.phi_total, d0[meas], s=22, color=col["meas"], label="measured", zorder=3)
        for lab, mk in (("Stage B", "s"), ("E1", "^")):
            dm = x[(x.Tlev == T) & (x.model == lab)].sort_values("phi_total")
            a.scatter(dm.phi_total, dm[modc], s=18, marker=mk, facecolor="none", edgecolor=col[lab], label=lab)
        phi_x = d0.loc[(d0.phi_pilot - 1).abs().idxmin(), "phi_total"] if len(d0) else np.nan
        a.axvline(phi_x, color="0.6", lw=0.8, ls="--")
        a.set_yscale("log")
        a.set_ylabel(f"{sp} [g/kg]")
        a.set_title(f"Jet A, T_fuel ~{T} K, ~9.5 bar" if i == 0 else "")
        if i == 1:
            a.set_xlabel("phi metered (dashed: pilot phi = 1)")
        if i == 0 and j == 0:
            a.legend(fontsize=8)
fig.tight_layout()
fig.savefig(OUT / "phi_slope.png", dpi=150)
