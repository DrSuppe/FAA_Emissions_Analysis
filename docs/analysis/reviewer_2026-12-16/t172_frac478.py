"""T172: fraction of the 366->589 K NOx rise reached by 478 K. Reuses t169 data join and fit functions (exec of its header, lines 1-end of fit defs).
Run: .venv/bin/python docs/analysis/reviewer_2026-12-16/t172_frac478.py"""
from pathlib import Path
import numpy as np, pandas as pd, json
from scipy.optimize import minimize_scalar
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R=Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis"); OUT=R/"docs/analysis/reviewer_2026-12-16"
em=pd.read_csv(R/"data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv",usecols=["case","mode","ei_nox_g_kg","phi_metered"])
cs=pd.read_csv(R/"data/processed/cases.csv",usecols=["case","test_date","fuel","t_fuel_avg_k","p4_pa"])
d=cs.merge(em,on="case"); d=d[(d["mode"]=="pilot_and_main")&d.p4_pa.between(.5e6,1.5e6)&(d.fuel=="Jet A")&d.phi_metered.between(.47,.51)].dropna(subset=["ei_nox_g_kg","t_fuel_avg_k"]).copy()
d["test_date"]=d.test_date.astype(str); d=d.rename(columns={"t_fuel_avg_k":"T","ei_nox_g_kg":"y"})
full=d[d.groupby("test_date").case.transform("count")>=2].reset_index(drop=True)
sw=full[full.test_date.isin(["2026-10-15","2026-10-22"])].reset_index(drop=True)
T0=300.; TAUMAX=1000.
def design(T,day,nd,cols):
    D=np.zeros((len(T),nd-1))
    for j in range(1,nd): D[:,j-1]=(day==j)
    return np.column_stack([np.ones(len(T))]+cols+([D] if nd>1 else []))
def _fit_lin(X,y):
    b=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X@b; return b,float(r@r)
def fit(T,y,day,form):
    """returns dict(rss,k,pars,pred_fn) ; day = int codes 0..nd-1"""
    nd=len(np.unique(day)); n=len(y)
    w=np.array([(day==j).sum() for j in range(nd)])/n
    def finish(b,extra,kshape,cols_fn):
        off=np.r_[0,b[len(b)-(nd-1):]] if nd>1 else np.zeros(1)
        shift=float(w@off)           # centre offsets (n-weighted mean zero)
        return off-shift,shift
    if form=="linear":
        X=design(T,day,nd,[T-T0]); b,rss=_fit_lin(X,y); k=2
        off,sh=finish(b,0,0,0); a=b[0]+sh; return dict(rss=rss,k=k+nd-1,a=a,s=b[1],off=off,f=lambda t:a+b[1]*(t-T0))
    if form=="quad":
        X=design(T,day,nd,[T-T0,(T-T0)**2]); b,rss=_fit_lin(X,y); k=3
        off,sh=finish(b,0,0,0); a=b[0]+sh; return dict(rss=rss,k=k+nd-1,a=a,b1=b[1],b2=b[2],off=off,f=lambda t:a+b[1]*(t-T0)+b[2]*(t-T0)**2)
    if form=="hinge":
        best=None
        for tb in np.arange(330.,571.,1.):
            if (T<tb).sum()<4 or (T>=tb).sum()<4: continue
            X=design(T,day,nd,[np.minimum(T-tb,0),np.maximum(T-tb,0)]); b,rss=_fit_lin(X,y)
            if best is None or rss<best[0]: best=(rss,tb,b)
        rss,tb,b=best; off,sh=finish(b,0,0,0); a=b[0]+sh
        return dict(rss=rss,k=4+nd-1,tb=tb,s1=b[1],s2=b[2],a=a,off=off,f=lambda t:a+b[1]*np.minimum(t-tb,0)+b[2]*np.maximum(t-tb,0))
    if form=="exp":
        def g(lt):
            tau=np.exp(lt); X=design(T,day,nd,[1-np.exp(-(T-T0)/tau)]); return _fit_lin(X,y)
        grid=np.linspace(np.log(3),np.log(TAUMAX),60); v=[g(l)[1] for l in grid]; i=int(np.argmin(v))
        lo,hi=grid[max(i-1,0)],grid[min(i+1,len(grid)-1)]
        r=minimize_scalar(lambda l:g(l)[1],bounds=(lo,hi),method="bounded",options={"xatol":1e-6})
        lt=r.x if r.fun<=v[i] else grid[i]; b,rss=g(lt); tau=float(np.exp(lt))
        off,sh=finish(b,0,0,0); a=b[0]+sh; bb=b[1]
        return dict(rss=rss,k=3+nd-1,a=a,b=bb,tau=tau,asym=a+bb,off=off,atbound=bool(tau>0.98*TAUMAX),
                    f=lambda t:a+bb*(1-np.exp(-(t-T0)/tau)))
def aicc(rss,n,k):
    kk=k+1; return n*np.log(rss/n)+2*kk+2*kk*(kk+1)/(n-kk-1) if n-kk-1>0 else np.nan
def codes(g): u=sorted(g.test_date.unique()); return g.test_date.map({x:i for i,x in enumerate(u)}).to_numpy()
def run(g,form): return fit(g["T"].to_numpy(),g.y.to_numpy(),codes(g),form)
def ex_metrics(f,tau,b,a):
    s350=(f(350.)-f(300.))/50.; half=T0+tau*np.log(2); fr=(f(450.)-f(366.))/(f(589.)-f(366.))
    return s350,half,fr

