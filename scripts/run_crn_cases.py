#!/usr/bin/env python
"""Run the Stage A combustor reactor network over the case table (spec docs/specs/crn_stage_a.md, 6.1 and 6.4).

Reads ONLY cases.csv and the network config (invariant 9: no per-case hand-set value). One process per case.

    python scripts/run_crn_cases.py --cases data/processed/cases.csv --ftir-only \
        --config configs/crn_stage_a.yaml --S0 0.2 --S1 0 --q 1 --workers 8
"""

from __future__ import annotations

import argparse
import hashlib
import json
import multiprocessing as mp
import subprocess
import sys
import time
from dataclasses import asdict
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))

from faa_emissions_analysis.model.case_inputs import build_case_inputs  # noqa: E402
from faa_emissions_analysis.model.network import run_case  # noqa: E402
from faa_emissions_analysis.model.network_config import load_network_config  # noqa: E402
from faa_emissions_analysis.model.network_types import FreeParameters  # noqa: E402

CASE_KEYS = ("case", "test_date", "fuel", "config")
INPUT_ECHO = (
    "p4_pa", "t3_k", "mdot_air_kg_s", "mdot_fuel_main_kg_s", "mdot_fuel_pilot_primary_kg_s",
    "mdot_fuel_pilot_secondary_kg_s", "t_fuel_main_k", "t_fuel_pilot_primary_k", "t_fuel_pilot_secondary_k",
    "mdot_film_kg_s", "mdot_film_down_kg_s", "t_film_k", "t_film_down_k", "tamb_k", "relhum_pct", "patm_inhg",
    "x_water", "mode",
)
SPECIES = ("CO2", "H2O", "O2", "N2", "CO", "NO", "NO2", "N2O", "UHC")
_STATE: dict = {}


def _git(*args: str) -> str:
    try:
        return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, check=True).stdout.strip()
    except Exception:  # noqa: BLE001
        return "nogit"


def _worker(job):
    """One case in one process (maxtasksperchild=1). Returns a flat dict."""
    row, config_path, params = job[:3]
    overrides, n_cells = (job[3], job[4]) if len(job) > 3 else (None, None)
    cfg = load_network_config(Path(config_path))
    if overrides or n_cells:
        from faa_emissions_analysis.calibration.overrides import apply_overrides

        cfg = apply_overrides(cfg, overrides, n_cells)
    # a_pilot what-if: the sheet check guards a stale config and is meaningless when a_pilot is overridden (spec 5b)
    ci = build_case_inputs(row, cfg, tol=float("inf") if overrides and "a_pilot" in overrides else 1e-6)
    t0 = time.perf_counter()
    out = {k: getattr(ci, k) for k in CASE_KEYS + INPUT_ECHO}
    out["flags"] = ";".join(ci.flags)
    try:
        res = run_case(ci, cfg, FreeParameters(**params))
    except Exception as exc:  # noqa: BLE001
        out["error"] = f"{type(exc).__name__}: {str(exc)[:200]}"
        out["wall_clock_s"] = time.perf_counter() - t0
        return out
    if res.error:  # unconverged solve: failed case (EI columns absent -> NaN), never a half-integrated state
        out["error"] = res.error
        out["wall_clock_s"] = time.perf_counter() - t0
        return out
    sp = res.sampling_plane
    out.update({"T_sample_k": sp.T_k, "p_sample_pa": sp.p_pa, "mdot_sample_kg_s": sp.mdot_kg_s})
    for s in SPECIES:
        out[f"X_{s}"] = sp.X[s]
    out["EI_NOx_model"] = res.ei["EI_NOx"]
    out["EI_CO_model"] = res.ei["EI_CO"]
    out["beta_model"] = res.beta_model["total"]
    out["beta_model_set1"] = res.beta_model["set1"]
    out["beta_model_set2"] = res.beta_model["set2"]
    for k, v in res.extra.items():
        out[k] = v
    for k, v in res.closure.items():
        out[f"closure_{k}"] = v
    for st in res.states:
        out[f"T_{st.name}"] = st.T_k
        out[f"tau_{st.name}"] = st.tau_s
    out["wall_clock_s"] = res.wall_clock_s
    out["error"] = ""
    return out


def make_pool(workers: int, maxtasks: int | None = 200):
    """Persistent spawn pool for repeated run_many calls (the mechanism is cached per process)."""
    return mp.get_context("spawn").Pool(workers, maxtasksperchild=maxtasks)


