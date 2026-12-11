import sys, json, dataclasses, time
from pathlib import Path
import pandas as pd
REPO = Path.cwd()
from faa_emissions_analysis.calibration.overrides import apply_overrides
from faa_emissions_analysis.calibration.params import ParamSet
from faa_emissions_analysis.calibration.targets import load_cal_config
from faa_emissions_analysis.model import network as N
from faa_emissions_analysis.model.case_inputs import build_case_inputs
from faa_emissions_analysis.model.network_config import load_network_config
from faa_emissions_analysis.model.network_types import FreeParameters
case = float(sys.argv[1]); kap = float(sys.argv[2]); phid = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
ps = ParamSet.from_config(load_cal_config(str(REPO / "configs/calibration_stageb_e1.yaml")))
free, ov = ps.split([0.40, 0.03, 0.52, 0.05, kap])
cfg = apply_overrides(load_network_config(REPO / "configs/crn_stage_b.yaml"), ov, 10)
d = dataclasses.replace(cfg.defaults, solver_rtol=1e-7, solver_atol=1e-12, stoich_main={**cfg.defaults.stoich_main, "phi_d": phid})
cfg = dataclasses.replace(cfg, defaults=d)
cdf = pd.read_csv(REPO / "data/processed/cases.csv")
ci = build_case_inputs(cdf[cdf.case.astype(float) == case].iloc[0].to_dict(), cfg)
p = FreeParameters(**free)
fl = N.solve_mass_flows(ci, cfg, None, p)
t0 = time.time(); r = N.run_case(ci, cfg, p)
m = r.closure
out = {"case": case, "kap": kap, "phid": phid, "Tf": ci.t_fuel_main_k, "NOx": r.ei["EI_NOx"], "CO": r.ei["EI_CO"], "err": r.error,
       "f": m.get("e1_f_main"), "passes": m.get("passes_used"), "rec": m.get("recovered_from_pass"), "phi_ext": m.get("phi_ext_main"),
       "nbse": m.get("n_burning_started_extinguished"), "s": round(time.time()-t0,1)}
sec = fl["sections"]["main"]
out["phi_mean"] = sec["phi_mean"]; out["bins_phi"] = [round(b["phi"],4) for b in sec["bins"]]; out["bins_w"] = [float('%.3g'%b["fresh"]) for b in sec["bins"]]
st = {s.name: (round(s.T_k,1), float('%.3g' % s.X.get("NO", float('nan'))), float('%.3g' % s.X.get("CO", float('nan'))), float('%.3g'%s.mdot_kg_s)) for s in r.states }
out["states"] = {k: v for k, v in st.items() if len(k) <= 3}
print(json.dumps(out))
