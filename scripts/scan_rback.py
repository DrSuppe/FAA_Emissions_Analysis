#!/usr/bin/env python
"""Scan after the spec-14 topology/volume amendment (docs/specs/crn_stage_a.md, 14.3). No fitting.

Cases: the 12 Jet A pilot-and-main FTIR cases of scripts/scan_stage_a.py (sorted by phi_total, positions 3, 10, ...)
plus the 9 Jet A pilot-only FTIR cases of rig config 7 (cases 445, 457, 474-480; the 7 config-8 pilot-only cases are
left out to match the spec's count of 9). 2 cells per PFR segment. Variants change r_back_main and/or the zone volumes.
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import multiprocessing as mp
import subprocess
import sys
import time
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))

from faa_emissions_analysis.model.case_inputs import build_case_inputs  # noqa: E402
from faa_emissions_analysis.model.network import run_case  # noqa: E402
from faa_emissions_analysis.model.network_config import load_network_config  # noqa: E402
from faa_emissions_analysis.model.network_types import FreeParameters  # noqa: E402

OLD = {"frac": 1.0, "split": {"PP": 0.1, "PS": 0.1, "M": 0.4, "R": 0.4}}
VARIANTS = {
    "new defaults (b 0.5, new vol)": {"b": 0.5},
    "b 0 (new vol)": {"b": 0.0},
    "b 0.25 (new vol)": {"b": 0.25},
    "b 0.75 (new vol)": {"b": 0.75},
    "b 1.0 (new vol)": {"b": 1.0},
    "old vol, b 0.5": {"b": 0.5, **OLD},
    "old vol, b 0 (= merged Stage A)": {"b": 0.0, **OLD},
}


def make_cfg(cfg, v):
    d = cfg.defaults
    rs = {m: {**sp, "r_back_main": v["b"]} for m, sp in d.recirculation_split.items()}
    kw = {"recirculation_split": rs}
    if "frac" in v:
        kw["flame_zone_fraction_of_window"] = v["frac"]
        kw["flame_zone_split"] = v["split"]
    segs = tuple(dataclasses.replace(s, n_cells=2) for s in cfg.geometry.segments)
    return dataclasses.replace(
        cfg, defaults=dataclasses.replace(d, **kw), geometry=dataclasses.replace(cfg.geometry, segments=segs)
    )


def _job(job):
    variant, row, cfg_path = job
    cfg = make_cfg(load_network_config(Path(cfg_path)), VARIANTS[variant])
    ci = build_case_inputs(row, cfg)
    out = {"variant": variant, "mode": ci.mode, "case": ci.case, "phi_total": row["phi_total"]}
    t0 = time.perf_counter()
    try:
        res = run_case(ci, cfg, FreeParameters())
    except Exception as exc:  # noqa: BLE001
        out["error"] = str(exc)[:150]
        return out
    T = {s.name: s.T_k for s in res.states}
    out.update(
        nox_ratio=res.ei["EI_NOx"] / row["ei_nox_g_kg"],
        co_ratio=res.ei["EI_CO"] / row["ei_co_g_kg"],
        T_sample_k=res.sampling_plane.T_k,
        T_R=T.get("R", float("nan")),
        beta_model=res.beta_model["total"],
        converged=res.closure["converged"],
        wall_clock_s=time.perf_counter() - t0,
        error="",
    )
    for n in ("PP1", "PP2", "PP3", "PS1", "PS2", "PS3", "M1", "M2", "M3"):
        out[f"T_{n}"] = T.get(n, float("nan"))
    out["T_pilot_max"] = max(out[f"T_{n}"] for n in ("PP1", "PP2", "PP3", "PS1", "PS2", "PS3"))
    return out


def fmt(g, col):
    return f"{g[col].median():.3g} ({g[col].min():.3g}-{g[col].max():.3g})"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", default=str(REPO / "data" / "processed" / "cases.csv"))
    ap.add_argument("--config", default=str(REPO / "configs" / "crn_stage_a.yaml"))
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    df = pd.read_csv(a.cases)
    df = df[df.has_ftir.astype(bool) & (df.fuel == "Jet A")]
    pm = df[df.mdot_fuel_main_kg_s > 0].sort_values("phi_total").reset_index(drop=True).iloc[3::7].head(12)
    po = df[(df.mdot_fuel_main_kg_s == 0) & (df.config == 7)]
    sel = pd.concat([pm, po])
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=REPO, capture_output=True, text=True).stdout.strip()
    out = REPO / "data" / "processed" / "crn_stage_a" / f"scan_rback_{head}"
    out.mkdir(parents=True, exist_ok=True)
    jobs = [(v, r.to_dict(), a.config) for v in VARIANTS for _, r in sel.iterrows()]
    t0 = time.perf_counter()
    with mp.get_context("spawn").Pool(a.workers, maxtasksperchild=1) as pool:
        rows = list(pool.imap(_job, jobs, chunksize=1))
    total = time.perf_counter() - t0
    res = pd.DataFrame(rows)
    res.to_csv(out / "scan.csv", index=False)
    ok = res[res.error == ""]
    lines = [
        "# Stage A scan after spec 14 (r_back_main and zone volumes)",
        "",
        f"Cases: {len(pm)} pilot-and-main (phi_total {pm.phi_total.min():.3f}-{pm.phi_total.max():.3f}) + {len(po)} pilot-only "
        f"(config 7). 2 cells per PFR segment, 2-stream film, S0 0.2, S1 0, q 1, r_p 0.5, r_m 0.05. "
        f"New volumes: fraction 0.4, split PP .15 PS .15 M .30 R .40; old: fraction 1.0, split .1/.1/.4/.4. "
        f"Total {total:.0f} s ({len(jobs)} runs, {a.workers} workers); {len(res) - len(ok)} failed. "
        "Ratios are model/measured, median (min-max); M3 ignites = count of cases with T_M3 > 1200 K.",
        "",
        "| variant | mode | n | NOx ratio | CO ratio | T_M1 [K] | T_M2 [K] | T_M3 [K] | M3 ignites | T_R [K] | pilot-bin max T [K] | T_sample [K] | beta_model | run time [s] |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for v in VARIANTS:
        for mode in ("pilot_and_main", "pilot_only"):
            g = ok[(ok.variant == v) & (ok["mode"] == mode)]
            if g.empty:
                lines.append(f"| {v} | {mode} | 0 | failed | | | | | | | | | | |")
                continue
            if mode == "pilot_and_main":
                tm = [f"{g[f'T_M{i}'].median():.0f}" for i in (1, 2, 3)]
                ign = f"{int((g.T_M3 > 1200).sum())}/{len(g)}"
            else:
                tm, ign = ["-", "-", "-"], "-"
            lines.append(
                f"| {v} | {mode} | {len(g)} | {fmt(g, 'nox_ratio')} | {fmt(g, 'co_ratio')} | {tm[0]} | {tm[1]} | {tm[2]} | {ign} "
                f"| {g.T_R.median():.0f} | {g.T_pilot_max.median():.0f} | {g.T_sample_k.median():.0f} | {g.beta_model.median():.3g} | {g.wall_clock_s.median():.1f} |"
            )
    (out / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (out / "run.json").write_text(json.dumps({"code_hash": head, "variants": VARIANTS, "total_s": total}, indent=2))
    print(f"wrote {out} ({total:.0f} s)")


if __name__ == "__main__":
    main()
