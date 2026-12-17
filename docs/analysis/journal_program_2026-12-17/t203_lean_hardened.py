"""T203: hardening of the lean-end CO fall (Jet A, pilot_and_main, 1 MPa, phi<0.42). Stored data only, seed 0, B=2000.
Run: .venv/bin/python docs/analysis/journal_program_2026-12-17/t203_lean_hardened.py"""
import json
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
OUT = R/"docs/analysis/journal_program_2026-12-17"; B, SEED = 2000, 0
l = pd.read_csv(R/"docs/analysis/reviewer_2026-12-16/t164b_lean_cases.csv")
em = pd.read_csv(R/"data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv", usecols=["case","carbon_closure_out","drift_flag","carbon_balance_pct_sheet"])
l = l.merge(em, on="case"); l["T"] = l.t_fuel_avg_k; l["phi"] = l.phi_metered; l["day"] = l.day.astype(str)
l["closure_flag"] = np.where(l.carbon_closure_out, "closure_out", np.where(l.drift_flag, "drift", "ok"))
res = {}
tab = l.sort_values(["day","T"])[["case","day","phi","T","ei_co_g_kg","ei_nox_g_kg","ei_uhc_g_kg","carbon_balance_pct_sheet","closure_flag"]].rename(columns={"T":"t_fuel_k"})
tab.round(4).to_csv(OUT/"t203_lean_cases.csv", index=False)
# (1) plots
days = sorted(l.day.unique()); cols = dict(zip(days, ["tab:blue","tab:orange","tab:green","tab:red","tab:purple"]))
fig, ax = plt.subplots(1,3,figsize=(15,4.8))
for a,(c,lab) in zip(ax,[("ei_co_g_kg","EI_CO [g/kg]"),("ei_nox_g_kg","EI_NOx [g/kg]"),("ei_uhc_g_kg","EI_UHC [g/kg]")]):
    for dday,g in l.groupby("day"):
        g=g.sort_values("T"); a.plot(g["T"],g[c],"-o",c=cols[dday],ms=5,lw=.8,label=dday)
        for _,r in g.iterrows(): a.annotate(f"{r.phi:.3f}",(r["T"],r[c]),fontsize=6,xytext=(3,3),textcoords="offset points",color=cols[dday])
    a.set_xlabel("fuel T [K]"); a.set_ylabel(lab)
ax[0].legend(fontsize=7); fig.suptitle("Lean Jet A cases (phi<0.42, 1 MPa), labels = phi_metered"); fig.tight_layout(); fig.savefig(OUT/"t203_lean_by_day.png",dpi=130); plt.close(fig)

# (2) regression ln CO ~ phi + T + day offsets; day bootstrap
def fit(g, y, fe=True, phi=True):
    lab = g["_k"].to_numpy() if "_k" in g else g.day.to_numpy()
    X = [g["T"].to_numpy()-0]; names=["T"]
    if phi: X.append(g.phi.to_numpy()); names.append("phi")
    X = np.column_stack(X); yy = g[y].to_numpy() if isinstance(y,str) else y
    if fe:
        s = pd.Series(lab); X = X - pd.DataFrame(X).groupby(lab).transform("mean").to_numpy()
        yy = yy - pd.Series(yy).groupby(lab).transform("mean").to_numpy()
    else:
        X = np.column_stack([np.ones(len(X)), X]); names=["c"]+names
    b = np.linalg.lstsq(X, yy, rcond=None)[0]; return dict(zip(names,b))
BOOTN=[0]
def boot(g, y, **kw):
    rng = np.random.default_rng(SEED); ud = g.day.unique(); out=[]
    for _ in range(B):
        parts=[]
        for k,p in enumerate(rng.choice(ud,len(ud))):
            x=g[g.day==p].copy(); x["_k"]=k; parts.append(x)
        h=pd.concat(parts)
        # screen degenerate resamples: need >=2 distinct informative days (T range > 20 K) and non-singular design
        inf=sum(1 for d_ in h._k.unique() if np.ptp(h[h._k==d_]["T"])>20)
        if inf<2: continue
        try: out.append(fit(h,y,**kw))
        except Exception: pass
    o=pd.DataFrame(out).dropna(); BOOTN[0]=len(o); return o
def summ(g,y,label,**kw):
    b=fit(g,y,**kw); o=boot(g,y,**kw); r={}
    for k in b:
        if k=="c": continue
        r[k]=dict(est=b[k],sd=float(o[k].std()),lo=float(o[k].quantile(.025)),hi=float(o[k].quantile(.975)))
    r['n_valid_boot']=BOOTN[0]; res[label]=r; return r
