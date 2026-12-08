#!/usr/bin/env python
"""One-at-a-time scan of Stage A defaults on 12 Jet A pilot-and-main FTIR cases (spec docs/specs/crn_stage_a.md, 11).

Case rule: Jet A, FTIR, pilot-and-main cases sorted by phi_total; take sorted positions 3, 10, 17, ... (every 7th,
12 cases), which spreads phi_total over its range (t_fuel_avg_k range is reported in the README). 2 cells per PFR
segment. Each variant changes ONE thing relative to the baseline. No fitting.
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import multiprocessing as mp
import subprocess
import sys
import time
from datetime import date
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))

from faa_emissions_analysis.model.case_inputs import build_case_inputs  # noqa: E402
from faa_emissions_analysis.model.network import run_case  # noqa: E402
from faa_emissions_analysis.model.network_config import load_network_config  # noqa: E402
from faa_emissions_analysis.model.network_types import FreeParameters  # noqa: E402

BASE = {"S0": 0.2, "S1": 0.0, "q": 1.0}
VARIANTS = {
    "baseline": {},
    "r_p 0.2": {"r_p": 0.2},
    "r_p 0.8": {"r_p": 0.8},
    "r_m 0.0": {"r_m": 0.0},
    "r_m 0.2": {"r_m": 0.2},
    "S0 0.05": {"S0": 0.05},
    "S0 0.4": {"S0": 0.4},
    "q 0": {"q": 0.0},
    "q 3": {"q": 3.0},
    "zones PP.2 PS.2 M.3 R.3": {"split": {"PP": 0.2, "PS": 0.2, "M": 0.3, "R": 0.3}},
    "L_mix 0.15 m": {"l_mix": 0.15},
    "flame fraction 0.5": {"frac": 0.5},
    "uniform r 0.3": {"uniform": 0.3},
}


LE_VARIANTS = {f"L_e {v} m": {"L_e": v} for v in (0.1, 0.25, 0.5, 1.0, 2.0)}


def make_cfg(cfg, v):
    d = cfg.defaults
    kw = {}
    if "r_p" in v or "r_m" in v:
        kw["recirculation_split"] = {m: {"r_p": v.get("r_p", 0.5), "r_m": v.get("r_m", 0.05)} for m in d.recirculation_split}
    if "split" in v:
        kw["flame_zone_split"] = v["split"]
    if "l_mix" in v:
        kw["l_mix_m"] = v["l_mix"]
    if "frac" in v:
        kw["flame_zone_fraction_of_window"] = v["frac"]
    if "uniform" in v:
        kw["recycle"] = "uniform"
        kw["recirculation_fraction"] = {m: v["uniform"] for m in d.recirculation_fraction}
    segs = tuple(dataclasses.replace(s, n_cells=2) for s in cfg.geometry.segments)
    return dataclasses.replace(
        cfg, defaults=dataclasses.replace(d, **kw), geometry=dataclasses.replace(cfg.geometry, segments=segs)
    )


def _job(job):
    variant, row, cfg_path = job
    v = {**VARIANTS, **LE_VARIANTS}[variant]
    cfg = make_cfg(load_network_config(Path(cfg_path)), v)
    ci = build_case_inputs(row, cfg)
    params = FreeParameters(**{k: v.get(k, BASE[k]) for k in BASE}, L_e=v.get("L_e"))
    out = {"variant": variant, "case": ci.case, "phi_total": row["phi_total"], "t_fuel_avg_k": row["t_fuel_avg_k"]}
    t0 = time.perf_counter()
    try:
        res = run_case(ci, cfg, params)
    except Exception as exc:  # noqa: BLE001
        out["error"] = str(exc)[:150]
        return out
    T = {s.name: s.T_k for s in res.states}
    out.update(
        nox_ratio=res.ei["EI_NOx"] / row["ei_nox_g_kg"],
        co_ratio=res.ei["EI_CO"] / row["ei_co_g_kg"],
        T_sample_k=res.sampling_plane.T_k,
        T_R=T.get("R", float("nan")),
        wall_clock_s=time.perf_counter() - t0,
        T_film_probe=res.extra.get("T_film_probe", float("nan")),
        T_core_probe=res.extra.get("T_core_probe", float("nan")),
        beta_model=res.beta_model["total"],
        converged=res.closure["converged"],
        error="",
    )
    for n in ("PP1", "PP2", "PP3", "PS1", "PS2", "PS3", "M1", "M2", "M3"):
        out[f"T_{n}"] = T.get(n, float("nan"))
    out["T_pilot_max"] = max(out[f"T_{n}"] for n in ("PP1", "PP2", "PP3", "PS1", "PS2", "PS3"))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", required=True)
    ap.add_argument("--config", default=str(REPO / "configs" / "crn_stage_a.yaml"))
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", default=None)
    ap.add_argument("--scan", choices=["defaults", "le"], default="defaults")
    a = ap.parse_args()
    df = pd.read_csv(a.cases)
    df = df[df.has_ftir.astype(bool) & (df.fuel == "Jet A") & (df.mdot_fuel_main_kg_s > 0)]
    df = df.sort_values("phi_total").reset_index(drop=True)
    sel = df.iloc[3::7].head(12)
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=REPO, capture_output=True, text=True).stdout.strip()
    variants = VARIANTS if a.scan == "defaults" else LE_VARIANTS
    out = Path(a.out) if a.out else REPO / "data" / "processed" / "crn_stage_a" / (f"scan_{head}" if a.scan == "defaults" else f"scan_le_{head}")
    out.mkdir(parents=True, exist_ok=True)
    jobs = [(v, r.to_dict(), a.config) for v in variants for _, r in sel.iterrows()]
    t0 = time.perf_counter()
    with mp.get_context("spawn").Pool(a.workers, maxtasksperchild=1) as pool:
        rows = list(pool.imap(_job, jobs, chunksize=1))
    total = time.perf_counter() - t0
    res = pd.DataFrame(rows)
    res.to_csv(out / "scan.csv", index=False)
    ok = res[res.error == ""]
    lines = [
        "# Stage A scan (one change per variant vs baseline)",
        "",
        f"Cases: {len(sel)} Jet A pilot-and-main FTIR cases = sorted-by-phi_total positions 3, 10, ..., 80 of {len(df)}; "
        f"phi_total {sel.phi_total.min():.3f}-{sel.phi_total.max():.3f}, t_fuel_avg_k {sel.t_fuel_avg_k.min():.0f}-{sel.t_fuel_avg_k.max():.0f}. "
        f"2 cells per PFR segment. Baseline: r_p 0.5, r_m 0.05, S0 0.2, S1 0, q 1, film_model from config (two_stream). Total scan time {total:.0f} s "
        f"({len(jobs)} runs, {a.workers} workers); {len(res) - len(ok)} failed.",
        "",
        "| variant | n | NOx ratio median (min-max) | CO ratio median (min-max) | median pilot-bin max T [K] | median T_R [K] | median T_sample [K] | median T_film_probe [K] | median T_core_probe [K] | median beta_model | median run time [s] |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for v in variants:
        g = ok[ok.variant == v]
        if g.empty:
            lines.append(f"| {v} | 0 | failed | | | | | |")
            continue
        lines.append(
            f"| {v} | {len(g)} | {g.nox_ratio.median():.3g} ({g.nox_ratio.min():.3g}-{g.nox_ratio.max():.3g}) "
            f"| {g.co_ratio.median():.3g} ({g.co_ratio.min():.3g}-{g.co_ratio.max():.3g}) "
            f"| {g.T_pilot_max.median():.0f} | {g.T_R.median():.0f} | {g.T_sample_k.median():.0f} | {g.T_film_probe.median():.0f} | {g.T_core_probe.median():.0f} | {g.beta_model.median():.3g} | {g.wall_clock_s.median():.1f} |"
        )
    (out / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (out / "run.json").write_text(json.dumps({"code_hash": head, "variants": variants, "total_s": total}, indent=2))
    print(f"wrote {out} ({total:.0f} s)")


if __name__ == "__main__":
    main()
