"""YAML <-> CombustorNetworkConfig for the Stage A reactor network (spec docs/specs/crn_stage_a.md, 6.1)."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Mapping

import yaml

from faa_emissions_analysis._yaml import load_yaml

from .network_types import (
    CombustorGeometry,
    CombustorNetworkConfig,
    FilmStreamConfig,
    NetworkDefaults,
    PfrSegmentConfig,
    SectionConfig,
)

REPO_ROOT = Path(__file__).resolve().parents[3]


def resolve_mechanism(path: str) -> str:
    """Mechanism path relative to the repo root unless absolute (or a Cantera-bundled name)."""
    p = Path(path)
    if p.is_absolute():
        return str(p)
    cand = REPO_ROOT / p
    return str(cand) if cand.exists() else path


QUADRATURE_DEFAULT = {"scheme": "gauss_hermite", "n_burning": 5, "phi_ext_tol": 1.0e-4, "passes": 2, "sections": ("main",)}
S_FLOOR_DEFAULT = {"kind": "hard", "eps": 0.01}
STOICH_MAIN_DEFAULT = {"enabled": False, "phi_d": 1.0, "t_ref_k": 366.0, "eps_k": 5.0}
_SECTION_NAMES = ("main", "pilot_primary", "pilot_secondary")


def _parse_quadrature(q: Mapping[str, Any] | None) -> dict[str, Any]:
    """defaults.quadrature (spec crn_stage_b.md 5); absent = legacy Gauss-Hermite on every section."""
    raw = {**QUADRATURE_DEFAULT, **(q or {})}
    out = {
        "scheme": str(raw["scheme"]),
        "n_burning": int(raw["n_burning"]),
        "phi_ext_tol": float(raw["phi_ext_tol"]),
        "passes": int(raw["passes"]),
        "sections": tuple(str(x) for x in raw["sections"]),
    }
    if out["scheme"] not in ("gauss_hermite", "extinction_split"):
        raise ValueError(f"quadrature.scheme must be gauss_hermite or extinction_split, got {out['scheme']!r}")
    if out["n_burning"] < 1 or out["passes"] < 1 or out["phi_ext_tol"] <= 0.0:
        raise ValueError("quadrature: n_burning >= 1, passes >= 1, phi_ext_tol > 0")
    if not set(out["sections"]) <= set(_SECTION_NAMES):
        raise ValueError(f"quadrature.sections must be a subset of {_SECTION_NAMES}")
    return out


def _parse_s_floor(f: Mapping[str, Any] | None) -> dict[str, Any]:
    raw = {**S_FLOOR_DEFAULT, **(f or {})}
    out = {"kind": str(raw["kind"]), "eps": float(raw["eps"])}
    if out["kind"] not in ("hard", "softplus") or out["eps"] <= 0.0:
        raise ValueError("s_floor: kind hard | softplus, eps > 0")
    return out


def _choice(v: Any, key: str, allowed: tuple[str, ...]) -> str:
    if str(v) not in allowed:
        raise ValueError(f"{key}: one of {allowed}, got {v!r}")
    return str(v)


def _parse_stoich_main(m: Mapping[str, Any] | None) -> dict[str, Any]:
    """defaults.stoich_main (spec crn_stage_b.md 5); absent = E1 off."""
    raw = {**STOICH_MAIN_DEFAULT, **(m or {})}
    out = {"enabled": bool(raw["enabled"]), "phi_d": float(raw["phi_d"]), "t_ref_k": float(raw["t_ref_k"]), "eps_k": float(raw["eps_k"])}
    if out["phi_d"] <= 0.0 or out["eps_k"] <= 0.0:
        raise ValueError("stoich_main: phi_d > 0, eps_k > 0")
    return out


def parse_network_config(payload: Mapping[str, Any]) -> CombustorNetworkConfig:
    geo = payload["geometry"]
    segments = tuple(
        PfrSegmentConfig(
            name=str(s["name"]),
            x0_m=float(s["x0_m"]),
            x1_m=float(s["x1_m"]),
            volume_m3=float(s["volume_m3"]),
            wall_area_m2=float(s["wall_area_m2"]),
            wall_temperature_k=float(s["wall_temperature_k"]),
            n_cells=int(s.get("n_cells", 20)),
        )
        for s in geo["segments"]
    )
    geometry = CombustorGeometry(
        window_volume_m3=float(geo["window_volume_m3"]),
        window_wall_area_m2=float(geo["window_wall_area_m2"]),
        window_wall_temperature_k=float(geo["window_wall_temperature_k"]),
        x_probe_m=float(geo["x_probe_m"]),
        segments=segments,
    )
    d = payload["defaults"]
    defaults = NetworkDefaults(
        flame_zone_split={k: float(v) for k, v in d["flame_zone_split"].items()},
        recirculation_fraction={k: float(v) for k, v in d["recirculation_fraction"].items()},
        l_mix_m=float(d.get("l_mix_m", 0.05)),
        h_ref_w_m2_k=float(d.get("h_ref_w_m2_k", 100.0)),
        t_ref_k=float(d.get("t_ref_k", 366.0)),
        recycle=str(d.get("recycle", "split")),
        recirculation_split={
            mode: {"r_p": float(v["r_p"]), "r_m": float(v["r_m"]), "r_back_main": float(v.get("r_back_main", 0.5))}
            for mode, v in (
                d.get("recirculation_split")
                or {m: {"r_p": 0.5, "r_m": 0.05, "r_back_main": 0.5} for m in ("pilot_and_main", "pilot_only")}
            ).items()
        },
        flame_zone_fraction_of_window=float(d.get("flame_zone_fraction_of_window", 0.4)),
        film_model=str(d.get("film_model", "two_stream")),
        l_e_m=float(d.get("l_e_m", 0.5)),
        solver_rtol=float((payload.get("solver") or {}).get("rtol", 1.0e-9)),
        solver_atol=float((payload.get("solver") or {}).get("atol", 1.0e-15)),
        quadrature=_parse_quadrature(d.get("quadrature")),
        s_floor=_parse_s_floor(d.get("s_floor")),
        stoich_main=_parse_stoich_main(d.get("stoich_main")),
        e1_shape=_choice(d.get("e1_shape", "linear"), "e1_shape", ("linear", "saturating")),
        pilot_unmixedness=_choice(d.get("pilot_unmixedness", "shared"), "pilot_unmixedness", ("shared", "separate")),
    )
    sections = tuple(
        SectionConfig(
            name=str(s["name"]),
            air_fraction=None if s.get("air_fraction") is None else float(s["air_fraction"]),
            n_bins=int(s.get("n_bins", 3)),
        )
        for s in payload["sections"]
    )
    films = tuple(
        FilmStreamConfig(name=str(f["name"]), x_slot_m=float(f["x_slot_m"]), segments=tuple(f["segments"]))
        for f in payload["films"]
    )
    return CombustorNetworkConfig(
        mechanism=str(payload["mechanism"]),
        fuel_species=str(payload["fuel_species"]),
        a_pilot=float(payload["a_pilot"]),
        sections=sections,
        films=films,
        geometry=geometry,
        defaults=defaults,
        tags={str(k): str(v) for k, v in (payload.get("tags") or {}).items()},
    )


def load_network_config(path: Path) -> CombustorNetworkConfig:
    return parse_network_config(load_yaml(Path(path)))


def config_to_dict(cfg: CombustorNetworkConfig) -> dict[str, Any]:
    """Inverse of :func:`parse_network_config` (round trip, tags included)."""
    g = cfg.geometry
    solver = {} if (cfg.defaults.solver_rtol, cfg.defaults.solver_atol) == (1.0e-9, 1.0e-15) else {
        "solver": {"rtol": cfg.defaults.solver_rtol, "atol": cfg.defaults.solver_atol}
    }
    d_ = cfg.defaults
    stage_b = {}  # emitted only when non-default, so Stage A config dumps stay unchanged
    if dict(d_.quadrature) != QUADRATURE_DEFAULT:
        stage_b["quadrature"] = {**d_.quadrature, "sections": list(d_.quadrature["sections"])}
    if dict(d_.s_floor) != S_FLOOR_DEFAULT:
        stage_b["s_floor"] = dict(d_.s_floor)
    if dict(d_.stoich_main) != STOICH_MAIN_DEFAULT:
        stage_b["stoich_main"] = dict(d_.stoich_main)
    if d_.e1_shape != "linear":
        stage_b["e1_shape"] = d_.e1_shape
    if d_.pilot_unmixedness != "shared":
        stage_b["pilot_unmixedness"] = d_.pilot_unmixedness
    return {
        **solver,
        "mechanism": cfg.mechanism,
        "fuel_species": cfg.fuel_species,
        "a_pilot": cfg.a_pilot,
        "sections": [{"name": s.name, "air_fraction": s.air_fraction, "n_bins": s.n_bins} for s in cfg.sections],
        "geometry": {
            "window_volume_m3": g.window_volume_m3,
            "window_wall_area_m2": g.window_wall_area_m2,
            "window_wall_temperature_k": g.window_wall_temperature_k,
            "x_probe_m": g.x_probe_m,
            "segments": [
                {
                    "name": s.name,
                    "x0_m": s.x0_m,
                    "x1_m": s.x1_m,
                    "volume_m3": s.volume_m3,
                    "wall_area_m2": s.wall_area_m2,
                    "wall_temperature_k": s.wall_temperature_k,
                    "n_cells": s.n_cells,
                }
                for s in g.segments
            ],
        },
        "films": [{"name": f.name, "x_slot_m": f.x_slot_m, "segments": list(f.segments)} for f in cfg.films],
        "defaults": {
            "flame_zone_split": dict(cfg.defaults.flame_zone_split),
            "recirculation_fraction": dict(cfg.defaults.recirculation_fraction),
            "l_mix_m": cfg.defaults.l_mix_m,
            "h_ref_w_m2_k": cfg.defaults.h_ref_w_m2_k,
            "t_ref_k": cfg.defaults.t_ref_k,
            "recycle": cfg.defaults.recycle,
            "recirculation_split": {k: dict(v) for k, v in cfg.defaults.recirculation_split.items()},
            "flame_zone_fraction_of_window": cfg.defaults.flame_zone_fraction_of_window,
            "film_model": cfg.defaults.film_model,
            "l_e_m": cfg.defaults.l_e_m,
            **stage_b,
        },
        "tags": dict(cfg.tags),
    }


def dump_network_config(cfg: CombustorNetworkConfig, path: Path) -> None:
    Path(path).write_text(yaml.safe_dump(config_to_dict(cfg), sort_keys=False), encoding="utf-8")