import numpy as np
print("matched band all cases",len(d),"days",d.test_date.nunique(),"full",len(full))
rows=[]
# raw level means
lv={366:d[(d["T"]-366).abs()<=15],478:d[(d["T"]-478).abs()<=15],589:d[(d["T"]-589).abs()<=25]}
for k,g in lv.items(): print(k,len(g),round(g.y.mean(),2),sorted(g.test_date.unique()))
print("589 cases:",lv[589][["case","test_date","T","y","phi_metered","p4_pa"]].to_string())
for k,g in lv.items(): rows.append(dict(item="raw level mean",level=k,n=len(g),value=g.y.mean(),days=g.test_date.nunique()))
# level means with day offsets
L=pd.concat([g.assign(lev=k) for k,g in lv.items()])
cnt=L.groupby("test_date").case.transform("count"); Ls=L[cnt>=2].reset_index(drop=True)
def levfit(g):
    dd=sorted(g.test_date.unique()); day=g.test_date.map({x:i for i,x in enumerate(dd)}).to_numpy(); nd=len(dd)
    Lm=np.column_stack([(g.lev==k).astype(float) for k in (366,478,589)])
    D=np.column_stack([(day==j).astype(float) for j in range(1,nd)]) if nd>1 else np.zeros((len(g),0))
    X=np.column_stack([Lm,D]); y=g.y.to_numpy()
    b=np.linalg.lstsq(X,y,rcond=None)[0]
    off=np.r_[0,b[3:]]; w=np.bincount(day,minlength=nd)/len(g); sh=float(w@off)
    m=b[:3]+sh; return m
m=levfit(Ls); print("levels with day offsets (n=%d, days %d)"%(len(Ls),Ls.test_date.nunique()),m)
rng=np.random.default_rng(0); B=2000; bm=[]; bf=[]
for _ in range(B):
    g2=pd.concat([x.iloc[rng.integers(0,len(x),len(x))] for _,x in Ls.groupby("test_date")])
    if g2.lev.nunique()<3: continue
    try: mm=levfit(g2)
    except Exception: continue
    bm.append(mm); bf.append((mm[1]-mm[0])/(mm[2]-mm[0]))
bm=np.array(bm); bf=np.array(bf)
for i,k in enumerate((366,478,589)): rows.append(dict(item="level mean, day offsets",level=k,n=int((Ls.lev==k).sum()),value=m[i],lo=np.percentile(bm[:,i],2.5),hi=np.percentile(bm[:,i],97.5)))
fr=(m[1]-m[0])/(m[2]-m[0]); print("level-mean fraction",fr,"boot median/2.5/97.5/16/84",np.percentile(bf,[50,2.5,97.5,16,84]),"share with 589-366<=0.5:",(np.abs(bm[:,2]-bm[:,0])<0.5).mean())
rows.append(dict(item="fraction at 478 from day-offset level means",value=fr,lo=np.percentile(bf,2.5),hi=np.percentile(bf,97.5)))
rows.append(dict(item="rise 366->478, 478->589 (day-offset level means)",value=m[1]-m[0],lo=m[2]-m[1]))
# smooth fits
for sname,g in [("full set (n=%d)"%len(full),full),("sweep days",sw)]:
    for form in ["linear","hinge","exp","quad"]:
        r=run(g,form); f=r["f"]; fr=lambda t:(f(t)-f(366.))/(f(589.)-f(366.))
        extra=("tb=%.0f"%r["tb"]) if form=="hinge" else ""
        print(sname,form,"frac450 %.3f frac478 %.3f rise %.2f f366 %.2f f478 %.2f f589 %.2f"%(fr(450.),fr(478.),f(589.)-f(366.),f(366.),f(478.),f(589.)),extra)
        rows.append(dict(item="smooth fit "+form,set=sname,frac450=fr(450.),frac478=fr(478.),rise=f(589.)-f(366.),note=extra))
# bootstrap (case, within-day) of smooth-fit frac478 on full set
res={f:[] for f in ["linear","hinge","exp","quad"]}
for _ in range(1000):
    g2=pd.concat([x.iloc[rng.integers(0,len(x),len(x))] for _,x in full.groupby("test_date")])
    for form in res:
        try:
            f=run(g2,form)["f"]; res[form].append((f(478.)-f(366.))/(f(589.)-f(366.)))
        except Exception: pass
for form,v in res.items():
    p=np.percentile(v,[2.5,50,97.5]); print("case-boot frac478",form,p.round(3)); rows.append(dict(item="case-boot frac478 "+form,value=p[1],lo=p[0],hi=p[2]))
pd.DataFrame(rows).to_csv(OUT/"t172_frac478.csv",index=False)
# t140-style: no p4 filter, nearest level within 25 K
em2=pd.read_csv(R/"data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv",usecols=["case","mode","ei_nox_g_kg","phi_metered"])
c2=pd.read_csv(R/"data/processed/cases.csv",usecols=["case","test_date","fuel","t_fuel_avg_k","p4_pa"])
e=c2.merge(em2,on="case"); e=e[(e.fuel=="Jet A")&(e["mode"]=="pilot_and_main")&(e.ei_nox_g_kg>0)&e.phi_metered.between(.47,.51)]
for lvl in (366,589):
    h=e[((e.t_fuel_avg_k-lvl).abs()<=25)&((e.t_fuel_avg_k-lvl).abs()<=(e.t_fuel_avg_k-(589 if lvl==366 else 366)).abs())]
    print("t140-style",lvl,len(h),round(h.ei_nox_g_kg.mean(),2),"p4 MPa",sorted((h.p4_pa/1e6).round(2).unique())[:12],"days",sorted(h.test_date.astype(str).unique()))
    if lvl==589: print(h[["case","test_date","t_fuel_avg_k","ei_nox_g_kg","p4_pa"]].to_string())
