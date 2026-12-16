"""T140 rebase at 1 MPa: t140_lean_end.py join and level rule (nearest of 366/589 K within 25 K; Jet A; pilot_and_main;
ei_nox > 0), with an added P4 filter 0.5-1.5 MPa (cases.csv p4_pa). Baseline: 2026-12-11_stageb; two-mode: 2026-12-14_stageb_e1_rmfix."""
import numpy as np, pandas as pd
R="/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/"
e=pd.read_csv(R+"data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv",usecols=["case","phi_metered","ei_nox_g_kg"])
cs=pd.read_csv(R+"data/processed/cases.csv",usecols=["case","t_fuel_avg_k","p4_pa"])
def ld(p,n):
    m=pd.read_csv(R+p+"/model_final.csv",usecols=["case","test_date","fuel","mode","EI_NOx_model"]); return m.rename(columns={"EI_NOx_model":n})
a=ld("data/processed/calibration/2026-12-14_stageb_e1_rmfix","two"); b=ld("data/processed/calibration/2026-12-11_stageb","base")[["case","base"]]
d=a.merge(b,on="case").merge(e,on="case").merge(cs,on="case")
d=d[(d.fuel=="Jet A")&(d["mode"]=="pilot_and_main")&(d.ei_nox_g_kg>0)]
for pf,(plo,phi_) in {"all P4":(0,1e9),"1 MPa (0.5-1.5)":(0.5e6,1.5e6)}.items():
  dd=d[(d.p4_pa>=plo)&(d.p4_pa<=phi_)]
  for bn,(lo,hi) in {"lean 0.35-0.40":(0.35,0.40),"0.47-0.51":(0.47,0.51)}.items():
    g=dd[(dd.phi_metered>=lo)&(dd.phi_metered<=hi)]; s={}
    for lv in (366,589):
        o=589 if lv==366 else 366
        h=g[(abs(g.t_fuel_avg_k-lv)<=25)&(abs(g.t_fuel_avg_k-lv)<=abs(g.t_fuel_avg_k-o))]
        s[lv]=h[["ei_nox_g_kg","base","two"]].mean()
        print(pf,bn,lv,"n",len(h),"T %.0f"%h.t_fuel_avg_k.mean(),"meas %.2f base %.2f two %.2f"%tuple(s[lv]),
              "ratio base %.3f two %.3f"%(s[lv].base/s[lv].ei_nox_g_kg,s[lv].two/s[lv].ei_nox_g_kg))
        if lv==589: print("   hot cases:",h[["case","test_date","p4_pa","ei_nox_g_kg"]].round(0).values.tolist())
    r=s[589]-s[366]; print(pf,bn,"RISE meas %.2f base %.2f two %.2f"%tuple(r),"recovery base %.2f two %.2f"%(r.base/r.ei_nox_g_kg,r.two/r.ei_nox_g_kg))
