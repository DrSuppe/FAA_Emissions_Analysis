from __future__ import annotations

from pathlib import Path

import pandas as pd

from faa_emissions_analysis.ingestion import SourceConfig, align_station_and_ftir, load_source_frame


def test_load_source_frame_csv(tmp_path: Path) -> None:
    src = tmp_path / "station.csv"
    pd.DataFrame(
        {
            "timestamp": ["2026-01-01T00:00:00", "2026-01-01T00:00:01"],
            "loc": ["A", "A"],
            "distance": [0.5, 0.5],
            "T": [900.0, 905.0],
            "P": [200000.0, 199500.0],
            "mdot": [0.10, 0.11],
            "CO2_raw": [0.07, 0.071],
        }
    ).to_csv(src, index=False)

    cfg = SourceConfig(
        path=src,
        time_column="timestamp",
        column_map={
            "location": "loc",
            "distance_m": "distance",
            "temperature_k": "T",
            "pressure_pa": "P",
            "mass_flow_kg_s": "mdot",
        },
        species_map={"CO2": "CO2_raw"},
        dataset_label="station",
    )
    out = load_source_frame(cfg)
    assert {"timestamp", "time_s", "temperature_k", "CO2"}.issubset(out.columns)
    assert out["time_s"].iloc[0] == 0.0
    assert out["CO2"].iloc[1] > out["CO2"].iloc[0]


def test_align_station_and_ftir_nearest() -> None:
    station = pd.DataFrame({"time_s": [0.0, 1.0, 2.0], "temperature_k": [100.0, 200.0, 300.0]})
    ftir = pd.DataFrame({"time_s": [0.2, 1.6], "CO2": [0.1, 0.2]})

    aligned = align_station_and_ftir(station, ftir, tolerance_s=0.6)
    assert len(aligned) == 2
    assert aligned["temperature_k"].tolist() == [100.0, 300.0]


# ---- case table (scripts/build_cases.py, spec docs/specs/ingestion.md U1) ----
import sys  # noqa: E402

import pytest  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_cases as bc  # noqa: E402


def _synthetic_sheet(tmp_path: Path) -> tuple[Path, Path]:
    """5 Inputs rows (case 5 has no Results row); Results has a blank-Case# padding row and a sentinel; fuel sheet lists 2 days."""
    inp = pd.DataFrame({
        "Case #": [1, 2, 3, 4, 5], "Test Date": pd.to_datetime(["2025-11-12"] * 2 + ["2026-10-15"] * 2 + ["2022-01-14"]),
        "Test Name": ["A_Test001", "A_Test002", "B_Test001", "B_Test002", "C_Test001"],
        "Test Type": ["Emissions", "LII", "LII", "Emissions", "cold-flow"], "CONFIG": [8, 8, 8, 8, 2],
        "LF Filename": ["DataLog_a.tdms", "DataLog_a.tdms", "DataLog_b", "DataLog_c", ""],
        "FTIR PRN Filename": [20251112, 20251112, "x", "x", ""],
        "EmissionsIntervals": ["[100,130]", "[]", "[]", "[200,230]", "[]"], "CropIntervals [sec]": ["[]", "[]", "[]", "[]", "[]"],
        "Patm [inhg]": [30.0] * 5, "VN-EM Diameter [in]": [0.01] * 5})
    res = pd.DataFrame({
        "Case #": [1, 2, 3, 4, None], "Test Date": pd.to_datetime(["2025-11-12"] * 2 + ["2026-10-15"] * 2 + ["2022-01-14"]),
        "Test Name": ["A_Test001", "A_Test002", "B_Test001", "B_Test002", "pad"],
        "Inlet Air Temperature (T3.1) [degF]": [212.0, 212.0, 32.0, 32.0, None],
        "Inlet Air Pressure (P3.1) [psia]": [100.0, 100.0, 14.5, 14.5, None],
        "Main Air Mdot [lbm/s]": [1.0, 1.0, 2.0, -3e12, None], "Main Fuel Mdot [lbm/hr]": [3600.0, 0, 0, 0, None],
        "Average Fuel Temperature [degF]": [100.0, 100.0, 100.0, 100.0, None], "Overall Phi": [0.3, 0.3, 0.3, 0.3, None],
        "NOx EI [g/kg]": [10.0, None, None, 12.0, None]})
    sheet = tmp_path / "sheet.xlsx"
    with pd.ExcelWriter(sheet) as w:
        inp.to_excel(w, sheet_name="Inputs", index=False)
        res.to_excel(w, sheet_name="Results", index=False)
    meta = tmp_path / "meta.xlsx"
    pd.DataFrame({"TestDate": ["2025-11-12", "2026-10-15"], "Fuel": ["HEFA", None]}).to_excel(meta, sheet_name="TestDays", index=False)
    return sheet, meta


def test_build_cases_join_units_sentinel_fuel_schema(tmp_path: Path) -> None:
    bc.FUEL_OVERRIDE = Path("/nonexistent/fuel_days_override.csv")   # the user's per-day overrides are not part of this fixture
    sheet, meta = _synthetic_sheet(tmp_path)
    out = tmp_path / "out" / "cases.csv"
    assert bc.main(["--sheet", str(sheet), "--metadata", str(meta), "--out", str(out)]) == 0
    d = pd.read_csv(out).set_index("case")
    assert list(d.index) == [1, 2, 3, 4, 5]                                    # every Inputs case kept, padding row dropped
    assert d.loc[1, "t3_k"] == pytest.approx(373.15) and d.loc[3, "t3_k"] == pytest.approx(273.15)
    assert d.loc[1, "p3_pa"] == pytest.approx(100 * 6894.757293168)
    assert d.loc[1, "mdot_fuel_main_kg_s"] == pytest.approx(0.45359237)        # 3600 lbm/hr = 1 lbm/s
    assert pd.isna(d.loc[4, "mdot_air_kg_s"]) and pd.isna(d.loc[4, "mdot_air_lbm_s"])  # sentinel -> NaN, in both units
    assert pd.isna(d.loc[5, "t3_k"])                                           # case without a Results row
    assert d["has_ftir"].tolist() == [True, False, False, True, False] and d.loc[1, "basis"] == "wet"
    assert d.loc[1, "fuel"] == "HEFA" and d.loc[3, "fuel"] == "UNMAPPED" and d.loc[5, "fuel"] == "UNMAPPED"  # blank and absent
    assert d.loc[5, "test_type"] == "Cold-Flow" and d.loc[3, "is_lii_day"] and not d.loc[5, "is_lii_day"]
    assert d.loc[1, "ftir_prn_file"] == "20251112" and d.loc[1, "lf_file"] == "DataLog_a.tdms"
    assert bool(d.loc[1, "simultaneous_lii"]) and not bool(d.loc[4, "simultaneous_lii"])   # same log as an LII row / different log
    schema = (out.parent / "cases_schema.md").read_text(encoding="utf-8")
    assert "| `t3_k` | K |" in schema and "UNMAPPED fuel days (2): 2022-01-14, 2026-10-15" in schema and "## Assumptions" in schema
    bc.main(["--sheet", str(sheet), "--metadata", str(meta), "--out", str(tmp_path / "again.csv")])
    assert (tmp_path / "again.csv").read_bytes() == out.read_bytes()           # deterministic


def test_build_cases_without_metadata_marks_all_unmapped(tmp_path: Path) -> None:
    sheet, _ = _synthetic_sheet(tmp_path)
    df, _, log = bc.build(sheet, tmp_path / "missing.xlsx")
    assert set(df["fuel"]) == {"UNMAPPED"} and log["fuel_warning"]
