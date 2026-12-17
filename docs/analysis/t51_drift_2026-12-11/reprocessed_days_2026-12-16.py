"""T131(b): 2020-11-13 original vs reprocessed PRNs (FAA-HFC recipe, Diesel_EXTENDED_R4). Run: .venv/bin/python <this file>.
PRN copies (read-only copy from /Volumes/crank) in /tmp/t131b: o13 = 20201113.prn (pipeline input), h13 = ..._FAA-HFC.prn, r13 = ..._DIESEL_EXTENDED_R4.prn."""
import sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
sys.path.insert(0, "src"); sys.path.insert(0, "docs/analysis/t51_drift_2026-12-11")
import recipe_comparison as rc
from faa_emissions_analysis.reduction.pipeline import reduce_case
from faa_emissions_analysis.reduction.fuel_props import load_fuels
from faa_emissions_analysis._yaml import load_yaml
rc.T = Path("/tmp/t131b"); OUT = Path("docs/analysis/t51_drift_2026-12-11")
o, h, r = rc.load("o13"), rc.load("h13"), rc.load("r13")
print({k: (len(v), v.index.min(), v.index.max()) for k, v in dict(o=o, h=h, r=r).items()})
print("R4 O2 range", r["O2 (%)"].min(), r["O2 (%)"].max(), "| h13 O2", h["O2 (%)"].min(), h["O2 (%)"].max(), "| o13 O2", o["O2 (%)"].min(), o["O2 (%)"].max())
for n, v in (("h", h), ("r", r)):
    ci = o.index.intersection(v.index); dt = (v.attrs["ts"].loc[ci] - o.attrs["ts"].loc[ci]).dt.total_seconds(); print(n, "dt s med/min/max", dt.median(), dt.min(), dt.max(), len(ci))
cases = pd.read_csv("data/processed/cases.csv", low_memory=False)
c = cases[(cases.test_date.astype(str) == "2020-11-13") & cases.emissions_k1.notna()].copy()
c["k1"] = c[["emissions_k1", "emissions_k2"]].min(axis=1); c["k2"] = c[["emissions_k1", "emissions_k2"]].max(axis=1)
win = list(zip(c.k1, c.k2))
pairs_h = [(x, x) for x in o.columns if x in h.columns]
t1 = rc.compare(o, h, win, pairs_h); t1.insert(0, "cmp", "orig->FAA-HFC reproc"); 
R4 = {v: k for k, v in rc.PAIR.items()}
pairs_r = [(k, v) for k, v in rc.PAIR.items() if k in o and v in r] + [(x, x) for x in rc.COMMON if x in o and x in r]
t2 = rc.compare(o, r, win, pairs_r); t2.insert(0, "cmp", "orig->DIESEL_EXT_R4 reproc")
pd.concat([t1, t2]).to_csv(OUT / "reprocessed_ratio_20201113.csv", index=False)
print(t1[t1.old.isin(["CO2% 191C","H2O% 191C","CO ppm 191C (1of2)","NO 191C","NO2 Low 191C (1of2)","O2 (%)"])].to_string()); print(t2.to_string())
cfg = load_yaml(Path("configs/reduction.yaml")); fuels = load_fuels(Path(cfg["paths"]["fuels"]))
res = {}
for tag, v, kind in (("orig", o, "hfc"), ("FAA-HFC reproc", h, "hfc"), ("DIESEL_EXT_R4 reproc", r, "r4")):
    can = rc.to_canon(v, kind)
    if tag != "orig":   # reprocessed O2 column is 0: take O2 from the original PRN, same NNNN
        can["o2_pct"] = o["O2 (%)"].reindex(can.nnnn).values
    rr = []
    for rec in c.to_dict("records"):
        rec["emissions_k1"], rec["emissions_k2"] = rec["k1"], rec["k2"]; rr.append(reduce_case(rec, can, None, cfg, fuels))
    res[tag] = pd.DataFrame(rr).set_index("case")
cols = ["co2_pct_wet", "co2_pct_dry", "o2_pct_dry", "h2o_pct_wet", "co_ppm_wet", "no_ppm_wet", "no2_ppm_wet", "uhc_ppm_wet", "phi_cb", "phi_metered", "beta_n2", "ei_nox_g_kg", "ei_co_g_kg", "carbon_balance_pct_sheet"]
a = res["orig"]; out = []
for tag in ("FAA-HFC reproc", "DIESEL_EXT_R4 reproc"):
    b = res[tag]; q = pd.DataFrame({k: b[k] / a[k] for k in cols if k in a}); q["cb_met_orig"] = a.phi_cb / a.phi_metered; q["cb_met_new"] = b.phi_cb / b.phi_metered; q.insert(0, "cmp", tag); out.append(q)
    print(tag); print(q.T.to_string())
pd.concat(out).to_csv(OUT / "reprocessed_reduction_ratio_20201113.csv")
ec = pd.read_csv(sorted(Path("data/processed/emissions").glob("2026-12-08_*"))[0] / "emissions_cases.csv")
e = ec[ec.test_date.astype(str) == "2020-11-13"].set_index("case")
print("existing run phi_cb/phi_met:", (e.phi_cb / e.phi_metered).round(4).to_dict(), "| my orig reduce:", (a.phi_cb / a.phi_metered).round(4).to_dict())
print("existing co2_pct_wet", e.co2_pct_wet.round(4).to_dict(), "mine", a.co2_pct_wet.round(4).to_dict())
