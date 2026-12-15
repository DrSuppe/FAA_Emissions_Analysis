"""Free-parameter set v2 (spec calibration.md 4b): one mapping from theta to (FreeParameters values, config overrides).

`free` entries are {name, kind, low, high}; kind `free` = a network FreeParameters field (S0, S1, q, L_e), kind
`override` = a key of `apply_overrides`, kind `s_level` (Stage B, spec crn_stage_b.md 3) = S at a fuel-temperature level:
the pair S_366, S_589 maps to S0 = S_366, S1 = (S_589 - S_366) / (589 - 366) K, which is S(T_f) = S0 + S1 (T_f - 366 K)
of the network (t_ref_k = 366) evaluated at the two levels, so S_366 and S_589 are exactly the S of the CAL levels. One level may be free while the
other is a `fixed` entry (D33 = A: S_589 fixed at the Stage B theta*); the mapping then uses the fixed value for that level; kind absent = `free`, so configs written before 4b are unchanged. `fixed`
gives the value of every FreeParameters field that is not free. theta is the `free` list in order. The model runner,
and therefore Objective, the restart check, profiles, folds and the final run, all go through `split`.
"""

from __future__ import annotations

import dataclasses
from dataclasses import dataclass, field
from typing import Mapping, Sequence

from faa_emissions_analysis.model.network_types import FreeParameters

from .overrides import OVERRIDE_KEYS

FREE_FIELDS = tuple(f.name for f in dataclasses.fields(FreeParameters))  # S0, S1, q, L_e, kappa_d
OPTIONAL_FIELDS = {"kappa_d": 0.0, "f_max": 0.0, "tau_d": 100.0, "S_pilot": None}  # f_max, tau_d, S_pilot: D39 (spec 2.5, 2.6)  # E1 (spec crn_stage_b.md 2.4): may be absent from free and fixed, then held at its default (E1 off)
REQUIRED_FIELDS = tuple(f for f in FREE_FIELDS if f not in OPTIONAL_FIELDS)  # S0, S1, q, L_e: the legacy four
S_LEVEL_LOW_K, S_LEVEL_HIGH_K = 366.0, 589.0  # the two CAL fuel-temperature levels; S_366 = S at the network's t_ref_k
S_LEVEL_NAMES = ("S_366", "S_589")


def s_levels_to_s0_s1(s_366: float, s_589: float) -> tuple[float, float]:
    """(S0, S1) of the network's S law from the S values at the two levels (spec crn_stage_b.md 3)."""
    return float(s_366), float((s_589 - s_366) / (S_LEVEL_HIGH_K - S_LEVEL_LOW_K))


def s0_s1_to_s_levels(s0: float, s1: float) -> tuple[float, float]:
    """Inverse of `s_levels_to_s0_s1`: (S_366, S_589)."""
    return float(s0), float(s0 + s1 * (S_LEVEL_HIGH_K - S_LEVEL_LOW_K))


def one_fixed_level(free_levels: set, fixed: Mapping, name: str) -> bool:
    """True when `name` is the s_level held in `fixed` while the other level is the one free s_level (D33 = A)."""
    return name in S_LEVEL_NAMES and name not in free_levels and len(free_levels) == 1 and name in fixed


def check_switches(free_names: Sequence[str], defaults) -> None:
    """D39 guard: a free parameter whose network switch is off would be unidentified (zero Jacobian column); raise at config time.
    f_max/tau_d need e1_shape saturating, kappa_d needs linear, S_pilot needs pilot_unmixedness separate."""
    free = set(free_names)
    if defaults.e1_shape != "saturating" and free & {"f_max", "tau_d"}:
        raise ValueError(f"free {sorted(free & {'f_max', 'tau_d'})} need network e1_shape: saturating (got {defaults.e1_shape!r})")
    if defaults.e1_shape == "saturating" and "kappa_d" in free:
        raise ValueError("free kappa_d is unused under e1_shape: saturating; free f_max and tau_d instead")
    if defaults.pilot_unmixedness != "separate" and "S_pilot" in free:
        raise ValueError(f"free S_pilot needs network pilot_unmixedness: separate (got {defaults.pilot_unmixedness!r})")


