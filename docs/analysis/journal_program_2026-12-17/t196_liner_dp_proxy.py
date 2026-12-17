"""T196: natural variation of liner dP/P (atomising-air velocity proxy) and within-cell response of EI_NOx, EI_CO.
Run: .venv/bin/python docs/analysis/journal_program_2026-12-17/t196_liner_dp_proxy.py   (stored data only, seed 0)"""
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R=Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis"); OUT=R/"docs/analysis/journal_program_2026-12-17"
em=pd.read_csv(R/"data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv",usecols=["case","mode","ei_nox_g_kg","ei_co_g_kg","phi_metered"])
cs=pd.read_csv(R/"data/processed/cases.csv",usecols=["case","test_date","fuel","t_fuel_avg_k","p4_pa","t3_k","dp_over_p_pct","mdot_air_kg_s","p_venturi_up_pa"])
d=cs.merge(em,on="case"); d=d[(d["mode"]=="pilot_and_main")&d.p4_pa.between(.5e6,1.5e6)&(d.fuel=="Jet A")].dropna(subset=["dp_over_p_pct","t_fuel_avg_k","phi_metered","ei_nox_g_kg"]).copy()
d["day"]=d.test_date.astype(str); d=d[d.ei_co_g_kg>0]
# velocity proxy: U ~ sqrt(dp/rho), rho ~ P4/T3, dp=(dp/P)*P4 -> U ~ sqrt((dp/P)*T3)
d["U"]=np.sqrt(d.dp_over_p_pct/100*d.t3_k); d["lnU"]=np.log(d.U)
rows=[]
rows.append(("n_cases",len(d))); rows.append(("n_days",d.day.nunique()))
rows.append(("dpp_min",d.dp_over_p_pct.min())); rows.append(("dpp_max",d.dp_over_p_pct.max())); rows.append(("dpp_sd",d.dp_over_p_pct.std()))
rows.append(("lnU_sd",d.lnU.std()))
pd_=d.groupby("day").agg(n=("case","count"),dpp_min=("dp_over_p_pct","min"),dpp_max=("dp_over_p_pct","max"),dpp_sd=("dp_over_p_pct","std"),T_min=("t_fuel_avg_k","min"),T_max=("t_fuel_avg_k","max"))
pd_["dpp_range"]=pd_.dpp_max-pd_.dpp_min; pd_.to_csv(OUT/"t196_per_day.csv")
print(pd_.round(3).to_string())
print("dp/P all: min %.3f max %.3f mean %.3f sd %.3f"%(d.dp_over_p_pct.min(),d.dp_over_p_pct.max(),d.dp_over_p_pct.mean(),d.dp_over_p_pct.std()))
# correlations: raw and within-day (day-demeaned)
dm=lambda s:s-s.groupby(d.day).transform("mean")
cor={}
for v in ["t_fuel_avg_k","phi_metered","mdot_air_kg_s","t3_k","p4_pa"]:
    cor[v]=(np.corrcoef(d.dp_over_p_pct,d[v])[0,1], np.corrcoef(dm(d.dp_over_p_pct),dm(d[v]))[0,1])
# day effect: share of variance between days
tot=d.dp_over_p_pct.var(); within=dm(d.dp_over_p_pct).var()*(len(d)-1)/(len(d)-d.day.nunique())
cor["between-day variance share"]=(1-within/tot,np.nan)
print({k:tuple(round(x,3) for x in v) for k,v in cor.items()})
# cells: day x fuel-T level (single-linkage gaps <=15 K) x phi (greedy bins <=0.01 wide)
def cells(g):
    g=g.sort_values("t_fuel_avg_k"); lab=(g.t_fuel_avg_k.diff()>15).cumsum().values; g=g.assign(tl=lab); out=[]
    for tl,h in g.groupby("tl"):
        h=h.sort_values("phi_metered"); p=h.phi_metered.values; b=np.zeros(len(h),int); s=p[0]; k=0
        for i,x in enumerate(p):
            if x-s>0.01: k+=1; s=x
            b[i]=k
        out.append(h.assign(cell=[f"{g.day.iloc[0]}|{tl}|{kk}" for kk in b]))
    return pd.concat(out)
