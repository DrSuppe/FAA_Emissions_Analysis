"""T42 diagnostic: 5 s block means of em/ftir/P3/P4/MA raw signals in one LF file (read-only).
usage: tdms_pressure_timeseries.py LF_FILE.tdms"""
import sys
import numpy as np
from nptdms import TdmsFile

CH = ["pt-ta-001", "pt-ta-002", "pt-ma-cd-001", "pt-em-cd-001", "pt-ftir-104"]
with TdmsFile.open(sys.argv[1]) as f:
    g = next(g for g in f.groups() if g.name.startswith("Data"))
    d = {c: g[c][:].astype(float) for c in CH if c in {x.name for x in g.channels()}}
n = min(len(x) for x in d.values())
nb = 500  # 5 s at 100 Hz
print("t_s", *d.keys(), sep="\t")
for i in range(0, n - nb + 1, nb * 4):
    print(i // 100, *[f"{d[c][i:i + nb].mean():.3f}" for c in d], sep="\t")
