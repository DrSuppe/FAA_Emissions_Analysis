"""T191: reconcile the phi dependence of the ln EI_NOx fuel-temperature slope (t183 item 2 interaction vs quorumA band slopes).
Stored data, seed 0, B=2000 day bootstrap. Run: .venv/bin/python docs/analysis/reviewer_2026-12-17/t191_phi_dependence.py
Slopes per 100 K; d per 0.1 phi per 100 K. Day offsets = dummies (pooled within-day OLS)."""
from pathlib import Path
import numpy as np, pandas as pd, json
R=Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis"); OUT=R/"docs/analysis/reviewer_2026-12-17"
B=2000; rng=np.random.default_rng(0)
em=pd.read_csv(R/"data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv",usecols=["case","mode","ei_nox_g_kg","phi_metered"])
cs=pd.read_csv(R/"data/processed/cases.csv",usecols=["case","test_date","fuel","t_fuel_avg_k","p4_pa"])
A=cs.merge(em,on="case"); A["test_date"]=A.test_date.astype(str)
A=A.rename(columns={"t_fuel_avg_k":"T","ei_nox_g_kg":"y","phi_metered":"phi"}).dropna(subset=["y","T","phi"])
PM=A[(A["mode"]=="pilot_and_main")&A.p4_pa.between(.5e6,1.5e6)].copy(); PM["lnE"]=np.log(PM.y)
JA=PM[PM.fuel=="Jet A"].copy()
def design(cols,day):
    u=np.unique(day); D=[(day==j).astype(float) for j in u[1:]]; return np.column_stack([np.ones(len(day))]+cols+D)
def ols(cols,y,day):
    X=design(cols,day); b,*_=np.linalg.lstsq(X,y,rcond=None); return b
def ci(v): v=v[np.isfinite(v)]; return [float(np.percentile(v,2.5)),float(np.percentile(v,97.5))]
def dayboot(df,stat):
    days=df.test_date.unique(); g={k:v for k,v in df.groupby("test_date")}; out=[]
    for _ in range(B):
        pick=rng.choice(len(days),len(days)); s=pd.concat([g[days[j]].assign(test_date=f"{days[j]}#{i}") for i,j in enumerate(pick)])
        try: out.append(stat(s))
        except Exception: out.append(np.nan)
    return np.array(out)
def keep2(x): return x[x.groupby("test_date").case.transform("count")>=2]
def slope(df): return ols([df["T"].to_numpy()/100],df.lnE.to_numpy(),df.test_date.to_numpy())[1]
def dint(df):
    ph=(df.phi.to_numpy()-.45)/.1; Tc=(df["T"].to_numpy()-450)/100
    return ols([ph,Tc,ph*Tc],df.lnE.to_numpy(),df.test_date.to_numpy())[3]
def cint(df):
    ph=(df.phi.to_numpy()-.45)/.1; Tc=(df["T"].to_numpy()-450)/100
    return ols([ph,Tc,ph*Tc],df.lnE.to_numpy(),df.test_date.to_numpy())[2]
BANDS=[("<0.40",0,.40),("0.40-0.44",.40,.44),("0.44-0.47",.44,.47),("0.47-0.51",.47,.51),("0.51-0.60",.51,.60)]
# --- t183 sweep-day set (rule copied from t183) ---
def groups(df):
    out=[]
    for dday,g in df.groupby("test_date"):
        g=g.sort_values("T"); cur=[]
        for i,r in g.iterrows():
            if cur and r["T"]-g.loc[cur[0],"T"]>=30: out.append((dday,cur)); cur=[]
            cur.append(i)
        if cur: out.append((dday,cur))
    return out
sw=[]
for dday,idx in groups(PM):
    g=PM.loc[idx]
    if len(g)>=4 and g.phi.max()-g.phi.min()>=.10: sw+=idx
S=PM.loc[sw].copy(); SJ=S[S.fuel=="Jet A"]
sets={"chemist: all Jet A days (n>=2/day in band)":JA,"t183 sweep set, all fuels (77)":S,"t183 sweep set, Jet A (42)":SJ}
res={"n":{k:int(len(v)) for k,v in sets.items()}}
rows=[]
for sn,D in sets.items():
    for bn,lo,hi in BANDS:
        x=keep2(D[(D.phi>=lo)&(D.phi<hi if hi<.6 else D.phi<=hi)]);
        if len(x)<4 or x.test_date.nunique()<1: continue
        nd=x.test_date.nunique()
        # case-level bootstrap within-day fallback not needed: day bootstrap
        s=slope(x); bs=dayboot(x,slope) if nd>1 else np.array([np.nan])
        # T range within day
        rg=x.groupby("test_date")["T"].agg(lambda t:t.max()-t.min())
        rows.append(dict(set=sn,band=bn,n=len(x),days=nd,slope=s,lo=ci(bs)[0] if nd>1 else np.nan,hi=ci(bs)[1] if nd>1 else np.nan,
                         T_min=x["T"].min(),T_max=x["T"].max(),mean_within_day_T_range=rg.mean(),sxx_share_top_day=float(((x.groupby("test_date")["T"].apply(lambda t:((t-t.mean())**2).sum()))/(x.groupby("test_date")["T"].apply(lambda t:((t-t.mean())**2).sum())).sum()).max())))
