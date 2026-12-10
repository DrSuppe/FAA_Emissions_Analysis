"""Free-parameter set v2 (spec calibration.md 4b): one mapping from theta to (FreeParameters values, config overrides).

`free` entries are {name, kind, low, high}; kind `free` = a network FreeParameters field (S0, S1, q, L_e), kind
`override` = a key of `apply_overrides`; kind absent = `free`, so configs written before 4b are unchanged. `fixed`
gives the value of every FreeParameters field that is not free. theta is the `free` list in order. The model runner,
and therefore Objective, the restart check, profiles, folds and the final run, all go through `split`.
"""

from __future__ import annotations

import dataclasses
from dataclasses import dataclass, field
from typing import Mapping, Sequence

from faa_emissions_analysis.model.network_types import FreeParameters

from .overrides import OVERRIDE_KEYS

FREE_FIELDS = tuple(f.name for f in dataclasses.fields(FreeParameters))  # S0, S1, q, L_e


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
        return cls(tuple({"name": n, "kind": "free", "low": float("nan"), "high": float("nan")} for n in FREE_FIELDS), {})

    def _validated(self) -> "ParamSet":
        names = [p["name"] for p in self.free]
        if len(set(names)) != len(names):
            raise ValueError(f"duplicate names in free: {names}")
        for p in self.free:
            if not p["low"] < p["high"]:
                raise ValueError(f"parameter {p['name']!r}: need low < high, got {p['low']} and {p['high']}")
            if p["kind"] not in ("free", "override"):
                raise ValueError(f"parameter {p['name']!r}: kind must be 'free' or 'override', got {p['kind']!r}")
            if p["kind"] == "free" and p["name"] not in FREE_FIELDS:
                raise ValueError(f"free parameter {p['name']!r} is not a FreeParameters field {FREE_FIELDS}; use kind: override for config overrides")
            if p["kind"] == "override" and p["name"] not in OVERRIDE_KEYS:
                raise ValueError(f"override parameter {p['name']!r} is not an accepted override key {sorted(OVERRIDE_KEYS)}")
        free_fields = {p["name"] for p in self.free if p["kind"] == "free"}
        for k in self.fixed:
            if k not in FREE_FIELDS:
                raise ValueError(f"fixed entry {k!r} is not a FreeParameters field {FREE_FIELDS}")
            if k in free_fields:
                raise ValueError(f"FreeParameters field {k!r} is both free and fixed")
        for f in FREE_FIELDS:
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
        """(FreeParameters values S0, S1, q, L_e; config overrides) for theta in `free` order."""
        if len(theta) != len(self.free):
            raise ValueError(f"theta has {len(theta)} values, the free set has {len(self.free)}: {self.names}")
        free4 = {k: float(v) for k, v in self.fixed.items()}
        ov: dict[str, float] = {}
        for p, v in zip(self.free, theta):
            (free4 if p["kind"] == "free" else ov)[p["name"]] = float(v)
        return {f: free4[f] for f in FREE_FIELDS}, ov

    def record(self) -> dict:
        """free and fixed as written to fit.json / final_run.json."""
        return {"free": [dict(p) for p in self.free], "fixed": dict(self.fixed)}