c=pd.concat([cells(g) for _,g in d.groupby("day")])
c=c[c.groupby("cell").case.transform("count")>=2].copy()
print("cells with n>=2:",c.cell.nunique(),"cases",len(c))
c["dpp_c"]=c.dp_over_p_pct-c.groupby("cell").dp_over_p_pct.transform("mean")
print("within-cell dp/P sd %.3f, range max %.3f"%(c.dpp_c.std(),(c.groupby("cell").dp_over_p_pct.max()-c.groupby("cell").dp_over_p_pct.min()).max()))
def slope(df,yc,x="dp_over_p_pct"):
    y=np.log(df[yc]); yc_=y-y.groupby(df.cell).transform("mean"); xc=df[x]-df.groupby("cell")[x].transform("mean")
    return float((xc*yc_).sum()/(xc**2).sum()) if (xc**2).sum()>0 else np.nan
rng=np.random.default_rng(0); days=c.day.unique(); res={}
for yc in ["ei_nox_g_kg","ei_co_g_kg"]:
    s0=slope(c,yc); bs=[]
    for _ in range(2000):
        pick=rng.choice(days,len(days)); b=pd.concat([c[c.day==dd].assign(cell=c[c.day==dd].cell+f"#{i}") for i,dd in enumerate(pick)])
        if (b.groupby("cell").dp_over_p_pct.transform(lambda s:s-s.mean())**2).sum()>0: bs.append(slope(b,yc))
    lo,hi=np.nanpercentile(bs,[2.5,97.5]); res[yc]=(s0,lo,hi,np.nanstd(bs))
    # also U-based slope (dlnEI/dlnU)
    res[yc+"_lnU"]=(slope(c,yc,"lnU"),)
    print(yc,"slope per 1%% dp/P = %.4f  CI[%.4f,%.4f] se %.4f ; dlnEI/dlnU=%.3f"%(s0,lo,hi,res[yc][3],res[yc+'_lnU'][0]))
# per-day dlnEI/dT within cells? use T slope (day offsets) to convert to model prediction
dT=d.copy(); dT["lnN"]=np.log(dT.ei_nox_g_kg)
X=np.column_stack([dT.t_fuel_avg_k-dT.t_fuel_avg_k.mean(),dT.phi_metered-dT.phi_metered.mean()]+[(dT.day==k).astype(float) for k in sorted(dT.day.unique())[1:]]+[np.ones(len(dT))])
bT=np.linalg.lstsq(X,dT.lnN,rcond=None)[0]; print("dlnNOx/dT (day offsets, phi) = %.5f /K"%bT[0])
# model prediction: dlnNOx/dlnU = 0.9 * dlnNOx/d(35K per 10% U) ; 10% U = ln 1.1 = 0.0953
predU=0.9*bT[0]*35/np.log(1.1)
print("model dlnNOx/dlnU ~ %.2f ; per 1%% dp/P (at mean dp/P %.2f, dlnU=0.5*dp/dpbar): %.4f"%(predU,d.dp_over_p_pct.mean(),predU*0.5/d.dp_over_p_pct.mean()))
# minimum detectable slope: 2.8*se (80% power, alpha .05) ; and the step needed
for yc in ["ei_nox_g_kg","ei_co_g_kg"]: print(yc,"MDS = 2.8*se = %.4f per 1%% dpp"%(2.8*res[yc][3]))
d.to_csv(OUT/"t196_cases_used.csv",index=False)
fig,ax=plt.subplots(1,3,figsize=(14,4))
for k,g in d.groupby("day"): ax[0].plot(g.t_fuel_avg_k,g.dp_over_p_pct,"o",ms=4,label=k)
ax[0].set_xlabel("T_fuel (K)");ax[0].set_ylabel("dp/P (%)");ax[0].set_title("dp/P vs fuel T (colour=day)")
ax[1].hist(d.dp_over_p_pct,20);ax[1].set_xlabel("dp/P (%)");ax[1].set_title("distribution, Jet A p&m ~1 MPa")
ax[2].scatter(c.dpp_c,np.log(c.ei_nox_g_kg)-np.log(c.ei_nox_g_kg).groupby(c.cell).transform("mean"),s=12,label="NOx")
ax[2].scatter(c.dpp_c,np.log(c.ei_co_g_kg)-np.log(c.ei_co_g_kg).groupby(c.cell).transform("mean"),s=12,label="CO")
ax[2].set_xlabel("dp/P minus cell mean (%)");ax[2].set_ylabel("ln EI minus cell mean");ax[2].legend();ax[2].set_title("within-cell response")
plt.tight_layout();plt.savefig(OUT/"t196_liner_dp_proxy.png",dpi=130)
