"""T42: write configs/tdms_pressure_calibration.csv from the per-day zero extraction.
usage: tdms_pressure_table.py DIR_WITH_tdms_pressure_zero_raw.csv OUT_CSV"""
import sys
from pathlib import Path
import pandas as pd

z = pd.read_csv(Path(sys.argv[1]) / "tdms_pressure_zero_raw.csv")
ROW = {"pt-ma-cd-001": ("Analog Inputs row 5 (PT-MA-CD-001, Main Air Pressure - 1)", "0-1000 psia = 0-10 V (GE Sensing UNIK5000)", True),
       "pt-ta-001": ("Analog Inputs row 20 (PT-TA-001, P3 Pressure)", "0-1000 psia = 0-10 V (GE Sensing UNIK5000)", True),
       "pt-ta-002": ("Analog Inputs row 22 (PT-TA-002, P4 Pressure)", "0-1000 psia = 0-10 V (GE Sensing UNIK5000)", True),
       "pt-em-cd-001": ("not in list", "0-500 psi per 0-10 V INFERRED from logger Slope=50 (unconfirmed)", False),
       "pt-ftir-104": ("not in list", "0-200 psi per 0-10 V INFERRED from logger Slope=20 (unconfirmed)", False)}
out = z.copy()
out["gain_psi_per_v"] = out.tdms_slope
out["p_ambient_psia"] = out.patm_psia.round(4)
out["zero_implied_psia"] = (out.gain_psi_per_v * out.zero_raw).round(3)
out["instrumentation_list_row"] = out.channel.map(lambda c: ROW[c][0])
out["transducer_range"] = out.channel.map(lambda c: ROW[c][1])
out["gain_source"] = out.channel.map(lambda c: "instrumentation list (equals logger Slope)" if ROW[c][2] else "TDMS channel property Slope only")
out["tdms_unit_label"] = out.tdms_unit
out["zero_raw_v"] = out.zero_raw.round(5)
out["zero_std_v"] = out.zero_std.round(5)
out = out[["channel", "test_date", "zero_file", "zero_raw_v", "zero_std_v", "n_zero", "gain_psi_per_v", "p_ambient_psia", "zero_implied_psia",
           "tdms_unit_label", "transducer_range", "instrumentation_list_row", "gain_source"]].sort_values(["channel", "test_date"])
HEAD = """# TDMS pressure calibration (T42). Raw LF TDMS pt-* values are transducer VOLTS (F3/F3b), not psia.
# p_psia = gain_psi_per_v * (raw_v - zero_raw_v) + p_ambient_psia
#   raw_v         : window mean of the TDMS channel as read by the TDMS pass (the file Unit label is wrong)
#   zero_raw_v    : mean of the channel over the whole day's zero file (LF ZeroData, ambient, no flow); one row per channel per day
#   p_ambient_psia: sheet patm_inhg of the day * 0.4911541 psi/inHg (the zero file is atmosphere, so zero_raw_v maps to ambient, NOT to 0 psia)
#   all channels are treated as absolute transducers zeroed to ambient; pt-ftir-104 gauge/absolute is unconfirmed (no zeroing target in the logger)
#   zero_implied_psia = gain*zero_raw_v is a gain sanity check: it should sit within about 1 psi of p_ambient_psia
# p_pa = p_psia * 6894.757293168
"""
with open(sys.argv[2], "w") as fh:
    fh.write(HEAD)
    out.to_csv(fh, index=False)
d = out.assign(off=out.zero_implied_psia - out.p_ambient_psia)
print(d.groupby("channel").off.agg(["min", "mean", "max"]).round(2), len(out))
