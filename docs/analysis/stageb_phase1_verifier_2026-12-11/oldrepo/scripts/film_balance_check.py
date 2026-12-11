#!/usr/bin/env python3
"""Kinetics-free check of the film-cooling composition and mix-out from the FTIR major species.

For every FTIR case, predict the wet CO2, O2 and H2O mole fractions at the sampling plane under
complete combustion and three hypotheses for the two film streams (sheet columns mdot_film_kg_s,
mdot_film_down_kg_s): (n2) oxygen-free nitrogen purge, fully mixed; (air) air, fully mixed; (none) the
probe sees no film at all. Compare with the measured medians per fuel, and solve per case for the
fraction beta of the metered film N2 that the sampled gas contains (beta = 1: fully mixed N2 film).

Chemistry: fuel as CH_(H/C) units, complete oxidation to CO2 and H2O, dry air 0.2095 O2 / 0.7905 N2
(humidity neglected: at 50 % RH and 300 K the air carries ~1 % water, which lowers every predicted
fraction by ~1 % and is below the FTIR CO2 uncertainty). H/C per fuel is an assumption until the lot
certificates arrive (D7): the values of the kaysert metadata Fuels tab (from the legacy reduction script's
carbon counts and molar masses: Jet A C11.389, 158.6 g/mol -> 1.8995; HEFA C11.364, 161.26 -> 2.1624; GS190
C11.565, 164.0 -> 2.1528 [Medium: legacy script comments, "verify vs datasheet"]); unmapped 2026 days 1.95 [Guess].

Outputs: data/processed/film_balance/film_balance.csv (per case), summary.csv (per fuel and hypothesis),
docs/figures/film_balance_check.png. Finding F1 in docs/findings.md; decision D18.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

M_C, M_H, M_N2, M_AIR = 12.011, 1.008, 28.0134, 28.965
X_O2_AIR = 0.2095
HC_DEFAULT = {"Jet A": 1.899522, "HEFA": 2.162377, "GS190": 2.152789, "UNMAPPED": 1.95}  # kaysert metadata/FAA_TestMetadata.xlsx Fuels tab (legacy script C counts and MW); UNMAPPED [Guess]


def predict_wet(row: pd.Series, hc: float, film: str) -> tuple[float, float, float]:
    """Wet CO2, O2, H2O [%] at the sampling plane for one film hypothesis."""
    m_fuel = row.mdot_fuel_main_kg_s + row.mdot_fuel_pilot_primary_kg_s + row.mdot_fuel_pilot_secondary_kg_s
    m_film = row.mdot_film_kg_s + row.mdot_film_down_kg_s
    n_c = m_fuel / (M_C + hc * M_H)
    n_h = hc * n_c
    n_air = row.mdot_air_kg_s / M_AIR
    n_co2, n_h2o = n_c, n_h / 2
    n_o2 = X_O2_AIR * n_air - n_c - n_h / 4
    n_n2 = (1 - X_O2_AIR) * n_air
    if film == "n2":
        n_n2 += m_film / M_N2
    elif film == "air":
        n_o2 += X_O2_AIR * m_film / M_AIR
        n_n2 += (1 - X_O2_AIR) * m_film / M_AIR
    tot = n_co2 + n_h2o + n_o2 + n_n2
    return 100 * n_co2 / tot, 100 * n_o2 / tot, 100 * n_h2o / tot


def beta_from_co2(row: pd.Series, hc: float) -> float:
    """Fraction of the metered film N2 present in the sampled gas, from the measured wet CO2."""
    m_fuel = row.mdot_fuel_main_kg_s + row.mdot_fuel_pilot_primary_kg_s + row.mdot_fuel_pilot_secondary_kg_s
    m_film = row.mdot_film_kg_s + row.mdot_film_down_kg_s
    n_c = m_fuel / (M_C + hc * M_H)
    n_h = hc * n_c
    n_air = row.mdot_air_kg_s / M_AIR
    tot_no_film = n_c + n_h / 2 + (X_O2_AIR * n_air - n_c - n_h / 4) + (1 - X_O2_AIR) * n_air
    tot_measured = 100 * n_c / row.co2_pct_wet
    return (tot_measured - tot_no_film) / (m_film / M_N2)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cases", default="data/processed/cases.csv")
    ap.add_argument("--out", default="data/processed/film_balance")
    ap.add_argument("--fig", default="docs/figures/film_balance_check.png")
    args = ap.parse_args()

    d = pd.read_csv(args.cases, low_memory=False)
    f = d[d.has_ftir.astype(str).str.lower() == "true"].copy()
    f["hc_assumed"] = f.fuel.map(HC_DEFAULT).fillna(1.95)
    for film in ("n2", "air", "none"):
        p = f.apply(lambda r: predict_wet(r, r.hc_assumed, film), axis=1, result_type="expand")
        f[[f"co2_pred_{film}", f"o2_pred_{film}", f"h2o_pred_{film}"]] = p.to_numpy()
    f["beta_n2"] = f.apply(lambda r: beta_from_co2(r, r.hc_assumed), axis=1)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    keep = ["case", "test_date", "fuel", "config", "phi_total", "mdot_air_kg_s", "mdot_film_kg_s",
            "mdot_film_down_kg_s", "hc_assumed", "co2_pct_wet", "o2_pct_wet", "h2o_pct_wet", "carbon_balance_pct",
            "beta_n2"] + [c for c in f.columns if "_pred_" in c]
    f[keep].to_csv(out / "film_balance.csv", index=False)

    rows = []
    for film in ("n2", "air", "none"):
        for fuel, g in f.groupby("fuel"):
            rows.append({"film": film, "fuel": fuel, "n": len(g),
                         "co2_meas_over_pred": (g.co2_pct_wet / g[f"co2_pred_{film}"]).median(),
                         "o2_meas_over_pred": (g.o2_pct_wet / g[f"o2_pred_{film}"]).median(),
                         "h2o_meas_over_pred": (g.h2o_pct_wet / g[f"h2o_pred_{film}"]).median()})
    summary = pd.DataFrame(rows)
    summary.to_csv(out / "summary.csv", index=False)
    beta = f.groupby("fuel").beta_n2.describe()[["count", "mean", "std", "min", "50%", "max"]]
    print(summary.round(3).to_string(index=False))
    print("\nbeta_n2 per fuel:\n" + beta.round(3).to_string())
    print("\ncorr(beta_n2, sheet carbon_balance_pct) = %.3f" % np.corrcoef(f.beta_n2, f.carbon_balance_pct)[0, 1])

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 3, figsize=(12, 3.8))
    for ax, sp, lab in zip(axes, ("co2", "o2", "h2o"), ("CO2 [% wet]", "O2 [% wet]", "H2O [% wet]")):
        for film, mk in (("n2", "o"), ("air", "s"), ("none", "^")):
            ax.scatter(f[f"{sp}_pred_{film}"], f[f"{sp}_pct_wet"], s=10, marker=mk, alpha=0.6,
                       label={"n2": "film = N2, mixed", "air": "film = air, mixed", "none": "no film"}[film])
        lim = [0, max(ax.get_xlim()[1], ax.get_ylim()[1])]
        ax.plot(lim, lim, "k-", lw=0.8)
        ax.set_xlabel("predicted, complete combustion " + lab)
        ax.set_ylabel("measured " + lab)
    axes[0].legend(fontsize=8)
    fig.suptitle("Film composition and mix-out from the carbon/oxygen balance, 256 FTIR cases (scripts/film_balance_check.py)")
    fig.tight_layout()
    Path(args.fig).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.fig, dpi=130)
    print(f"\nwrote {out}/film_balance.csv, {out}/summary.csv, {args.fig}")


if __name__ == "__main__":
    main()