BT=pd.DataFrame(rows); BT.to_csv(OUT/"t191_band_slopes.csv",index=False); print(BT.round(3).to_string())
# --- interaction d on each set ---
drows=[]
for sn,D in {**sets,"chemist set, phi 0.36-0.60 (keep2)":keep2(JA),"chemist set, phi<0.47 only":keep2(JA[JA.phi<.47]),"chemist set, phi 0.44-0.60":keep2(JA[JA.phi>=.44])}.items():
    D=keep2(D); d=dint(D); bs=dayboot(D,dint)
    drows.append(dict(set=sn,n=len(D),days=D.test_date.nunique(),d=d,lo=ci(bs)[0],hi=ci(bs)[1],c_at_045=cint(D),
        slope_at_038=cint(D)+d*(-.7),slope_at_050=cint(D)+d*.5))
DT=pd.DataFrame(drows); DT.to_csv(OUT/"t191_interaction.csv",index=False); print(DT.round(3).to_string())
# --- band slopes as an alternative single model: separate band slopes (pooled, day offsets), on chemist set; trend of band slope vs phi centre
def bandmodel(D):
    D=keep2(D[(D.phi>=.36)&(D.phi<=.60)]); cols=[]; names=[]
    for bn,lo,hi in BANDS:
        ind=((D.phi>=lo)&(D.phi<hi)).to_numpy().astype(float); cols.append(ind*D["T"].to_numpy()/100); names.append(bn)
    cols.append(D.phi.to_numpy()/.1)
    return ols(cols,D.lnE.to_numpy(),D.test_date.to_numpy())[1:6],D
bm,_=bandmodel(JA); print("separate-slope model (chemist set, phi regressor):",dict(zip([b[0] for b in BANDS],np.round(bm,3))))
res["sep_slope_model"]=dict(zip([b[0] for b in BANDS],map(float,bm)))
# --- leverage: drop-one-day on d, chemist and t183 Jet A sets; hot lean level inventory ---
lev=[]
for sn,D in {"chemist Jet A":keep2(JA),"t183 sweep Jet A":SJ}.items():
    for dd in sorted(D.test_date.unique()):
        E=keep2(D[D.test_date!=dd])
        lev.append(dict(set=sn,dropped=dd,n_dropped=int((D.test_date==dd).sum()),d=dint(E)))
LV=pd.DataFrame(lev); LV.to_csv(OUT/"t191_drop_one_day.csv",index=False); print(LV.round(3).to_string())
lean=JA[JA.phi<.44]; inv=lean.assign(Tlev=pd.cut(lean["T"],[0,330,420,520,700],labels=["cold<330","mid330-420","warm420-520","hot>520"])).groupby(["Tlev","test_date"],observed=True).size().unstack(fill_value=0)
inv.to_csv(OUT/"t191_lean_inventory.csv"); print(inv)
print(JA[JA.phi<.44].groupby("test_date").agg(n=("T","size"),Tmin=("T","min"),Tmax=("T","max"),phimin=("phi","min"),phimax=("phi","max")).round(2))
# phi x T coverage: within-day T range by band in each day
JSON=OUT/"t191_results.json"; json.dump(res,open(JSON,"w"),indent=1)
# ======== part 2: why the sets disagree ========
print("\n=== part 2 ===")
J=keep2(JA[(JA.phi>=.36)&(JA.phi<=.60)])
def cols_q(df,quad=True):
    ph=(df.phi.to_numpy()-.45)/.1; Tc=(df["T"].to_numpy()-450)/100
    return [ph,Tc,ph*Tc]+([Tc**2] if quad else [])
def dq(df): return ols(cols_q(df),df.lnE.to_numpy(),df.test_date.to_numpy())[3]
def qq(df): return ols(cols_q(df),df.lnE.to_numpy(),df.test_date.to_numpy())[4]
bs=dayboot(J,dq); o=[dict(model="chemist set + T^2 term",d=dq(J),lo=ci(bs)[0],hi=ci(bs)[1],q=qq(J))]
SJk=keep2(SJ); bs=dayboot(SJk,dq); o.append(dict(model="t183 sweep Jet A + T^2",d=dq(SJk),lo=ci(bs)[0],hi=ci(bs)[1],q=qq(SJk)))
# chemist set minus the sweep-group cases (the 'T-sweep / mixed' cases only)
rest=keep2(J[~J.index.isin(SJ.index)]); bs=dayboot(rest,dint); o.append(dict(model="chemist set minus sweep cases (n=%d)"%len(rest),d=dint(rest),lo=ci(bs)[0],hi=ci(bs)[1],q=np.nan))
# days with within-day T range >=100 K, any phi
rg=J.groupby("test_date")["T"].agg(lambda t:t.max()-t.min()); wide=J[J.test_date.isin(rg[rg>=100].index)]
bs=dayboot(wide,dint); o.append(dict(model="days with T range>=100 K (n=%d, %d days)"%(len(wide),wide.test_date.nunique()),d=dint(wide),lo=ci(bs)[0],hi=ci(bs)[1],q=np.nan))
Q=pd.DataFrame(o); Q.to_csv(OUT/"t191_interaction_variants.csv",index=False); print(Q.round(3).to_string())
# day structure of the chemist set: n, T range, phi range, share of Sxx(T)
st=J.groupby("test_date").apply(lambda g:pd.Series(dict(n=len(g),T_lo=g["T"].min(),T_hi=g["T"].max(),phi_lo=g.phi.min(),phi_hi=g.phi.max(),Sxx_T_100K2=((g["T"]-g["T"].mean())**2).sum()/1e4,in_t183=int(g.index.isin(SJ.index).sum()))))
st["Sxx_share"]=st.Sxx_T_100K2/st.Sxx_T_100K2.sum(); st.to_csv(OUT/"t191_day_structure.csv"); print(st.round(2).to_string())
# lean (phi<0.44) hot (T>520) cases
print(JA[(JA.phi<.44)&(JA["T"]>520)][["test_date","T","phi","y"]].round(3).to_string())
# band slopes with bands defined on the chemist set but split by T window to show T range
