"""Paper figures (spec docs/specs/figures.md section 5): each script runs into a temp dir and writes a PDF and a numbers CSV."""
from __future__ import annotations

import importlib
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "paper_figures"))
import _style as S  # noqa: E402

SCRIPTS = ["fig_matrix", "fig_ei_tfuel", "fig_ei_phi", "fig_crn", "fig_closure"]
NAMES = {"fig_matrix": "matrix", "fig_ei_tfuel": "ei_tfuel", "fig_ei_phi": "ei_phi", "fig_crn": "crn", "fig_closure": "closure"}


def _run_dir() -> Path:
    d = S.find_data_root() / "data/processed/emissions" / S.RUN
    if not (d / "emissions_cases.csv").exists():
        pytest.skip("U3 run folder not available in this checkout")
    return d


@pytest.mark.parametrize("mod", SCRIPTS)
def test_script_writes_pdf_and_numbers(mod, tmp_path):
    run = _run_dir()
    importlib.import_module(mod).main(["--emissions", str(run), "--out", str(tmp_path / "f"), "--numbers", str(tmp_path / "n")])
    assert (tmp_path / "f" / f"{NAMES[mod]}.pdf").stat().st_size > 1000
    assert (tmp_path / "f" / f"{NAMES[mod]}.png").exists()
    assert (tmp_path / "n" / f"{NAMES[mod]}_numbers.csv").exists()


def test_level_rule_on_synthetic_temperatures():
    temps = [300, 335, 336, 366, 380, 395, 396, 420, 450, 477, 478, 500, 507, 508, 560, 589, 600, 619, 620, float("nan")]
    assert len(temps) == 20
    expect = ["off_level", "off_level", "366", "366", "366", "366", "off_level", "off_level", "478", "478", "478", "478",
              "478", "off_level", "off_level", "589", "589", "589", "off_level", "off_level"]
    # boundaries: 366+-30 -> 336..396; 478+-30 -> 448..508; 589+-30 -> 559..619. Recompute expectations from the rule text.
    for t, e in zip(temps, expect):
        want = "off_level"
        if np.isfinite(t):
            c = min((366, 478, 589), key=lambda L: abs(t - L))
            want = str(c) if abs(t - c) <= 30 else "off_level"
        assert S.assign_level(t) == want, (t, e)
    assert S.assign_level(396) == "366" and S.assign_level(396.5) == "off_level"
    assert S.assign_level(float("nan")) == "off_level"


def test_level_rule_matches_calibration_targets_if_present():
    try:
        from faa_emissions_analysis.calibration import targets
    except ImportError:
        pytest.skip("calibration/targets.py not merged yet (U6)")
    fn = next((getattr(targets, n) for n in ("assign_level", "level_of", "level") if hasattr(targets, n)), None)
    if fn is None:
        pytest.skip("targets.py has no level function under a known name")
    for t in np.linspace(300, 640, 20):
        assert str(fn(t)).replace(".0", "") == S.assign_level(t)


def test_fuel_colour_map_is_shared():
    for mod in ["fig_matrix", "fig_ei_tfuel", "fig_ei_phi", "fig_closure"]:
        m = importlib.import_module(mod)
        assert m.S.FUEL_COLOURS is S.FUEL_COLOURS
    assert S.FUEL_COLOURS == {"Jet A": "#1f77b4", "HEFA": "#2ca02c", "GS190": "#d95f02"}


def test_model_meas_matches_holdout(tmp_path):
    import json

    import pandas as pd
    fm = importlib.import_module("fig_model_meas")
    cal = fm.default_calibration()
    if not (cal / "residuals_final.csv").exists():
        pytest.skip("calibration run folder not available in this checkout")
    fm.main(["--calibration", str(cal), "--out", str(tmp_path / "f"), "--numbers", str(tmp_path / "n")])
    assert (tmp_path / "f" / "model_meas.pdf").stat().st_size > 1000
    num = pd.read_csv(tmp_path / "n" / "model_meas_numbers.csv")
    ho = pd.read_csv(cal / "holdout.csv")
    ho = ho[ho.config == "all"].set_index("set")
    sig = json.loads((cal / "fit.json").read_text())["sigma_ln"]
    assert set(num.sigma_ln) == {sig["nox"], sig["co"]}
    for _, r in num.iterrows():
        h = ho.loc[r["set"]]
        assert r.n == h.n
        assert r.median_ratio == pytest.approx(h[f"median_ratio_{r.observable}"], rel=1e-4)
        assert r.frac_inside_2sigma == pytest.approx(h[f"frac_inside_{r.observable}"], abs=1e-5)
