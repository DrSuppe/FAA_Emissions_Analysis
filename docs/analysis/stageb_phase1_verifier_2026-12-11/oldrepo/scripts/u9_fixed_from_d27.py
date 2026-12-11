"""Write the D27 theta* for q and S1 into configs/calibration_u9.yaml as the fixed values (spec calibration.md 4b; follow-up chain)."""
import json, pathlib, re, sys
run = sys.argv[1] if len(sys.argv) > 1 else "data/processed/calibration/2026-12-10_d27"
f = json.load(open(f"{run}/fit.json")); q, s1 = f["theta"]["q"], f["theta"]["S1"]
p = pathlib.Path("configs/calibration_u9.yaml"); s = p.read_text()
s2 = re.sub(r"(\n\s*q:\s*)[-0-9.eE+]+", rf"\g<1>{q:.6g}", s, count=1)
s2 = re.sub(r"(\n\s*S1:\s*)[-0-9.eE+]+", rf"\g<1>{s1:.6g}", s2, count=1)
assert s2 != s, "fixed block not found in configs/calibration_u9.yaml"
p.write_text(s2); print(f"fixed q {q:.6g} S1 {s1:.6g} from {run}")