def run_many(
    case_ids,
    params: dict | None = None,
    cfg_overrides: dict | None = None,
    n_cells: int | None = None,
    workers: int = 4,
    cases: pd.DataFrame | None = None,
    config_path: str | Path | None = None,
    pool=None,
) -> pd.DataFrame:
    """Python entry for the calibration (spec calibration.md 9): one model run per case id, flat table like model_cases.csv.

    params: dict with S0, S1, q, L_e (defaults as the CLI); cfg_overrides: see calibration/overrides.py;
    n_cells: cells per PFR segment (None = config). Pass ``pool`` (see make_pool) to reuse worker processes.
    """
    cases = cases if cases is not None else pd.read_csv(REPO / "data" / "processed" / "cases.csv")
    ids = [float(c) for c in case_ids]
    sub = cases.set_index(cases.case.astype(float)).loc[ids].reset_index(drop=True)
    p = {"S0": 0.2, "S1": 0.0, "q": 1.0, "L_e": None, **(params or {})}
    cfgp = str(config_path or REPO / "configs" / "crn_stage_a.yaml")
    jobs = [(r.to_dict(), cfgp, p, dict(cfg_overrides or {}), n_cells) for _, r in sub.iterrows()]
    if pool is not None:
        rows = pool.map(_worker, jobs, chunksize=1)
    else:
        with make_pool(workers, 1) as tmp:
            rows = tmp.map(_worker, jobs, chunksize=1)
    out = pd.DataFrame(rows)
    out["case"] = out["case"].astype(float)
    return out


def _ratio_table(df: pd.DataFrame) -> str:
    lines = ["| fuel | mode | n | NOx model/measured median (min-max) | CO model/measured median (min-max) |", "|---|---|---|---|---|"]
    for (fuel, mode), g in df.groupby(["fuel", "mode"]):
        rn = g.EI_NOx_model / g.ei_nox_g_kg
        rc = g.EI_CO_model / g.ei_co_g_kg
        lines.append(f"| {fuel} | {mode} | {len(g)} | {rn.median():.3g} ({rn.min():.3g}-{rn.max():.3g}) | {rc.median():.3g} ({rc.min():.3g}-{rc.max():.3g}) |")
    return "\n".join(lines)