@dataclass(frozen=True)
class ParamSet:
    free: tuple  # of {name, kind, low, high}, in theta order
    fixed: Mapping[str, float] = field(default_factory=dict)

    @classmethod
    def from_config(cls, cfg: Mapping) -> "ParamSet":
        entries = [{"name": p["name"], "kind": p.get("kind", "free"), "low": p["low"], "high": p["high"]} for p in cfg["free"]]
        fixed = dict(cfg.get("fixed") or {})
        for k, v in fixed.items():
            if v is None:
                raise ValueError(f"fixed entry {k!r} has no value (null): give the number to hold it at")
        return cls(tuple(entries), {k: float(v) for k, v in fixed.items()})._validated()

    @classmethod
    def legacy(cls) -> "ParamSet":
        """The four network parameters, all free, no ranges: what a runner built without a ParamSet maps theta through."""
        return cls(tuple({"name": n, "kind": "free", "low": float("nan"), "high": float("nan")} for n in REQUIRED_FIELDS), {})

    def _validated(self) -> "ParamSet":
        names = [p["name"] for p in self.free]
        if len(set(names)) != len(names):
            raise ValueError(f"duplicate names in free: {names}")
        for p in self.free:
            if not p["low"] < p["high"]:
                raise ValueError(f"parameter {p['name']!r}: need low < high, got {p['low']} and {p['high']}")
            if p["kind"] not in ("free", "override", "s_level"):
                raise ValueError(f"parameter {p['name']!r}: kind must be 'free', 'override' or 's_level', got {p['kind']!r}")
            if p["kind"] == "s_level" and p["name"] not in S_LEVEL_NAMES:
                raise ValueError(f"s_level parameter {p['name']!r} must be one of {S_LEVEL_NAMES}")
            if p["kind"] == "free" and p["name"] not in FREE_FIELDS:
                raise ValueError(f"free parameter {p['name']!r} is not a FreeParameters field {FREE_FIELDS}; use kind: override for config overrides")
            if p["kind"] == "override" and p["name"] not in OVERRIDE_KEYS:
                raise ValueError(f"override parameter {p['name']!r} is not an accepted override key {sorted(OVERRIDE_KEYS)}")
        free_fields = {p["name"] for p in self.free if p["kind"] == "free"}
        lv = {p["name"] for p in self.free if p["kind"] == "s_level"}
        if lv:
            one_fixed = len(lv) == 1 and (set(S_LEVEL_NAMES) - lv) <= set(self.fixed)  # D33 = A: one level free, the other held in `fixed`
            if lv != set(S_LEVEL_NAMES) and not one_fixed:
                raise ValueError(f"kind s_level needs both {S_LEVEL_NAMES} in the free list, got {sorted(lv)}")
            if free_fields & {"S0", "S1"}:
                raise ValueError("S_366/S_589 (s_level) and S0/S1 (free) cannot both be free")
            free_fields |= {"S0", "S1"}  # supplied by the level mapping
        for k in self.fixed:
            if k in S_LEVEL_NAMES and one_fixed_level(lv, self.fixed, k):
                continue
            if k not in FREE_FIELDS:
                raise ValueError(f"fixed entry {k!r} is not a FreeParameters field {FREE_FIELDS}")
            if k in free_fields:
                raise ValueError(f"FreeParameters field {k!r} is both free and fixed")
        for f in REQUIRED_FIELDS:
            if f not in free_fields and f not in self.fixed:
                raise ValueError(f"FreeParameters field {f!r} is neither free nor fixed: add it to `fixed` in the calibration config")
        return self

    @property
    def names(self) -> list[str]:
        return [p["name"] for p in self.free]

    @property
    def low(self) -> list[float]:
        return [p["low"] for p in self.free]

    @property
    def high(self) -> list[float]:
        return [p["high"] for p in self.free]

    def split(self, theta: Sequence[float]) -> tuple[dict[str, float], dict[str, float]]:
        """(FreeParameters values S0, S1, q, L_e, kappa_d; config overrides) for theta in `free` order."""
        if len(theta) != len(self.free):
            raise ValueError(f"theta has {len(theta)} values, the free set has {len(self.free)}: {self.names}")
        free4 = {k: float(v) for k, v in self.fixed.items()}
        ov: dict[str, float] = {}
        lev: dict[str, float] = {}
        for p, v in zip(self.free, theta):
            {"free": free4, "override": ov, "s_level": lev}[p["kind"]][p["name"]] = float(v)
        if lev:
            for n in S_LEVEL_NAMES:  # the other level may sit in `fixed` (one s_level free, D33 = A)
                if n not in lev:
                    lev[n] = free4[n]
            free4["S0"], free4["S1"] = s_levels_to_s0_s1(lev["S_366"], lev["S_589"])
        return {f: free4[f] for f in FREE_FIELDS if f in free4 or f not in OPTIONAL_FIELDS}, ov  # optional fields (kappa_d) only when given: FreeParameters defaults them

    def record(self) -> dict:
        """free and fixed as written to fit.json / final_run.json."""
        return {"free": [dict(p) for p in self.free], "fixed": dict(self.fixed)}
