"""T183: four data-only discriminators for the fuel-temperature NOx mechanism (plenum items 2-5). Stored data, seed 0, B=2000.
Run: .venv/bin/python docs/analysis/reviewer_2026-12-16/t183_discriminators.py
Day offsets are dummies. Matched band = pilot_and_main, 0.5<=P4<=1.5 MPa, phi_metered 0.47-0.51 (as t169/t170)."""
from pathlib import Path
import numpy as np, pandas as pd, json
from scipy import stats
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R=Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis"); OUT=R/"docs/analysis/reviewer_2026-12-16"
B=2000; rng=np.random.default_rng(0)
em=pd.read_csv(R/"data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv",usecols=["case","mode","ei_nox_g_kg","phi_metered"])
cs=pd.read_csv(R/"data/processed/cases.csv",usecols=["case","test_date","fuel","t_fuel_avg_k","t_fuel_main_k","t_fuel_pilot_primary_k","t3_k","p4_pa","main_fuel_pressure_pa"])
A=cs.merge(em,on="case"); A["test_date"]=A.test_date.astype(str)
A=A.rename(columns={"t_fuel_avg_k":"T","ei_nox_g_kg":"y","phi_metered":"phi","t3_k":"T3"}); A=A.dropna(subset=["y","T","phi"])
PM=A[(A["mode"]=="pilot_and_main")&A.p4_pa.between(.5e6,1.5e6)].copy()
BAND=PM[PM.phi.between(.47,.51)].copy()
res={}
def design(cols,day):
    u=np.unique(day); D=[(day==j).astype(float) for j in u[1:]]
    return np.column_stack([np.ones(len(day))]+cols+D)
def ols(cols,y,day):
    X=design(cols,day); b,*_=np.linalg.lstsq(X,y,rcond=None); r=y-X@b; n,p=X.shape
    s2=float(r@r)/max(n-p,1); se=np.sqrt(np.diag(s2*np.linalg.pinv(X.T@X))); return b,se,float(r@r),n,p
def ci(v): return [float(np.percentile(v,2.5)),float(np.percentile(v,97.5))]
def dayboot(df,stat,B=B,within=False):
    """resample days with replacement (optionally also cases within each drawn day); stat(df)->float; days renamed so duplicates get own offsets"""
    days=df.test_date.unique(); g={k:v for k,v in df.groupby("test_date")}; out=[]
    for _ in range(B):
        pick=rng.choice(len(days),len(days)); parts=[]
        for i,j in enumerate(pick):
            s=g[days[j]]
            if within: s=s.iloc[rng.integers(0,len(s),len(s))]
            parts.append(s.assign(test_date=f"{days[j]}#{i}"))
        try: v=stat(pd.concat(parts))
        except Exception: v=np.nan
        out.append(v)
    return np.array(out)
def casboot(df,stat,B=B):
    out=[]
    for _ in range(B):
        s=df.iloc[rng.integers(0,len(df),len(df))]
        try: out.append(stat(s))
        except Exception: out.append(np.nan)
    return np.array(out)
def nanci(v): v=v[np.isfinite(v)]; return ci(v)+[int(len(v))]

# ---------------- (1) pilot-only slope at flat T3 ----------------
def lnslope(df,extra=()):
    cols=[df["T"].to_numpy()/100]+[df[c].to_numpy() for c in extra]
    day=df.test_date.to_numpy(); return ols(cols,np.log(df.y.to_numpy()),day)[0][1]
PO=A[A["mode"]=="pilot_only"].copy()
flat=PO[PO.test_date=="2025-11-12"].copy()
b,se,_,n,_=ols([flat["T"].to_numpy()/100],np.log(flat.y.to_numpy()),flat.test_date.to_numpy())
s_flat=b[1]; s_flat_phi=lnslope(flat,["phi"])
bs_flat=casboot(flat,lnslope); bs_flat_phi=casboot(flat,lambda d:lnslope(d,["phi"]))
r1=dict(flat_n=int(n),flat_T=[float(flat["T"].min()),float(flat["T"].max())],flat_T3=[float(flat.T3.min()),float(flat.T3.max())],
  flat_slope_per100K=float(s_flat),flat_se_ols=float(se[1]),flat_ci_casebootstrap=ci(bs_flat),
  flat_slope_phi_ctrl=float(s_flat_phi),flat_ci_phi_ctrl=ci(bs_flat_phi))
