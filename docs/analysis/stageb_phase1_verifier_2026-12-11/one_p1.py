"""usage: one.py <tag> <srcdir> <scheme legacy|split|off> <case> <S0> <S1> <q> <L_e>  -> JSON line"""
import sys, json, time, dataclasses
tag, src, scheme, case = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
S0, S1, q, Le = map(float, sys.argv[5:9])
sys.path.insert(0, src)
W = '/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/.claude/worktrees/agent-aaf10025f772bc4d9'
import pandas as pd, numpy as np
from faa_emissions_analysis.calibration.overrides import apply_overrides
from faa_emissions_analysis.model.case_inputs import build_case_inputs
import faa_emissions_analysis.model.network as nw
from faa_emissions_analysis.model.network_config import load_network_config
from faa_emissions_analysis.model.network_types import FreeParameters
cfg = apply_overrides(load_network_config(W + '/configs/crn_stage_a.yaml'), {"solver_rtol": 1e-7, "solver_atol": 1e-12}, 10)
log = []
if scheme == 'split':
    d = cfg.defaults
    qd = {**d.quadrature, "scheme": "extinction_split", "n_burning": 5, "passes": 1}
    cfg = dataclasses.replace(cfg, defaults=dataclasses.replace(d, quadrature=qd, s_floor={"kind": "softplus", "eps": 0.01}))
    orig = nw.extinction_limit
    def wrapped(*a, **k):
        t0 = time.perf_counter(); v = orig(*a, **k); log.append((round(v, 6), round(time.perf_counter() - t0, 2))); return v
    nw.extinction_limit = wrapped
    ob = nw.bank_bins_split
    def wb(*a, **k):
        out = ob(*a, **k); log.append([(round(b['w'], 6), round(b['phi'], 4)) for b in out]); return out
    nw.bank_bins_split = wb
row = pd.read_csv(W + '/data/processed/cases.csv'); row = row[row.case.astype(float) == case].iloc[0].to_dict()
ci = build_case_inputs(row, cfg)
t0 = time.perf_counter()
r = nw.run_case(ci, cfg, FreeParameters(S0=S0, S1=S1, q=q, L_e=Le))
out = dict(tag=tag, scheme=scheme, src=src[-8:], case=case, S0=S0, S1=S1, q=q, L_e=Le, wall=round(time.perf_counter() - t0, 2),
           EI_CO=float(r.ei["EI_CO"]), EI_NOx=float(r.ei["EI_NOx"]), meas_co=float(row["ei_co_g_kg"]),
           TM={s.name: round(float(s.T_k), 1) for s in r.states if s.name.startswith("M") or s.name == "R"}, log=log)
print(json.dumps(out), flush=True)
