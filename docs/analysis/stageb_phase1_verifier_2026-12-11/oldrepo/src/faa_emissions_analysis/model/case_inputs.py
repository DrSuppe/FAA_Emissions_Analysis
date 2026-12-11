"""cases.csv row -> CaseInputs for the Stage A network (spec docs/specs/crn_stage_a.md, section 4)."""

from __future__ import annotations

import math
from functools import lru_cache
from typing import Mapping

import cantera as ct

from .network_config import resolve_mechanism
from .network_types import CaseInputs, CombustorNetworkConfig

DRY_AIR_X = {"O2": 0.2095, "N2": 0.7905}
INHG_TO_HPA = 33.863886666667
SECTIONS = ("pilot_primary", "pilot_secondary", "main")


@lru_cache(maxsize=None)
def stoich_far(mechanism: str, fuel_species: str) -> float:
    """Stoichiometric fuel/air MASS ratio of the mechanism's fuel species in dry air (0.2095 O2 / 0.7905 N2)."""
    gas = ct.Solution(resolve_mechanism(mechanism))
    gas.set_equivalence_ratio(1.0, fuel_species, DRY_AIR_X)
    y_f = gas.Y[gas.species_index(fuel_species)]
    return float(y_f / (1.0 - y_f))


def water_mole_fraction(tamb_k: float, relhum_pct: float, patm_inhg: float) -> float:
    """Ambient water-vapour mole fraction from the Magnus formula.

    es = 6.1094 hPa exp(17.625 T / (243.04 + T)), T in deg C (Alduchov & Eskridge 1996, J. Appl. Meteorol.
    35, 601-609; coefficients from recall, verify before the paper). x_w = RH es / p_atm.
    """
    if not (math.isfinite(tamb_k) and math.isfinite(relhum_pct) and math.isfinite(patm_inhg)):
        return 0.0
    t_c = tamb_k - 273.15
    es_hpa = 6.1094 * math.exp(17.625 * t_c / (243.04 + t_c))
    return (relhum_pct / 100.0) * es_hpa / (patm_inhg * INHG_TO_HPA)


def air_composition(x_water: float) -> dict[str, float]:
    return {"O2": (1.0 - x_water) * DRY_AIR_X["O2"], "N2": (1.0 - x_water) * DRY_AIR_X["N2"], "H2O": x_water}


def section_air_flows(cfg: CombustorNetworkConfig, mdot_air: float, fuel: Mapping[str, float]) -> dict[str, float]:
    """Air mass flow per section. Pilot sections with air_fraction None share a_pilot in proportion to fuel (D19)."""
    pilot_air = cfg.a_pilot * mdot_air
    f_pilot = fuel["pilot_primary"] + fuel["pilot_secondary"]
    out: dict[str, float] = {}
    for s in cfg.sections:
        if s.air_fraction is not None:
            out[s.name] = s.air_fraction * mdot_air
        elif f_pilot > 0.0:
            out[s.name] = pilot_air * fuel[s.name] / f_pilot
        else:
            out[s.name] = pilot_air / 2.0
    return out


def build_case_inputs(row: Mapping[str, object], cfg: CombustorNetworkConfig, tol: float = 1e-6) -> CaseInputs:
    """Build CaseInputs from one cases.csv row (mapping of column -> value); asserts a_pilot against the sheet."""

    def f(key: str) -> float:
        return float(row[key])  # type: ignore[arg-type]

    far = stoich_far(cfg.mechanism, cfg.fuel_species)
    phi_p_sheet, phi_m_sheet = f("phi_pilot"), f("phi_main")
    split, phi_t = f("pilot_fuel_split"), f("phi_total")
    if math.isfinite(phi_p_sheet) and phi_p_sheet > 0 and math.isfinite(split) and math.isfinite(phi_t):
        a_sheet = (split / 100.0) * phi_t / phi_p_sheet
        if abs(a_sheet - cfg.a_pilot) > tol:
            raise ValueError(f"case {row['case']}: a_pilot {cfg.a_pilot} disagrees with sheet-implied {a_sheet}")

    fuel = {
        "pilot_primary": f("mdot_fuel_pilot_primary_kg_s"),
        "pilot_secondary": f("mdot_fuel_pilot_secondary_kg_s"),
        "main": f("mdot_fuel_main_kg_s"),
    }
    mdot_air = f("mdot_air_kg_s")
    air = section_air_flows(cfg, mdot_air, fuel)
    phi = {k: (fuel[k] / air[k]) / far if air[k] > 0 else 0.0 for k in SECTIONS}
    flags: list[str] = []
    fuel_name = str(row.get("fuel", ""))
    if fuel_name == "UNMAPPED":
        flags.append("fuel_unmapped_jet_a_mechanism")
    elif fuel_name != "Jet A":
        flags.append("fuel_proxy_jet_a_mechanism")
    x_w = water_mole_fraction(f("tamb_k"), f("relhum_pct"), f("patm_inhg"))
    return CaseInputs(
        case=str(row["case"]),
        test_date=str(row.get("test_date", "")),
        fuel=fuel_name,
        config=str(row.get("config", "")),
        p4_pa=f("p4_pa"),
        t3_k=f("t3_k"),
        mdot_air_kg_s=mdot_air,
        mdot_fuel_main_kg_s=fuel["main"],
        mdot_fuel_pilot_primary_kg_s=fuel["pilot_primary"],
        mdot_fuel_pilot_secondary_kg_s=fuel["pilot_secondary"],
        t_fuel_main_k=f("t_fuel_main_k"),
        t_fuel_pilot_primary_k=f("t_fuel_pilot_primary_k"),
        t_fuel_pilot_secondary_k=f("t_fuel_pilot_secondary_k"),
        mdot_film_kg_s=f("mdot_film_kg_s"),
        mdot_film_down_kg_s=f("mdot_film_down_kg_s"),
        t_film_k=f("combustor_film_manifold_temperature_k"),
        t_film_down_k=f("downstream_film_manifold_temperature_k"),
        tamb_k=f("tamb_k"),
        relhum_pct=f("relhum_pct"),
        patm_inhg=f("patm_inhg"),
        x_water=x_w,
        mode="pilot_only" if fuel["main"] == 0.0 else "pilot_and_main",
        far_stoich=far,
        phi=phi,
        sheet_phi_pilot=phi_p_sheet,
        sheet_phi_main=phi_m_sheet,
        flags=tuple(flags),
    )
