"""T186: N2O trend validation: noise floor, CO/CO2/H2O interference, background reading.
Run: .venv/bin/python docs/analysis/reviewer_2026-12-16/t186_n2o_validation.py   (reads /Volumes/crank PRNs read-only)
Selection = T181 (pilot_and_main, p4 0.5-1.5 MPa, matched band: Jet A/HEFA phi_metered 0.47-0.51, GS190 0.51-0.56; days with >=2 cases).
Window = [t_start,t_end] of emissions_cases.csv applied to PRN rows, deduplicated on the spectrum name keep-first (as recipe_comparison.py)."""
from pathlib import Path
import re, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R=Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis"); OUT=R/"docs/analysis/reviewer_2026-12-16"
rng=np.random.default_rng(0); B=2000
em=pd.read_csv(R/"data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv",
  usecols=["case","mode","phi_metered","n2o_ppm_mean","no_ppm_wet","co_ppm_wet","co2_pct_wet","h2o_pct_wet","t_start","t_end","n_window"])
cs=pd.read_csv(R/"data/processed/cases.csv",usecols=["case","test_date","fuel","t_fuel_avg_k","p4_pa","ftir_prn_file"])
d=cs.merge(em,on="case"); d=d[(d["mode"]=="pilot_and_main")&d.p4_pa.between(.5e6,1.5e6)].dropna(subset=["t_fuel_avg_k"]).copy()
d["test_date"]=d.test_date.astype(str); d["T"]=d.t_fuel_avg_k
G={"JetA":("Jet A",.47,.51),"HEFA":("HEFA",.47,.51),"GS190":("GS190",.51,.56)}
def sel(g):
    f,lo,hi=G[g]; x=d[(d.fuel==f)&(d.phi_metered>=lo)&(d.phi_metered<=hi)]
    return x[x.groupby("test_date").case.transform("count")>=2].copy()
sets={g:sel(g) for g in G}
# ---------------- PRN access
cache={}
def prn(day,name):
    key=(day,name)
    if key in cache: return cache[key]
    p=Path("/Volumes/crank/data/FAA-HFC")/day.replace("-","")/"Emissions"/(name if name.endswith(".prn") else name+".prn")
    df=pd.read_csv(p,sep="\t",dtype=str,index_col=False)
    df["ts"]=pd.to_datetime(df.iloc[:,1]+" "+df.iloc[:,2],format="%m/%d/%Y %H:%M:%S.%f")
    df=df[~df.iloc[:,0].str.contains("BKG",na=False)].drop_duplicates(df.columns[0],keep="first")
    def col(pat):
        for c in df.columns[3:]:
            if re.match(pat,c) and not c.endswith((" average"," stdev")) and "autorange" not in c: return c
    names={"n2o":col(r"N2O"),"co":col(r"CO ppm|CO \(500\)"),"co2":col(r"CO2%"),"h2o":col(r"H2O%"),"no":col(r"NO (191C|\(350)")}
    out=pd.DataFrame({"ts":df.ts})
    for k,c in names.items(): out[k]=pd.to_numeric(df[c],errors="coerce") if c else np.nan
    cache[key]=(out,names); return cache[key]
def lag1(v):
    v=v-v.mean(); return (v[1:]*v[:-1]).sum()/(v*v).sum() if len(v)>3 else np.nan
rows=[]
for g,x in sets.items():
    for _,r in x.iterrows():
        try: pr,names=prn(r.test_date,r.ftir_prn_file)
        except Exception as e: print("PRN fail",r.test_date,r.ftir_prn_file,e); continue
        w=pr[(pr.ts>=pd.Timestamp(r.t_start))&(pr.ts<=pd.Timestamp(r.t_end))].dropna(subset=["n2o"])
        if len(w)<10: continue
        cc=w[["n2o","co"]].dropna(); cn=w[["n2o","no"]].dropna(); c2=w[["n2o","co2"]].dropna()
        rows.append(dict(group=g,case=r.case,day=r.test_date,T=r["T"],phi=r.phi_metered,n=len(w),n2o_prn_mean=w.n2o.mean(),n2o_csv=r.n2o_ppm_mean,
           n2o_sd=w.n2o.std(),n2o_lag1=lag1(w.n2o.values),co_sd=w.co.std(),co_mean=w.co.mean(),
           r_n2o_co_1hz=cc.corr().iloc[0,1] if len(cc)>5 else np.nan,r_n2o_no_1hz=cn.corr().iloc[0,1] if len(cn)>5 else np.nan,r_n2o_co2_1hz=c2.corr().iloc[0,1] if len(c2)>5 else np.nan))
