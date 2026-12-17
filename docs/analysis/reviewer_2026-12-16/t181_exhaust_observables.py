"""T181: exhaust observables vs fuel temperature (N2O, NO2/NOx, NO, NO2, CO vs NOx) with day offsets + day bootstrap
(B=2000, seed 0), plus scoring of stored model outputs. Stored data only; no model runs.
Run: .venv/bin/python docs/analysis/reviewer_2026-12-16/t181_exhaust_observables.py
Day-offset slope = pooled within-day OLS slope (equivalent to OLS with one dummy per day); days with n<2 dropped.
Ambient N2O: pipeline (reduction/pipeline.py) applies NO ambient N2O correction (only ambient CO2 in the carbon balance),
so n2o_ppm_mean is raw; 'excess' = raw - 0.337 ppm (NOAA GML global mean ~2023, recalled, unverified)."""
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R=Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis"); OUT=R/"docs/analysis/reviewer_2026-12-16"
AMB=0.337; B=2000; rng=np.random.default_rng(0)
em=pd.read_csv(R/"data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv",
  usecols=["case","mode","phi_metered","n2o_ppm_mean","no_ppm_wet","no2_ppm_wet","co_ppm_wet","ei_nox_g_kg","ei_no_g_kg","ei_no2_g_kg","ei_co_g_kg"])
cs=pd.read_csv(R/"data/processed/cases.csv",usecols=["case","test_date","fuel","t_fuel_avg_k","p4_pa"])
d=cs.merge(em,on="case"); d=d[(d["mode"]=="pilot_and_main")&d.p4_pa.between(.5e6,1.5e6)].dropna(subset=["t_fuel_avg_k"]).copy()
d["test_date"]=d.test_date.astype(str); d["T"]=d.t_fuel_avg_k
d["nox_ppm"]=d.no_ppm_wet+d.no2_ppm_wet; d["no2_nox"]=d.no2_ppm_wet/d.nox_ppm
d["n2o_ei"]=d.n2o_ppm_mean*44.013/46.005*d.ei_no2_g_kg/d.no2_ppm_wet   # g N2O/kg fuel via the NO2 EI-per-ppm factor
d["n2o_exc"]=d.n2o_ppm_mean-AMB
for k,c in [("ln_n2o","n2o_ppm_mean"),("ln_n2o_exc","n2o_exc"),("ln_no","no_ppm_wet"),("ln_no2","no2_ppm_wet"),("ln_nox","nox_ppm"),("ln_co","co_ppm_wet"),("ln_ei_nox","ei_nox_g_kg")]:
    d[k]=np.log(d[c].where(d[c]>0))
QS=["n2o_ppm_mean","n2o_ei","ln_n2o","ln_n2o_exc","no2_nox","no_ppm_wet","ln_no","no2_ppm_wet","ln_no2","ln_nox","ln_co"]
GROUPS={"JetA_matched":("Jet A",.47,.51),"HEFA_matched":("HEFA",.47,.51),"GS190_matched":("GS190",.51,.56),"JetA_lean":("Jet A",0,.42)}
def sel(g):
    f,lo,hi=GROUPS[g]; x=d[(d.fuel==f)&(d.phi_metered>=lo)&(d.phi_metered<=hi)]
    return x[x.groupby("test_date").case.transform("count")>=2]
def daystats(x,qs):
    """per day: sxx, sxy per quantity (within-day centred) -> list over days"""
    out=[]
    for _,g in x.groupby("test_date"):
        t=g["T"].values-g["T"].mean(); r={"sxx":(t*t).sum()}
        for q in qs:
            v=g[q].values; ok=np.isfinite(v)
            tt=g["T"].values[ok]; tt=tt-tt.mean() if ok.sum()>1 else tt
            r[q]=((tt*(v[ok]-v[ok].mean())).sum() if ok.sum()>1 else 0.,(tt*tt).sum() if ok.sum()>1 else 0.)
        out.append(r)
    return out
def pooled(ds,idx,q): 
    sxy=sum(ds[i][q][0] for i in idx); sxx=sum(ds[i][q][1] for i in idx); return 100*sxy/sxx if sxx>0 else np.nan
def boot(ds,fn):
    n=len(ds); pt=fn(range(n)); bs=np.array([fn(rng.integers(0,n,n)) for _ in range(B)])
    return pt,np.nanpercentile(bs,2.5),np.nanpercentile(bs,97.5)
rows=[];perday=[]
for g in GROUPS:
    x=sel(g); ds=daystats(x,QS+["ln_nox","ln_co"]); nd=len(ds)
    lo_b,hi_b=(290,340),(560,620)
    for q in QS:
        pt,lo,hi=boot(ds,lambda idx,q=q:pooled(ds,idx,q))
        a=x[x["T"].between(*lo_b)][q]; b=x[x["T"].between(*hi_b)][q]
        rows.append(dict(group=g,quantity=q,n=len(x),days=nd,slope_per100K=pt,ci_lo=lo,ci_hi=hi,bin_290_340=a.mean(),n_lo=a.notna().sum(),bin_560_620=b.mean(),n_hi=b.notna().sum()))
    pt,lo,hi=boot(ds,lambda idx:pooled(ds,idx,"ln_co")/pooled(ds,idx,"ln_nox"))
    rows.append(dict(group=g,quantity="dlnCO/dlnNOx_pooled",n=len(x),days=nd,slope_per100K=pt,ci_lo=lo,ci_hi=hi))
    for day,gg in x.groupby("test_date"):
        span=gg["T"].max()-gg["T"].min()
        if span>100 and len(gg)>=5:
            s=lambda q:100*np.polyfit(gg["T"],gg[q],1)[0] if gg[q].notna().sum()>2 else np.nan
            gk=gg.dropna(subset=["ln_co","ln_nox"])
            perday.append(dict(group=g,day=day,n=len(gg),span=span,d_no2nox=s("no2_nox"),d_n2o_ppm=s("n2o_ppm_mean"),d_ln_n2o=s("ln_n2o"),
              d_ln_nox=s("ln_nox"),d_ln_co=s("ln_co"),ratio=s("ln_co")/s("ln_nox"),d_no=s("no_ppm_wet"),d_no2=s("no2_ppm_wet"),d_ln_no=s("ln_no"),d_ln_no2=s("ln_no2")))
