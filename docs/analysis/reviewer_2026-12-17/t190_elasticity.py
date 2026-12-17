"""T190: reconcile the two-mode d ln CO/d ln NOx (t181 as-run -1.84 vs t184 paired -0.81) and baseline (-3.0 vs -2.2). Stored data only.
Run: .venv/bin/python docs/analysis/reviewer_2026-12-17/t190_elasticity.py"""
from pathlib import Path
import numpy as np, pandas as pd
R=Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis"); T16=R/"docs/analysis/reviewer_2026-12-16"
pd.set_option("display.width",250,"display.float_format","{:.4g}".format)
em=pd.read_csv(R/"data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv",usecols=["case","mode","phi_metered","co_ppm_wet","no_ppm_wet","no2_ppm_wet"])
cs=pd.read_csv(R/"data/processed/cases.csv",usecols=["case","test_date","fuel","t_fuel_avg_k","p4_pa"])
d=cs.merge(em,on="case"); d=d[(d["mode"]=="pilot_and_main")&d.p4_pa.between(.5e6,1.5e6)].dropna(subset=["t_fuel_avg_k"]).copy()
d["test_date"]=d.test_date.astype(str); d["T"]=d.t_fuel_avg_k
x=d[(d.fuel=="Jet A")&(d.phi_metered>=.47)&(d.phi_metered<=.51)]; x=x[x.groupby("test_date").case.transform("count")>=2].copy()
def within(g,col):  # pooled within-day OLS slope per 100 K, days n>=2
    sxy=sxx=0
    for _,h in g.groupby("test_date"):
        if len(h)<2: continue
        t=h["T"]-h["T"].mean(); sxy+=(t*(h[col]-h[col].mean())).sum(); sxx+=(t*t).sum()
    return 100*sxy/sxx
def load(run):
    m=pd.read_csv(R/"data/processed/calibration"/run/"model_final.csv",usecols=["case","X_CO","X_NO","X_NO2","mdot_air_kg_s","mdot_fuel_main_kg_s","mdot_fuel_pilot_primary_kg_s","mdot_fuel_pilot_secondary_kg_s","t3_k","p4_pa","t_fuel_main_k"])
    m["ln_co"]=np.log(m.X_CO); m["ln_nox"]=np.log(m.X_NO+m.X_NO2)
    m["phi_in"]=(m.mdot_fuel_main_kg_s+m.mdot_fuel_pilot_primary_kg_s+m.mdot_fuel_pilot_secondary_kg_s)/m.mdot_air_kg_s
    m["ln_phi"]=np.log(m.phi_in); m["ln_air"]=np.log(m.mdot_air_kg_s); m["ln_t3"]=np.log(m.t3_k); m["ln_p4"]=np.log(m.p4_pa)
    return m.drop(columns=["p4_pa","t_fuel_main_k"])
