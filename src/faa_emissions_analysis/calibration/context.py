"""Shared set-up for the calibration scripts: config, targets, sigma, sets, hashes and the run folder."""

from __future__ import annotations

import hashlib
import subprocess
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

from .fit import Box
from .params import ParamSet
from .targets import REPO, co_excluded_cases, load_cal_config, load_targets, make_sets, sigma_fit, sigma_ln, sigma_model_of


def git_head() -> str:
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=REPO, capture_output=True, text=True, check=True).stdout.strip()
    except Exception:  # noqa: BLE001
        return "nogit"


def sha256(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


@dataclass
class Context:
    cfg: dict
    targets: pd.DataFrame
    u3: dict
    sigma: dict
    sets: dict
    box: Box
    names: list
    out: Path
    cases: pd.DataFrame
    hashes: dict
    drops: dict = field(default_factory=dict)
    sigma_model: dict = field(default_factory=lambda: {"nox": 0.0, "co": 0.0})
    params: ParamSet | None = None  # free/fixed mapping; the runner is built with it
    sigma_fit: dict = field(default_factory=dict)  # weights used in residuals, clipping and J (spec 2b); ctx.sigma stays sigma_ln


def make_context(config_path: str | None = None, out: str | None = None) -> Context:
    cfg = load_cal_config(config_path)
    t, u3 = load_targets(cfg)
    ex = co_excluded_cases(t, cfg)
    if len(ex):
        t = t.assign(use_co=~t.case.isin(ex))  # kept as a column so every Objective built from ctx.targets honours it
    params = ParamSet.from_config(cfg)  # validates free / fixed (spec 4b)
    names = params.names
    box = Box(params.low, params.high)
    head = git_head()
    out_dir = Path(out) if out else REPO / cfg["out_root"] / f"{date.today().isoformat()}_{head}"
    out_dir.mkdir(parents=True, exist_ok=True)
    cases = pd.read_csv(REPO / cfg["cases"])
    hashes = {
        "code_hash": head,
        "calibration_yaml_sha256": sha256(Path(config_path) if config_path else REPO / "configs" / "calibration.yaml"),
        "network_config_sha256": sha256(REPO / cfg["network_config"]),
        "cases_sha256": sha256(REPO / cfg["cases"]),
        **{f"u3_{k}": v for k, v in u3.items()},
    }
    s_ln, s_model = sigma_ln(t, cfg["sigma_floor"]), sigma_model_of(cfg)
    return Context(cfg, t, u3, s_ln, make_sets(t, cfg), box, names, out_dir, cases, hashes, dict(t.attrs.get("drops", {})), s_model, params, sigma_fit(s_ln, s_model))
