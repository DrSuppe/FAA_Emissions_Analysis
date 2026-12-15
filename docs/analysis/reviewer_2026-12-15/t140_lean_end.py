"""T140: two-mode (stageb_e1_lowS) vs baseline (stageb) EI_NOx at lean end. Jet A, pilot_and_main. Model: model_final.csv EI_NOx_model;
measured: emissions_cases.csv ei_nox_g_kg; phi: emissions_cases.phi_metered; T: cases.csv t_fuel_avg_k. Nearest level to 366 K / 589 K (by t_fuel_avg_k), hot-cold rise = mean(589 K level) - mean(366 K level)."""
import numpy as np, pandas as pd
R="/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/"
c=pd.read_csv(R+"data/processed/cases.csv",usecols=["case","t_fuel_avg_k"]) if False else None
e=pd.read_csv(R+"data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv",usecols=["case","phi_metered","ei_nox_g_kg"])
cs=pd.read_csv(R+"data/processed/cases.csv",usecols=["case","t_fuel_avg_k"])
def ld(p,n):
    m=pd.read_csv(R+p+"/model_final.csv",usecols=["case","test_date","fuel","mode","EI_NOx_model"]); return m.rename(columns={"EI_NOx_model":n})
a=ld("data/processed/calibration/2026-12-13_stageb_e1_lowS","two"); b=ld("data/processed/calibration/2026-12-11_stageb","base")[["case","base"]]
d=a.merge(b,on="case").merge(e,on="case").merge(cs,on="case")
d=d[(d.fuel=="Jet A")&(d["mode"]=="pilot_and_main")&(d.ei_nox_g_kg>0)]
bands={"lean 0.35-0.40":(0.35,0.40),"0.47-0.51":(0.47,0.51)}
out=[]
for bn,(lo,hi) in bands.items():
    g=d[(d.phi_metered>=lo)&(d.phi_metered<=hi)]
    print(bn,len(g),"cases",g.test_date.nunique(),"days; T range",g.t_fuel_avg_k.min(),g.t_fuel_avg_k.max())
    for lv in (366,589):
        # nearest level: cases whose nearest of {366,589} is lv, within 25 K
        h=g[(abs(g.t_fuel_avg_k-lv)<=25)&(abs(g.t_fuel_avg_k-lv)<=abs(g.t_fuel_avg_k-(589 if lv==366 else 366)))]
        r=dict(band=bn,level=lv,n=len(h),Tmean=h.t_fuel_avg_k.mean(),meas=h.ei_nox_g_kg.mean(),base=h.base.mean(),two=h.two.mean())
        r["ratio_base"]=r["base"]/r["meas"] if len(h) else np.nan; r["ratio_two"]=r["two"]/r["meas"] if len(h) else np.nan
        r["median_ratio_two"]=(h.two/h.ei_nox_g_kg).median() if len(h) else np.nan; r["median_ratio_base"]=(h.base/h.ei_nox_g_kg).median() if len(h) else np.nan
        out.append(r)
T=pd.DataFrame(out); print(T.round(3).to_string()); T.to_csv(R+"docs/analysis/reviewer_2026-12-15/t140_lean_end.csv",index=False)
for bn in bands:
    s=T[T.band==bn].set_index("level")
    if len(s)==2 and s.n.min()>0:
        print(bn,"rise meas %.3f base %.3f two %.3f"%tuple(s.loc[589,k]-s.loc[366,k] for k in("meas","base","two")))
g=d[(d.phi_metered>=0.35)&(d.phi_metered<=0.40)]; print(g[["case","test_date","phi_metered","t_fuel_avg_k","ei_nox_g_kg","base","two"]].sort_values("t_fuel_avg_k").round(3).to_string())
