"""T194 items 1-2: UHC lean-end slope and CO/NOx coupling by phi band. Jet A, pilot_and_main, P4 0.5-1.5 MPa (1 MPa set), stored data.
Day-offset dummies (pooled within-day OLS), day bootstrap B=2000 seed 0, days with >=2 cases in the band. Slopes per 100 K.
Run: .venv/bin/python docs/analysis/journal_program_2026-12-17/t194_stats.py"""
from pathlib import Path
import numpy as np, pandas as pd, json
R=Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis"); OUT=R/"docs/analysis/journal_program_2026-12-17"
B=2000; rng=np.random.default_rng(0)
em=pd.read_csv(R/"data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv",usecols=["case","mode","ei_nox_g_kg","ei_co_g_kg","ei_uhc_g_kg","uhc_ppm_wet","phi_metered"])
cs=pd.read_csv(R/"data/processed/cases.csv",usecols=["case","test_date","fuel","t_fuel_avg_k","p4_pa"])
A=cs.merge(em,on="case"); A["test_date"]=A.test_date.astype(str); A=A.rename(columns={"t_fuel_avg_k":"T","phi_metered":"phi"})
JA=A[(A["mode"]=="pilot_and_main")&A.p4_pa.between(.5e6,1.5e6)&(A.fuel=="Jet A")].dropna(subset=["T","phi","ei_nox_g_kg","ei_co_g_kg"]).copy()
JA["lnN"]=np.log(JA.ei_nox_g_kg); JA["lnC"]=np.log(JA.ei_co_g_kg); JA["Tc"]=JA["T"]/100
def ols(cols,y,day):
    u=np.unique(day); D=[(day==j).astype(float) for j in u[1:]]; X=np.column_stack([np.ones(len(day))]+cols+D)
    return np.linalg.lstsq(X,y,rcond=None)[0]
def ci(v): v=v[np.isfinite(v)]; return [float(np.percentile(v,2.5)),float(np.percentile(v,97.5))]
def dayboot(df,stat):
    days=df.test_date.unique(); g={k:v for k,v in df.groupby("test_date")}; out=[]
    for _ in range(B):
        pick=rng.choice(len(days),len(days)); s=pd.concat([g[days[j]].assign(test_date=f"{days[j]}#{i}") for i,j in enumerate(pick)])
        try: out.append(stat(s))
        except Exception: out.append(np.nan)
    return np.array(out)
def keep2(x): return x[x.groupby("test_date").case.transform("count")>=2]
def sl(y): return lambda d: ols([d.Tc.to_numpy()],d[y].to_numpy(),d.test_date.to_numpy())[1]
def ratio(d): return sl("lnC")(d)/sl("lnN")(d)
def direct(d): return ols([d.lnN.to_numpy()],d.lnC.to_numpy(),d.test_date.to_numpy())[1]
res={}
# ---------- item 2: bands
bands=[("0.51-0.60",.51,.60),("0.47-0.51",.47,.51),("0.42-0.47",.42,.47),("<0.42",0,.42)]
rows=[]
for bn,lo,hi in bands:
    x=keep2(JA[(JA.phi>=lo)&((JA.phi<hi)|(hi==.60)&(JA.phi<=hi))]); nd=x.test_date.nunique()
    r=dict(band=bn,n=len(x),days=nd,Trange=f"{x['T'].min():.0f}-{x['T'].max():.0f}")
    for nm,f in [("lnNOx",sl("lnN")),("lnCO",sl("lnC")),("ratio",ratio),("direct",direct)]:
        v=f(x); b=dayboot(x,f); lo_,hi_=ci(b); r[nm]=v; r[nm+"_lo"]=lo_; r[nm+"_hi"]=hi_
    rows.append(r)
