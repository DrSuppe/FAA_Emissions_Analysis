"""T121: FTIR recipe comparison (2026-10-22 and 2020-08-17 PRNs). Run: .venv/bin/python <this file>.
PRN copies live in $T (crank is slow). Aligns spectra on the NNNN in the LAB name."""
import re, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
sys.path.insert(0, "src")
from faa_emissions_analysis.reduction.pipeline import reduce_case
from faa_emissions_analysis.reduction.fuel_props import load_fuels
from faa_emissions_analysis._yaml import load_yaml
T = Path("/Users/timkayser/.claude/jobs/c4ca384d/tmp")
OUT = Path("docs/analysis/t51_drift_2026-12-11")
NN = re.compile(r"_(\d+)\.LAB", re.I)

def load(f):
    d = pd.read_csv(T / f"{f}.prn", sep="\t", dtype=str, index_col=False)
    d["nnnn"] = d.iloc[:, 0].map(lambda s: int(NN.search(s).group(1)) if NN.search(s) else -1)  # BKG spectra (NNNNBKG.LAB) dropped
    d["timestamp"] = pd.to_datetime(d.iloc[:, 1] + " " + d.iloc[:, 2], format="%m/%d/%Y %H:%M:%S.%f")
    d = d[d.nnnn > 0].drop_duplicates("nnnn", keep="first").set_index("nnnn")
    cols = [c for c in d.columns[3:] if not c.endswith((" average", " stdev")) and not c.startswith("Unnamed") and c not in ("nnnn", "timestamp")]
    v = d[cols].apply(pd.to_numeric, errors="coerce")
    v.attrs["ts"] = d["timestamp"]
    return v

# pairs old(FAA_HFC set) -> R4 set (same physical quantity, different recipe component name)
PAIR = {"CO2% 191C": "CO2% (20) 191C (1of2) R4", "H2O% 191C": "H2O% (25) 191C", "CO ppm 191C (1of2)": "CO (500) 191C (1of3)",
        "CO% 191C (2of2)": "CO% (1) 191C (2of3)", "NO 191C": "NO (350,3000) 191C", "NO2 Low 191C (1of2)": "NO2 (150) 191C (1of2)",
        "NO2 High 191C (2of2)": "NO2 (2000) 191C (2of2)", "CH4 191C": "CH4 (250) 191C (1of2)", "Ethane 191C": "Ethane (1000) 191C",
        "Ethylene 191C": "Ethylene (100,3000) 191C", "Acetylene 191c": "Acetylene (1000) 191C", "Propylene 191C": "Propylene (200,1000) 191C",
        "Diesel 191c": "Diesel C1 (4500) 191C", "Formaldehyde 191c": "Formaldehyde (70,500) 191C", "N2O 191C": "N2O (100,200,300) 191C (1of2)",
        "NH3 191C": "NH3 (300) 191C (1of2)", "HNCO 191C": "HNCO (400) 191C"}
COMMON = ["O2 (%)", "Temp (C)", "Pressure (Atm)", "NO2 autorange", "CO autorange", "CH4 autorange", "NOx autorange", "CO autorange dry",
          "CO2% autorange dry", "CO2% autorange", "NO dry", "NO2 autorange dry", "NOx autorange dry", "N2O autorange", "NH3 autorange",
          "FIDeq NMHC ppmC", "FIDeq NMNEHC ppmC", "FTIR NMHC ppmC", "FTIR NMNEHC ppmC", "SNR 2500", "sBeam @ 2500", "Linearizer Check"]

def compare(old, new, windows, pairs):
    rows = []
    for o, n in pairs:
        if o not in old or n not in new: continue
        per_case, per_spec = [], []
        for k1, k2 in windows:
            idx = old.index[(old.index >= k1) & (old.index <= k2)].intersection(new.index)
            a, b = old.loc[idx, o], new.loc[idx, n]
            if len(idx) and np.isfinite(a.mean()) and abs(a.mean()) > 1e-9: per_case.append(b.mean() / a.mean())
            m = a.abs() > 1e-9
            per_spec += list((b[m] / a[m]).replace([np.inf, -np.inf], np.nan).dropna())
        pc = np.array(per_case)
        if len(pc) == 0: continue
        rows.append(dict(old=o, new=n, n_case=len(pc), med_case=np.median(pc), p16=np.percentile(pc, 16), p84=np.percentile(pc, 84),
                         med_spec=np.median(per_spec) if per_spec else np.nan, mean_old=np.nanmean([old.loc[k1:k2, o].mean() for k1, k2 in windows])))
    return pd.DataFrame(rows)