# matched-band pm slopes, T<=480 K (as the statistics note), phi control, day offsets
def pm_slope(df): return lnslope(df,["phi"])
bands={}
for name,sel in {"JetA":BAND[(BAND.fuel=="Jet A")&(BAND["T"]<=480)],"HEFA":BAND[(BAND.fuel=="HEFA")&(BAND["T"]<=480)],
                 "HEFA_2025-11-12_allphi":PM[(PM.test_date=="2025-11-12")&(PM["T"]<=480)],
                 "HEFA_noTcap":BAND[BAND.fuel=="HEFA"],"JetA_noTcap":BAND[BAND.fuel=="Jet A"]}.items():
    sel=sel[sel.groupby("test_date").case.transform("count")>=3]
    s=pm_slope(sel); nd=sel.test_date.nunique()
    bs=dayboot(sel,pm_slope) if nd>1 else casboot(sel,pm_slope)
    bands[name]=dict(n=int(len(sel)),days=int(nd),slope=float(s),ci=ci(bs),how="day bootstrap" if nd>1 else "case bootstrap")
    bands[name]["_bs"]=bs; bands[name]["_df"]=sel
r1["pm"]={k:{kk:vv for kk,vv in v.items() if not kk.startswith("_")} for k,v in bands.items()}
# ratios: pilot (case bootstrap on its one day) over pm (independent day bootstrap), paired by draw index
def ratio(num,den): 
    m=min(len(num),len(den)); r=num[:m]/den[:m]; return r
r1["ratio"]={}
for k in ["HEFA","JetA","HEFA_2025-11-12_allphi","HEFA_noTcap","JetA_noTcap"]:
    for lab,nb,ns in [("nophi",bs_flat,s_flat),("phi",bs_flat_phi,s_flat_phi)]:
        den=bands[k]["_bs"]; rr=ratio(nb,den); rr=rr[np.isfinite(rr)]
        r1["ratio"][f"{lab}_{k}"]=dict(point=float(ns/bands[k]["slope"]),ci=ci(rr))
# pooled pilot-only with T3, phi, day offsets
PO2=PO[PO.groupby("test_date").case.transform("count")>=3].copy()
def pooled(df,cols=("T3","phi")): return lnslope(df,cols)
def pooled_s(df): 
    cols=[df["T"].to_numpy()/100,df.T3.to_numpy()/100,df.phi.to_numpy()]; return ols(cols,np.log(df.y.to_numpy()),df.test_date.to_numpy())
b,se,_,n,p=pooled_s(PO2)
bsp=dayboot(PO2,lambda d:pooled_s(d)[0][1]); bsp_c=dayboot(PO2,lambda d:pooled_s(d)[0][1],within=True)
b0,se0,*_=ols([PO2["T"].to_numpy()/100],np.log(PO2.y.to_numpy()),PO2.test_date.to_numpy())
r1["pooled"]=dict(n=int(n),days=int(PO2.test_date.nunique()),T_slope_adj=float(b[1]),se_ols=float(se[1]),T3_coef_per100K=float(b[2]),ci_day=nanci(bsp),ci_day_case=nanci(bsp_c),T_slope_unadj=float(b0[1]))
pw=PO2.groupby("test_date").apply(lambda d:pd.Series(dict(n=len(d),Trange=d["T"].max()-d["T"].min(),T3range=d.T3.max()-d.T3.min(),r_T_T3=np.corrcoef(d["T"],d.T3)[0,1])))
pw.to_csv(OUT/"t183_1_pilot_days.csv"); r1["pilot_days"]=pw.round(3).to_dict("index")
var=[]
for lab,df in {"n34_4days":PO2,"n38_6days":PO[PO.groupby("test_date").case.transform("count")>=2]}.items():
    for nm,fn in {"T only":lambda d:[d["T"].to_numpy()/100],"T+T3":lambda d:[d["T"].to_numpy()/100,d.T3.to_numpy()/100],"T+T3+phi":lambda d:[d["T"].to_numpy()/100,d.T3.to_numpy()/100,d.phi.to_numpy()],"T+phi":lambda d:[d["T"].to_numpy()/100,d.phi.to_numpy()]}.items():
        b,se,_,n,_=ols(fn(df),np.log(df.y.to_numpy()),df.test_date.to_numpy()); var.append(dict(set=lab,model=nm,n=int(n),T_slope_per100K=b[1],se=se[1],T3_coef=(b[2] if "T3" in nm else np.nan)))
