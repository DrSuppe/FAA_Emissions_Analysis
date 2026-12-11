"""T42 step 2: convert raw window means with the per-day zero and the TDMS Slope, compare with sheet P3/P4.

usage: tdms_pressure_validate.py DIR_WITH_RAW_CSVS [ambient: patm|14.7]
Reads tdms_pressure_zero_raw.csv / tdms_pressure_validation_raw.csv (from tdms_pressure_calibration.py).
Formula: p_psia = gain * (raw - zero_raw) + p_ambient_psia.
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

D = Path(sys.argv[1])
AMB = sys.argv[2] if len(sys.argv) > 2 else "patm"
pd.set_option("display.width", 250, "display.max_columns", 30)
z = pd.read_csv(D / "tdms_pressure_zero_raw.csv")
v = pd.read_csv(D / "tdms_pressure_validation_raw.csv")
print(z.pivot(index="test_date", columns="channel", values="zero_raw").round(4))
print(z.groupby("channel")[["tdms_slope", "tdms_zeroing_target"]].agg(["min", "max"]))
print(z.groupby("channel").tdms_unit.unique())
print("max zero std:", z.groupby("channel").zero_std.max().round(4).to_dict())
G = {r.channel: r.tdms_slope for r in z.drop_duplicates("channel").itertuples()}
v["era"] = v.test_date.str[:4]
for ch in G:
    zr = v.test_date.map(z[z.channel == ch].set_index("test_date").zero_raw)
    amb = v.patm_psia if AMB == "patm" else 14.7
    v[ch + "_p"] = G[ch] * (v[ch] - zr) + amb
for ch, ref in [("pt-ta-001", "p3_psia"), ("pt-ta-002", "p4_psia")]:
    x, y = v[ch + "_p"], v[ref]
    s, o = np.polyfit(y, x, 1)
    res = x - y
    print(f"{ch} vs {ref}: slope {s:.4f} offset {o:.3f} rms {np.sqrt((res**2).mean()):.3f} bias {res.mean():.3f} n={len(v)}",
          "bias by era", res.groupby(v.era).mean().round(3).to_dict())
    for e, gg in v.groupby("era"):
        r = gg[ch + "_p"] - gg[ref]
        print("   ", e, f"bias {r.mean():.3f} rms {np.sqrt((r**2).mean()):.3f} max|{r.abs().max():.3f}| n={len(gg)}  rel bias {(r / gg[ref]).mean() * 100:.2f}%")
v["ma_over_p3"] = v["pt-ma-cd-001_p"] / v.p3_psia
print("MA/P3 ratio", v.groupby("era").ma_over_p3.describe().round(3))
cols = ["test_date", "case", "window", "p3_psia", "p4_psia", "pt-ma-cd-001", "pt-ma-cd-001_p", "pt-ta-001", "pt-ta-001_p",
        "pt-em-cd-001", "pt-em-cd-001_p", "pt-ftir-104", "pt-ftir-104_p", "patm_psia"]
print(v[cols].round(3).to_string())
v.to_csv(D / f"v_conv_{AMB}.csv", index=False)
