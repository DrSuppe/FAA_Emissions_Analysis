"""T65 summary (spec docs/specs/crn_stage_a.md section 16): summary.csv, summary.md, lean_co_by_variant.png."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

MAIN = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
D = Path("data/processed/diagnostics/2026-12-09_t65")
U3 = MAIN / "data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv"
VARS = ["baseline", "mech_detailed", "single_stream", "adiabatic_duct", "entrain_fast", "entrain_slow"]
LEAN = [65, 60, 260, 229, 45, 236, 313, 271, 527, 33]
NOM = [561, 245, 601, 429]
PO = [445, 502, 576]
grp = {c: "lean" for c in LEAN} | {c: "nominal" for c in NOM} | {c: "pilot_only" for c in PO}

meas = pd.read_csv(U3)[["case", "ei_nox_g_kg", "ei_co_g_kg", "phi_metered", "mode"]]
meas["case"] = meas.case.astype(float)
walls = {}
wf = D / "walltimes.txt"
if wf.exists():
    for ln in wf.read_text().split("\n"):
        p = ln.split()
        if len(p) == 2 and p[0] != "done":
            walls[p[0]] = float(p[1])
rows = []
for v in VARS:
    f = D / v / "model_cases.csv"
    if not f.exists():
        continue
    m = pd.read_csv(f)
    m["case"] = m.case.astype(float)
    m = m.drop(columns=["ei_nox_g_kg", "ei_co_g_kg"], errors="ignore").merge(meas.drop(columns=["mode"]), on="case")
    m["t_fuel_k"] = np.where(m.t_fuel_main_k > 0, m.t_fuel_main_k, m.t_fuel_pilot_primary_k)
    m["variant"] = v
    m["group"] = m.case.astype(int).map(grp)
    m["co_ratio"] = m.EI_CO_model / m.ei_co_g_kg
    m["nox_ratio"] = m.EI_NOx_model / m.ei_nox_g_kg
    m["wall_s"] = m.wall_clock_s
    rows.append(m)
s = pd.concat(rows)
out = s[["case", "variant", "group", "mode", "phi_metered", "t_fuel_k", "ei_co_g_kg", "EI_CO_model", "co_ratio",
         "ei_nox_g_kg", "EI_NOx_model", "nox_ratio", "wall_s", "error"]].rename(
    columns={"ei_co_g_kg": "ei_co_meas", "ei_nox_g_kg": "ei_nox_meas"})
out.to_csv(D / "summary.csv", index=False)

G = ["lean", "nominal", "pilot_only"]
med = s.groupby(["variant", "group"])[["co_ratio", "nox_ratio"]].median()
L = ["# T65 summary (summary.csv in this folder)", "",
     "Medians of model/measured; measured EI from the U3 run `2026-12-08_0f94eda` (emissions_cases.csv). theta*: S0 0.353, S1 -0.002, q 2.289; L_e 0.524 m except entrain_fast 0.262, entrain_slow 1.048.", "",
     "| variant | wall time [s] | lean CO | lean NOx | nominal CO | nominal NOx | pilot-only CO | pilot-only NOx | failed cases |", "|---|---|---|---|---|---|---|---|---|"]
for v in VARS:
    if v not in med.index.get_level_values(0):
        continue
    r = [f"{med.loc[(v, g), c]:.3g}" if (v, g) in med.index else "n/a" for g in G for c in ("co_ratio", "nox_ratio")]
    nf = int((s[s.variant == v].error.fillna("") != "").sum())
    L.append(f"| {v} | {walls.get(v, float('nan')):.0f} | " + " | ".join(r) + f" | {nf} |")
L += ["", "CO change relative to baseline (median co_ratio of variant / median co_ratio of baseline - 1):", "",
      "| variant | lean | nominal | pilot-only |", "|---|---|---|---|"]
for v in VARS[1:]:
    if v not in med.index.get_level_values(0):
        continue
    L.append(f"| {v} | " + " | ".join(f"{med.loc[(v, g), 'co_ratio'] / med.loc[('baseline', g), 'co_ratio'] - 1:+.1%}" for g in G) + " |")
# decision rule
dec = ["", "Decision rule (spec 16), applied literally:", ""]
def mr(v, g, c="co_ratio"):
    return med.loc[(v, g), c] if (v, g) in med.index else float("nan")
if "mech_detailed" in med.index.get_level_values(0):
    dl = mr("mech_detailed", "lean") / mr("baseline", "lean") - 1
    dn = mr("mech_detailed", "nominal") / mr("baseline", "nominal") - 1
    a = abs(dl) < 0.2 and abs(dn) < 0.2
    dec.append(f"- (a) mechanism excluded if |lean CO change| < 20 % and |nominal CO change| < 20 %: lean {dl:+.1%}, nominal {dn:+.1%} -> {'MET' if a else 'NOT met'}.")
else:
    dec.append("- (a) variant mech_detailed not available.")
b_hits = []
for v in ["single_stream", "adiabatic_duct", "entrain_fast", "entrain_slow"]:
    if v not in med.index.get_level_values(0):
        continue
    lc, nc = mr(v, "lean"), mr(v, "nominal")
    ok_l = (1 / 1.5) <= lc <= 1.5
    ok_n = (1 / 1.5) <= nc <= 1.5
    dec.append(f"- (b) {v}: lean median CO ratio {lc:.3g} (within factor 1.5 of 1: {ok_l}); nominal median CO ratio {nc:.3g} (within factor 1.5: {ok_n}) -> {'LEVER' if ok_l and ok_n else 'not a lever'}.")
    if ok_l and ok_n:
        b_hits.append(v)
a_met = "mech_detailed" in med.index.get_level_values(0) and a
if b_hits:
    branch = f"(b): {', '.join(b_hits)}"
elif a_met:
    branch = "(a) met and no network variant meets (b), hence (c): no variant qualifies"
else:
    branch = "(c): no variant qualifies" + ("" if a_met else "; (a) not met")
dec.append(f"- (c) applies if no variant qualifies under (b).")
dec.append(f"- **Outcome: branch {branch}.** Rule (a) and (b) are evaluated independently as written; (a) met = {a_met}.")
(D / "summary.md").write_text("\n".join(L + dec) + "\n")

# plot
fig, ax = plt.subplots(figsize=(9, 5))
x = np.arange(len(LEAN))
for v in VARS:
    g = s[(s.variant == v) & (s.group == "lean")].set_index(s[(s.variant == v) & (s.group == "lean")].case.astype(int)).reindex(LEAN)
    ax.plot(x, g.co_ratio, "o-", label=v, lw=2 if v == "baseline" else 1.2)
ax.axhline(1, color="k", lw=0.8)
ax.set_yscale("log")
ax.set_xticks(x, [str(c) for c in LEAN])
ax.set_xlabel("case (lean pilot-and-main)")
ax.set_ylabel("CO model / measured")
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(D / "lean_co_by_variant.png", dpi=150)
print("\n".join(L + dec))