pd.DataFrame(var).to_csv(OUT/"t183_1_pooled_variants.csv",index=False); r1["pooled_variants"]=var
res["1_pilot_only"]=r1

# ---------------- (2) phi x T interaction on the sweep days ----------------
def groups(df):
    out=[]
    for dday,g in df.groupby("test_date"):
        g=g.sort_values("T"); cur=[]; 
        for i,r in g.iterrows():
            if cur and r["T"]-g.loc[cur[0],"T"]>=30: out.append((dday,cur)); cur=[]
            cur.append(i)
        if cur: out.append((dday,cur))
    return out
rows=[]; sweep_idx=[]
for dday,idx in groups(PM):
    g=PM.loc[idx]
    if len(g)>=4 and g.phi.max()-g.phi.min()>=.10:
        rows.append(dict(day=dday,fuel=g.fuel.iloc[0],n=len(g),T_mean=g["T"].mean(),T_rng=g["T"].max()-g["T"].min(),phi_lo=g.phi.min(),phi_hi=g.phi.max())); sweep_idx+=idx
SW=pd.DataFrame(rows); SW.to_csv(OUT/"t183_2_sweep_groups.csv",index=False)
S=PM.loc[sweep_idx].copy(); S["lnE"]=np.log(S.y)
def fit_int(df,off="day"):
    Tc=(df["T"].to_numpy()-450)/100; ph=(df.phi.to_numpy()-0.45)/0.1   # T in 100 K from 450, phi in 0.1 from 0.45
    g=df.test_date.to_numpy() if off=="day" else df.fuel.to_numpy()
    b,se,rss,n,p=ols([ph,Tc,ph*Tc],df.lnE.to_numpy(),g); return b,se,n,p
def stat_d(df): return fit_int(df)[0][3]
def stat_c(df): return fit_int(df)[0][2]
def stat_b(df): return fit_int(df)[0][1]
r2={"groups":SW.round(3).to_dict("records"),"n":int(len(S)),"days":int(S.test_date.nunique())}
for lab,sub in {"all7":S,"JetA_only":S[S.fuel=="Jet A"]}.items():
    b,se,n,p=fit_int(sub); bsd=dayboot(sub,stat_d); bsd_c=dayboot(sub,stat_d,within=True) if sub.test_date.nunique()>1 else None
    bsc=dayboot(sub,stat_c); bsb=dayboot(sub,stat_b)
    r2[lab]=dict(n=int(n),days=int(sub.test_date.nunique()),b_phi_per0p1=float(b[1]),c_T_per100K_at_phi0p45=float(b[2]),d_phixT=float(b[3]),d_se_ols=float(se[3]),
      d_ci_day=nanci(bsd),d_ci_day_case=nanci(bsd_c),c_ci_day=nanci(bsc),b_ci_day=nanci(bsb),
      T_slope_per100K_at_phi={f"{ph:.2f}":float(b[2]+b[3]*((ph-.45)/.1)) for ph in (.38,.42,.46,.50)},
      phi_slope_per0p1_at_T={f"{T}":float(b[1]+b[3]*((T-450)/100)) for T in (370,450,580)})
ND=["2022-08-05","2025-11-12","2021-04-21","2022-06-28","2022-08-16","2022-07-01"]; Sn=S[S.test_date.isin(ND)]
b,se,n,p=fit_int(Sn); bsd=dayboot(Sn,stat_d); r2["note_days_6"]=dict(n=int(n),days=int(Sn.test_date.nunique()),d=float(b[3]),d_se=float(se[3]),d_ci_day=nanci(bsd),c=float(b[2]),T_slope_per100K_at_phi={f"{ph:.2f}":float(b[2]+b[3]*((ph-.45)/.1)) for ph in (.38,.42,.46,.50)})
# sensitivity: fuel offsets instead of day offsets (T identified across days, era-confounded)
b,se,n,p=fit_int(S,off="fuel"); r2["all7_fuel_offsets"]=dict(d=float(b[3]),d_se=float(se[3]),c=float(b[2]),b=float(b[1]))
# per-level phi slopes (within-group) and the T slope within the one day with both levels
lv=[]
for dday,idx in groups(PM):
    g=PM.loc[idx]
    if len(g)>=4 and g.phi.max()-g.phi.min()>=.10:
        bb,ss,*_=ols([g.phi.to_numpy()/0.1],np.log(g.y.to_numpy()),np.zeros(len(g),int))
        lv.append(dict(day=dday,fuel=g.fuel.iloc[0],T_mean=g["T"].mean(),n=len(g),dlnE_per0p1phi=bb[1],se=ss[1]))
