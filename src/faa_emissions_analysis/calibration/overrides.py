"""Apply flow-field / hardware overrides and the cell count to a network config (spec calibration.md section 4).

The network FreeParameters (S0, S1, q, L_e) are free or fixed per the config (params.py, spec 4b); a free-list entry of kind
override, and everything else the Morris screening varies, is a config override handled here. Keys of ``overrides``:

    r_p, r_m, r_back_main            recirculation split (both modes)
    flame_zone_fraction_of_window    fraction of the window section that is flame zone
    R_share                          share of the flame zone that is the recirculation PSR; PP, PS, M keep the
                                     default proportions among themselves (so PP <= M is preserved)
    t_wall_u                         one factor u in [0, 1] moving BOTH wall temperatures together:
                                     window wall 700 + 400 u K, metal segments 450 + 350 u K
    a_pilot                          pilot air share of the total air (spec calibration.md 5b); every section with
                                     an explicit air_fraction (main) gets 1 - a_pilot, pilot sections stay None
                                     (D19 fuel-proportional split), so the air still sums to 1
"""

from __future__ import annotations

import dataclasses
from typing import Mapping

WINDOW_WALL_K = (700.0, 1100.0)
METAL_WALL_K = (450.0, 800.0)
# keys a calibration `free` entry of kind override may name (solver_rtol/atol are added by the runner per stage)
OVERRIDE_KEYS = frozenset({"r_p", "r_m", "r_back_main", "flame_zone_fraction_of_window", "R_share", "t_wall_u", "a_pilot"})


def apply_overrides(cfg, overrides: Mapping[str, float] | None = None, n_cells: int | None = None):
    ov = dict(overrides or {})
    d = cfg.defaults
    geo = cfg.geometry
    kw: dict = {}
    split_keys = {k: ov.pop(k) for k in ("r_p", "r_m", "r_back_main") if k in ov}
    if split_keys:
        kw["recirculation_split"] = {m: {**sp, **split_keys} for m, sp in d.recirculation_split.items()}
    if "flame_zone_fraction_of_window" in ov:
        kw["flame_zone_fraction_of_window"] = float(ov.pop("flame_zone_fraction_of_window"))
    if "R_share" in ov:
        r = float(ov.pop("R_share"))
        s = dict(d.flame_zone_split)
        rest = s["PP"] + s["PS"] + s["M"]
        kw["flame_zone_split"] = {"R": r, **{k: (1.0 - r) * s[k] / rest for k in ("PP", "PS", "M")}}
    for k, f in (("solver_rtol", "solver_rtol"), ("solver_atol", "solver_atol")):  # T61: per-stage bank-solve tolerances
        if k in ov:
            kw[f] = float(ov.pop(k))
    if "t_wall_u" in ov:
        u = float(ov.pop("t_wall_u"))
        segs = tuple(
            dataclasses.replace(sg, wall_temperature_k=METAL_WALL_K[0] + u * (METAL_WALL_K[1] - METAL_WALL_K[0]))
            for sg in geo.segments
        )
        geo = dataclasses.replace(
            geo, segments=segs, window_wall_temperature_k=WINDOW_WALL_K[0] + u * (WINDOW_WALL_K[1] - WINDOW_WALL_K[0])
        )
    secs = None
    if "a_pilot" in ov:
        a = float(ov.pop("a_pilot"))
        secs = tuple(dataclasses.replace(sc, air_fraction=1.0 - a) if sc.air_fraction is not None else sc for sc in cfg.sections)
    if ov:
        raise KeyError(f"unknown override(s): {sorted(ov)}")
    if n_cells is not None:
        geo = dataclasses.replace(geo, segments=tuple(dataclasses.replace(sg, n_cells=int(n_cells)) for sg in geo.segments))
    new = dataclasses.replace(cfg, defaults=dataclasses.replace(d, **kw), geometry=geo)
    if secs is not None:
        new = dataclasses.replace(new, a_pilot=a, sections=secs)
    return new