res=pd.DataFrame(rows); pdy=pd.DataFrame(perday)
res.to_csv(OUT/"t181_exhaust_observables.csv",index=False); pdy.to_csv(OUT/"t181_perday.csv",index=False)
pd.set_option("display.width",250,"display.float_format","{:.4g}".format); print(res.to_string()); print(pdy.to_string())
# ---- model scoring
def regr_ratio(x,cols):
    ds=daystats(x,["m_ln_co","m_ln_nox","m_no2nox","m_ln_n2o"]); out={}
    for q in ["m_no2nox","m_ln_n2o","m_ln_nox","m_ln_co"]: out[q]=boot(ds,lambda idx,q=q:pooled(ds,idx,q))
    out["ratio"]=boot(ds,lambda idx:pooled(ds,idx,"m_ln_co")/pooled(ds,idx,"m_ln_nox")); return out,len(ds)
mrows=[]
for run in ["2026-12-11_stageb","2026-12-11_stageb_e1","2026-12-12_stageb_e1_fixs589","2026-12-13_stageb_e1_lowS","2026-12-14_stageb_e1_rmfix","2026-12-15_stageb_e1_hpo","2026-12-15_stageb_e1_sat"]:
    p=R/"data/processed/calibration"/run/"model_final.csv"
    if not p.exists(): mrows.append(dict(run=run,note="no model_final.csv on disk")); continue
    m=pd.read_csv(p,usecols=["case","X_CO","X_NO","X_NO2","X_N2O"])
    m["m_nox"]=m.X_NO+m.X_NO2; m["m_no2nox"]=m.X_NO2/m.m_nox
    m["m_ln_co"]=np.log(m.X_CO); m["m_ln_nox"]=np.log(m.m_nox); m["m_ln_n2o"]=np.log(m.X_N2O); m["m_n2o_ppm"]=m.X_N2O*1e6
    for g in GROUPS:
        x=sel(g).merge(m,on="case"); 
        if len(x)<5: continue
        o,nd=regr_ratio(x,None)
        # measured on the same case subset
        xs=x.copy(); xs["m_ln_co"]=xs.ln_co; xs["m_ln_nox"]=xs.ln_nox; xs["m_no2nox"]=xs.no2_nox; xs["m_ln_n2o"]=xs.ln_n2o
        ob,_=regr_ratio(xs,None)
        for src,oo in (("model",o),("meas_same_cases",ob)):
            mrows.append(dict(run=run,group=g,src=src,n=len(x),days=nd,**{f"{k}_{s}":v for k,t in oo.items() for k,v in [(k,None)] for s,v in zip(("pt","lo","hi"),t)},
              no2nox_mean=(x.m_no2nox if src=="model" else x.no2_nox).mean()))
mr=pd.DataFrame(mrows); mr.to_csv(OUT/"t181_model_scoring.csv",index=False); print(mr.to_string())
# ---- figure
x=sel("JetA_matched"); fig,ax=plt.subplots(2,3,figsize=(13,7)); ax=ax.ravel()
days=sorted(x.test_date.unique()); cm=plt.get_cmap("tab10")
for i,(y,lab) in enumerate([("n2o_ppm_mean","N2O [ppm]"),("no2_nox","NO2/NOx"),("no_ppm_wet","NO [ppm wet]"),("no2_ppm_wet","NO2 [ppm wet]")]):
    for j,dy in enumerate(days):
        g=x[x.test_date==dy]; ax[i].plot(g["T"],g[y],"o",ms=4,color=cm(j%10),label=dy)
    ax[i].set_xlabel("T_fuel [K]"); ax[i].set_ylabel(lab)
ax[0].axhline(AMB,color="k",ls=":"); ax[0].text(300,AMB+.01,"ambient 0.337 (recalled)",fontsize=7)
for j,dy in enumerate(days):
    g=x[x.test_date==dy]; ax[4].plot(g.ln_nox,g.ln_co,"o",ms=4,color=cm(j%10))
ax[4].set_xlabel("ln NOx ppm"); ax[4].set_ylabel("ln CO ppm"); ax[0].legend(fontsize=6,ncol=2)
y=sel("HEFA_matched"); z=sel("GS190_matched")
for g,c,l in ((x,"C0","Jet A"),(y,"C1","HEFA"),(z,"C2","GS190")): ax[5].plot(g["T"],g.n2o_ppm_mean,"o",ms=3,color=c,label=l)
ax[5].set_xlabel("T_fuel [K]"); ax[5].set_ylabel("N2O [ppm]"); ax[5].legend(fontsize=7)
fig.suptitle("T181 matched band (Jet A phi 0.47-0.51), colour = test day"); fig.tight_layout(); fig.savefig(OUT/"t181_exhaust_observables.png",dpi=130)