LV=pd.DataFrame(lv); LV.to_csv(OUT/"t183_2_phi_slopes_by_level.csv",index=False); r2["phi_slope_by_group"]=LV.round(3).to_dict("records")
res["2_phi_x_T"]=r2
fig,ax=plt.subplots(1,2,figsize=(10,4))
for (dday,idx) in groups(PM):
    g=PM.loc[idx]
    if len(g)>=4 and g.phi.max()-g.phi.min()>=.10:
        ax[0].scatter(g.phi,np.log(g.y),s=14,label=f"{dday} {g.fuel.iloc[0]} {g['T'].mean():.0f} K",marker="o" if g["T"].mean()<500 else "^")
ax[0].set_xlabel("phi_metered"); ax[0].set_ylabel("ln EI_NOx"); ax[0].legend(fontsize=6)
bb=r2["all7"]; ph=np.array([.38,.42,.46,.50]); ax[1].plot(ph,[bb["T_slope_per100K_at_phi"][f"{p:.2f}"] for p in ph],"o-")
ax[1].set_xlabel("phi"); ax[1].set_ylabel("d ln EI / d(T/100 K)"); ax[1].set_title("T slope vs phi (all 7 days, day offsets)")
plt.tight_layout(); plt.savefig(OUT/"t183_2_phi_x_T.png",dpi=130); plt.close()

# ---------------- (3) density and momentum transforms ----------------
def rho(T): return 813.6-0.70*(T-288.15)          # kg/m3; 813.6 tab:fuels; -0.70 recalled, CRC 635 to verify
JA=BAND[BAND.fuel=="Jet A"].copy(); JA=JA[JA.groupby("test_date").case.transform("count")>=2].reset_index(drop=True)
JA["dpm"]=JA.main_fuel_pressure_pa-JA.p4_pa
sw=JA[JA.test_date.isin(["2026-10-15","2026-10-22"])].reset_index(drop=True)
sets={"10-15":sw[sw.test_date=="2026-10-15"],"10-22":sw[sw.test_date=="2026-10-22"],"both sweep days":sw,"full set":JA}
def aicc(rss,n,k): kk=k+1; return n*np.log(rss/n)+2*kk+2*kk*(kk+1)/(n-kk-1)
def ols_q(x,y,day,quad):
    nd=day.max()+1; xs=(x-x.mean())/x.std(); cols=[xs]+([xs**2] if quad else [])
    D=[(day==j).astype(float) for j in range(1,nd)]
    X=np.column_stack([np.ones(len(y))]+cols+D); b,*_=np.linalg.lstsq(X,y,rcond=None); r=y-X@b; rss=float(r@r); n,p=X.shape
    o=dict(rms=np.sqrt(rss/n),aicc=aicc(rss,n,p))
    if quad: s2=rss/(n-p); se=np.sqrt(s2*np.linalg.inv(X.T@X)[2,2]); t=b[2]/se; o.update(t=float(t),p=float(2*stats.t.sf(abs(t),n-p)))
    return o
rows=[]
for s,g in sets.items():
    T=g["T"].to_numpy(); y=g.y.to_numpy(); u=sorted(g.test_date.unique()); day=g.test_date.map({x:i for i,x in enumerate(u)}).to_numpy(); r=rho(T)
    X={"T (K)":T,"1/T":1/T,"1/rho_L":1/r,"q^0.5 ~ rho^-0.5 (fixed mdot)":r**-0.5}
    dpok=g.dpm.notna().all() and (g.dpm>0).all()
    if dpok: X["sqrt(dP_main) measured (=(rho u^2/2)^0.5)"]=np.sqrt(g.dpm.to_numpy())
    for nm,x in X.items():
        l=ols_q(x,y,day,False); q=ols_q(x,y,day,True)
        rows.append(dict(set=s,n=len(g),x=nm,rms_lin=l["rms"],aicc_lin=l["aicc"],rms_quad=q["rms"],aicc_quad=q["aicc"],quad_t=q["t"],quad_p=q["p"]))