def _plot(df: pd.DataFrame, path: Path) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(11, 5))
    colors = {"Jet A": "tab:blue", "HEFA": "tab:green", "GS190": "tab:orange", "UNMAPPED": "tab:gray"}
    markers = {"pilot_and_main": "o", "pilot_only": "^"}
    for ax, (mod, meas, name) in zip(axes, (("EI_NOx_model", "ei_nox_g_kg", "EI NOx (as NO2) [g/kg]"), ("EI_CO_model", "ei_co_g_kg", "EI CO [g/kg]"))):
        for (fuel, mode), g in df.groupby(["fuel", "mode"]):
            ax.scatter(g[meas], g[mod], c=colors.get(fuel, "k"), marker=markers.get(mode, "o"), s=22, alpha=0.8, label=f"{fuel}, {mode}")
        lo, hi = np.nanmin(df[[meas, mod]].values) * 0.5, np.nanmax(df[[meas, mod]].values) * 2
        xs = np.array([lo, hi])
        ax.plot(xs, xs, "k-", lw=1)
        ax.plot(xs, 2 * xs, "k--", lw=0.8)
        ax.plot(xs, xs / 2, "k--", lw=0.8)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlim(lo, hi)
        ax.set_ylim(lo, hi)
        ax.set_xlabel(f"measured {name}")
        ax.set_ylabel(f"model {name}")
        ax.set_title(name + " (dashed: factor 2)")
    axes[0].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def _readme(df: pd.DataFrame, args, total_s: float, note: str) -> str:
    ok = df[df.error == ""]
    worst = lambda c: float(ok[c].max()) if len(ok) else float("nan")  # noqa: E731
    jet = ok[(ok.fuel == "Jet A") & (ok["mode"] == "pilot_and_main")]
    jr = (jet.EI_NOx_model / jet.ei_nox_g_kg).median() if len(jet) else float("nan")
    verdict = "inside" if (len(jet) and 0.5 <= jr <= 2.0) else "OUTSIDE"
    return f"""# CRN Stage A forward run

{note}

- Cases run: {len(df)} ({len(df) - len(ok)} failed); S0 = {args.S0}, S1 = {args.S1}, q = {args.q}; workers = {args.workers}
- Total run time: {total_s:.1f} s ({total_s / 60:.1f} min); median wall-clock per case {ok.wall_clock_s.median():.1f} s
- Worst mass closure: sampling plane {worst('closure_mass_sampling_rel'):.2e}, per reactor {worst('closure_mass_reactor_worst_rel'):.2e}
- Worst element closure: C {worst('closure_element_C_rel'):.2e}, H {worst('closure_element_H_rel'):.2e}, O {worst('closure_element_O_rel'):.2e}, N {worst('closure_element_N_rel'):.2e}
- beta_model range (total): {ok.beta_model.min():.4f} to {ok.beta_model.max():.4f}; set 2: {ok.beta_model_set2.min():.4f} to {ok.beta_model_set2.max():.4f}
- T_film_probe range: {ok.T_film_probe.min():.0f} to {ok.T_film_probe.max():.0f} K; T_core_probe range: {ok.T_core_probe.min():.0f} to {ok.T_core_probe.max():.0f} K
- Enthalpy closure: not meaningful at q > 0 (walls remove heat); worst value recorded in column closure_enthalpy_rel = {worst('closure_enthalpy_rel'):.2e}; the q = 0 value is measured in a separate test
- Not converged: {int((ok.closure_converged < 0.5).sum())}

## Median ratio model / measured (EI on the carbon-balance basis)

{_ratio_table(ok)}

Jet A pilot-and-main NOx median ratio {jr:.3g}: {verdict} a factor 2.

Non-Jet-A fuels run with the Jet A mechanism (HyChem POSF10325) as a proxy until D7 is closed; UNMAPPED days likewise (flag column).
No parameter was fitted.
"""


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cases", required=True)
    ap.add_argument("--ftir-only", action="store_true")
    ap.add_argument("--cases-list", help="comma-separated case numbers to run")
    ap.add_argument("--fuel", help="restrict to one fuel label, e.g. 'Jet A'")
    ap.add_argument("--config", default=str(REPO / "configs" / "crn_stage_a.yaml"))
    ap.add_argument("--S0", type=float, default=0.2)
    ap.add_argument("--S1", type=float, default=0.0)
    ap.add_argument("--q", type=float, default=1.0)
    ap.add_argument("--L_e", type=float, default=None, help="film entrainment length [m] (two-stream model); default from config")
    ap.add_argument("--out", default=None)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--note", default="")
    args = ap.parse_args()

    df = pd.read_csv(args.cases)
    if args.ftir_only:
        df = df[df.has_ftir.astype(bool)]
    if args.cases_list:
        keep = {float(c) for c in args.cases_list.split(",")}
        df = df[df.case.astype(float).isin(keep)]
    if args.fuel:
        df = df[df.fuel == args.fuel]
    if args.limit:
        df = df.head(args.limit)
    head = _git("rev-parse", "--short", "HEAD")
    out_dir = Path(args.out) if args.out else REPO / "data" / "processed" / "crn_stage_a" / f"{date.today().isoformat()}_{head}"
    out_dir.mkdir(parents=True, exist_ok=True)

    params = {"S0": args.S0, "S1": args.S1, "q": args.q, "L_e": args.L_e}
    jobs = [(row._asdict() if hasattr(row, "_asdict") else dict(row), args.config, params) for _, row in df.iterrows()]
    t0 = time.perf_counter()
    with mp.get_context("spawn").Pool(args.workers, maxtasksperchild=1) as pool:
        rows = list(pool.imap(_worker, jobs, chunksize=1))
    total = time.perf_counter() - t0

    res = pd.DataFrame(rows)
    meas = df[["case", "ei_nox_g_kg", "ei_co_g_kg", "ei_uhc_g_kg", "co2_pct_wet", "co_ppm_wet", "nox_ppm_wet", "carbon_balance_pct"]].copy()
    res["case"] = res["case"].astype(float)
    meas["case"] = meas["case"].astype(float)
    res = res.merge(meas, on="case", how="left")
    res.to_csv(out_dir / "model_cases.csv", index=False)
    ok = res[res.error == ""] if "error" in res else res
    if len(ok):
        _plot(ok, out_dir / "model_vs_measured.png")
    cfg = load_network_config(Path(args.config))
    run = {
        "args": vars(args),
        "code_hash": head,
        "git_dirty": bool(_git("status", "--porcelain")),
        "config_hash_sha256": hashlib.sha256(Path(args.config).read_bytes()).hexdigest(),
        "cases_sha256": hashlib.sha256(Path(args.cases).read_bytes()).hexdigest(),
        "tags": dict(cfg.tags),
        "total_run_time_s": total,
        "n_cases": len(res),
        "n_failed": int(len(res) - len(ok)),
    }
    (out_dir / "run.json").write_text(json.dumps(run, indent=2, default=str), encoding="utf-8")
    if len(ok):
        (out_dir / "README.md").write_text(_readme(res, args, total, args.note), encoding="utf-8")
    print(f"wrote {out_dir} ({len(res)} cases, {total:.1f} s)")


if __name__ == "__main__":
    main()