w1=pd.DataFrame(rows); w1["sem_indep"]=w1.n2o_sd/np.sqrt(w1.n)
w1["neff"]=w1.n*(1-w1.n2o_lag1.clip(-.9,.9))/(1+w1.n2o_lag1.clip(-.9,.9)); w1["sem_ar1"]=w1.n2o_sd/np.sqrt(w1.neff.clip(lower=1))
w1=w1.merge(d[["case","co_ppm_wet","co2_pct_wet","h2o_pct_wet","no_ppm_wet"]],on="case")
w1.to_csv(OUT/"t186_window_noise.csv",index=False)
print("max |prn mean - csv mean| (ppm):",(w1.n2o_prn_mean-w1.n2o_csv).abs().describe()[["50%","max"]].to_dict())
# ---------------- (1) noise floor
J=w1[w1.group=="JetA"].copy()
print("Jet A matched: windows",len(J),"days",J.day.nunique(),"median n",J.n.median())
nz={"jetA_window_sd_median":J.n2o_sd.median(),"jetA_window_sd_p10":J.n2o_sd.quantile(.1),"jetA_window_sd_p90":J.n2o_sd.quantile(.9),
    "lag1_median":J.n2o_lag1.median(),"sem_indep_median":J.sem_indep.median(),"sem_ar1_median":J.sem_ar1.median(),"n_median":J.n.median()}
def clusters(x,tol=15):
    out=[];lab=pd.Series(-1,index=x.index)
    for day,g in x.groupby("day"):
        g=g.assign(ph=g.phi.round(2)).sort_values("T")
        for ph,h in g.groupby("ph"):
            h=h.sort_values("T"); cur=[];k=0
            for i,t in zip(h.index,h["T"]):
                if cur and t-h.loc[cur[0],"T"]>tol: out.append(cur);cur=[]
                cur.append(i)
            if cur: out.append(cur)
    return out
def rep_sd(x):
    cl=[c for c in clusters(x) if len(c)>=2]
    ss=sum(x.loc[c,"n2o_prn_mean"].var(ddof=1)*(len(c)-1) for c in cl); dof=sum(len(c)-1 for c in cl)
    return (np.sqrt(ss/dof) if dof else np.nan),len(cl),dof,cl
for g in G:
    x=w1[w1.group==g]
    if len(x)<3: continue
    s,nc,dof,cl=rep_sd(x); nz[f"{g}_replicate_sd"]=s; nz[f"{g}_replicate_groups"]=nc; nz[f"{g}_replicate_dof"]=dof
    print(g,"replicate sd",s,"groups",nc,"dof",dof)
    if g=="JetA":
        pd.DataFrame([dict(day=x.loc[c[0],"day"],phi=round(x.loc[c[0],"phi"],2),n=len(c),T_range=x.loc[c,"T"].max()-x.loc[c,"T"].min(),n2o_mean=x.loc[c,"n2o_prn_mean"].mean(),n2o_sd=x.loc[c,"n2o_prn_mean"].std(),n2o_vals=";".join(f"{v:.3f}" for v in x.loc[c,"n2o_prn_mean"])) for c in cl]).to_csv(OUT/"t186_replicate_groups.csv",index=False)
# trend: within-day slope, residual sd, day-cluster bootstrap, bin difference significance
def daysl(x,ycol="n2o_prn_mean"):
    num=den=0.;res=[]
    for _,g in x.groupby("day"):
        if len(g)<2: continue
        t=g["T"]-g["T"].mean(); y=g[ycol]-g[ycol].mean(); num+=(t*y).sum(); den+=(t*t).sum()
    return 100*num/den
