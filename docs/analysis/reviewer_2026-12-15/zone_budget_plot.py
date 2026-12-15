"""Tables and stacked-bar figure from zone_budget_elements.csv / zone_budget_cases.csv (no runs)."""
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).parent
el = pd.read_csv(OUT / "zone_budget_elements.csv")
cs = pd.read_csv(OUT / "zone_budget_cases.csv")
el = el.merge(cs[["tag", "case", "NO_exit", "NO2_exit"]], on=["tag", "case"])
el["share_NOx"] = (el.NO_formed + el.NO2_formed) / (el.NO_exit + el.NO2_exit)  # NOx = NO + NO2 (what EI_NOx counts)
el = el.drop(columns=["NO_exit", "NO2_exit"])
ZONES = ["pilot", "main_burning", "main_unburnt", "main_D", "recirculation", "post_flame_core", "film_stream"]
COL = {"pilot": "#0072B2", "main_burning": "#E69F00", "main_unburnt": "#F0E442", "main_D": "#D55E00",
       "recirculation": "#009E73", "post_flame_core": "#999999", "film_stream": "#56B4E9"}
pd.set_option("display.width", 250)

# zone table: share, flow-weighted T, tau sum, local phi
g = el.groupby(["tag", "case", "zone"])
zt = g.agg(share=("share_NO", "sum"), share_NOx=("share_NOx", "sum"), fix_thermal=("fix_thermal", "sum"), fix_prompt=("fix_prompt", "sum"),
           fix_N2O=("fix_N2O", "sum"), fix_sink=("fix_sink", "sum"), NO2_formed=("NO2_formed", "sum")).reset_index()
zt = zt.merge(cs[["tag", "case", "NO_exit", "t_fuel_main"]], on=["tag", "case"])
for c in ("fix_thermal", "fix_prompt", "fix_N2O", "fix_sink", "NO2_formed"):
    zt[c] = zt[c] / zt.NO_exit  # as fraction of exit NO (molar)
zt.to_csv(OUT / "zone_budget_zones.csv", index=False)
print(zt.drop(columns=["NO_exit"]).round(3).to_string())

# element table for flame-zone reactors
fz = el[el.zone.isin(["pilot", "main_burning", "main_unburnt", "main_D", "recirculation"])]
print(fz[["tag", "case", "element", "zone", "phi_bin", "phi_local", "T_K", "tau_s", "share_NO", "fix_thermal", "fix_prompt", "fix_N2O", "w_bin", "branch"]]
      .assign(fix_thermal=lambda d: d.fix_thermal / d.merge(cs, on=["tag", "case"]).NO_exit.values,
              fix_prompt=lambda d: d.fix_prompt / d.merge(cs, on=["tag", "case"]).NO_exit.values,
              fix_N2O=lambda d: d.fix_N2O / d.merge(cs, on=["tag", "case"]).NO_exit.values).round(4).to_string())
fz.to_csv(OUT / "zone_budget_flamezone.csv", index=False)
# chain summary: T range, tau sum
ch = el[el.zone.isin(["post_flame_core", "film_stream"])].groupby(["tag", "case", "zone"]).agg(
    T_max=("T_K", "max"), T_min=("T_K", "min"), tau_sum=("tau_s", "sum"), phi_first=("phi_local", "first"), phi_last=("phi_local", "last")).reset_index()
print(ch.round(4).to_string())
print(cs.round(4).to_string())

# figure
fig, ax = plt.subplots(figsize=(10, 5.2))
order = [(c, t) for c in (244.0, 237.0, 245.0, 478.0) for t in ("StageB", "E1")]
x, labels, pos = [], [], 0.0
for i, (c, t) in enumerate(order):
    x.append(pos)
    r = cs[(cs.case == c) & (cs.tag == t)].iloc[0]
    lab = "pilot only" if c == 478.0 else f"{r.t_fuel_main:.0f} K"
    labels.append(f"{'baseline' if t == 'StageB' else 'two-mode'}\n{lab}")
    pos += 1.0 if t == "StageB" else 1.6
x = np.array(x)
posb, negb = np.zeros(len(order)), np.zeros(len(order))
for z in ZONES:
    v = np.array([zt[(zt.case == c) & (zt.tag == t) & (zt.zone == z)].share_NOx.sum() for c, t in order])
    bot = np.where(v >= 0, posb, negb)
    ax.bar(x, v, bottom=bot, color=COL[z], width=0.8, label={"main_D": "main near-stoichiometric bin (two-mode)", "main_unburnt": "main extinguished/air-only"}.get(z, z.replace("_", " ")), edgecolor="white", lw=0.4)
    posb += np.clip(v, 0, None)
    negb += np.clip(v, None, 0)
ax.axhline(0, color="k", lw=0.6)
ax.axhline(1, color="0.5", lw=0.6, ls=":")
ax.set_xticks(x)
ax.set_xticklabels(labels, fontsize=8)
ax.set_ylabel("share of NO$_x$ at the sampling plane\nformed in the zone")
ax.set_title("NO$_x$ formed per zone, Jet A at 0.95 MPa and equivalence ratio 0.47 (pilot-only case at 0.5 MPa), baseline network and two-mode network", fontsize=9)
ax.legend(ncol=4, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.2))
fig.tight_layout()
fig.savefig(OUT / "zone_no_budget.png", dpi=150)