T3=pd.DataFrame(rows); T3.to_csv(OUT/"t183_3_density_momentum_fits.csv",index=False)
t170=pd.read_csv(OUT/"t170_transform_fits.csv"); t170=t170[t170.x.isin(["T (K)","1/T"])]
chk=T3[T3.x.isin(["T (K)","1/T"])].merge(t170,on=["set","x"],suffixes=("","_t170")); res["3_check_vs_t170_max_abs_aicc_diff"]=float(max(abs(chk.aicc_lin-chk.aicc_lin_t170).max(),abs(chk.aicc_quad-chk.aicc_quad_t170).max()))
# dP column sanity
dd=JA.groupby("test_date").apply(lambda g:pd.Series(dict(n=len(g),dP_bar_mean=g.dpm.mean()/1e5,dP_bar_slope_per100K=np.polyfit(g["T"],g.dpm/1e5,1)[0]*100 if len(g)>2 else np.nan,
     rho_slope_pct_per100K=-100*0.7*100/rho(g["T"].mean()),r_dp_T=np.corrcoef(g["T"],g.dpm)[0,1] if len(g)>2 else np.nan)))
dd.to_csv(OUT/"t183_3_dp_main_by_day.csv"); res["3_dp_main"]=dd.round(3).to_dict("index")
res["3_rho"]=dict(rho_300=float(rho(300)),rho_450=float(rho(450)),rho_590=float(rho(590)))
fig,ax=plt.subplots(1,2,figsize=(10,4))
for nm,mk in [("T (K)","o"),("1/rho_L","s"),("1/T","^")]:
    d=T3[(T3.x==nm)&(T3.set!="10-15")]; ax[0].plot(d.set,d.aicc_quad,mk,label=nm)
ax[0].set_ylabel("AICc (quadratic)"); ax[0].legend(); ax[0].tick_params(axis="x",rotation=20)
for u in sw.test_date.unique():
    g=sw[sw.test_date==u]; ax[1].scatter(1/rho(g["T"].to_numpy())*1e3,g.y,s=12,label=u)
ax[1].set_xlabel("1000/rho_L [m3/kg]"); ax[1].set_ylabel("EI_NOx g/kg"); ax[1].legend(fontsize=7)
plt.tight_layout(); plt.savefig(OUT/"t183_3_density_momentum.png",dpi=130); plt.close()

# ---------------- (4) HEFA shift test ----------------
def quadfit(df):
    T=df["T"].to_numpy(); y=df.y.to_numpy(); u=sorted(df.test_date.unique()); day=df.test_date.map({x:i for i,x in enumerate(u)}).to_numpy()
    x=(T-450)/100; X=design([x,x**2],day); b,*_=np.linalg.lstsq(X,y,rcond=None); nd=len(u)
    w=np.array([(day==j).mean() for j in range(nd)]); off=np.r_[0,b[3:]]; a=b[0]+w@off
    lo,hi=T.min(),T.max(); 
    return lambda t:a+b[1]*((np.clip(t,lo,hi)-450)/100)+b[2]*((np.clip(t,lo,hi)-450)/100)**2,(lo,hi)
DT=np.arange(-80,81,1.0)
def shiftfit(f,H,mode,hday_off=False):
    T=H["T"].to_numpy(); y=H.y.to_numpy(); day=H.test_date.to_numpy(); best=None
    grid=DT if mode in("both","dT") else [0.]
    for dT in grid:
        g=f(T+dT)
        if mode in("both","A"):
            if hday_off:
                X=design([g],day)    # y = c0 + A g + day offsets (additive)
                bb,*_=np.linalg.lstsq(X,y,rcond=None); r=y-X@bb; Aamp=bb[1]
            else:
                Aamp=float(g@y/(g@g)); r=y-Aamp*g
        else: Aamp=1.; r=y-g
        rss=float(r@r)
        if best is None or rss<best[0]: best=(rss,dT,Aamp)
    return best
Jet=BAND[BAND.fuel=="Jet A"]; Jet=Jet[Jet.groupby("test_date").case.transform("count")>=2]
HE=BAND[BAND.fuel=="HEFA"].copy()
f0,rng0=quadfit(Jet); r4=dict(jet_n=int(len(Jet)),jet_days=int(Jet.test_date.nunique()),jet_T_range=[float(rng0[0]),float(rng0[1])],hefa_n=int(len(HE)),hefa_days=int(HE.test_date.nunique()),
   hefa_T_range=[float(HE["T"].min()),float(HE["T"].max())])
