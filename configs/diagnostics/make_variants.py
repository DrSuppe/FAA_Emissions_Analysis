"""Generate the six T65 variant configs from configs/crn_stage_a.yaml (spec docs/specs/crn_stage_a.md section 16)."""
import re
from pathlib import Path

root = Path(__file__).resolve().parents[2]
base = (root / "configs" / "crn_stage_a.yaml").read_text()
V = {
    "baseline": ("baseline, identical to configs/crn_stage_a.yaml", lambda t: t),
    "mech_detailed": ("mechanism -> mechanisms/A2NOx_detailed.yaml",
                      lambda t: t.replace("mechanism: mechanisms/A2NOx_skeletal.yaml", "mechanism: mechanisms/A2NOx_detailed.yaml", 1)),
    "single_stream": ("defaults.film_model distributed, defaults.l_mix_m 0.001",
                      lambda t: re.sub(r"l_mix_m: 0\.05\b", "l_mix_m: 0.001", t.replace("film_model: two_stream ", "film_model: distributed ", 1), count=1)),
    "adiabatic_duct": ("segments F1-F3 wall_area_m2 0.0",
                       lambda t: re.sub(r"(name: F[123],.*?)wall_area_m2: [0-9.]+", r"\1wall_area_m2: 0.0", t)),
    "entrain_fast": ("config equals the baseline; L_e 0.262 m is passed on the command line with --L_e", lambda t: t),
    "entrain_slow": ("config equals the baseline; L_e 1.048 m is passed on the command line with --L_e", lambda t: t),
}
for i, (n, (hdr, f)) in enumerate(V.items()):
    head = f"# T65 variant {n}: {hdr}\n# Differs from configs/crn_stage_a.yaml only as stated (spec docs/specs/crn_stage_a.md section 16).\n"
    (root / "configs" / "diagnostics" / f"t65_{n}.yaml").write_text(head + f(base))
