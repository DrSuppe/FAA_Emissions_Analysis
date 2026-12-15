#!/usr/bin/env python
"""Merge the full-profile point files of scripts/run_profiles.py into profiles_full.csv and the bands (rule: profiles.band, D35).

    python scripts/merge_profiles.py --out <run>
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))

from faa_emissions_analysis.calibration.fit import Box  # noqa: E402
from faa_emissions_analysis.calibration.params import ParamSet  # noqa: E402
from faa_emissions_analysis.calibration.profiles import band_width, profile_bands  # noqa: E402
from faa_emissions_analysis.calibration.targets import load_cal_config  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", required=True)
    ap.add_argument("--config", help="calibration config (default configs/calibration.yaml)")
    a = ap.parse_args()
    out = Path(a.out)
    cfg = load_cal_config(a.config)
    ps = ParamSet.from_config(cfg)
    names = ps.names
    box = Box(ps.low, ps.high)
    fit = json.loads((out / "fit.json").read_text())
    rows = [json.loads(p.read_text()) for p in sorted((out / "profiles_full").glob("*.json"))]
    df = pd.DataFrame([{k: v for k, v in r.items() if k != "theta"} | dict(zip((f"theta_{n}" for n in names), r["theta"])) for r in rows])
    df.to_csv(out / "profiles_full.csv", index=False)
    rule, width = band_width(cfg["profiles"], fit["n_cal"], fit.get("n_resid"))
    bands = profile_bands(df, [fit["theta"][n] for n in names], names, fit["J"], box, width, rule)
    present = list(bands.param)
    bands.to_csv(out / "profiles_full_bands.csv", index=False)
    print(f"merged {len(rows)} points; band rule {rule}, width {width:.6g}; bands for {present}")
    print(bands.to_string(index=False))


if __name__ == "__main__":
    main()
