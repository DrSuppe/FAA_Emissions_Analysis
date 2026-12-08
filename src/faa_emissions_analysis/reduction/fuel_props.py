"""Fuel properties from configs/fuels.yaml (spec section 2; provisional until the certificates, D7)."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from faa_emissions_analysis._yaml import load_yaml

M_AIR, X_O2_AIR = 28.965, 0.2095


@dataclass(frozen=True)
class FuelProps:
    name: str
    hc: float
    mw: float
    c_atoms: float
    lhv_mj_kg: float
    lhv_source: str
    unmapped: bool
    source: str


def load_fuels(path: Path) -> dict:
    """Return the ``fuels`` mapping of the YAML plus the file's ``source`` line under key ``_source``."""
    d = load_yaml(path)
    out = dict(d["fuels"])
    out["_source"] = d.get("source", "")
    return out


def get_fuel(fuels: dict, name: str, sheet_lhv: float | None = None) -> FuelProps:
    """Properties of *name*; an unknown or UNMAPPED fuel gets its YAML values and ``unmapped=True``.

    LHV: the YAML value when present, else the case's sheet LHV (HEFA), else NaN.
    """
    unmapped = name not in fuels or name == "UNMAPPED"
    p = fuels["UNMAPPED"] if unmapped and "UNMAPPED" in fuels else fuels["Jet A"] if unmapped else fuels[name]
    lhv, src = p.get("lhv_mj_kg"), "yaml"
    if lhv is None:
        ok = sheet_lhv is not None and sheet_lhv == sheet_lhv
        lhv, src = (sheet_lhv, "sheet") if ok else (float("nan"), "none")
    return FuelProps(name, float(p["hc"]), float(p["mw"]), float(p["c_atoms"]), float(lhv), src, unmapped, fuels["_source"])


def far_stoich(hc: float, m_c: float = 12.0107, m_h: float = 1.00797) -> float:
    """Stoichiometric fuel-air mass ratio of CH_hc in dry air (O2 0.2095): (M_C + hc M_H) / ((1 + hc/4)/0.2095 M_air)."""
    return (m_c + hc * m_h) / ((1.0 + hc / 4.0) / X_O2_AIR * M_AIR)
