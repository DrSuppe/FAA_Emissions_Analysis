"""T170: is EI_NOx linear in a viscosity/atomisation proxy where it is concave in T_fuel? Stored data only.
Run: .venv/bin/python docs/analysis/reviewer_2026-12-16/t170_viscosity_collapse.py
Same data/sets/AICc as t169_saturating_fit.py. Day offsets as dummies. Quadratic term tested by OLS t-test (df = n-k).
Viscosity: Walther/ASTM D341  log10 log10(nu+0.7)=A-B log10 T, two anchors: nu(253.15 K)=5.5 mm2/s (own Jet A COAs 5.0-5.9, verified in
docs/data/fuel_folder_inventory.md) and nu(313.15 K)=1.3 mm2/s [unverified, typical Jet A recalled; CRC Report 635 not in repo]. Sensitivity: 40 C = 1.1, 1.5."""
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R=Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis"); OUT=R/"docs/analysis/reviewer_2026-12-16"
em=pd.read_csv(R/"data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv",usecols=["case","mode","ei_nox_g_kg","phi_metered"])
cs=pd.read_csv(R/"data/processed/cases.csv",usecols=["case","test_date","fuel","t_fuel_avg_k","p4_pa"])
d=cs.merge(em,on="case"); d=d[(d["mode"]=="pilot_and_main")&d.p4_pa.between(.5e6,1.5e6)&(d.fuel=="Jet A")&d.phi_metered.between(.47,.51)].dropna(subset=["ei_nox_g_kg","t_fuel_avg_k"]).copy()
d["test_date"]=d.test_date.astype(str); d=d.rename(columns={"t_fuel_avg_k":"T","ei_nox_g_kg":"y"})
full=d[d.groupby("test_date").case.transform("count")>=2].reset_index(drop=True)
sw=full[full.test_date.isin(["2026-10-15","2026-10-22"])].reset_index(drop=True)
sets={"10-15":sw[sw.test_date=="2026-10-15"],"10-22":sw[sw.test_date=="2026-10-22"],"both sweep days":sw,"full set":full}
def walther(nu40,nu_m20=5.5):
    T1,T2=253.15,313.15; z=lambda n:np.log10(np.log10(n+.7)); B=(z(nu_m20)-z(nu40))/(np.log10(T2)-np.log10(T1)); A=z(nu40)+B*np.log10(T2)
    return lambda T:10**(10**(A-B*np.log10(T)))-.7
def aicc(rss,n,k):
    kk=k+1; return n*np.log(rss/n)+2*kk+2*kk*(kk+1)/(n-kk-1)
def ols(x,y,day,quad):
    nd=day.max()+1; xs=(x-x.mean())/x.std(); cols=[xs]+([xs**2] if quad else [])
    D=[(day==j).astype(float) for j in range(1,nd)]
    X=np.column_stack([np.ones(len(y))]+cols+D); b,*_=np.linalg.lstsq(X,y,rcond=None); r=y-X@b; rss=float(r@r); n,p=X.shape
    out=dict(rss=rss,k=p,rms=np.sqrt(rss/n),aicc=aicc(rss,n,p))
    if quad:
        s2=rss/(n-p); se=np.sqrt(s2*np.linalg.inv(X.T@X)[2,2]); t=b[2]/se; out.update(q=b[2],t=t,p=2*stats.t.sf(abs(t),n-p),lin=b[1])
    return out
def codes(g): u=sorted(g.test_date.unique()); return g.test_date.map({x:i for i,x in enumerate(u)}).to_numpy()
nu=walther(1.3)
def transforms(T):
    n=nu(T); r={"T (K)":T,"ln nu":np.log(n),"nu":n,"nu^0.25 (SMD proxy)":n**.25,"nu^0.4 (SMD proxy)":n**.4,"1/T":1/T}
    for B in (3000,5100,7000): r[f"p_v ~ exp(-B/T), B={B}"]=np.exp(-B/T)
    return r
rows=[]
t169=pd.read_csv(OUT/"t169_fits.csv")
for s,g in sets.items():
    T=g["T"].to_numpy(); y=g.y.to_numpy(); day=codes(g); n=len(g)
    for name,x in transforms(T).items():
        l=ols(x,y,day,False); q=ols(x,y,day,True)
        rows.append(dict(set=s,n=n,x=name,rms_lin=l["rms"],aicc_lin=l["aicc"],rms_quad=q["rms"],aicc_quad=q["aicc"],quad_t=q["t"],quad_p=q["p"],
            # curvature sign of y(x) quadratic coefficient; x increasing with T except for nu-type and 1/T
            quad_sign=np.sign(q["q"])))
tab=pd.DataFrame(rows); 
# direction: x is increasing in T for T and p_v; decreasing for nu-types and 1/T. Concave-in-T-equivalent sign shown separately
tab.to_csv(OUT/"t170_transform_fits.csv",index=False)
pd.set_option("display.width",250); pd.set_option("display.float_format","{:.4g}".format); print(tab.to_string())
# viscosity sensitivity (both sweep days + full): quad t-stat and AICc for ln nu, nu, nu^0.25
sens=[]
for nu40 in (1.1,1.3,1.5):
    f=walther(nu40)
    for s in ("both sweep days","full set","10-15","10-22"):
        g=sets[s]; T=g["T"].to_numpy(); y=g.y.to_numpy(); day=codes(g)
        for nm,x in (("ln nu",np.log(f(T))),("nu",f(T)),("nu^0.25",f(T)**.25)):
            q=ols(x,y,day,True); l=ols(x,y,day,False); sens.append(dict(nu40=nu40,set=s,x=nm,rms_lin=l["rms"],rms_quad=q["rms"],aicc_lin=l["aicc"],aicc_quad=q["aicc"],quad_t=q["t"],nu_300=f(300.),nu_450=f(450.),nu_550=f(550.)))
sn=pd.DataFrame(sens); sn.to_csv(OUT/"t170_viscosity_sensitivity.csv",index=False); print(sn.to_string())
print("nu(T) base:",{T:round(float(nu(T)),3) for T in (253.15,300,350,400,450,500,550)})
# figure
fig,ax=plt.subplots(1,4,figsize=(17,4)); 
g=sw; day=codes(g); T=g["T"].to_numpy(); y=g.y.to_numpy(); off=np.array([0,0.])
for a,(nm,x) in zip(ax,[("T (K)",T),("ln nu",np.log(nu(T))),("nu^0.25",nu(T)**.25),("p_v ~ exp(-5100/T)",np.exp(-5100/T))]):
    for dd,c in zip(sorted(g.test_date.unique()),("tab:blue","tab:orange")): m=g.test_date.to_numpy()==dd; a.plot(x[m],y[m],"o",ms=3.5,color=c,label=dd)
    a.set_xlabel(nm); a.set_ylabel("EI_NOx (g/kg)")
ax[0].legend(fontsize=7); fig.tight_layout(); fig.savefig(OUT/"t170_viscosity_collapse.png",dpi=110)