sl=daysl(J); days=[g for _,g in J.groupby("day")]
bs=[]
for _ in range(B):
    idx=rng.integers(0,len(days),len(days)); xx=pd.concat([days[i].assign(day=f"{i}_{k}") for k,i in enumerate(idx)]); bs.append(daysl(xx))
nz.update(slope_per100K=sl,slope_lo=np.percentile(bs,2.5),slope_hi=np.percentile(bs,97.5))
# residual sd after day-offset + common slope
J["res"]=0.
for day,g in J.groupby("day"):
    J.loc[g.index,"res"]=(g.n2o_prn_mean-g.n2o_prn_mean.mean())-sl/100*(g["T"]-g["T"].mean())
dof=len(J)-J.day.nunique()-1; nz["resid_sd_after_trend"]=np.sqrt((J.res**2).sum()/dof)
lo=J[J["T"].between(290,340)].n2o_prn_mean; hi=J[J["T"].between(560,620)].n2o_prn_mean
nz.update(bin_lo_mean=lo.mean(),bin_lo_n=len(lo),bin_lo_sd=lo.std(),bin_hi_mean=hi.mean(),bin_hi_n=len(hi),bin_hi_sd=hi.std(),bin_diff=hi.mean()-lo.mean())
sed=np.sqrt(lo.var()/len(lo)+hi.var()/len(hi)); nz["bin_diff_se_welch"]=sed; nz["bin_diff_over_se"]=(hi.mean()-lo.mean())/sed
nz["bin_diff_over_window_sd"]=(lo.mean()-hi.mean())/J.n2o_sd.median()
# slope over the 100 K step vs single window noise
nz["slope_over_window_sd"]=abs(sl)/J.n2o_sd.median(); nz["slope_over_replicate_sd"]=abs(sl)/nz.get("JetA_replicate_sd",np.nan)
# ---------------- (2) interference
def resid(y,Xs):
    X=np.column_stack([np.ones(len(y))]+Xs); b=np.linalg.lstsq(X,y,rcond=None)[0]; return y-X@b
def pcorr(x,a,b,ctrl):
    """partial correlation of a,b after removing day dummies + ctrl columns (list)"""
    D=pd.get_dummies(x.day,drop_first=True).values.astype(float)
    Z=[D[:,i] for i in range(D.shape[1])]+[x[c].values for c in ctrl]
    ra=resid(x[a].values,Z); rb=resid(x[b].values,Z); r=np.corrcoef(ra,rb)[0,1]; return r,ra,rb
def pc_boot(x,a,b,ctrl):
    ds=[g for _,g in x.groupby("day")]; out=[]
    for _ in range(B):
        idx=rng.integers(0,len(ds),len(ds)); xx=pd.concat([ds[i].assign(day=f"{i}_{k}") for k,i in enumerate(idx)])
        try: out.append(pcorr(xx,a,b,ctrl)[0])
        except Exception: pass
    return np.nanpercentile(out,2.5),np.nanpercentile(out,97.5)
for x in (w1,):
    x["lnco"]=np.log(x.co_ppm_wet.where(x.co_ppm_wet>0)); x["lnno"]=np.log(x.no_ppm_wet.where(x.no_ppm_wet>0))
