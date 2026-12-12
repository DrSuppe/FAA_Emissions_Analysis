"""Case overrides (configs/case_overrides.csv) and the fuel-temperature rule of scripts/build_cases.py."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

_spec = importlib.util.spec_from_file_location("build_cases", Path(__file__).resolve().parents[1] / "scripts" / "build_cases.py")
bc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bc)


def _table() -> pd.DataFrame:
    return pd.DataFrame({
        "case": [1, 2, 3, 4, 5], "has_ftir": [True, True, True, False, False],
        "t_fuel_avg_k": [400.0, np.nan, np.nan, np.nan, np.nan],
        "t_fuel_main_k": [390.0, 291.0, np.nan, 300.0, np.nan], "tamb_k": [290.0, 280.0, 285.0, 280.0, 280.0],
    })


def test_overrides_reader_and_apply(tmp_path: Path) -> None:
    f = tmp_path / "o.csv"
    f.write_text('case,field,value,source\n4,has_ftir,true,ruling A\n4,user_flag,"added by ruling, verify",ruling A\n')
    out = bc.apply_overrides(_table(), bc.read_overrides(f))
    assert bool(out.loc[out.case == 4, "has_ftir"].iloc[0]) is True
    assert out.loc[out.case == 4, "user_flag"].iloc[0] == "added by ruling, verify"
    assert (out.loc[out.case != 4, "user_flag"] == "").all()


def test_overrides_missing_file_is_empty(tmp_path: Path) -> None:
    assert bc.read_overrides(tmp_path / "none.csv").empty


@pytest.mark.parametrize("body,msg", [
    ("case,field,value,source\n4,mdot_air_kg_s,1,x\n", "not allowed"),
    ("case,field,value,source\n4,has_ftir,true,\n", "needs a source"),
    ("case,field,value\n4,has_ftir,true\n", "missing columns"),
])
def test_overrides_refused(tmp_path: Path, body: str, msg: str) -> None:
    f = tmp_path / "o.csv"
    f.write_text(body)
    with pytest.raises(ValueError, match=msg):
        bc.read_overrides(f)


def test_override_unknown_case_and_bad_bool(tmp_path: Path) -> None:
    f = tmp_path / "o.csv"
    f.write_text("case,field,value,source\n99,has_ftir,true,x\n")
    with pytest.raises(ValueError, match="no such case"):
        bc.apply_overrides(_table(), bc.read_overrides(f))
    f.write_text("case,field,value,source\n4,has_ftir,maybe,x\n")
    with pytest.raises(ValueError, match="not a boolean"):
        bc.apply_overrides(_table(), bc.read_overrides(f))


def test_fuel_temperature_rule() -> None:
    out = bc.fuel_temperature_rule(_table()).set_index("case")
    assert out.loc[1, "t_fuel_source"] == "measured" and out.loc[1, "t_fuel_avg_k"] == 400.0
    assert out.loc[2, "t_fuel_source"] == "main_line" and out.loc[2, "t_fuel_avg_k"] == 291.0   # main line wins over ambient
    assert out.loc[3, "t_fuel_source"] == "ambient" and out.loc[3, "t_fuel_avg_k"] == 285.0
    assert out.loc[4, "t_fuel_source"] == "" and np.isnan(out.loc[4, "t_fuel_avg_k"])            # non-FTIR rows untouched
    assert np.isnan(out.loc[5, "t_fuel_avg_k"])
