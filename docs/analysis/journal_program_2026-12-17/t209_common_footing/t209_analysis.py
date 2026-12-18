"""T209: common-footing table from t209_runs.csv -> t209_table.csv, t209_table.md (printed).

Paired ratio = geometric mean over the 11 t184 cold cases of EI(589 K, all three circuits) / EI(as run); lean pair = case 14
EI(589 K) / EI(as run, 366 K). Measured: paired NOx 1.49 and CO 0.62 (bin means 340-390 -> 560-620 K, t184 / F60 basis);
lean CO 0.65 and NOx x1.35-1.43 (same-day pairs 2021-05-12, F77). NOx share = ln(model ratio) / ln(1.49).

    <main>/.venv/bin/python docs/analysis/journal_program_2026-12-17/t209_common_footing/t209_analysis.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).parent
COLD = (28.0, 29.0, 244.0, 429.0, 452.0, 555.0, 558.0, 561.0, 631.0, 633.0, 635.0)
ORDER = ["baseline", "two_mode_bin", "sensible_only", "E3_b589_0.3", "E2_film_g0.01", "M3_film_g0.01", "M3_postflame0_g0.1",
         "E6_pilot_h0.03", "E6_recirc_h0.03", "S_main_0.25"]
LABEL = {"baseline": ("Baseline (kappa_d 0)", "S(T) only", "fitted"),
         "two_mode_bin": ("Two-mode bin E1", "kappa_d 4.9e-4 /K (f(589) 0.11)", "fitted"),
         "sensible_only": ("Sensible heat only", "S_589 = S_366, kappa_d 0", "screened"),
         "E3_b589_0.3": ("Flame position b(T) E3", "b(589) 0.3", "screened"),
         "E2_film_g0.01": ("Late burnout E2 (film sink)", "g_366 0.01", "screened"),
         "M3_film_g0.01": ("Film-side draw M3 (film sink)", "g_366 0.01", "screened"),
         "M3_postflame0_g0.1": ("Film-side draw M3 (post-flame sink)", "g_366 0.1", "screened"),
         "E6_pilot_h0.03": ("Interface fuel E6 (pilot feed)", "h(589) 0.03", "screened"),
         "E6_recirc_h0.03": ("Interface fuel E6 (recirc feed)", "h(589) 0.03", "screened"),
         "S_main_0.25": ("Main unmixedness S_main(T)", "S_main(589)/S_366 0.25", "screened")}

d = pd.read_csv(OUT / "t209_runs.csv")
d["t"] = d.t_override.fillna(-1.0)
# sanity: re-run rows (source run) vs the reused rows of the same key
reused = d[d.source != "run"]
for r in d[d.source == "run"].itertuples():
    m = reused[(reused.variant == r.variant) & (reused.case == r.case) & (reused.t == r.t)]
    if len(m):
        print(f"sanity {r.variant} {r.case} {r.t}: NOx {m.EI_NOx.iloc[0]:.4f} -> {r.EI_NOx:.4f}, CO {m.EI_CO.iloc[0]:.4f} -> {r.EI_CO:.4f}")
d = d.sort_values("source", key=lambda s: s != "run").drop_duplicates(["variant", "case", "t"])  # prefer this run's rows
print(f"rows {len(d)}, errors {int(d.error.fillna('').astype(str).str.len().gt(0).sum())}, max |elemC| {d.elemC.abs().max():.2e}, "
      f"reused {int((d.source != 'run').sum())}")

rows = []
for v in ORDER:
    g = d[d.variant == v].set_index(["case", "t"])
    def ratio(sp, case):
        return g.loc[(case, 589.0), sp] / g.loc[(case, -1.0), sp]
    try:
        rn = np.array([ratio("EI_NOx", c) for c in COLD]); rc = np.array([ratio("EI_CO", c) for c in COLD])
    except KeyError:
        rn = rc = np.full(len(COLD), np.nan)
    gm = lambda x: float(np.exp(np.mean(np.log(x))))
    name, setting, status = LABEL[v]
    rows.append(dict(variant=v, element=name, setting=setting, paired_NOx=gm(rn), paired_NOx_min=rn.min(), paired_NOx_max=rn.max(),
                     NOx_share=np.log(gm(rn)) / np.log(1.49), paired_CO=gm(rc), paired_CO_min=rc.min(), paired_CO_max=rc.max(),
                     lean_NOx=ratio("EI_NOx", 14.0), lean_CO=ratio("EI_CO", 14.0), status=status,
                     n_cold=int(np.isfinite(rn).sum())))
t = pd.DataFrame(rows)
t.to_csv(OUT / "t209_table.csv", index=False)
print("| element | setting | paired NOx (meas. 1.49) | share of ln rise | paired CO (meas. 0.62) | lean CO (meas. ~0.65) | lean NOx (meas. 1.35-1.43) | status |")
print("|---|---|---|---|---|---|---|---|")
for r in t.itertuples():
    print(f"| {r.element} | {r.setting} | {r.paired_NOx:.3f} ({r.paired_NOx_min:.2f}-{r.paired_NOx_max:.2f}) | {r.NOx_share:.2f} | "
          f"{r.paired_CO:.3f} ({r.paired_CO_min:.2f}-{r.paired_CO_max:.2f}) | {r.lean_CO:.3f} | {r.lean_NOx:.3f} | {r.status} |")
