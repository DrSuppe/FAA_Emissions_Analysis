"""U6 pre-tasks (spec crn 14.4.4, 14.4.5): zero-flow pilot section guard and the silenced initial-guess equilibrate."""

from __future__ import annotations

import dataclasses

import numpy as np
import pytest

pytest.importorskip("cantera")

from faa_emissions_analysis.model.case_inputs import build_case_inputs  # noqa: E402
from faa_emissions_analysis.model.network import _equilibrate_hp, get_gas, run_case, solve_mass_flows  # noqa: E402
from faa_emissions_analysis.model.network_config import load_network_config  # noqa: E402

from test_network import CONFIG, row, with_cells  # noqa: E402


@pytest.fixture(scope="module")
def cfg_small():
    return with_cells(load_network_config(CONFIG), 2)


def test_zero_pilot_secondary_fuel_gets_no_bank_and_runs(cfg_small):
    """A pilot section with no fresh flow gets no recycle and no bank (cases 535, 540, 617)."""
    ci = build_case_inputs(row(mdot_fuel_pilot_secondary_kg_s=0.0), cfg_small)
    f = solve_mass_flows(ci, cfg_small)
    assert "pilot_secondary" not in f["sections"] and {"pilot_primary", "main"} <= set(f["sections"])
    rec = sum(b["rec_in"] for s in f["sections"].values() for b in s["bins"])
    assert rec == pytest.approx(f["m_R"], rel=1e-13)
    res = run_case(ci, cfg_small)
    assert res.closure["converged"] == 1.0 and res.closure["mass_sampling_rel"] < 1e-10


def test_equilibrate_hp_helper_matches_plain_call(cfg_small):
    """The warning-silenced initial-guess call leaves the equilibrium state unchanged."""
    g1, g2 = get_gas(cfg_small.mechanism, "a"), get_gas(cfg_small.mechanism, "b")
    for g in (g1, g2):
        g.TPX = 900.0, 1.0e6, {"O2": 0.2, "N2": 0.75, cfg_small.fuel_species: 0.02}
    import warnings

    with warnings.catch_warnings():
        warnings.simplefilter("error")  # any warning escaping the helper fails the test
        _equilibrate_hp(g1)
    g2.equilibrate("HP")
    assert g1.T == pytest.approx(g2.T, rel=1e-12) and g1.T > 2000.0
    np.testing.assert_allclose(g1.Y, g2.Y, atol=1e-12)
