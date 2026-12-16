"""T169: saturating (exponential) vs hinge vs linear vs quadratic for EI_NOx(T_fuel). Stored data only, seed 0.
Run: .venv/bin/python docs/analysis/reviewer_2026-12-16/t169_saturating_fit.py
Model with day offsets solved by variable projection: nonlinear params (tau or break) on a grid, the rest by OLS.
Offsets are centred so the n-weighted mean offset is zero (a+b is the asymptote of the average day).
Singleton days (n=1) are dropped from the full set (an offset would absorb them): 89 of 91 cases."""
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
FORMS=["linear","hinge","exp","quad"]
sets={"10-15 alone":sw[sw.test_date=="2026-10-15"],"10-22 alone":sw[sw.test_date=="2026-10-22"],"both sweep days (common shape, day offset)":sw,"full set (common shape, day offsets)":full}
rows=[]; fits={}
for sname,g in sets.items():
    n=len(g)
    for form in FORMS:
        r=run(g,form); fits[(sname,form)]=r
        row=dict(set=sname,n=n,form=form,k_total=r["k"]+1,rms=np.sqrt(r["rss"]/n),aicc=aicc(r["rss"],n,r["k"]))
        for key in ("a","s","b1","b2","s1","s2","tb","b","tau","asym"):
            if key in r: row[key]=r[key]
        if form=="exp": row["tau_at_bound"]=r["atbound"]
        rows.append(row)
tab=pd.DataFrame(rows)
tab["dAICc_vs_best"]=tab.groupby("set").aicc.transform(lambda s:s-s.min())
tab.to_csv(OUT/"t169_fits.csv",index=False)
pd.set_option("display.width",250); pd.set_option("display.max_columns",30); pd.set_option("display.float_format","{:.4g}".format); print(tab.to_string())
# AICc exp - hinge
for s in sets: 
    t=tab[tab.set==s].set_index("form"); print(s,"AICc(exp)-AICc(hinge) =",round(t.loc["exp","aicc"]-t.loc["hinge","aicc"],2))
# (2) bootstraps
rng=np.random.default_rng(0); B=2000
def metrics(r):
    s350,half,fr=ex_metrics(r["f"],r["tau"],r["b"],r["a"]); return dict(tau=r["tau"],asym=r["asym"],s0=r["b"]/r["tau"],s350=s350,half=half,frac450=fr,bound=r["atbound"])
def pct(x):
    x=np.asarray(x,float); return np.percentile(x,[2.5,16,50,84,97.5])
boot={}
# day bootstrap, full set
days=sorted(full.test_date.unique()); parts={dd:full[full.test_date==dd] for dd in days}; out=[]
for _ in range(B):
    pick=rng.integers(0,len(days),len(days)); gs=[]
    for j,i in enumerate(pick): p=parts[days[i]].copy(); p["test_date"]=f"d{j}"; gs.append(p)
    g=pd.concat(gs); 
    if g["T"].nunique()<5: continue
    out.append(metrics(run(g,"exp")))
boot["full: day bootstrap"]=pd.DataFrame(out)
# within-day case bootstrap
def case_boot(g,label,joint=True):
    out=[]; dd=sorted(g.test_date.unique())
    for _ in range(B):
        g2=pd.concat([x.iloc[rng.integers(0,len(x),len(x))] for _,x in g.groupby("test_date")])
        out.append(metrics(run(g2,"exp")))
    boot[label]=pd.DataFrame(out)
case_boot(sw,"sweep days joint: case bootstrap")
for dd in ["2026-10-15","2026-10-22"]: case_boot(sw[sw.test_date==dd],f"{dd} alone: case bootstrap")
brow=[]
for lab,df in boot.items():
    for m in ["tau","asym","s0","s350","half","frac450"]:
        p=pct(df[m]); brow.append(dict(boot=lab,metric=m,p2_5=p[0],p16=p[1],p50=p[2],p84=p[3],p97_5=p[4],frac_tau_at_bound=df.bound.mean(),B=len(df)))
