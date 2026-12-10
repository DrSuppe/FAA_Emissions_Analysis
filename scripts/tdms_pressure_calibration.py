"""T42: per-day zero/gain extraction for the LF TDMS pressure channels (read-only on the TDMS root).

usage: tdms_pressure_calibration.py TDMS_ROOT CASES_CSV OUT_DIR
Writes OUT_DIR/tdms_pressure_zero_raw.csv (one row per channel per day: zero-file mean and TDMS channel properties)
and OUT_DIR/tdms_pressure_validation_raw.csv (raw window means per case).
Conversion used downstream: p_psia = gain * (raw - zero_raw) + p_ambient_psia  (docs/data/tdms_pressure_calibration.md).
"""
import sys
from pathlib import Path
import pandas as pd
from nptdms import TdmsFile

ROOT, CASES, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
CH = ["pt-ma-cd-001", "pt-ta-001", "pt-ta-002", "pt-em-cd-001", "pt-ftir-104"]
FS = 100.0
VAL_DAYS = {"2025-10-22", "2025-11-12", "2026-10-15", "2026-10-22"}  # 100 MB files: validate a subset only
N_PER_DAY = 6
INHG_PSI = 0.4911541  # psi per inHg (3386.389 Pa / 6894.757 Pa)


def read(path, chans):
    out, props = {}, {}
    with TdmsFile.open(path) as f:
        g = next(g for g in f.groups() if g.name.startswith("Data"))
        names = {c.name for c in g.channels()}
        for c in chans:
            if c in names:
                out[c] = g[c][:].astype(float)
                props[c] = dict(g[c].properties)
    return out, props


def find(day, name):
    d = ROOT / day.replace("-", "") / "LF"
    for n in (name, name + ".tdms"):
        if (d / n).exists():
            return d / n
    return None


c = pd.read_csv(CASES)
c = c[c.p_venturi_up_pa.notna()]
rows, val = [], []
for day, g in c.groupby("test_date"):
    zp = find(day, g.lf_zero_file.iloc[0])
    zd, zprop = read(zp, CH)
    patm = g.patm_inhg.iloc[0] * INHG_PSI
    for ch in CH:
        if ch in zd:
            p = zprop[ch]
            rows.append(dict(channel=ch, test_date=day, zero_file=zp.name, zero_raw=zd[ch].mean(), zero_std=zd[ch].std(ddof=1),
                             n_zero=len(zd[ch]), tdms_slope=p["Slope"], tdms_zeroing_target=p["Zeroing Target"],
                             tdms_unit=p["Unit"], patm_inhg=g.patm_inhg.iloc[0], patm_psia=patm))
    if day not in VAL_DAYS:
        continue
    gs = g.dropna(subset=["p3_psia"]).sort_values("p3_psia")
    gs = gs.iloc[[int(i) for i in pd.Series(range(N_PER_DAY)) * (len(gs) - 1) / (N_PER_DAY - 1)]]  # spread over the P3 range
    for fname, gf in gs.groupby("lf_file"):
        fp = find(day, fname)
        if fp is None:
            continue
        d, _ = read(fp, CH)
        for _, r in gf.iterrows():
            crop = pd.notna(r.crop_t0_s) and r.crop_t1_s > r.crop_t0_s
            rec = dict(test_date=day, case=r.case, lf_file=fname, window="crop" if crop else "whole_file",
                       p3_psia=r.p3_psia, p4_psia=r.p4_psia, patm_psia=patm)
            for ch in CH:
                if ch in d:
                    x = d[ch]
                    if crop:
                        x = x[int(round(r.crop_t0_s * FS)): int(round(r.crop_t1_s * FS))]
                    rec[ch] = x.mean()
            val.append(rec)
            print(" ", day, r.case, flush=True)
    print(day, len(g), flush=True)
    pd.DataFrame(rows).to_csv(OUT / "tdms_pressure_zero_raw.csv", index=False)
    pd.DataFrame(val).to_csv(OUT / "tdms_pressure_validation_raw.csv", index=False)
pd.DataFrame(rows).to_csv(OUT / "tdms_pressure_zero_raw.csv", index=False)
pd.DataFrame(val).to_csv(OUT / "tdms_pressure_validation_raw.csv", index=False)