irows=[]
for g in G:
    x=w1[w1.group==g].dropna(subset=["n2o_prn_mean","co_ppm_wet","co2_pct_wet","h2o_pct_wet","lnco"]).copy()
    if len(x)<8: continue
    for lab,ctrl,b in [("N2O~CO | day",[],"co_ppm_wet"),("N2O~CO | day,T",["T"],"co_ppm_wet"),("N2O~lnCO | day,T",["T"],"lnco"),
                       ("N2O~CO | day,T,CO2,H2O",["T","co2_pct_wet","h2o_pct_wet"],"co_ppm_wet"),("N2O~CO2 | day,T",["T"],"co2_pct_wet"),
                       ("N2O~H2O | day,T",["T"],"h2o_pct_wet"),("N2O~lnNO | day,T",["T"],"lnno"),("N2O~T | day",[],"T")]:
        r,ra,rb=pcorr(x,"n2o_prn_mean",b,ctrl); lo_,hi_=pc_boot(x,"n2o_prn_mean",b,ctrl)
        irows.append(dict(group=g,test=lab,n=len(x),days=x.day.nunique(),r=r,ci_lo=lo_,ci_hi=hi_))
        if g=="JetA" and lab=="N2O~CO | day,T": PR=(ra,rb)
    # slope of N2O on T with and without CO covariate (day dummies)
    D=pd.get_dummies(x.day,drop_first=True).values.astype(float)
    for lab,cv in [("T only",["T"]),("T + CO",["T","co_ppm_wet"]),("T + CO,CO2,H2O",["T","co_ppm_wet","co2_pct_wet","h2o_pct_wet"])]:
        X=np.column_stack([np.ones(len(x)),D]+[x[c].values for c in cv]); b=np.linalg.lstsq(X,x.n2o_prn_mean.values,rcond=None)[0]
        irows.append(dict(group=g,test="slope per 100K, "+lab,n=len(x),days=x.day.nunique(),r=100*b[1+D.shape[1]]))
    # per sweep day
    for day,h in x.groupby("day"):
        if h["T"].max()-h["T"].min()>100 and len(h)>=6:
            r,_,_=pcorr(h.assign(day=day),"n2o_prn_mean","co_ppm_wet",["T"]) if False else (np.corrcoef(resid(h.n2o_prn_mean.values,[h["T"].values]),resid(h.co_ppm_wet.values,[h["T"].values]))[0,1],0,0)
            sN=100*np.polyfit(h["T"],h.n2o_prn_mean,1)[0]; sC=100*np.polyfit(h["T"],h.lnco,1)[0]
            irows.append(dict(group=g,test=f"sweep day {day}: partial r(N2O,CO|T); slope N2O/100K; dlnCO/100K",n=len(h),days=1,r=r,ci_lo=sN,ci_hi=sC))
I=pd.DataFrame(irows); I.to_csv(OUT/"t186_interference.csv",index=False)
# 1 Hz within-window cross-talk
xt={g:dict(r_co_median=w1[w1.group==g].r_n2o_co_1hz.median(),r_co_iqr=(w1[w1.group==g].r_n2o_co_1hz.quantile(.25),w1[w1.group==g].r_n2o_co_1hz.quantile(.75)),
   r_no_median=w1[w1.group==g].r_n2o_no_1hz.median(),r_co2_median=w1[w1.group==g].r_n2o_co2_1hz.median(),n=len(w1[w1.group==g])) for g in G}
# ---------------- (3) background
brow=[]
for (day,name) in sorted({(r.test_date,r.ftir_prn_file) for g in sets.values() for _,r in g.iterrows()}):
    try: pr,_=prn(day,name)
    except Exception: continue
    first=d[(d.test_date==day)&(d.ftir_prn_file==name)].t_start.map(pd.Timestamp).min()
    pre=pr[pr.ts<first].dropna(subset=["n2o"]); 
    cold=pr[(pr.co2<0.12)&(pr.co<5)].dropna(subset=["n2o"])  # non-combustion rows anywhere in file
    for lab,s in (("before first window",pre),("CO2<0.12% & CO<5 ppm, whole file",cold)):
        if len(s): brow.append(dict(day=day,subset=lab,n=len(s),n2o_mean=s.n2o.mean(),n2o_sd=s.n2o.std(),n2o_median=s.n2o.median(),co2_pct_mean=s.co2.mean(),h2o_pct_mean=s.h2o.mean(),co_ppm_mean=s.co.mean()))
