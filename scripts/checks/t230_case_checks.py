"""T230 (c)-(e): CO coverage of the Jet A slope set, fuel properties used by the reduction, fuel-temperature substitutes.
Read-only; pandas only. Usage: .venv/bin/python scripts/checks/t230_case_checks.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
em = pd.read_csv(ROOT / "data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv")  # configs/calibration.yaml u3_run
cs = pd.read_csv(ROOT / "data/processed/cases.csv", low_memory=False)
man = pd.read_csv(ROOT / "docs/analysis/reviewer_2026-12-15/case_manifest.csv")

# (c) slope set = manifest slope_set & Jet A (92 cases, 12 days)
s = man[(man.slope_set == True) & (man.fuel == "Jet A")][["case"]].merge(em[["case", "ei_co_g_kg", "co_ppm_wet"]], on="case")  # noqa: E712
print(f"(c) slope set {len(s)} cases; EI_CO>0: {(s.ei_co_g_kg > 0).sum()}; CO ppm missing: {s.co_ppm_wet.isna().sum()}")

# (d) fuel properties actually used, per fuel and campaign year
em["year"] = em.test_date.str[:4]
print("(d)\n", em.groupby(["fuel", "hc_used", "lhv_used_mj_kg", "lhv_source"]).agg(n=("case", "size"),
      years=("year", lambda x: ",".join(sorted(set(x))))).to_string())

# (e) fuel-temperature source in the 262-case reduction
c = cs[cs.case.isin(em.case)].copy()
c["src"] = c.t_fuel_source.fillna("none")
print("(e)", c.src.value_counts().to_dict())
x = c[c.src != "measured"][["case", "test_date", "fuel", "t_fuel_avg_degf", "t_fuel_avg_k", "t_fuel_main_k"]]
x = x.merge(man[["case", "phi_metered", "slope_set", "paired_set", "in_cal"]], on="case", how="left")
for run in ("2026-12-11_stageb", "2026-12-14_stageb_e1_rmfix"):
    r = pd.read_csv(ROOT / "data/processed/calibration" / run / "residuals_final.csv")[["case", "set"]]
    x = x.merge(r.rename(columns={"set": f"set_{run[:10]}"}).assign(**{f"in_{run[:10]}": True}), on="case", how="left")
print(x.to_string())
