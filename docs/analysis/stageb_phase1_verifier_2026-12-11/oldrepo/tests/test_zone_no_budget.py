"""Synthetic two-element check of the zone NO budget arithmetic (T84); no Cantera."""
import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd

spec = importlib.util.spec_from_file_location("zone_no_budget", Path(__file__).resolve().parents[1] / "scripts" / "zone_no_budget.py")
znb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(znb)


def test_budget_and_shares():
    # PP makes 3 of the 4 units; the chain element takes them in and adds 1; the exit row carries 4
    el = pd.DataFrame([
        dict(zone="PP", NO_in_kg_s=0.0, NO_out_kg_s=3.0, NOeq_out_kg_s=6.0, X_NO=1e-5, X_NO_eq=4e-5, T_K=1800.0),
        dict(zone="chain", NO_in_kg_s=3.0, NO_out_kg_s=4.0, NOeq_out_kg_s=8.0, X_NO=2e-5, X_NO_eq=4e-5, T_K=1700.0),
        dict(zone="exit", NO_in_kg_s=4.0, NO_out_kg_s=4.0, NOeq_out_kg_s=8.0, X_NO=2e-5, X_NO_eq=5e-5, T_K=1650.0),
    ])
    b = znb.add_budget(el)
    assert np.allclose(b.NO_formed_kg_s, [3.0, 1.0, 0.0])
    assert np.allclose(b.NO_over_NOeq, [0.25, 0.5, 0.4])
    s = znb.case_summary(b, no_exit_kg_s=4.0)
    assert np.isclose(s["share_PP"], 0.75) and np.isclose(s["share_chain"], 0.25)
    assert np.isclose(s["share_sum"], 1.0)
    assert np.isclose(s["NO_over_NOeq_pilot"], 0.5) and np.isclose(s["NO_over_NOeq_exit"], 0.4) and s["T_exit_K"] == 1650.0
