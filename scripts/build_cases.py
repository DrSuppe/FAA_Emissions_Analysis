"""Build the one-row-per-test-case table data/processed/cases.csv (+ cases_schema.md) from the campaign test summary.

Spec: docs/specs/ingestion.md (U1).  Run:  python3 scripts/build_cases.py [--sheet PATH] [--metadata PATH]
Optional second pass (U1b):  --tdms [--tdms-days 20261015 ...]  adds sample-line mean/std columns from the LF TDMS files.

READ-ONLY RULE: /Volumes/crank/data/FAA-HFC (raw campaign data) and the kaysert volume are only ever opened for reading
here. Every output goes to data/processed/ in this repo.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
MAIN_CHECKOUT = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
DEFAULT_SHEET = MAIN_CHECKOUT / "references/FAA_TestSummary.xlsx"
DEFAULT_METADATA = Path("/Volumes/kaysert/Projects/EMISSIONS/FAA/metadata/FAA_TestMetadata.xlsx")  # read-only
DEFAULT_TDMS_ROOT = Path("/Volumes/crank/data/FAA-HFC")                                           # read-only
DEFAULT_OUT = ROOT / "data/processed/cases.csv"
TDMS_CONFIG = ROOT / "configs/tdms_channels.yaml"
SENTINEL = -1e6                      # anything below is a logger sentinel (seen down to -8e12) -> NaN
PSI_TO_PA = 6894.757293168
LBM_TO_KG = 0.45359237

# Inputs header -> column name (all others are slugged automatically)
INPUT_COLS = {
    "Case #": "case", "Test Date": "test_date", "Test Name": "test_name", "Test Type": "test_type_raw", "CONFIG": "config",
    "LF Filename": "lf_file", "HF Filename": "hf_file", "LF ZeroData": "lf_zero_file", "HF ZeroData": "hf_zero_file",
    "FTIR PRN Filename": "ftir_prn_file", "FID CSV Filename": "fid_csv_file", "Patm [inhg]": "patm_inhg",
    "Tamb [degF]": "tamb_degf", "RelHum [%]": "relhum_pct", "Fuel LHV [MJ/kg]": "fuel_lhv_mj_kg", "Notes": "notes",
}
# Results header -> column name in the ORIGINAL unit (SI twin is derived from the suffix: degf->k, psia->pa, lbm_s|lbm_hr->kg_s)
RESULT_COLS = {
    "Inlet Air Temperature (T3.1) [degF]": "t3_degf", "Inlet Air Pressure (P3.1) [psia]": "p3_psia",
    "Chamber Pressure (P4.1) [psia]": "p4_psia", "dP/P [%]": "dp_over_p_pct",
    "Pilot Phi": "phi_pilot", "Main Phi": "phi_main", "Overall Phi": "phi_total",
    "Pilot Primary/Secondary Split [%]": "pilot_primary_secondary_split_pct", "Pilot/Total Split [%]": "pilot_fuel_split",
    "Main Air Mdot [lbm/s]": "mdot_air_lbm_s", "Adiabatic Flame Temperature (T4.0) [degF]": "t4_adiabatic_degf",
    "Combustor Film Cooling Mdot [lbm/s]": "mdot_film_lbm_s", "Downstream Film Cooling Mdot [lbm/s]": "mdot_film_down_lbm_s",
    "Main Fuel Mdot [lbm/hr]": "mdot_fuel_main_lbm_hr", "Pilot Primary Fuel Mdot [lbm/hr]": "mdot_fuel_pilot_primary_lbm_hr",
    "Pilot Secondary Fuel Mdot [lbm/hr]": "mdot_fuel_pilot_secondary_lbm_hr",
    "Main Fuel Temperature [degF]": "t_fuel_main_degf", "Pilot Primary Fuel Temperature [degF]": "t_fuel_pilot_primary_degf",
    "Pilot Secondary Fuel Temperature [degF]": "t_fuel_pilot_secondary_degf", "Average Fuel Temperature [degF]": "t_fuel_avg_degf",
    # emissions block, WET basis (FTIR hot undried), as reduced in the sheet
    "Combustion Efficiency [%]": "eta_b_pct",
    "CO2 % (wet)": "co2_pct_wet", "CO2 % (wet) std. dev.": "co2_pct_wet_std",
    "O2 % (wet)": "o2_pct_wet", "O2 % (wet) std. dev.": "o2_pct_wet_std",
    "H2O % (wet)": "h2o_pct_wet", "H2O % (wet) std. dev.": "h2o_pct_wet_std",
    "CO ppm (wet)": "co_ppm_wet", "CO ppm (wet) std. dev.": "co_ppm_wet_std",
    "CO EI [g/kg]": "ei_co_g_kg", "CO EI std. dev. [g/kg]": "ei_co_g_kg_std",
    "NO ppm (wet)": "no_ppm_wet", "NO ppm (wet) std. dev.": "no_ppm_wet_std", "NO EI [g/kg]": "ei_no_g_kg",
    "NO2 ppm (wet)": "no2_ppm_wet", "NO2 ppm (wet) std. dev.": "no2_ppm_wet_std", "NO2 EI [g/kg]": "ei_no2_g_kg",
    "NOx ppm (wet)": "nox_ppm_wet", "NOx ppm (wet) std. dev.": "nox_ppm_wet_std",
    "NOx EI [g/kg]": "ei_nox_g_kg", "NOx EI std. dev. [g/kg]": "ei_nox_g_kg_std",
    "UHC ppm (wet)": "uhc_ppm_wet", "UHC ppm (wet) std. dev.": "uhc_ppm_wet_std",
    "UHC EI [g/kg]": "ei_uhc_g_kg", "UHC EI std. dev. [g/kg]": "ei_uhc_g_kg_std",
    "FID UHC ppm (wet)": "fid_uhc_ppm_wet", "FID UHC ppm (wet) std. dev.": "fid_uhc_ppm_wet_std",
    "Carbon balance [%]": "carbon_balance_pct",
}
UNIT_SLUG = {"degF": "degf", "psia": "psia", "lbm/s": "lbm_s", "lbm/hr": "lbm_hr", "%": "pct", "BTU/s": "btu_s", "g/kg": "g_kg"}
LII_FAMILY = {"LII": "is_lii_day", "PIV": "is_piv_day", "PLIF": "is_plif_day", "Mie": "is_mie_day"}
TDMS_META_COLS = ("tdms_window", "tdms_status")
FUEL_OVERRIDE = ROOT / "configs" / "fuel_days_override.csv"   # user-assigned fuel per day (T28); tests may point it elsewhere
CASE_OVERRIDES = ROOT / "configs" / "case_overrides.csv"      # user rulings per case (T63, T73): case, field, value, source
OVERRIDE_FIELDS = {"has_ftir": bool, "user_flag": str, "emissions_k1": int, "emissions_k2": int, "fuel": str}        # fields an override may set; anything else is refused


def slug(header: str) -> str:
    """Automatic column name for a header without an explicit entry: 'Quench Stage 1 Mdot [lbm/s]' -> quench_stage_1_mdot_lbm_s."""
    m = re.search(r"\[([^\]]*)\]", header)
    unit = UNIT_SLUG.get(m.group(1), re.sub(r"[^a-z0-9]+", "_", m.group(1).lower()).strip("_")) if m else ""
    base = re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", header)
    base = re.sub(r"[^a-z0-9]+", "_", base.lower()).strip("_")
    return f"{base}_{unit}" if unit else base


def parse_pair(s) -> tuple[float, float]:
    """'[a, b]' -> (a, b); '[]' or anything unparsable -> (nan, nan)."""
    try:
        v = json.loads(str(s))
        return (float(v[0]), float(v[1])) if isinstance(v, list) and len(v) == 2 else (np.nan, np.nan)
    except (ValueError, TypeError):
        return (np.nan, np.nan)


def si_name(col: str) -> str | None:
    for suf, new in (("_degf", "_k"), ("_psia", "_pa"), ("_lbm_s", "_kg_s"), ("_lbm_hr", "_kg_s")):
        if col.endswith(suf):
            return col[: -len(suf)] + new
    return None


def to_si(col: str, s: pd.Series) -> pd.Series:
    if col.endswith("_degf"):
        return (s - 32.0) * 5.0 / 9.0 + 273.15
    if col.endswith("_psia"):
        return s * PSI_TO_PA
    if col.endswith("_lbm_s"):
        return s * LBM_TO_KG
    if col.endswith("_lbm_hr"):
        return s * LBM_TO_KG / 3600.0
    raise ValueError(col)


def norm_fuel(raw) -> str:
    """Metadata fuel label -> one spelling per fuel ('Jet-A', 'Jet -A' -> 'Jet A'; 'GS-190' -> 'GS190'); blank -> UNMAPPED."""
    if raw is None or (isinstance(raw, float) and np.isnan(raw)) or not str(raw).strip():
        return "UNMAPPED"
    key = re.sub(r"[^a-z0-9]", "", str(raw).lower())
    return {"jeta": "Jet A", "gs190": "GS190", "hefa": "HEFA"}.get(key, str(raw).strip())


def read_fuel_map(metadata: Path | None) -> tuple[dict[str, str], str]:
    """{ISO date: fuel} from the TestDays sheet; empty map plus a warning text when the file cannot be read."""
    if metadata is None or not Path(metadata).exists():
        return {}, f"metadata workbook not found ({metadata}); every day is UNMAPPED"
    td = pd.read_excel(metadata, sheet_name="TestDays")
    td["d"] = pd.to_datetime(td["TestDate"]).dt.strftime("%Y-%m-%d")
    return {d: norm_fuel(f) for d, f in zip(td["d"], td["Fuel"])}, ""


def read_overrides(path: Path | None) -> pd.DataFrame:
    """configs/case_overrides.csv -> DataFrame(case:int, field, value, source); empty frame if the file is absent.
    Refuses unknown fields and rows without a source, so every override is traceable to a user ruling."""
    cols = ["case", "field", "value", "source"]
    if path is None or not Path(path).is_file():
        return pd.DataFrame(columns=cols)
    ov = pd.read_csv(path, dtype=str, keep_default_na=False)
    missing = [c for c in cols if c not in ov.columns]
    if missing:
        raise ValueError(f"{path}: missing columns {missing}")
    bad = sorted(set(ov["field"]) - set(OVERRIDE_FIELDS))
    if bad:
        raise ValueError(f"{path}: field(s) {bad} not allowed; allowed: {sorted(OVERRIDE_FIELDS)}")
    if (ov["source"].str.strip() == "").any():
        raise ValueError(f"{path}: every override needs a source")
    ov["case"] = ov["case"].astype(int)
    return ov[cols]


def apply_overrides(df: pd.DataFrame, ov: pd.DataFrame) -> pd.DataFrame:
    """Set df[field] for the listed cases (in file order). Adds user_flag ('' default). Unknown case -> ValueError.
    Booleans accept true/false (any case), 1/0, yes/no; emissions_k1/k2 take integers (PRN spectrum numbers)."""
    df = df.copy()
    if "user_flag" not in df:
        df["user_flag"] = ""
    for r in ov.itertuples():
        hit = df["case"] == r.case
        if not hit.any():
            raise ValueError(f"override for case {r.case}: no such case in the table")
        if r.field == "fuel":
            continue   # applied in main() after the sheet mapping builds the fuel column (apply_fuel_overrides)
        if OVERRIDE_FIELDS[r.field] is bool:
            v = str(r.value).strip().lower()
            if v not in ("true", "false", "1", "0", "yes", "no"):
                raise ValueError(f"override case {r.case} {r.field}: value {r.value!r} is not a boolean")
            df.loc[hit, r.field] = v in ("true", "1", "yes")
        elif OVERRIDE_FIELDS[r.field] is int:
            try:
                iv = int(str(r.value).strip())
            except ValueError:
                raise ValueError(f"override case {r.case} {r.field}: value {r.value!r} is not an integer") from None
            df.loc[hit, r.field] = float(iv)   # column is float (NaN where the sheet has no window)
        else:
            df.loc[hit, r.field] = str(r.value)
    return df


def apply_fuel_overrides(df: pd.DataFrame, ov: pd.DataFrame) -> pd.DataFrame:
    """Set df['fuel'] (normalised spelling) for cases with a `fuel` override row; call after the sheet/day mapping."""
    df = df.copy()
    for r in ov[ov["field"] == "fuel"].itertuples():
        df.loc[df["case"] == r.case, "fuel"] = norm_fuel(r.value)
    return df


def fuel_temperature_rule(df: pd.DataFrame) -> pd.DataFrame:
    """Fill t_fuel_avg_k where the sheet has none, and record how (column t_fuel_source), for FTIR cases only.
    measured = sheet average of the fuel-line readings; main_line = main fuel-line reading; ambient = tamb_k.
    Non-FTIR rows keep their sheet value (NaN stays NaN) with t_fuel_source = measured if present, else ''."""
    df = df.copy()
    src = pd.Series("", index=df.index, dtype=object)
    meas = df["t_fuel_avg_k"].notna()
    src[meas] = "measured"
    todo = df["has_ftir"].astype(bool) & ~meas
    main = todo & df["t_fuel_main_k"].notna()
    amb = todo & ~main & df["tamb_k"].notna()
    df.loc[main, "t_fuel_avg_k"] = df.loc[main, "t_fuel_main_k"]
    df.loc[amb, "t_fuel_avg_k"] = df.loc[amb, "tamb_k"]
    src[main], src[amb] = "main_line", "ambient"
    df["t_fuel_source"] = src
    return df


def prn_day(name) -> str | None:
    m = re.match(r"(\d{8})", str(name))
    return m.group(1) if m else None


def simultaneous_lii(df: pd.DataFrame) -> pd.Series:
    """Non-LII row with an LII row on the same Test Date that has the same Test Name, or the same LF log file with
    overlapping CropIntervals (an empty crop on either side counts as 'whole file', so it overlaps). Approximation."""
    out = pd.Series(False, index=df.index)
    lf = df["lf_file"].fillna("").str.replace(r"\.tdms$", "", regex=True)
    for _, g in df.groupby("test_date"):
        lii = g[g["test_type"] == "LII"]
        if lii.empty:
            continue
        for idx, r in g[g["test_type"] != "LII"].iterrows():
            for _, q in lii.iterrows():
                same_name = r["test_name"] == q["test_name"]
                same_log = bool(lf[idx]) and lf[idx] == lf[q.name]
                overlap = True
                if not (np.isnan(r["crop_t0_s"]) or np.isnan(q["crop_t0_s"])):
                    overlap = max(r["crop_t0_s"], q["crop_t0_s"]) < min(r["crop_t1_s"], q["crop_t1_s"])
                if same_name or (same_log and overlap):
                    out[idx] = True
                    break
    return out


def build(sheet: Path, metadata: Path | None) -> tuple[pd.DataFrame, dict, dict]:
    """Return (cases, doc, log): doc maps column -> (unit, source, transform); log holds run-log material."""
    inp = pd.read_excel(sheet, sheet_name="Inputs")
    res = pd.read_excel(sheet, sheet_name="Results")
    log: dict = {"n_results_blank": int(res["Case #"].isna().sum())}
    res = res[res["Case #"].notna()].copy()
    res["Case #"] = res["Case #"].astype(int)
    doc: dict[str, tuple[str, str, str]] = {}

    df = pd.DataFrame(index=inp.index)
    for h in inp.columns:
        if h in INPUT_COLS:
            name = INPUT_COLS[h]
        elif h in ("EmissionsIntervals", "CropIntervals [sec]"):
            continue
        else:
            name = slug(h)
        df[name] = inp[h]
        doc[name] = (re.search(r"\[([^\]]*)\]", h).group(1) if "[" in h else "", f"Inputs: {h}", "as given")
    df["test_date"] = pd.to_datetime(df["test_date"]).dt.strftime("%Y-%m-%d")
    doc["test_date"] = ("ISO date", "Inputs: Test Date", "formatted YYYY-MM-DD")
    for c in ("lf_file", "hf_file", "lf_zero_file", "hf_zero_file", "ftir_prn_file", "fid_csv_file"):
        if c not in df:
            continue
        df[c] = df[c].map(lambda v: "" if pd.isna(v) else str(v))  # bare dates in the PRN column arrive as ints
    pairs = inp["EmissionsIntervals"].map(parse_pair)
    df["emissions_k1"], df["emissions_k2"] = [p[0] for p in pairs], [p[1] for p in pairs]
    pairs = inp["CropIntervals [sec]"].map(parse_pair)
    df["crop_t0_s"], df["crop_t1_s"] = [p[0] for p in pairs], [p[1] for p in pairs]
    doc["emissions_k1"] = ("PRN spectrum number", "Inputs: EmissionsIntervals", "first of '[k1,k2]'; NaN if '[]' (k = spectrum row, 1 Hz, not seconds)")
    doc["emissions_k2"] = ("PRN spectrum number", "Inputs: EmissionsIntervals", "second of '[k1,k2]'; NaN if '[]'")
    doc["crop_t0_s"] = ("s", "Inputs: CropIntervals [sec]", "first of '[t0,t1]' (steady window in the LF TDMS); NaN if '[]'")
    doc["crop_t1_s"] = ("s", "Inputs: CropIntervals [sec]", "second of '[t0,t1]'; NaN if '[]'")

    rr = res.rename(columns={h: RESULT_COLS.get(h, slug(h)) for h in res.columns if h not in ("Case #", "Test Date", "Test Name")})
    rr = rr.drop(columns=["Test Date", "Test Name"]).rename(columns={"Case #": "case"})
    src = {RESULT_COLS.get(h, slug(h)): h for h in res.columns}
    df = df.merge(rr, on="case", how="left", validate="one_to_one")
    for c in rr.columns:
        if c != "case":
            doc[c] = (re.search(r"\[([^\]]*)\]", src[c]).group(1) if "[" in src[c] else "", f"Results: {src[c]}", "as given; sentinel < -1e6 -> NaN")

    # sentinels -> NaN, on every numeric column
    n_sent = 0
    for c in df.select_dtypes("number").columns:
        bad = df[c] < SENTINEL
        n_sent += int(bad.sum())
        df.loc[bad, c] = np.nan
    log["n_sentinel_cells"] = n_sent

    # SI twins (originals kept)
    for c in [c for c in df.columns if si_name(c)]:
        n = si_name(c)
        df[n] = to_si(c, df[c])
        unit = "K" if n.endswith("_k") else "Pa" if n.endswith("_pa") else "kg/s"
        form = {"K": "(degF - 32) * 5/9 + 273.15", "Pa": "psia * 6894.757293168", "kg/s": "lbm * 0.45359237 (/3600 if per hour)"}[unit]
        doc[n] = (unit, f"derived from {c}", form)

    # test type and flags
    canon = {t.lower(): t for t in ("Emissions", "Ignition", "Ramp", "LII", "PIV", "PLIF", "Mie", "Cold-Flow")}
    df["test_type"] = df["test_type_raw"].astype(str).str.strip().map(lambda t: canon.get(t.lower(), t))
    doc["test_type"] = ("", "Inputs: Test Type", "normalised spelling ('cold-flow' -> 'Cold-Flow'); raw kept as test_type_raw")
    df["has_ftir"] = df["emissions_k1"].notna() & df["ei_nox_g_kg"].notna()
    doc["has_ftir"] = ("bool", "Inputs: EmissionsIntervals + Results: NOx EI", "EmissionsIntervals non-empty AND NOx EI populated (case carries reduced FTIR emissions)")
    df["basis"] = np.where(df["has_ftir"], "wet", "")
    doc["basis"] = ("", "inventory", "'wet' = FTIR hot undried; '' for cases without emissions")
    # user rulings (configs/case_overrides.csv) are applied here, so basis and the later fuel rule see them
    df = apply_overrides(df, read_overrides(CASE_OVERRIDES))
    doc["user_flag"] = ("", "configs/case_overrides.csv", "free text set by a user ruling ('' = none); lets sensitivity runs exclude user-added cases")
    log["overrides"] = read_overrides(CASE_OVERRIDES)
    df["has_ftir"] = df["has_ftir"].astype(bool)
    df["basis"] = np.where(df["has_ftir"], "wet", "")
    types_by_day = df.groupby("test_date")["test_type"].agg(set)
    for t, col in LII_FAMILY.items():
        df[col] = df["test_date"].map(lambda d, t=t: t in types_by_day[d])
        doc[col] = ("bool", "Inputs: Test Type", f"this Test Date has at least one '{t}' row")
    df["simultaneous_lii"] = simultaneous_lii(df)
    doc["simultaneous_lii"] = ("bool", "Inputs: Test Type, Test Name, LF Filename, CropIntervals",
                               "non-LII row; same Test Date as an LII row AND (same Test Name OR same LF log file with overlapping crop; empty crop = whole file). APPROXIMATION until the user confirms")

    # fuel
    fmap, warn = read_fuel_map(metadata)
    override = FUEL_OVERRIDE   # days the user assigned directly (T28); wins over the metadata sheet
    if override.is_file():
        ov = pd.read_csv(override, dtype=str)
        fmap.update({str(r.test_date): norm_fuel(r.fuel) for r in ov.itertuples()})
    df["fuel"] = df["test_date"].map(lambda d: fmap.get(d, "UNMAPPED"))
    df = apply_fuel_overrides(df, read_overrides(CASE_OVERRIDES))   # per-case `fuel` rulings win over the day mapping
    doc["fuel"] = ("", "kaysert FAA_TestMetadata.xlsx, sheet TestDays, by date; configs/fuel_days_override.csv wins (user-assigned days, with source); configs/case_overrides.csv `fuel` rows win over both", "normalised spelling; day missing or blank in the sheet -> 'UNMAPPED' (no LHV guessing)")
    log["fuel_warning"] = warn

    df = fuel_temperature_rule(df)
    doc["t_fuel_source"] = ("", "inventory", "'measured' = sheet average fuel temperature; 'main_line' = main fuel-line reading used because no pilot line is listed; 'ambient' = tamb_k because no fuel-line reading exists (FTIR cases only; user ruling 2026-12-09/11)")
    doc["t_fuel_avg_k"] = ("K", "derived from Results: Average Fuel Temperature [degF]", "(degF - 32) * 5/9 + 273.15; where NaN on an FTIR case filled by the t_fuel_source rule (main line, else ambient)")

    # tdms columns exist always (NaN until --tdms); meaning is in configs/tdms_channels.yaml
    cfg = yaml.safe_load(TDMS_CONFIG.read_text(encoding="utf-8")) if TDMS_CONFIG.exists() else {"channels": []}
    for ch in cfg["channels"]:
        for suffix, what in (("", "mean"), ("_std", "std (ddof=1)")):
            df[ch["column"] + suffix] = np.nan
            doc[ch["column"] + suffix] = ("Pa" if ch["column"].endswith("_pa") else "K", f"LF TDMS channel {ch['channel']} ({ch['meaning']})",
                                           f"window {what}; filled only by --tdms, else NaN")
    for c in TDMS_META_COLS:
        df[c] = ""
    doc["tdms_window"] = ("", "--tdms", "'crop' = CropIntervals used; 'whole_file' = crop empty or invalid; '' = not read")
    doc["tdms_status"] = ("", "--tdms", "'ok', 'no_file' (not on crank / before min_date), or comma list of missing channels")

    front = ["case", "test_date", "test_name", "test_type", "config", "fuel", "has_ftir", "basis", "user_flag", "t_fuel_source"]
    df = df[front + [c for c in df.columns if c not in front]]
    log.update(prn=prn_pitfalls(df), unmapped_days=sorted(d for d in df["test_date"].unique() if fmap.get(d, "UNMAPPED") == "UNMAPPED"),
               lf_no_ext=int((df["lf_file"].ne("") & ~df["lf_file"].str.endswith(".tdms")).sum()),
               crop_reversed=int((df["crop_t1_s"] < df["crop_t0_s"]).sum()), crop_empty_ftir=int((df["has_ftir"] & df["crop_t0_s"].isna()).sum()))
    return df, doc, log


def prn_pitfalls(df: pd.DataFrame) -> dict:
    """File-name pitfalls: PRN name date != Test Date, several PRNs on one day, bare numbers (dates) instead of names."""
    d = df[df["ftir_prn_file"] != ""]
    wrong = sorted({(r.test_date, r.ftir_prn_file) for r in d.itertuples()
                    if prn_day(r.ftir_prn_file) and prn_day(r.ftir_prn_file) != r.test_date.replace("-", "")})
    multi = {day: sorted(set(g["ftir_prn_file"])) for day, g in d.groupby("test_date") if g["ftir_prn_file"].nunique() > 1}
    bare = int(d["ftir_prn_file"].str.fullmatch(r"\d{8}").sum())
    return {"wrong_year": wrong, "multi": multi, "bare_dates": bare}


def tdms_pass(df: pd.DataFrame, root: Path, days: list[str] | None, progress=lambda m: print(m, flush=True)) -> dict:
    """U1b: fill the sample-line columns from the LF TDMS (read-only, one file at a time, only the needed channels)."""
    from nptdms import TdmsFile

    cfg = yaml.safe_load(TDMS_CONFIG.read_text(encoding="utf-8"))
    fs, chans, unit_si = float(cfg["sample_rate_hz"]), cfg["channels"], cfg["unit_si"]
    stats = Counter()
    missing: list[str] = []
    todo = df[(df["test_date"] >= cfg["min_date"]) & (df["lf_file"] != "")]
    if days:
        todo = todo[todo["test_date"].str.replace("-", "").isin(days)]
    for day, g in todo.groupby("test_date"):
        folder = Path(root) / day.replace("-", "") / "LF"
        progress(f"[tdms] {day}: {len(g)} cases, {g['lf_file'].nunique()} files")
        for fname, gf in g.groupby("lf_file"):
            path = folder / (fname if fname.endswith(".tdms") else fname + ".tdms")
            if not path.is_file():
                df.loc[gf.index, "tdms_status"] = "no_file"
                stats["no_file"] += len(gf)
                missing.append(f"{day} {path.name}: file not found")
                continue
            data: dict[str, tuple[np.ndarray, str]] = {}
            with TdmsFile.open(path) as f:                      # lazy: only the five channels are read
                grp = next((g_ for g_ in f.groups() if g_.name.startswith(cfg["group_prefix"])), None)
                names = {c.name for c in grp.channels()} if grp else set()
                for ch in chans:
                    if ch["channel"] in names:
                        c = grp[ch["channel"]]
                        data[ch["channel"]] = (c[:].astype(float), str(c.properties.get("Unit", "")).lower())
            for idx, r in gf.iterrows():
                use_crop = bool(r["crop_t1_s"] > r["crop_t0_s"]) if pd.notna(r["crop_t0_s"]) else False
                miss = []
                for ch in chans:
                    if ch["channel"] not in data:
                        miss.append(ch["channel"])
                        continue
                    x, unit = data[ch["channel"]]
                    if use_crop:
                        x = x[int(round(r["crop_t0_s"] * fs)): int(round(r["crop_t1_s"] * fs))]
                    if x.size < 2 or unit not in unit_si:
                        miss.append(ch["channel"] + ("" if unit in unit_si else f"(unit {unit!r})"))
                        continue
                    u = unit_si[unit]
                    df.loc[idx, ch["column"]] = x.mean() * u["scale"] + u["offset"]
                    df.loc[idx, ch["column"] + "_std"] = x.std(ddof=1) * u["scale"]
                df.loc[idx, "tdms_window"] = "crop" if use_crop else "whole_file"
                df.loc[idx, "tdms_status"] = "ok" if not miss else ",".join(miss)
                stats["ok" if not miss else "partial"] += 1
                if miss:
                    missing.append(f"{r['test_name']}: missing {','.join(miss)}")
    return {"stats": dict(stats), "missing": missing, "n_candidates": len(todo)}


def write_schema(df: pd.DataFrame, doc: dict, log: dict, tdms: dict | None, path: Path, sheet: Path) -> None:
    L = ["# cases.csv schema and run log", "",
         "Generated by `scripts/build_cases.py` (spec `docs/specs/ingestion.md`). One row per test case; do not edit by hand.",
         f"Source sheet: `{sheet}` (tabs Inputs and Results joined on `Case #`). The CSV itself is git-ignored.", "",
         "## Columns", "", "| column | unit | source | transformation |", "|---|---|---|---|"]
    for c in df.columns:
        u, s, t = doc.get(c, ("", "", ""))
        L.append(f"| `{c}` | {u} | {s} | {t} |")
    L += ["", "## Run log", "", f"- rows: {len(df)}; with FTIR (`has_ftir`): {int(df['has_ftir'].sum())} on "
          f"{df.loc[df['has_ftir'], 'test_date'].nunique()} days; test days: {df['test_date'].nunique()}",
          f"- Results rows with blank `Case #` dropped: {log['n_results_blank']}; sentinel cells (< -1e6) set to NaN: {log['n_sentinel_cells']}"]
    if log["fuel_warning"]:
        L.append(f"- WARNING: {log['fuel_warning']}")
    ov = log["overrides"]
    L.append(f"- case overrides applied from configs/case_overrides.csv: {len(ov)} rows ("
             + "; ".join(f"{r.case} {r.field}={r.value}" for r in ov.itertuples()) + ")")
    L.append("- fuel temperature source (FTIR cases): " + ", ".join(f"{k} {v}" for k, v in df.loc[df["has_ftir"], "t_fuel_source"].value_counts().items()))
    L.append(f"- UNMAPPED fuel days ({len(log['unmapped_days'])}): {', '.join(log['unmapped_days']) or 'none'}")
    L += ["", "Cases per day per fuel:", "", "| day | fuel | cases | FTIR cases |", "|---|---|---|---|"]
    for (d, f), g in df.groupby(["test_date", "fuel"]):
        L.append(f"| {d} | {f} | {len(g)} | {int(g['has_ftir'].sum())} |")
    p = log["prn"]
    L += ["", "File-name pitfalls hit:", "",
          f"- LF Filename without `.tdms` extension: {log['lf_no_ext']} rows (extension appended when locating files)",
          f"- PRN names whose date differs from Test Date (wrong year or wrong day in name): {len(p['wrong_year'])} (day, name): "
          + "; ".join(f"{d} {n}" for d, n in p["wrong_year"]),
          f"- Days with more than one PRN: " + ("; ".join(f"{d}: {', '.join(v)}" for d, v in p["multi"].items()) or "none") + " (the sheet names one PRN for 2025-11-10, but the crank folder holds two, the second in Emissions_V2: duplicate PRNs on that day, see inventory)",
          f"- Rows whose PRN entry is a bare date number instead of a name: {p['bare_dates']} (stored as the 8-digit string)",
          f"- Crop intervals with t1 < t0: {log['crop_reversed']} (treated as invalid -> whole file in the TDMS pass)",
          f"- FTIR cases with empty CropIntervals: {log['crop_empty_ftir']} of {int(df['has_ftir'].sum())}"]
    if tdms is None:
        L += ["", "TDMS pass: not run (sample-line columns are NaN). Run with `--tdms`."]
    else:
        L += ["", f"TDMS pass: {tdms['n_candidates']} candidate cases; {tdms['stats']}.", "Missing TDMS files and channels:", ""]
        L += [f"- {m}" for m in sorted(set(tdms["missing"]))[:60]] or ["- none"]
        if len(set(tdms["missing"])) > 60:
            L.append(f"- ... {len(set(tdms['missing'])) - 60} more")
    L += ["", "## Assumptions", "",
          "Where the spec was silent the simplest reading was taken:", "",
          "1. `has_ftir` = EmissionsIntervals non-empty AND NOx EI populated, then user overrides from `configs/case_overrides.csv` (cases 295, 297, 449, 615, 623 added by ruling 2026-12-11; case 641 stays out: empty summary row). (EmissionsIntervals alone is non-empty on 264 rows, including 2 Ramp rows; the acceptance count 256 is the NOx-EI count from the inventory.)",
          "2. Fuel: the metadata workbook labels are normalised (`Jet-A`/`Jet -A` -> `Jet A`, `GS-190` -> `GS190`); a day listed with a blank Fuel is UNMAPPED, same as a day absent from the sheet. The sheet lists only 27 days, so most non-FTIR days of 2020-22 are UNMAPPED.",
          "3. Results rows with blank `Case #` (103) are padding and are dropped; cases 656 and 657 have no Results row and keep NaN there.",
          "4. `test_type` normalises case/spelling (`cold-flow` -> `Cold-Flow`); the raw value stays in `test_type_raw`.",
          "5. SI conversion is applied to every Results column in degF, psia, lbm/s or lbm/hr (not only the ones the spec names); Patm/Tamb are left in their sheet units.",
          "6. `is_*_day` flags exist for LII, PIV, PLIF and Mie (the optical test types).",
          "7. TDMS window: CropIntervals in seconds from file start at 100 Hz (`sample_rate_hz` in the config). Most FTIR cases have an EMPTY CropIntervals, so the window is then the WHOLE LF file (`tdms_window = whole_file`); FTIR windows are spectrum numbers on another clock and are not mapped to TDMS time here. The group name is matched by prefix `Data`.",
          "8. TDMS values are the channel's engineering units converted with the channel `Unit` property (`psia`, `psi`, `f`); `pt-ftir-104` reports `psi` and is treated as absolute. Zero files (`*_zero.txt`) are NOT applied (the logger already stores a zeroing correction in the channel properties). Both points are for the rig owner to confirm.",
          "9. Rebuilding without `--tdms` resets the TDMS columns to NaN (the CSV is regenerated, not patched).",
          ""]
    path.write_text("\n".join(L), encoding="utf-8")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sheet", type=Path, default=DEFAULT_SHEET, help="FAA_TestSummary.xlsx (tabs Inputs, Results)")
    ap.add_argument("--metadata", type=Path, default=DEFAULT_METADATA, help="FAA_TestMetadata.xlsx (sheet TestDays: Fuel by date)")
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT, help="output CSV (schema is written next to it)")
    ap.add_argument("--tdms", action="store_true", help="also read sample-line channels from the LF TDMS files (slow, read-only)")
    ap.add_argument("--tdms-root", type=Path, default=DEFAULT_TDMS_ROOT)
    ap.add_argument("--tdms-days", nargs="*", default=None, help="restrict the TDMS pass to these YYYYMMDD days")
    a = ap.parse_args(argv)
    df, doc, log = build(a.sheet, a.metadata)
    tdms = tdms_pass(df, a.tdms_root, a.tdms_days) if a.tdms else None
    a.out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(a.out, index=False)
    write_schema(df, doc, log, tdms, a.out.with_name("cases_schema.md"), a.sheet)
    nf = df[df["has_ftir"]]
    print(f"wrote {a.out}: {len(df)} rows, {len(nf)} FTIR rows on {nf['test_date'].nunique()} FTIR days, {df['test_date'].nunique()} test days")
    print(f"UNMAPPED fuel days ({len(log['unmapped_days'])}): {', '.join(log['unmapped_days'])}")
    if tdms:
        print(f"tdms: {tdms['stats']} of {tdms['n_candidates']} candidates; {len(tdms['missing'])} log lines in the schema")
    return 0


if __name__ == "__main__":
    sys.exit(main())
