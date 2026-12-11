import sys, time, dataclasses, numpy as np, pandas as pd
W='/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/.claude/worktrees/agent-aaf10025f772bc4d9'
sys.path.insert(0, W+'/src')
from faa_emissions_analysis.calibration.overrides import apply_overrides
from faa_emissions_analysis.model.case_inputs import build_case_inputs
import faa_emissions_analysis.model.network as nw
from faa_emissions_analysis.model.network_config import load_network_config
from faa_emissions_analysis.model.network_types import FreeParameters
cfg = apply_overrides(load_network_config(W+'/configs/crn_stage_a.yaml'), {"solver_rtol":1e-7,"solver_atol":1e-12}, 10)
d=cfg.defaults; qd={**d.quadrature,"scheme":"extinction_split","n_burning":5}
cfg=dataclasses.replace(cfg, defaults=dataclasses.replace(d, quadrature=qd, s_floor={"kind":"softplus","eps":0.01}))
row=pd.read_csv(W+'/data/processed/cases.csv'); row=row[row.case.astype(float)==62.0].iloc[0].to_dict()
ci=build_case_inputs(row,cfg); P=FreeParameters(S0=0.390,S1=-0.001674,q=4.55,L_e=0.50543)
net,reg=nw.build_network(ci,cfg,P,None,chain=False)
print('R init T (t_eq of whole fresh)', reg['reactors']['R'].phase.T)
net.advance_to_steady_state(residual_threshold=nw.STEADY_RESIDUAL)
rr=reg['reactors']['R'].phase; rs=(float(rr.T), rr.Y.copy()); print('pass0 R T', rs[0], {k:round(v.phase.T,1) for k,v in reg['reactors'].items() if k.startswith('M')})
net,reg=nw.build_network(ci,cfg,P,None,chain=False,r_state=rs)
sec=reg['flows']['sections']['main']; print('phi_ext',sec.get('phi_ext'),'z_ext',sec.get('z_ext'))
# transient trace of M5 and R during the pass-1 march
M5=reg['reactors']['M5']; R=reg['reactors']['R']; tr=[]
t=0.0
for k in range(4000):
    t=net.step(); 
    if k%100==0: tr.append((round(t*1e3,3),round(M5.phase.T,1),round(R.phase.T,1)))
    if t>0.2: break
print('trace (ms, T_M5, T_R):', tr[:25])
net.advance_to_steady_state(residual_threshold=nw.STEADY_RESIDUAL)
rr=reg['reactors']['R'].phase; print('pass1 R T', rr.T, {k:round(v.phase.T,1) for k,v in reg['reactors'].items() if k.startswith('M')})
b=sec['bins'][4]; print('M5 bin phi',b['phi'],'fresh',b['fresh'],'rec_in',b['rec_in'],'vol',b['volume'])
# isolated PSR with M5's actual inflow and R's pass-1 steady state, from HP eq vs from the network state
gas=nw.get_gas(cfg.mechanism); p4=ci.p4_pa
gas.TPX=300,p4,dict(nw.air_composition(ci.x_water)); y_air=gas.Y.copy()
y_fuel=np.zeros(gas.n_species); y_fuel[gas.species_index(cfg.fuel_species)]=1.0
nw._mix_hp(gas,p4,[(b['air'],ci.t3_k,y_air),(b['fuel'],sec['fuel_T'],y_fuel),(b['rec_in'],float(rr.T),rr.Y.copy())])
t_in,y_in=gas.T,gas.Y.copy(); nw._equilibrate_hp(gas); t_eq,y_eq=gas.T,gas.Y.copy(); print('t_in',t_in,'t_eq',t_eq)
u=P.q*d.h_ref_w_m2_k; geo=cfg.geometry; wall=(geo.window_wall_area_m2*b['volume']/geo.window_volume_m3, geo.window_wall_temperature_k)
for lab,init in (('from eq',(t_eq,y_eq)),('from network M5',(M5.phase.T,M5.phase.Y.copy()))):
    cs=nw._CellStream(gas,p4,y_air,with_wall=True)
    cs.solve(gas,p4,b['volume'],(b['air']+b['fuel']+b['rec_in'],t_in,y_in),wall,u,y_air,init=init,rtol=1e-7,atol=1e-12)
    print('isolated M5',lab,'->',cs.reac.phase.T)