a=pd.read_csv(T16/"t184_sensible_runs.csv"); cf=pd.read_csv(T16/"t184_counterfactual_runs.csv")
cold=sorted(a[a.level=="cold"].case.unique().astype(int)); hot=sorted(a[a.level=="hot"].case.unique().astype(int))
out=[]
for run,tag,lab in [("2026-12-14_stageb_e1_rmfix","E1rmfix","two-mode"),("2026-12-11_stageb","StageB","baseline")]:
    m=load(run); xm=x.merge(m,on="case"); 
    xm["m_co"]=xm.ln_co; 
    r={}
    r["A as-run, 89 cases (t181 def)"]=(len(xm),xm.test_date.nunique(),within(xm,"ln_co")/within(xm,"ln_nox"))
    sub=xm[xm.case.isin(cold+hot)]
    r["B as-run, 18 t184 cases (11 cold+7 hot)"]=(len(sub),sub.test_date.nunique(),within(sub,"ln_co")/within(sub,"ln_nox"))
    # same, but the 11 paired cold cases only (as-run, within-day, days n>=2)
    s11=xm[xm.case.isin(cold)]
    s11=s11[s11.groupby("test_date").case.transform("count")>=2]
    r["C as-run, 11 cold cases only (within-day)"]=(len(s11),s11.test_date.nunique(),within(s11,"ln_co")/within(s11,"ln_nox") if len(s11)>2 else np.nan)
    # D: paired, definition t184 (per-case ratio of log endpoint changes, mean); E: ratio of mean log changes
    g=cf[cf.tag==tag].merge(a[(a.tag==tag)&(a.level=="cold")],on=["case","tag"],suffixes=("_589","_366"))
    dco=np.log(g.EI_CO_589/g.EI_CO_366); dn=np.log(g.EI_NOx_589/g.EI_NOx_366)
    r["D paired 11, mean of per-case ratios (t184)"]=(len(g),np.nan,(dco/dn).mean())
    r["E paired 11, ratio of mean ln changes"]=(len(g),np.nan,dco.mean()/dn.mean())
    r["E2 paired 11, ratio of sum (dlnCO,dlnNOx) LS slope thru origin"]=(len(g),np.nan,(dco*dn).sum()/(dn*dn).sum())
    # F: as-run all 89 endpoint definition: bin means 290-340 vs 560-620, ratio of ln change of means
    lo=xm[xm["T"].between(290,340)]; hi=xm[xm["T"].between(560,620)]
    r["F as-run 89, bin-mean endpoint ratio of ln changes"]=(len(lo)+len(hi),np.nan,(hi.ln_co.mean()-lo.ln_co.mean())/(hi.ln_nox.mean()-lo.ln_nox.mean()))
    # model confounder check: within-day slope per 100 K of model ln co / nox / inputs on the 89
    cov={q:within(xm,q) for q in ["ln_co","ln_nox","ln_phi","ln_air","ln_t3","ln_p4"]}
    # does within-day T correlate with phi_in? partial: regress ln_co, ln_nox on T + phi_in + air within-day
    def partial(col):
        Y=[];Xs=[]
        for _,h in xm.groupby("test_date"):
            if len(h)<2: continue
            Y.append((h[col]-h[col].mean()).values); Xs.append(np.c_[(h["T"]-h["T"].mean()).values/100,(h.ln_phi-h.ln_phi.mean()).values,(h.ln_air-h.ln_air.mean()).values,(h.ln_t3-h.ln_t3.mean()).values])
        Y=np.concatenate(Y);Xs=np.vstack(Xs); b=np.linalg.lstsq(Xs,Y,rcond=None)[0]; return b
    bco,bnx=partial("ln_co"),partial("ln_nox")
    print(f"\n=== {lab} ({run})"); 
    for k,v in r.items(): print(f"{k:62s} n={v[0]} days={v[1]}  ratio={v[2]:.3f}")
    print("within-day slopes per 100K on 89:",{k:round(v,4) for k,v in cov.items()})
    print("partial coefs [T/100K, ln phi, ln air, ln T3] ln CO:",bco.round(3)," ln NOx:",bnx.round(3)," ratio of T coefs:",round(bco[0]/bnx[0],3))
    for k,v in r.items(): out.append(dict(network=lab,definition=k,n=v[0],days=v[1],ratio=v[2]))
    # day offsets in the 11 cold vs 7 hot
    if lab=="two-mode":
        s=xm.assign(grp=np.where(xm.case.isin(cold),"cold11",np.where(xm.case.isin(hot),"hot7","other")))
        print(s.groupby("grp")[["T","phi_in","mdot_air_kg_s","t3_k","ln_co","ln_nox"]].mean().round(4)); print(s[s.grp!="other"].groupby(["grp","test_date"]).size())
        # as-run slope within paired days: per-day
        for dy,h in xm.groupby("test_date"):
            if h["T"].max()-h["T"].min()>100 and len(h)>=5: print(dy,len(h),"dlnCO/dlnNOx per-day",round(np.polyfit(h["T"],h.ln_co,1)[0]/np.polyfit(h["T"],h.ln_nox,1)[0],3))
pd.DataFrame(out).to_csv(Path(__file__).with_suffix(".csv"),index=False)
