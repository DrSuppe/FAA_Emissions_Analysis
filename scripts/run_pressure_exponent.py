"""U8 part 1: measured NOx (and CO) pressure exponent from matched 10-vs-20 bar pairs at 589 K (spec docs/specs/pressure_exponent.md).

Usage (repo root):  PYTHONPATH=src python scripts/run_pressure_exponent.py --out data/processed/analysis/2026-12-09_pexp
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/paper_figures"))
import _style as S  # noqa: E402  (rcParams, fuel colours, COL2 width)
import matplotlib.pyplot as plt  # noqa: E402
from faa_emissions_analysis.analysis import pressure_exponent as pe  # noqa: E402



def u3_folder() -> Path:
    txt = (ROOT / "configs/calibration.yaml").read_text()
    return ROOT / re.search(r"^u3_run:\s*(\S+)", txt, re.M).group(1)


def load() -> pd.DataFrame:
    em = pd.read_csv(u3_folder() / "emissions_cases.csv", usecols=["case", "ei_nox_g_kg", "ei_co_g_kg", "phi_metered"])
    cs = pd.read_csv(ROOT / "data/processed/cases.csv",
                     usecols=["case", "test_date", "fuel", "config", "has_ftir", "p4_pa", "t3_k", "t_fuel_avg_k",
                              "mdot_air_kg_s", "mdot_fuel_main_kg_s"])
    d = cs.merge(em, on="case")
    d = d[(d.has_ftir == True) & np.isfinite(d.phi_metered) & d.p4_pa.notna()]  # noqa: E712
    return pe.prepare(d)


def pair_table(d: pd.DataFrame, col: str, sigma: float, rule: str = "all"):
    v = d[(d["mode"] == "pilot_and_main") & (d.tf_level == 589) & (d[col] > 0) & np.isfinite(d[col])]
    hi = v[v.p_bar > pe.TOL["p_hi_min_bar"]]
    pairs = pe.make_pairs(hi, v, ei_col=col, rule=rule)
    return pairs, pe.pair_exponents(pairs, sigma)


def figure(pn: pd.DataFrame, pf: pd.DataFrame, path: Path) -> None:
    cfgs = sorted(set(pn.config_hi))
    mk = dict(zip(cfgs, "osD^vP*X"))
    fig, (a, b) = plt.subplots(1, 2, figsize=(S.COL2, 3.2), constrained_layout=True)
    for _, r in pn.iterrows():
        c = S.FUEL_COLOURS.get(r.fuel, "k")
        a.plot(np.log([r.p_lo, r.p_hi]), np.log([r.ei_lo, r.ei_hi]), "-", color=c, lw=0.8, alpha=0.7)
        a.plot(np.log(r.p_lo), np.log(r.ei_lo), mk[r.config_hi], color=c, ms=4, mfc="none")
        a.plot(np.log(r.p_hi), np.log(r.ei_hi), mk[r.config_hi], color=c, ms=4)
    a.set_xlabel("ln (P4 / bar)")
    a.set_ylabel(r"ln (EI$_\mathrm{NOx}$ / g kg$^{-1}$)")
    a.set_title("matched pairs (colour: fuel, marker: config, open: low-P mean)")
    for f, q in pn.groupby("fuel"):
        c = S.FUEL_COLOURS.get(f, "k")
        b.errorbar(q.phi, q.n, yerr=q.sigma_n, fmt="o", color=c, ms=4, capsize=2, label=f"{f} (N={len(q)})")
        m = pf[pf.fuel == f].iloc[0]
        b.axhline(m.n_wmean, color=c, lw=0.8, ls="--")
        b.axhspan(m.n_wmean - m.quoted_unc, m.n_wmean + m.quoted_unc, color=c, alpha=0.12, lw=0)
    b.set_xlabel(r"$\phi$ (pair mean)")
    b.set_ylabel("n per pair")
    b.set_title("exponent vs phi (dashed: fuel mean, band: quoted unc.)")
    b.legend()
    fig.savefig(path, dpi=200)
    plt.close(fig)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    out = ap.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
    d = load()
    pe.inventory(d).to_csv(out / "inventory.csv", index=False)
    pn_all, pn = pair_table(d, "ei_nox_g_kg", pe.SIGMA_LN_NOX)
    pc_all, pc = pair_table(d, "ei_co_g_kg", pe.SIGMA_LN_CO)
    # unmatched high-pressure cases stay in the file (matched=False) so nothing is silently dropped
    pn_all.round(5).to_csv(out / "pairs_nox_all.csv", index=False)
    pn.round(5).to_csv(out / "pairs_nox.csv", index=False)
    pc.round(5).to_csv(out / "pairs_co.csv", index=False)
    pfn, pfc = pe.per_fuel(pn), pe.per_fuel(pc)
    sens = []
    for rule in pe.RULES:
        pf_r = pe.per_fuel(pn if rule == "all" else pair_table(d, "ei_nox_g_kg", pe.SIGMA_LN_NOX, rule)[1])
        sens += [dict(rule=rule, fuel=m.fuel, n_pairs=int(m.n_pairs), n_wmean=m.n_wmean, se_formal=m.se_formal)
                 for _, m in pf_r.iterrows()]
    sens = pd.DataFrame(sens)
    sens.round(4).to_csv(out / "method_sensitivity.csv", index=False)
    spread = sens.groupby("fuel").n_wmean.agg(lambda x: x.max() - x.min())
    pfn.assign(species="NOx").pipe(lambda x: pd.concat([x, pfc.assign(species="CO")])).round(4).to_csv(out / "per_fuel.csv", index=False)
    r = d[(d["mode"] == "pilot_and_main") & (d.tf_level == 589) & d.fuel.isin(["Jet A", "GS190"])
          & (d.ei_nox_g_kg > 0)]
    reg = {"data": f"pilot_and_main, 589 K level, Jet A + GS190, all pressures, N={len(r)}",
           "no_interaction": pe.pooled_regression(r, False), "interaction": pe.pooled_regression(r, True)}
    (out / "regression.json").write_text(json.dumps(reg, indent=2))
    figure(pn, pfn, out / "pressure_exponent.png")

    lines = [f"NOx pairs: {len(pn)} matched, {int((~pn_all.matched).sum())} unmatched of {len(pn_all)} high-P cases"]
    for _, m in pfn.iterrows():
        sub = pn if m.fuel == "ALL" else pn[pn.fuel == m.fuel]
        n_days = sub.date_hi.nunique()  # verifier 2026-12-09: the +/- assumes independent pairs; the day count says how many independent high-P days stand behind it
        lines.append(f"  {m.fuel}: pairs={int(m.n_pairs)} on {n_days} high-P day(s) n_wmean={m.n_wmean:.3f} se_formal={m.se_formal:.3f} sd={m['sd']:.3f} "
                     f"sem={m['sem']:.3f} quoted_unc={m.quoted_unc:.3f} (formal; pairs share partners and days, so the realistic uncertainty is larger) "
                     f"method_spread={spread[m.fuel]:.3f} (max-min over {len(pe.RULES)} partner rules)")
    um = pn_all[~pn_all.matched]
    if len(um):
        lines.append("unmatched high-P cases (no low-P case inside every tolerance): " + "; ".join(f"{int(r.case_hi)} ({r.fuel}, phi {r.phi_hi:.3f}, {r.date_hi})" for _, r in um.iterrows()))
    lines.append("CO pairs (sigma_ln 0.10): " + "; ".join(f"{m.fuel} N={int(m.n_pairs)} n={m.n_wmean:.3f}+/-{m.quoted_unc:.3f}" for _, m in pfc.iterrows()))
    for k in ("no_interaction", "interaction"):
        g = reg[k]
        lines.append(f"regression {k}: N={g['N']} resid_sd={g['resid_sd']:.4f} " + ", ".join(f"{c}={v:.3f}+/-{g['se'][c]:.3f}" for c, v in g["coef"].items()))
    (out / "README.md").write_text(
        "# Measured pressure exponent of NOx (U8 part 1)\n\nGenerated by `scripts/run_pressure_exponent.py`; spec `docs/specs/pressure_exponent.md`.\n"
        f"Measured EI from {u3_folder().relative_to(ROOT)} (carbon balance), conditions from data/processed/cases.csv.\n\n```\n"
        + "\n".join(lines) + "\n```\n\n## Limits\n"
        "- Pairs are different days; the residual T3 difference (up to 40 K), day-to-day drift and the config difference are not "
        "corrected, only bounded by the pairing tolerances (|dphi|<=0.015, |dT_fuel|<=20 K, |dT3|<=40 K).\n"
        "- Canonical pairing: all eligible partners per high-pressure case (k_i reported); the method spread above is the max-min of the weighted mean over the four partner rules in method_sensitivity.csv.\n"
        "- sigma_n uses the replicate scatter sigma_ln (NOx 0.05, CO 0.10; calibration.md section 2) and is formal; "
        "the quoted uncertainty is the larger of the formal SE and sd/sqrt(N).\n"
        "- The pairs are not independent: one low-pressure case can serve several high-pressure cases.\n"
        "- Only the 589 K fuel-temperature level has both pressures; the exponent at 366/478 K is a model prediction (part 2).\n"
        "- Small N (Jet A and GS190 only; few distinct days): the weighted mean is dominated by day-to-day systematics, not counting noise.\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