g=l.copy(); g["lnco"]=np.log(g.ei_co_g_kg)
summ(g,"lnco","ln CO ~ T + phi + day offsets")
summ(g,"lnco","ln CO ~ T + phi, pooled (no day offsets)",fe=False)
summ(g,"lnco","ln CO ~ T + day offsets (no phi)",phi=False)
# residual contrast: remove phi effect (within-day phi slope), compare cold vs hot level means
bphi=fit(g,"lnco")["phi"]; g["lnco_adj"]=g.lnco-bphi*(g.phi-g.phi.mean())
cold=g[(g["T"]-366).abs()<25]; hot=g[(g["T"]-589).abs()<25]
def contrast(g0):
    c=g0[(g0["T"]-366).abs()<25]; h=g0[(g0["T"]-589).abs()<25]
    return np.exp(h.lnco_adj.mean()-c.lnco_adj.mean())-1 if len(c) and len(h) else np.nan
raw=hot.ei_co_g_kg.mean()/cold.ei_co_g_kg.mean()-1
rng=np.random.default_rng(SEED); bs=[]
ud=g.day.unique()
for _ in range(B):
    h=pd.concat([g[g.day==p] for p in rng.choice(ud,len(ud))]); bs.append(contrast(h))
bs=np.array(bs); 
res["levels"]=dict(cold_n=len(cold),hot_n=len(hot),cold_mean=cold.ei_co_g_kg.mean(),hot_mean=hot.ei_co_g_kg.mean(),raw_change=raw,
   cold_phi=cold.phi.mean(),hot_phi=hot.phi.mean(),phi_adj_change=contrast(g),phi_adj_boot_nan_frac=float(np.isnan(bs).mean()),
   phi_adj_ci=list(np.nanpercentile(bs,[2.5,97.5])),phi_adj_sd=float(np.nanstd(bs)))
# (3) within-day pairs
pairs=[]
for dday,x in g.groupby("day"):
    for _,c in x[x["T"]<400].iterrows():
        for _,h in x[x["T"]>500].iterrows():
            if abs(c.phi-h.phi)<=0.02: pairs.append(dict(day=dday,cold_case=int(c.case),hot_case=int(h.case),phi_cold=c.phi,phi_hot=h.phi,T_cold=c["T"],T_hot=h["T"],
              co_cold=c.ei_co_g_kg,co_hot=h.ei_co_g_kg,co_ratio=h.ei_co_g_kg/c.ei_co_g_kg,uhc_cold=c.ei_uhc_g_kg,uhc_hot=h.ei_uhc_g_kg,nox_ratio=h.ei_nox_g_kg/c.ei_nox_g_kg,hot_flag=h.closure_flag))
P=pd.DataFrame(pairs); P.round(4).to_csv(OUT/"t203_pairs.csv",index=False)
# best one-to-one matching per day (nearest phi)
res["pairs"]=P.round(4).to_dict("records")
if len(P):
    # nearest-phi one-to-one: use the three same-day pairs sharing phi rank
    m=P.loc[P.groupby("cold_case").apply(lambda q:(q.phi_cold-q.phi_hot).abs().idxmin())]
    m=m.loc[m.groupby("hot_case").apply(lambda q:(q.phi_cold-q.phi_hot).abs().idxmin())]
    res["pairs_matched"]=m.round(4).to_dict("records"); lr=np.log(m.co_ratio)
    res["pairs_summary"]=dict(n=len(m),geo_mean_ratio=float(np.exp(lr.mean())),min=float(m.co_ratio.min()),max=float(m.co_ratio.max()),sd_ln=float(lr.std(ddof=1)) if len(m)>1 else None,
        mean_dphi=float((m.phi_hot-m.phi_cold).mean()))
    # phi correction of the pairs with the within-day phi slope
    adj=lr-bphi*(m.phi_hot-m.phi_cold); res["pairs_summary"]["geo_mean_ratio_phi_adj"]=float(np.exp(adj.mean()))
