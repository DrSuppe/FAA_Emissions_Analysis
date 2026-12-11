"""Emissions reduction from the FTIR PRN files (spec: docs/specs/reduction.md, plan unit U3)."""

from faa_emissions_analysis.reduction.balances import (
    beta_n2,
    dry_basis,
    far_carbon_balance,
    phi_o2_balance,
)
from faa_emissions_analysis.reduction.emission_index import (
    EIResult,
    emission_index_cb,
    emission_index_metered,
    humid_ambient_h2o,
    uhc_fid_equivalent,
)
from faa_emissions_analysis.reduction.fuel_props import FuelProps, far_stoich, get_fuel, load_fuels
from faa_emissions_analysis.reduction.groups import assign_line_test_groups
from faa_emissions_analysis.reduction.prn import canonical_channel, load_prn, parse_prn
from faa_emissions_analysis.reduction.water import water_check
from faa_emissions_analysis.reduction.windows import window_stats

__all__ = [
    "EIResult",
    "FuelProps",
    "assign_line_test_groups",
    "beta_n2",
    "canonical_channel",
    "dry_basis",
    "emission_index_cb",
    "emission_index_metered",
    "far_carbon_balance",
    "far_stoich",
    "get_fuel",
    "humid_ambient_h2o",
    "load_fuels",
    "load_prn",
    "parse_prn",
    "phi_o2_balance",
    "uhc_fid_equivalent",
    "water_check",
    "window_stats",
]