bt=pd.DataFrame(brow); bt.to_csv(OUT/"t169_bootstrap.csv",index=False); print(bt.to_string())
# tau difference between days (case bootstrap, independent days)
a=boot["2026-10-15 alone: case bootstrap"].tau.to_numpy(); b=boot["2026-10-22 alone: case bootstrap"].tau.to_numpy()
dl=np.log(a)-np.log(b); print("log(tau15/tau22) 95%:",np.percentile(dl,[2.5,50,97.5]),"P(tau15>tau22)",(dl>0).mean())
dh=(300+a*np.log(2))-(300+b*np.log(2)); print("T_half diff 15-22 pct 2.5/50/97.5",np.percentile(dh,[2.5,50,97.5]))
# (3) truncation of 10-22 (and 10-15 alone for reference)
trows=[]
for dd in ["2026-10-22","2026-10-15"]:
    g0=sw[sw.test_date==dd]
    for tm in (None,478,450,420):
        g=g0 if tm is None else g0[g0["T"]<=tm]
        h=run(g,"hinge"); e=run(g,"exp"); l=run(g,"linear"); q=run(g,"quad")
        s350,half,fr=ex_metrics(e["f"],e["tau"],e["b"],e["a"])
        # bootstrap tau interval for truncated set
        bs=[run(g.iloc[rng.integers(0,len(g),len(g))],"exp") for _ in range(300)]
        ta=[x["tau"] for x in bs]; asy=[x["asym"] for x in bs]
        trows.append(dict(day=dd,trunc="none" if tm is None else f"<= {tm}",n=len(g),hinge_break=h["tb"],exp_tau=e["tau"],exp_Thalf=half,exp_asym=e["asym"],exp_b_over_tau=e["b"]/e["tau"],
            exp_tau_at_bound=e["atbound"],tau_p16=np.percentile(ta,16),tau_p84=np.percentile(ta,84),asym_p16=np.percentile(asy,16),asym_p84=np.percentile(asy,84),
            aicc_exp=aicc(e["rss"],len(g),e["k"]),aicc_hinge=aicc(h["rss"],len(g),h["k"]),aicc_lin=aicc(l["rss"],len(g),l["k"]),aicc_quad=aicc(q["rss"],len(g),q["k"])))
tr=pd.DataFrame(trows); tr.to_csv(OUT/"t169_truncation.csv",index=False); print(tr.to_string())
# (4) headline numbers from point fits
hl={}
for sname in ["both sweep days (common shape, day offset)","full set (common shape, day offsets)"]:
    e=fits[(sname,"exp")]; s350,half,fr=ex_metrics(e["f"],e["tau"],e["b"],e["a"]); hl[sname]=dict(tau=e["tau"],Thalf=half,s350=s350,s0=e["b"]/e["tau"],asym=e["asym"],frac450=fr,f366=e["f"](366.),f589=e["f"](589.),f450=e["f"](450.))
print(json.dumps(hl,indent=1))
json.dump(hl,open(OUT/"t169_headline.json","w"),indent=1)
# figure
fig,ax=plt.subplots(1,3,figsize=(15,4.4)); tt=np.linspace(295,595,300)
cols={"linear":"gray","hinge":"tab:red","exp":"tab:blue","quad":"tab:green"}
for a_,(sname,dday) in zip(ax[:2],[("10-15 alone","2026-10-15"),("10-22 alone","2026-10-22")]):
    g=sw[sw.test_date==dday]; a_.plot(g["T"],g.y,"ko",ms=3.5)
    for f in FORMS: a_.plot(tt,fits[(sname,f)]["f"](tt),color=cols[f],label=f"{f}" + (f" (break {fits[(sname,f)]['tb']:.0f} K)" if f=="hinge" else (f" (tau {fits[(sname,f)]['tau']:.0f} K)" if f=="exp" else "")))
    a_.set_title(sname); a_.set_xlabel("t_fuel_avg (K)"); a_.set_ylabel("EI_NOx (g/kg)"); a_.legend(fontsize=7); a_.set_xlim(295,595)
# full set offset-removed
g=full; day=codes(g); e=fits[("full set (common shape, day offsets)","exp")]; h=fits[("full set (common shape, day offsets)","hinge")]
yadj=g.y.to_numpy()-e["off"][day]
for dd,gg in g.groupby("test_date"): ax[2].plot(gg["T"],yadj[gg.index],"o",ms=3.5,label=dd if len(gg)>=6 else None)
ax[2].plot(tt,e["f"](tt),"b-",label=f"exp tau {e['tau']:.0f} K, asym {e['asym']:.1f}"); ax[2].plot(tt,h["f"](tt),"r-",label=f"hinge break {h['tb']:.0f} K")
ax[2].axhline(e["asym"],color="b",ls=":"); ax[2].set_title("full set, day offsets removed"); ax[2].set_xlabel("t_fuel_avg (K)"); ax[2].legend(fontsize=6); ax[2].set_xlim(295,595)
fig.tight_layout(); fig.savefig(OUT/"t169_saturating_fit.png",dpi=110)