# day sd of ln CO residual after phi,T (cross-day uncertainty)
b=fit(g,"lnco",fe=False); X=np.column_stack([np.ones(len(g)),g["T"],g.phi]); r=g.lnco-X@np.array([b["c"],b["T"],b["phi"]])
res["day_sd_resid_lnco"]=float(r.groupby(g.day).mean().std(ddof=1)); res["resid_sd_lnco"]=float(r.std(ddof=3))
# (4) UHC floor sensitivity
variants={}
g["co_uhc"]=g.ei_co_g_kg+g.ei_uhc_g_kg
g["co_uhc_floor"]=g.ei_co_g_kg+g.ei_uhc_g_kg.where(g.ei_uhc_g_kg>=0.05,0)
g["lnco_uhc"]=np.log(g.co_uhc); g["lnco_uhc_floor"]=np.log(g.co_uhc_floor)
for lab,col,sub in [("CO","lnco",g),("CO+UHC","lnco_uhc",g),("CO+UHC (UHC<0.05 set to 0)","lnco_uhc_floor",g)]:
    variants[lab]=summ(sub,col,"UHC variant: "+lab)
g5=g[g.ei_uhc_g_kg>=0.05].copy(); g5["lnuhc"]=np.log(g5.ei_uhc_g_kg)
res["n_uhc_below_0.05"]=int((g.ei_uhc_g_kg<0.05).sum())
variants["CO, cases with UHC>=0.05 only"]=summ(g5,"lnco","UHC variant: CO, UHC>=0.05 cases only")
variants["UHC alone, UHC>=0.05 only"]=summ(g5,"lnuhc","UHC variant: ln UHC, UHC>=0.05 only")
# (5) magnitude
dT=589-366; Tsl=res["ln CO ~ T + phi + day offsets"]["T"]
fall=lambda s:1-np.exp(s*dT)
reg=dict(fall=fall(Tsl["est"]),lo=fall(Tsl["hi"]),hi=fall(Tsl["lo"]))
o=boot(g,"lnco"); fb=1-np.exp(o["T"]*dT)
res["magnitude"]=dict(reg_fall_phi_T_dayFE=reg,reg_fall_boot_pct=list(np.percentile(fb,[2.5,97.5])),raw_fall_levels=-raw,phi_adj_fall=-res["levels"]["phi_adj_change"],
   phi_adj_fall_ci=[-res["levels"]["phi_adj_ci"][1],-res["levels"]["phi_adj_ci"][0]])
sens_ratio=0.883  # F60: sensible heat only, CO -11.7 %
base_model=l.co_baseline[(l["T"]>540)].mean()/l.co_baseline[(l["T"]<400)].mean()  # frozen baseline network on the lean cases
res["magnitude"]["baseline_model_hot_over_cold"]=float(base_model)
rows=[]
for lab,F,Flo,Fhi in [("regression (T,phi,day offsets)",reg["fall"],reg["lo"],reg["hi"]),
                      ("level means, phi-adjusted",-res["levels"]["phi_adj_change"],-res["levels"]["phi_adj_ci"][1],-res["levels"]["phi_adj_ci"][0]),
                      ("level means, raw",-raw,np.nan,np.nan)]:
    for sens,slab in [(1.0,"no deduction"),(sens_ratio,"sensible heat 0.883")]:
        Fx=lambda F_:1-(1-F_)/sens
        rows.append(dict(estimator=lab,sens=slab,fall=F,fall_lo=Flo,fall_hi=Fhi,fall_after_deduction=Fx(F),after_lo=Fx(Flo),after_hi=Fx(Fhi)))
M=pd.DataFrame(rows); M.round(3).to_csv(OUT/"t203_magnitude.csv",index=False)
res["magnitude_table"]=M.round(4).to_dict("records")
json.dump(res,open(OUT/"t203_results.json","w"),indent=1,default=float)
# figure: bound vs fall
fig,ax=plt.subplots(figsize=(7,3.8))
sel=M[M.sens=="sensible heat 0.883"].reset_index(drop=True)
for i,r in sel.iterrows():
    ax.errorbar(100*r.fall_after_deduction,i,xerr=[[100*(r.fall_after_deduction-r.after_lo)],[100*(r.after_hi-r.fall_after_deduction)]] if not np.isnan(r.after_lo) else None,fmt="ko",capsize=3)
ax.set_yticks(range(len(sel))); ax.set_yticklabels(sel.estimator,fontsize=8)
for f,c in [(0.06,"tab:green"),(0.11,"tab:blue"),(0.13,"tab:green"),(0.20,"tab:red")]: ax.axvline(100*f,c=c,ls="--",lw=1); ax.text(100*f,len(sel)-.45,f"f={f}",fontsize=7,c=c)
ax.set_xlabel("CO fall 366->589 K after sensible-heat deduction [%]  (pocket bound = 100 f)"); fig.tight_layout(); fig.savefig(OUT/"t203_magnitude.png",dpi=130)
print(json.dumps(res,indent=1,default=float)); print(M.round(3).to_string())