Bk=pd.DataFrame(brow); Bk.to_csv(OUT/"t186_background.csv",index=False)
# ---------------- print
pd.set_option("display.width",250,"display.float_format","{:.4g}".format,"display.max_rows",300)
print(pd.Series(nz).to_string()); print(I.to_string()); print(xt); print(Bk.to_string())
pd.Series(nz).to_csv(OUT/"t186_noise_summary.csv",header=["value"])
# ---------------- figure
fig,ax=plt.subplots(2,2,figsize=(11,8)); cm=plt.get_cmap("tab10")
for j,(day,g) in enumerate(J.groupby("day")):
    ax[0,0].errorbar(g["T"],g.n2o_prn_mean,yerr=g.sem_ar1,fmt="o",ms=4,color=cm(j%10),label=day,lw=.8)
ax[0,0].set_xlabel("T_fuel [K]");ax[0,0].set_ylabel("window-mean N2O [ppm]");ax[0,0].legend(fontsize=6,ncol=2);ax[0,0].set_title("Jet A matched; bars = 1 sd of mean (AR1)")
ax[0,1].hist(J.n2o_sd,bins=20,color="C0");ax[0,1].axvline(J.n2o_sd.median(),color="k");ax[0,1].set_xlabel("within-window sd of 1 Hz N2O [ppm]");ax[0,1].set_title("noise per spectrum")
ax[1,0].plot(PR[1],PR[0],"o",ms=4);ax[1,0].set_xlabel("CO residual (after day, T) [ppm]");ax[1,0].set_ylabel("N2O residual [ppm]")
ax[1,0].set_title(f"partial r = {np.corrcoef(PR[0],PR[1])[0,1]:.2f}")
for j,(day,g) in enumerate(Bk[Bk.subset.str.startswith("before")].groupby("day")): ax[1,1].bar(j,g.n2o_mean.iloc[0],yerr=g.n2o_sd.iloc[0],color=cm(j%10))
ax[1,1].set_xticks(range(Bk[Bk.subset.str.startswith("before")].day.nunique()));ax[1,1].set_xticklabels(Bk[Bk.subset.str.startswith("before")].day,rotation=60,fontsize=6)
ax[1,1].axhline(0.337,color="k",ls=":");ax[1,1].set_ylabel("N2O before first window [ppm]");ax[1,1].set_title("pre-run reading (dotted: ambient, recalled)")
fig.tight_layout();fig.savefig(OUT/"t186_n2o_validation.png",dpi=130)
# ---------------- (2b) cross-talk bound: 1 Hz within-window slope vs between-case slope, and slope with CO term removed (appended)
J=w1[w1.group=="JetA"].copy(); J["s1hz"]=J.r_n2o_co_1hz*J.n2o_sd/J.co_sd
t=J.s1hz.dropna(); print("1 Hz dN2O/dCO within windows: median %.4f mean %.4f se %.4f (n=%d windows)"%(t.median(),t.mean(),t.std()/np.sqrt(len(t)),len(t)))
def slT_CO(x):
    D=pd.get_dummies(x.day,drop_first=True).values.astype(float); X=np.column_stack([np.ones(len(x)),D,x["T"],x.co_ppm_wet])
    b=np.linalg.lstsq(X,x.n2o_prn_mean.values,rcond=None)[0]; return 100*b[-2],b[-1]
pt=slT_CO(J); dd=[g for _,g in J.groupby("day")]; bb=[]
for _ in range(B):
    idx=rng.integers(0,len(dd),len(dd)); xx=pd.concat([dd[i].assign(day=f"{i}_{k}") for k,i in enumerate(idx)])
    try: bb.append(slT_CO(xx))
    except Exception: pass
bb=np.array(bb); print("Jet A slope with CO term: %.4f per 100K [%.4f, %.4f]; CO coefficient %.4f ppm/ppm [%.4f, %.4f]"%(pt[0],*np.percentile(bb[:,0],[2.5,97.5]),pt[1],*np.percentile(bb[:,1],[2.5,97.5])))
J["n2o_leakcorr"]=J.n2o_prn_mean-0.0026*J.co_ppm_wet
print("leak-corrected (0.0026 ppm/ppm) slope per 100K: %.4f"%daysl(J.assign(),"n2o_leakcorr"))