point={}
for mode,off in [("both",False),("A",False),("dT",False),("both",True)]:
    rss,dT,Aamp=shiftfit(f0,HE,mode,off); point[f"{mode}{'+hday_off' if off else ''}"]=dict(rss=rss,dT=float(dT),A=float(Aamp))
r4["point"]=point
# bootstrap: Jet A days, HEFA days, then cases within day (two-stage); Jet A curve refitted
def boot4(mode,off):
    out=[]
    jd=Jet.test_date.unique(); hd=HE.test_date.unique(); gj={k:v for k,v in Jet.groupby("test_date")}; gh={k:v for k,v in HE.groupby("test_date")}
    for _ in range(B):
        pj=rng.choice(len(jd),len(jd)); ph=rng.choice(len(hd),len(hd))
        J=pd.concat([gj[jd[j]].iloc[rng.integers(0,len(gj[jd[j]]),len(gj[jd[j]]))].assign(test_date=f"{jd[j]}#{i}") for i,j in enumerate(pj)])
        H=pd.concat([gh[hd[j]].iloc[rng.integers(0,len(gh[hd[j]]),len(gh[hd[j]]))].assign(test_date=f"{hd[j]}#{i}") for i,j in enumerate(ph)])
        try: f,_=quadfit(J); rss,dT,Aamp=shiftfit(f,H,mode,off); out.append((dT,Aamp))
        except Exception: out.append((np.nan,np.nan))
    return np.array(out)
bs4={}
for mode,off in [("both",False),("A",False),("dT",False)]:
    v=boot4(mode,off); k=mode; bs4[k]=v
    r4[f"boot_{k}"]=dict(dT_ci=nanci(v[:,0]),A_ci=nanci(v[:,1]),dT_median=float(np.nanmedian(v[:,0])),frac_at_grid_edge=float(np.mean(np.abs(v[:,0])>=79.5)))
    r4[f"boot_{k}"]["P_dT_in_5_10"]=float(np.mean((v[:,0]>=5)&(v[:,0]<=10))); r4[f"boot_{k}"]["P_dT_in_20_26"]=float(np.mean((v[:,0]>=20)&(v[:,0]<=26)))
    r4[f"boot_{k}"]["P_dT_ge_15"]=float(np.mean(v[:,0]>=15))
# profile RSS over dT with A free (both) for plot
T=HE["T"].to_numpy(); y=HE.y.to_numpy(); prof=[]
for dT in DT:
    g=f0(T+dT); Aamp=g@y/(g@g); prof.append(float(((y-Aamp*g)**2).sum()))
prof=np.array(prof); n=len(y); aic=n*np.log(prof/n)
r4["profile_dT_within_2AIC_units_of_min"]=[float(DT[aic<=aic.min()+2].min()),float(DT[aic<=aic.min()+2].max())]
pd.DataFrame(dict(dT=DT,rss=prof)).to_csv(OUT/"t183_4_profile.csv",index=False)
# within-day HEFA slopes for context
fig,ax=plt.subplots(1,2,figsize=(10,4)); tt=np.linspace(290,580,200)
ax[0].scatter(Jet["T"],Jet.y,s=8,c="grey",label="Jet A band"); 
for u in HE.test_date.unique(): g=HE[HE.test_date==u]; ax[0].scatter(g["T"],g.y,s=14,label=f"HEFA {u}")
ax[0].plot(tt,f0(tt),"k-",lw=1,label="Jet A quad (avg day)")
pb=point["both"]; ax[0].plot(tt,pb["A"]*f0(tt+pb["dT"]),"r--",label=f"A={pb['A']:.2f}, dT={pb['dT']:.0f} K"); ax[0].legend(fontsize=6); ax[0].set_xlabel("T_fuel K"); ax[0].set_ylabel("EI_NOx g/kg")
ax[1].plot(DT,aic-aic.min()); ax[1].axvspan(5,10,alpha=.2,label="viscosity 5-10 K"); ax[1].axvspan(20,26,alpha=.2,color="C1",label="volatility 20-26 K"); ax[1].set_ylim(0,20)
ax[1].set_xlabel("dT K"); ax[1].set_ylabel("delta AIC (A free)"); ax[1].legend(fontsize=7)
plt.tight_layout(); plt.savefig(OUT/"t183_4_hefa_shift.png",dpi=130); plt.close()
res["4_hefa_shift"]=r4
json.dump(res,open(OUT/"t183_results.json","w"),indent=1,default=float)
print(json.dumps(res,indent=1,default=float))