def to_canon(v, kind):
    """Canonical channel table for reduce_case. kind 'hfc' (FAA_HFC set) or 'r4'."""
    m = {"co2_pct": "CO2% 191C", "h2o_pct": "H2O% 191C", "o2_pct": "O2 (%)", "co_ppm": "CO ppm 191C (1of2)", "no_ppm": "NO 191C",
         "no2_ppm": "NO2 Low 191C (1of2)", "ch4_ppm": "CH4 191C", "c2h6_ppm": "Ethane 191C", "c2h4_ppm": "Ethylene 191C", "c2h2_ppm": "Acetylene 191c",
         "c3h6_ppm": "Propylene 191C", "diesel_ppm": "Diesel 191c", "ch2o_ppm": "Formaldehyde 191c", "n2o_ppm": "N2O 191C", "nh3_ppm": "NH3 191C",
         "cell_t_c": "Temp (C)", "cell_p_atm": "Pressure (Atm)", "snr_2500": "SNR 2500", "bad_scans": "Bad Scan counter"}
    out = pd.DataFrame({"nnnn": v.index, "timestamp": v.attrs["ts"].values, "label": ""})
    for c, h in m.items():
        h = PAIR.get(h, h) if kind == "r4" else h
        if h in v: out[c] = v[h].values
    return out.reset_index(drop=True)

