"""T139: Jet A measured NOx slope robustness. Set = case_manifest.csv slope_set (== F13 selection of scripts/slope_bootstrap.py, 92 cases/12 days).
x = t_fuel_avg_k, y = ei_nox_g_kg (emissions_cases.csv U3 run). Day bootstrap: resample test_date with replacement, B=2000, seed 0.
Day FE: resampled days keep separate intercepts (duplicates are distinct days). Two-seg: continuous hinge y=a_day+b1 x+b2 max(x-c,0);
c by 1 K grid search (>=5 points each side) on the point estimate; bootstrap sd uses the break FIXED at 449 K (t115) to keep it cheap."""
import numpy as np, pandas as pd
R="/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/"
D=R+"docs/analysis/reviewer_2026-12-15/"
m=pd.read_csv(D+"case_manifest.csv"); m=m[(m.slope_set==True)&(m.fuel=="Jet A")].copy()
m["era"]=m.test_date.str[:4].map(lambda y:"2020-21" if y in("2020","2021") else y)
m["w"]=1.0
B,SEED,BK=2000,0,449.0
def dm(v,day,w):  # weighted within-day demean
    s=pd.Series(v*w).groupby(day).transform("sum")/pd.Series(w).groupby(day).transform("sum")
    return v-s.to_numpy()
def fit(x,y,day,w,fe,hinge=None):
    if fe: x=dm(x,day,w); y=dm(y,day,w); h=None if hinge is None else dm(hinge,day,w)
    else:
        mx=np.average(x,weights=w); my=np.average(y,weights=w); x=x-mx;y=y-my;h=None if hinge is None else hinge-np.average(hinge,weights=w)
    X=x[:,None] if h is None else np.c_[x,h]
    sw=np.sqrt(w); b,*_=np.linalg.lstsq(X*sw[:,None],y*sw,rcond=None)
    r=(y-X@b)*sw; return b,float(r@r)
def point(g,fe,two):
    x,y,day,w=g.t_fuel_avg_k.to_numpy(),g.ei_nox_g_kg.to_numpy(),g.test_date.to_numpy(),g.w.to_numpy()
    if not two: return fit(x,y,day,w,fe)[0][0]
    xs=np.sort(x); best=None
    for c in np.arange(np.ceil(xs[5]),np.floor(xs[-6])+1,1.0) if len(x)>=12 else []:
        b,s=fit(x,y,day,w,fe,np.maximum(x-c,0))
        if best is None or s<best[0]: best=(s,c,b)
    if best is None: return (np.nan,np.nan,np.nan)
    return (best[2][0],best[2][0]+best[2][1],best[1])  # below, above, break
def boot(g,fe,two,B=B):
    days=g.test_date.unique(); G=len(days)
    if G<3: return (np.nan,)*(2 if two else 1)
    rng=np.random.default_rng(SEED); parts={d:g[g.test_date==d] for d in days}; out=[]
    for _ in range(B):
        pick=rng.integers(0,G,G); gg=pd.concat([parts[days[i]].assign(test_date=f"{days[i]}#{k}") for k,i in enumerate(pick)])
        x,y,day,w=gg.t_fuel_avg_k.to_numpy(),gg.ei_nox_g_kg.to_numpy(),gg.test_date.to_numpy(),gg.w.to_numpy()
        if np.ptp(x)<1e-6: continue
        try:
            if two:
                b,_=fit(x,y,day,w,fe,np.maximum(x-BK,0)); out.append((b[0],b[0]+b[1]))
            else: out.append((fit(x,y,day,w,fe)[0][0],))
        except Exception: pass
    o=np.array(out); return tuple(o.std(0,ddof=1)) if len(o)>50 else (np.nan,)*o.shape[1]
subsets={"(a) all":m}
for e in ["2020-21","2022","2025","2026"]: subsets[f"(b) era {e} only"]=m[m.era==e]
flag=(m.drift_flag==True)|(m.short_window==True)|m["flags"].notna()
fcols=[c for c in m.columns if "closure" in c.lower() or "flag" in c.lower()]
subsets["(c) flagged removed"]=m[~flag]
for e in ["2020-21","2022","2025","2026"]: subsets[f"(d) leave out {e}"]=m[m.era!=e]
mw=m.copy(); n26=(mw.era=="2026").sum(); od=mw[mw.era!="2026"]
tw=len(od)/od.test_date.nunique()  # mean day weight (cases) of other days
for d,gd in mw[mw.era=="2026"].groupby("test_date"): mw.loc[gd.index,"w"]=tw/len(gd)
subsets["(e) 2026 days down-weighted"]=mw
rows=[]
for k,g in subsets.items():
    ng,nd=len(g),g.test_date.nunique()
    r=dict(subset=k,n=ng,days=nd)
    for fe,t in((False,"OLS"),(True,"FE")):
        r[t]=point(g,fe,False); r[t+"_sd"]=boot(g,fe,False)[0]
        tb=point(g,fe,True); r[t+"_lo"],r[t+"_hi"],r[t+"_brk"]=tb
        # fixed-break slopes + sd
        x,y,day,w=g.t_fuel_avg_k.to_numpy(),g.ei_nox_g_kg.to_numpy(),g.test_date.to_numpy(),g.w.to_numpy()
        b=fit(x,y,day,w,fe,np.maximum(x-BK,0))[0]; r[t+"_lo449"],r[t+"_hi449"]=b[0],b[0]+b[1]
        s=boot(g,fe,True); r[t+"_lo449_sd"],r[t+"_hi449_sd"]=s
    rows.append(r)
T=pd.DataFrame(rows); T.to_csv(D+"t139_slope_robustness.csv",index=False)
pd.set_option("display.width",250,"display.max_columns",40); print(T.round(4).T.to_string()); print("flag cols",fcols,"n flagged",flag.sum(),"tw",tw)
