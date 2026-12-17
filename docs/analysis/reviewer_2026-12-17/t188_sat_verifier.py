"""T188: saturating-share fit vs two-mode (rmfix) on CAL residual tables only (model_final.csv absent in the sat run).
Jet A, pilot_and_main, nearest of 366/589 K within 25 K, plain case means; bands phi 0.47-0.51 and 0.42-0.47 (CAL floor 0.42)."""
import pandas as pd, numpy as np
R="/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/data/processed/calibration/"
def ld(d,n):
    x=pd.read_csv(R+d+"/residuals_cal_fit.csv"); return x
s=ld("2026-12-15_stageb_e1_sat","s"); t=ld("2026-12-14_stageb_e1_rmfix","t")
print("modes in sat CAL:",s["mode"].value_counts().to_dict(),"n",len(s),"rmfix n",len(t))
d=s.merge(t[["case","EI_NOx_model","EI_CO_model"]],on="case",suffixes=("_sat","_two"))
d=d[(d.fuel=="Jet A")]
for mode in ("pilot_and_main","main_only"):
  dm=d[d["mode"]==mode]
  for bn,(lo,hi) in {"0.47-0.51":(0.47,0.51),"0.42-0.47":(0.42,0.47)}.items():
    g=dm[(dm.phi_metered>=lo)&(dm.phi_metered<hi+1e-9)]; m={}
    for lv in (366,589):
        o=589 if lv==366 else 366
        h=g[(abs(g.t_fuel_k-lv)<=25)&(abs(g.t_fuel_k-lv)<=abs(g.t_fuel_k-o))]
        m[lv]=h[["ei_nox_meas","EI_NOx_model_two","EI_NOx_model_sat","ei_co_meas","EI_CO_model_two","EI_CO_model_sat"]].mean(); m[lv]["n"]=len(h)
    r=m[589]-m[366]
    print(mode,bn,"n cold/hot",int(m[366].n),int(m[589].n))
    print("  NOx cold meas/two/sat %.2f %.2f %.2f hot %.2f %.2f %.2f"%(*m[366][:3],*m[589][:3]))
    print("  NOx rise meas/two/sat %.2f %.2f %.2f  recovery two %.2f sat %.2f"%(*r[:3],r.EI_NOx_model_two/r.ei_nox_meas,r.EI_NOx_model_sat/r.ei_nox_meas))
    print("  CO cold meas/two/sat %.2f %.2f %.2f hot %.2f %.2f %.2f"%(*m[366][3:6],*m[589][3:6]))
# whole-CAL pilot_and_main hot/cold NOx ratio model/meas
for lv in (366,589):
    h=d[(d["mode"]=="pilot_and_main")&(d.level==lv)]
    print(lv,len(h),"mean model/meas NOx two %.3f sat %.3f ; CO two %.3f sat %.3f"%(h.EI_NOx_model_two.mean()/h.ei_nox_meas.mean(),h.EI_NOx_model_sat.mean()/h.ei_nox_meas.mean(),h.EI_CO_model_two.mean()/h.ei_co_meas.mean(),h.EI_CO_model_sat.mean()/h.ei_co_meas.mean()))
print("phi range CAL",s.phi_metered.min(),s.phi_metered.max())
