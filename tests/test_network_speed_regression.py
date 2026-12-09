"""T61 regression: the reused-reactor refactor of the two-stream march must not change any number.

Frozen reference = the output of the pre-refactor code (commit before T61) for ONE case (case 50, Jet A,
pilot_and_main, the cheapest of the Morris subset) with S0 0.353, S1 -0.002, q 2.289, L_e 0.524, the shipped
configs/crn_stage_a.yaml and 10 cells per segment, in a fresh process (10 significant figures; the
before/after comparison over all 20 subset cases is in docs/specs/crn_stage_a.md, section 15).
Needs data/processed/cases.csv (git-ignored); skipped when it is absent.
"""

from __future__ import annotations

import dataclasses
import time
from pathlib import Path

import pandas as pd
import pytest

pytest.importorskip("cantera")

from faa_emissions_analysis.model.case_inputs import build_case_inputs  # noqa: E402
from faa_emissions_analysis.model.network import run_case  # noqa: E402
from faa_emissions_analysis.model.network_config import load_network_config  # noqa: E402
from faa_emissions_analysis.model.network_types import FreeParameters  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "data" / "processed" / "cases.csv"

REFERENCE = {  # from t61_before.csv, 10 significant figures
    "EI_NOx": 19.89567998,
    "EI_CO": 2.606641386,
    "T_sample_k": 1424.166206,
    "X_CO": 5.453027543e-05,
    "X_NO": 0.0002348160485,
    "T_F1_01_F": 1070.8978,  # film cell right after the W -> F1 wall-temperature change (pins the Wall reset)
}


@pytest.mark.skipif(not CASES.exists(), reason="data/processed/cases.csv not available")
def test_two_stream_reuse_reproduces_frozen_reference():
    cfg = load_network_config(ROOT / "configs" / "crn_stage_a.yaml")
    segs = tuple(dataclasses.replace(s, n_cells=10) for s in cfg.geometry.segments)
    cfg = dataclasses.replace(cfg, geometry=dataclasses.replace(cfg.geometry, segments=segs))
    cases = pd.read_csv(CASES)
    row = cases[cases.case.astype(float) == 50.0].iloc[0].to_dict()
    ci = build_case_inputs(row, cfg)
    t0 = time.process_time()
    res = run_case(ci, cfg, FreeParameters(S0=0.353, S1=-0.002, q=2.289, L_e=0.524))
    dt = time.process_time() - t0
    assert dt < 60.0, f"one case took {dt:.1f} s CPU"  # ~11 s CPU after T61 (21 s before)
    got = {
        "EI_NOx": res.ei["EI_NOx"],
        "EI_CO": res.ei["EI_CO"],
        "T_sample_k": res.sampling_plane.T_k,
        "X_CO": res.sampling_plane.X["CO"],
        "X_NO": res.sampling_plane.X["NO"],
        "T_F1_01_F": next(s.T_k for s in res.states if s.name == "F1_01_F"),
    }
    for k, ref in REFERENCE.items():
        assert got[k] == pytest.approx(ref, rel=1e-8), k