BT=pd.DataFrame(rows); BT.to_csv(OUT/"t194_band_coupling.csv",index=False); print(BT.round(3).to_string())
# ---------- item 1: UHC
L=keep2(JA[(JA.phi<.42)].dropna(subset=["ei_uhc_g_kg"])); M=keep2(JA[(JA.phi>=.47)&(JA.phi<.51)].dropna(subset=["ei_uhc_g_kg"]))
def uhcs(D,pos=0.0):
    out={}
    D=D.copy(); P=D[D.ei_uhc_g_kg>pos].copy(); P["lnU"]=np.log(P.ei_uhc_g_kg); P=keep2(P)
    f=sl("lnU"); out["n"]=len(P); out["days"]=P.test_date.nunique(); out["neg_or_floor_dropped"]=int(len(D)-len(P))
    out["slope"]=f(P); out["lo"],out["hi"]=ci(dayboot(P,f)); return out,P
U=[]
for nm,D in [("lean <0.42",L),("matched 0.47-0.51",M)]:
    for fl,lab in [(0.0,"EI>0"),(0.05,"EI>0.05 g/kg"),(0.10,"EI>0.10 g/kg")]:
        o,_=uhcs(D,fl); o.update(band=nm,cut=lab); U.append(o)
    # linear slope in g/kg per 100 K using all cases incl. negatives
    D=D.copy(); f=lambda d: ols([d.Tc.to_numpy()],d.ei_uhc_g_kg.to_numpy(),d.test_date.to_numpy())[1]
    b=dayboot(D,f); U.append(dict(band=nm,cut="linear g/kg per 100 K, all cases incl. negative",n=len(D),days=D.test_date.nunique(),neg_or_floor_dropped=0,slope=f(D),lo=ci(b)[0],hi=ci(b)[1]))
    U.append(dict(band=nm,cut="level: median EI_UHC g/kg; n(EI<=0); median uhc_ppm_wet",n=len(D),days=D.test_date.nunique(),neg_or_floor_dropped=int((D.ei_uhc_g_kg<=0).sum()),slope=float(D.ei_uhc_g_kg.median()),lo=float(D.uhc_ppm_wet.median()),hi=np.nan))
UT=pd.DataFrame(U); UT.to_csv(OUT/"t194_uhc_slopes.csv",index=False); print(UT.round(3).to_string())
# ---------- figure
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,2,figsize=(9,3.4)); x=np.arange(len(BT))
for nm,c,o in [("lnNOx","C0",-.12),("lnCO","C3",.12)]:
    ax[0].errorbar(x+o,BT[nm],yerr=[(BT[nm]-BT[nm+"_lo"]).clip(lower=0),(BT[nm+"_hi"]-BT[nm]).clip(lower=0)],fmt="o",c=c,label=nm.replace("ln","ln "))
ax[0].set_xticks(x); ax[0].set_xticklabels([f"{b}\n({n} cases, {d} d)" for b,n,d in zip(BT.band,BT.n,BT.days)],fontsize=7); ax[0].axhline(0,c="k",lw=.5)
ax[0].set_ylim(-1,1); ax[0].set_ylabel("slope per 100 K"); ax[0].legend(fontsize=7); ax[0].set_title("Within-day T slopes by phi band (95 % day bootstrap)",fontsize=8)
for xx,(nm,cut) in enumerate([("lean <0.42","EI>0"),("matched 0.47-0.51","EI>0")]):
    r=UT[(UT.band==nm)&(UT.cut==cut)].iloc[0]; ax[1].errorbar(xx,r.slope,yerr=[[r.slope-r.lo],[r.hi-r.slope]],fmt="o",c="C2")
ax[1].set_xticks([0,1]); ax[1].set_xticklabels(["lean <0.42","matched 0.47-0.51"]); ax[1].axhline(0,c="k",lw=.5); ax[1].set_xlim(-.5,1.5); ax[1].set_ylim(-1,0.5)
ax[1].set_title("ln EI_UHC slope per 100 K (EI_UHC > 0 only)",fontsize=8); plt.tight_layout(); plt.savefig(OUT/"t194_band_slopes.png",dpi=130)