if __name__ == "__main__":
    cases = pd.read_csv("data/processed/cases.csv", low_memory=False)
    c26 = cases[(cases.test_date.astype(str) == "2026-10-22") & cases.emissions_k1.notna()].copy()
    c26["k1"] = c26[["emissions_k1", "emissions_k2"]].min(axis=1); c26["k2"] = c26[["emissions_k1", "emissions_k2"]].max(axis=1)
    win = list(zip(c26.k1, c26.k2))
    o26, n26 = load("o26"), load("n26")
    print("2026 rows", len(o26), len(n26), "nnnn max", o26.index.max(), n26.index.max(), "windows", len(win), "beyond n26 end:", int((c26.k2 > n26.index.max()).sum()))
    # time offset on common spectra
    ci = o26.index.intersection(n26.index)
    dt = (n26.attrs["ts"].loc[ci] - o26.attrs["ts"].loc[ci]).dt.total_seconds()
    print("time offset new-old s: median", dt.median(), "min", dt.min(), "max", dt.max(), "n common", len(ci))
    co_o, co_n = o26["CO2% 191C"], n26["CO2% (20) 191C (1of2) R4"]
    ci2 = co_o.index.intersection(co_n.index)
    print("CO2 lag check (corr of diff series, shift in spectra):", {k: round(float(np.corrcoef(co_o.loc[ci2].diff().dropna().values[10:-10], co_n.reindex(ci2 + k).diff().dropna().values[10:-10][:len(co_o.loc[ci2].diff().dropna().values[10:-10])])[0, 1]), 3) if False else None for k in []})
    print("O2 col new: min/max", n26["O2 (%)"].min(), n26["O2 (%)"].max(), "old", o26["O2 (%)"].min(), o26["O2 (%)"].max())
    r = compare(o26, n26, win, list(PAIR.items()) + [(c, c) for c in COMMON]); print(r.to_string()); r.to_csv(OUT / "recipe_ratio_20261022.csv", index=False)
    cfg = load_yaml(Path("configs/reduction.yaml")); fuels = load_fuels(Path(cfg["paths"]["fuels"]))
    res = {}
    for tag, v, kind in (("FAA_HFC", o26, "hfc"), ("Diesel_R4", n26, "r4")):
        can = to_canon(v, kind); rr = []
        for rec in c26.to_dict("records"):
            rec["emissions_k1"], rec["emissions_k2"] = rec["k1"], rec["k2"]
            if rec["k2"] > can.nnnn.max(): continue
            o = reduce_case(rec, can, None, cfg, fuels); rr.append(o)
        res[tag] = pd.DataFrame(rr).set_index("case")
    cols = ["co2_pct_wet", "co2_pct_dry", "o2_pct_dry", "h2o_pct_wet", "co_ppm_wet", "uhc_ppm_wet", "no_ppm_wet", "no2_ppm_wet", "phi_cb", "phi_metered", "beta_n2", "ei_nox_g_kg", "ei_co_g_kg", "ei_uhc_g_kg"]
    a, b = res["FAA_HFC"], res["Diesel_R4"]; ix = a.index.intersection(b.index)
    q = pd.DataFrame({c: (b.loc[ix, c] / a.loc[ix, c]) for c in cols})
    q["phi_cb/phi_met_HFC"] = a.loc[ix, "phi_cb"] / a.loc[ix, "phi_metered"]; q["phi_cb/phi_met_R4"] = b.loc[ix, "phi_cb"] / b.loc[ix, "phi_metered"]
    print("n cases both", len(ix)); print(q.describe().loc[["mean", "50%", "std", "min", "max"]].T.to_string())
    q.to_csv(OUT / "recipe_reduction_ratio_20261022.csv")
    # 2025-26 reference closure (existing run)
    ec = pd.read_csv(sorted(Path("data/processed/emissions").glob("2026-12-08_*"))[0] / "emissions_cases.csv")
    ec["r"] = ec.phi_cb / ec.phi_metered; ec["yr"] = ec.test_date.astype(str).str[:4]
    print(ec.groupby("yr").r.agg(["count", "median", "mean"]).to_string())
    print("2026-10-22 existing run:", ec[ec.test_date.astype(str) == "2026-10-22"].r.agg(["count", "median", "mean"]).to_string())
    # 2020-08-17
    o20, n20, h20 = load("o20"), load("n20"), load("h20")
    print("2020 rows", len(o20), len(n20), len(h20), "nnnn max", o20.index.max(), n20.index.max(), h20.index.max())
    ci = o20.index.intersection(n20.index); dt = (n20.attrs["ts"].loc[ci] - o20.attrs["ts"].loc[ci]).dt.total_seconds(); print("2020 time offset med/min/max", dt.median(), dt.min(), dt.max(), len(ci))
    co2 = o20["CO2% (20) 191C (1of2) R4"]
    # segments: CO2 > 0.5 % contiguous
    on = (co2 > 0.5).astype(int); seg = (on.diff().fillna(0) != 0).cumsum(); segs = []
    for s, g in co2[on == 1].groupby(seg[on == 1]):
        if len(g) >= 20: segs.append((g.index.min(), g.index.max()))
    print("2020 segments CO2>0.5% (len>=20):", [(a_, b_, round(co2.loc[a_:b_].mean(), 3)) for a_, b_ in segs])
    allw = [(1, o20.index.max())]
    for name, (x, y, px, py) in {"orig(R4 raw)->FAA_HFC": (o20, h20, ["CO2% (20) 191C (1of2) R4", "H2O% (25) 191C", "CO (500) 191C (1of3)", "CO% (1) 191C (2of3)", "NO (350,3000) 191C"], None),
                                 "orig->Diesel_R4": (o20, n20, None, None)}.items():
        pass
    r1 = compare(o20, n20, segs, [(c, c) for c in o20.columns if c in n20.columns]); print("o20 -> n20 over CO2 segments"); print(r1.to_string()); r1.to_csv(OUT / "recipe_ratio_20200817_orig_to_R4.csv", index=False)
    pr = [(o, n) for o, n in PAIR.items()]
    r2 = compare(h20, n20, segs, pr + [(c, c) for c in COMMON]); print("h20(FAA_HFC) -> n20(Diesel_R4)"); print(r2.to_string()); r2.to_csv(OUT / "recipe_ratio_20200817_HFC_to_R4.csv", index=False)
    pr3 = [(PAIR[k], k) for k in PAIR]
    r3 = compare(o20, h20, segs, [(PAIR[k], k) for k in PAIR if PAIR[k] in o20] + [(c, c) for c in COMMON]); print("o20 -> h20"); print(r3.to_string()); r3.to_csv(OUT / "recipe_ratio_20200817_orig_to_HFC.csv", index=False)
    # figure
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ci = o26.index.intersection(n26.index); m = (o26.loc[ci, "CO2% 191C"] > 1)
    ax[0].plot(ci[m], (n26.loc[ci, "CO2% (20) 191C (1of2) R4"] / o26.loc[ci, "CO2% 191C"])[m], ".", ms=1); ax[0].axhline(1.046, c="r", ls=":"); ax[0].axhline(1/1.046, c="r", ls=":")
    ax[0].set(title="2026-10-22: CO2 Diesel_R4 / FAA_HFC", xlabel="spectrum NNNN", ylabel="ratio"); ax[0].set_ylim(0.9, 1.1)
    ci = h20.index.intersection(n20.index); m = (h20.loc[ci, "CO2% 191C"] > 1)
    ax[1].plot(ci[m], (n20.loc[ci, "CO2% (20) 191C (1of2) R4"] / h20.loc[ci, "CO2% 191C"])[m], ".", ms=2, label="R4/HFC")
    ci = o20.index.intersection(h20.index); m = o20.loc[ci, "CO2% (20) 191C (1of2) R4"] > 1
    ax[1].plot(ci[m], (h20.loc[ci, "CO2% 191C"] / o20.loc[ci, "CO2% (20) 191C (1of2) R4"])[m], ".", ms=2, label="HFC/orig"); ax[1].legend()
    ax[1].set(title="2020-08-17: CO2 ratios", xlabel="spectrum NNNN"); ax[1].set_ylim(0.9, 1.1)
    plt.tight_layout(); plt.savefig(OUT / "recipe_comparison.png", dpi=130)
