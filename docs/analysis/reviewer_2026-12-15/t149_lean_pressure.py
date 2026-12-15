"""T149: split the T140 lean-end cells and H-LEAN hold-out skill by p4 (1 MPa: 0.85-1.1 MPa; 2 MPa: >1.5 MPa). Read-only; no model runs."""
import numpy as np, pandas as pd
R="/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/"; D=R+"docs/analysis/reviewer_2026-12-15/"
man=pd.read_csv(D+"case_manifest.csv")
e=pd.read_csv(R+"data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv",usecols=["case","ei_nox_g_kg","ei_co_g_kg"]).rename(columns={"ei_nox_g_kg":"mn","ei_co_g_kg":"mc"})
def ld(p,n): return pd.read_csv(R+"data/processed/calibration/"+p+"/model_final.csv",usecols=["case","EI_NOx_model","EI_CO_model"]).rename(columns={"EI_NOx_model":n,"EI_CO_model":n+"_co"})
d=man[["case","test_date","fuel","mode","p4_pa","phi_metered","t_fuel_avg_k","holdout_set"]].merge(e,on="case").merge(ld("2026-12-14_stageb_e1_rmfix","two"),on="case").merge(ld("2026-12-11_stageb","base"),on="case")
d["p4"]=d.p4_pa/1e6; d["pc"]=np.where(d.p4.between(.85,1.1),"1MPa",np.where(d.p4>1.5,"2MPa","other"))
j=d[(d.fuel=="Jet A")&(d["mode"]=="pilot_and_main")&(d.mn>0)]
print("p4 classes",j.pc.value_counts().to_dict())
def cell(g,lv):
    return g[(abs(g.t_fuel_avg_k-lv)<=25)&(abs(g.t_fuel_avg_k-lv)<=abs(g.t_fuel_avg_k-(589 if lv==366 else 366)))]
L=j[(j.phi_metered>=.35)&(j.phi_metered<=.40)]
print(L.groupby(L.pc).size())
print(L[["case","test_date","p4","phi_metered","t_fuel_avg_k","mn","base","two"]].sort_values(["t_fuel_avg_k"]).round(3).to_string())
for lab,sel in [("ALL",L),("1MPa",L[L.pc=="1MPa"]),("2MPa",L[L.pc=="2MPa"])]:
    r={}
    for lv in (366,589):
        h=cell(sel,lv); r[lv]=(len(h),h.t_fuel_avg_k.mean(),h.mn.mean(),h.base.mean(),h.two.mean(),h.test_date.nunique())
        print(lab,lv,"n=%d T=%.0f meas=%.2f base=%.2f two=%.2f days=%d"%r[lv])
    if r[366][0] and r[589][0]: print(lab,"rise meas %.2f base %.2f two %.2f"%tuple(r[589][k]-r[366][k] for k in (2,3,4)))
# H-LEAN skill
H=d[d.holdout_set=="H-LEAN"]; print("H-LEAN n",len(H),H.fuel.value_counts().to_dict(),H["mode"].value_counts().to_dict(),H.pc.value_counts().to_dict())
for lab,g in [("all",H),("1MPa",H[H.pc=="1MPa"]),("2MPa",H[H.pc=="2MPa"])]:
    for m_,mm,nm in [("two","mn","NOx"),("base","mn","NOx (baseline)")]:
        r=np.log(g[m_]/g[mm]); print(lab,nm,"n=%d mean ln=%.2f median ratio=%.2f median ln=%.2f f2=%.2f"%(len(g),r.mean(),np.exp(r.median()),r.median(),(abs(r)<=np.log(2)).mean()))
    cr=g.two_co/g.mc; print(lab,"CO n=%d median ratio=%.2f f2=%.2f"%(len(g),cr.median(),(abs(np.log(cr))<=np.log(2)).mean()))
# slope sets
s=man[man.slope_set==True]; print("slope_set p4 range",s.p4_pa.min()/1e6,s.p4_pa.max()/1e6,"n>1.5MPa",(s.p4_pa>1.5e6).sum(),"phi range",s.phi_metered.min(),s.phi_metered.max())
print("2MPa in slope_set:",s[s.p4_pa>1.5e6][["case","test_date","p4_pa","phi_metered"]].to_string())
print("2MPa cases total",(man.p4_pa>1.5e6).sum(),man[man.p4_pa>1.5e6].holdout_set.value_counts().to_dict())
