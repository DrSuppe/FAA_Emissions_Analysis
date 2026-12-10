"""Morris inputs, screening subset, model runner and observables (spec calibration.md 4-5).

Inputs are screened in the unit box [0, 1] (ParameterSpec low=0, high=1) and mapped to physical values here, so that
mu* is the mean absolute change of the observable per full input range and the ten inputs are directly comparable
(the reused `sensitivity/morris.py` divides by the physical step; with unit specs that division is by the unit step).
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path
from typing import Callable, Mapping, Sequence

import numpy as np
import pandas as pd

from faa_emissions_analysis.calibration.params import ParamSet
from faa_emissions_analysis.sensitivity.morris import morris_screening
from faa_emissions_analysis.sensitivity.types import MorrisConfig, ParameterSpec

REPO = Path(__file__).resolve().parents[3]
OBSERVABLES = ("nox_lnratio_median", "co_lnratio_median", "T_sample_median_k", "m3_ignition_fraction")
M3_IGNITED_K = 1200.0


def runner_module():
    """scripts/run_crn_cases.py as a module (it is a script, not a package)."""
    sp = str(REPO / "scripts")
    if sp not in sys.path:
        sys.path.insert(0, sp)
    return importlib.import_module("run_crn_cases")


class ModelRunner:
    """run_cases(theta, case_ids, n_cells) callable around run_crn_cases.run_many with a persistent worker pool."""

    def __init__(self, cases: pd.DataFrame, workers: int = 8, config_path: str | None = None,
                 stage: str | None = None, solver: Mapping[str, Mapping[str, float]] | None = None,
                 params: ParamSet | None = None):
        """stage in {"screening", "fit", "final"} selects solver[stage] = {rtol, atol} (configs/calibration.yaml `solver`,
        spec calibration.md 6); no stage or no block = the network defaults."""
        if params is None:  # no silent fall-back to the four network parameters (spec 4b); pass ParamSet.legacy() explicitly if that is meant
            raise ValueError("ModelRunner needs an explicit ParamSet (params=...)")
        self.params = params  # theta -> (FreeParameters, overrides): the one mapping (spec 4b)
        self.stage = stage
        self.tolerance = ({"stage": stage, "rtol": float(solver[stage]["rtol"]), "atol": float(solver[stage]["atol"])}
                          if stage and solver else None)
        self.m = runner_module()
        self.cases, self.config_path = cases, config_path
        self.pool = self.m.make_pool(workers) if workers > 1 else None
        self.workers = workers

    def effective_overrides(self, overrides: Mapping[str, float] | None = None) -> dict[str, float]:
        """The config overrides handed to the network: the caller's plus this stage's bank-solve tolerances."""
        ov = dict(overrides or {})
        if self.tolerance:
            ov["solver_rtol"], ov["solver_atol"] = self.tolerance["rtol"], self.tolerance["atol"]
        return ov

    def run(self, theta: Sequence[float], case_ids: Sequence[float], n_cells: int, overrides: Mapping[str, float] | None = None) -> pd.DataFrame:
        """theta in the order of `self.params.free`; the ParamSet splits it into FreeParameters and overrides (spec 4b)."""
        free4, ov = self.params.split(theta)
        ov = {**ov, **(overrides or {})}
        return self.m.run_many(case_ids, free4, self.effective_overrides(ov), n_cells, self.workers, cases=self.cases, config_path=self.config_path, pool=self.pool)

    def __call__(self, theta, case_ids, n_cells):
        return self.run(theta, case_ids, n_cells)

    def close(self) -> None:
        if self.pool is not None:
            self.pool.close()
            self.pool.join()


def input_specs(cfg: Mapping) -> list[ParameterSpec]:
    return [ParameterSpec(path=f"x.{i['name']}", low=0.0, high=1.0) for i in cfg["morris"]["inputs"]]


def unit_to_values(unit: Mapping[str, float], cfg: Mapping) -> tuple[dict[str, float], dict[str, float]]:
    """(free-parameter values by name, config overrides by name) from unit-box coordinates keyed 'x.<name>'."""
    free, ov = {}, {}
    for i in cfg["morris"]["inputs"]:
        v = i["low"] + unit[f"x.{i['name']}"] * (i["high"] - i["low"])
        (free if i["kind"] == "free" else ov)[i["name"]] = float(v)
    return free, ov


def screening_subset(t: pd.DataFrame, n: Mapping[str, int]) -> pd.DataFrame:
    """12 Jet A pilot_and_main spread over phi, 4 HEFA pilot_and_main spread over phi, 4 Jet A pilot_only spread over
    (config, phi): evenly spaced ranks of the sorted candidates (deterministic)."""
    def pick(g: pd.DataFrame, k: int, by: list[str]) -> pd.DataFrame:
        g = g.sort_values(by + ["case"]).reset_index(drop=True)
        return g.iloc[np.unique(np.round(np.linspace(0, len(g) - 1, k)).astype(int))]

    pm = t["mode"] == "pilot_and_main"
    return pd.concat([
        pick(t[(t.fuel == "Jet A") & pm], n["jet_a_pm"], ["phi_metered"]),
        pick(t[(t.fuel == "HEFA") & pm], n["hefa_pm"], ["phi_metered"]),
        pick(t[(t.fuel == "Jet A") & ~pm], n["jet_a_po"], ["config", "phi_metered"]),
    ]).reset_index(drop=True)


def observables(model: pd.DataFrame, subset: pd.DataFrame) -> dict[tuple[str, str], float]:
    """{(observable, config group): value}; group 'all' plus one per rig config in the subset (config is carried in
    every table). Failed cases are dropped from the medians."""
    m = model.merge(subset[["case", "ei_nox_meas", "ei_co_meas", "config"]].rename(columns={"config": "cfg_t"}), on="case")
    ok = m[m.error.fillna("") == ""] if "error" in m else m
    out: dict[tuple[str, str], float] = {}
    groups = [("all", ok)] + [(str(int(c)) if float(c).is_integer() else str(c), ok[ok.cfg_t == c]) for c in sorted(subset.config.unique())]
    for name, g in groups:
        if len(g) == 0:
            vals = [np.nan] * 4
        else:
            pmg = g[g["mode"] == "pilot_and_main"]
            vals = [
                float(np.median(np.log(g.EI_NOx_model / g.ei_nox_meas))), float(np.median(np.log(g.EI_CO_model / g.ei_co_meas))),
                float(np.median(g.T_sample_k)), float((pmg.T_M3 > M3_IGNITED_K).mean()) if len(pmg) else np.nan,
            ]
        for o, v in zip(OBSERVABLES, vals):
            out[(o, name)] = v
    return out


def group_names(subset: pd.DataFrame) -> list[str]:
    return ["all"] + [str(int(c)) if float(c).is_integer() else str(c) for c in sorted(subset.config.unique())]


def run_morris(model_fn: Callable[[dict[str, float]], np.ndarray], cfg: Mapping, groups: Sequence[str]) -> pd.DataFrame:
    """Morris on the unit-box inputs; `model_fn` receives {'x.<name>': unit value} and returns len(OBSERVABLES) x
    len(groups) outputs (observable-major). Returns morris.csv: input, observable, config, mu_star, sigma, mu, rank."""
    mc = cfg["morris"]
    raw = morris_screening(model_fn, input_specs(cfg), MorrisConfig(n_trajectories=mc["trajectories"], n_levels=mc["levels"], random_seed=mc["seed"]), progress=False)
    return tidy_morris(raw, [i["name"] for i in mc["inputs"]], groups)


def tidy_morris(raw: pd.DataFrame, names: Sequence[str], groups: Sequence[str]) -> pd.DataFrame:
    ng = len(groups)
    df = raw.copy()
    df["input"] = df.parameter.str.replace("x.", "", n=1, regex=False)
    df["observable"] = [OBSERVABLES[i // ng] for i in df.output_index]
    df["config"] = [groups[i % ng] for i in df.output_index]
    df["rank"] = df.groupby(["observable", "config"]).mu_star.rank(ascending=False, method="min", na_option="bottom").astype(int)
    df = df.sort_values(["observable", "config", "rank"])
    return df[["input", "observable", "config", "mu_star", "sigma", "mu", "rank"]].reset_index(drop=True)
