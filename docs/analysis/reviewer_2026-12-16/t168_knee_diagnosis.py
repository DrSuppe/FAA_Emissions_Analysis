"""T168: does the NOx break in fuel temperature track a fuel property or an operating variable?
Run: .venv/bin/python docs/analysis/reviewer_2026-12-16/t168_knee_diagnosis.py  (stored data only, seed 0)"""
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = Path("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis")
OUT = R / "docs/analysis/reviewer_2026-12-16"
em = pd.read_csv(R/"data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv", usecols=["case","mode","ei_nox_g_kg","phi_metered"])
VARS = ["phi_metered","t3_k","p4_pa","mdot_air_kg_s","pilot_fuel_split","pilot_primary_secondary_split_pct","t_fuel_main_k",
        "t_fuel_pilot_primary_k","t_fuel_pilot_secondary_k","mdot_fuel_main_kg_s","mdot_fuel_pilot_primary_kg_s","mdot_fuel_pilot_secondary_kg_s",
        "t4_adiabatic_k","exit_temperature_k","mdot_film_kg_s","mdot_film_down_kg_s","pressure_vessel_mdot_kg_s","combustor_film_manifold_temperature_k",
        "quench_stage_1_mdot_kg_s","quench_stage_2_mdot_kg_s","quench_stage_3_mdot_kg_s","quench_stage_4_mdot_kg_s","tamb_k","relhum_pct","dp_over_p_pct",
        "main_fuel_pressure_pa","main_fuel_heater_inlet_temperature_k","main_fuel_heater_exit_temperature_k"]
cs = pd.read_csv(R/"data/processed/cases.csv", usecols=["case","test_date","fuel","t_fuel_avg_k"]+[v for v in VARS if v!="phi_metered"])
d = cs.merge(em, on="case"); d = d[(d["mode"]=="pilot_and_main")&d.p4_pa.between(.5e6,1.5e6)]
d["test_date"]=d.test_date.astype(str)
d["dT_main_pilot"]=d.t_fuel_main_k-d.t_fuel_pilot_primary_k
d["dT_sec_pilot"]=d.t_fuel_pilot_secondary_k-d.t_fuel_pilot_primary_k
d["pilot_frac_mass"]=(d.mdot_fuel_pilot_primary_kg_s+d.mdot_fuel_pilot_secondary_kg_s)/(d.mdot_fuel_main_kg_s+d.mdot_fuel_pilot_primary_kg_s+d.mdot_fuel_pilot_secondary_kg_s)
V = VARS+["dT_main_pilot","dT_sec_pilot","pilot_frac_mass"]
sw = d[(d.fuel=="Jet A")&d.test_date.isin(["2026-10-15","2026-10-22"])&d.phi_metered.between(.47,.51)].dropna(subset=["ei_nox_g_kg","t_fuel_avg_k"]).copy()
T="t_fuel_avg_k"
# (1) table
rows=[]
for v in V+[T]:
    r={"var":v}
    for dd,g in sw.groupby("test_date"):
        x=g[v]; r[f"{dd}_mean"]=x.mean(); r[f"{dd}_min"]=x.min(); r[f"{dd}_max"]=x.max(); r[f"{dd}_n"]=x.notna().sum()
    # correlation with T within day
    for dd,g in sw.groupby("test_date"):
        r[f"{dd}_r_vs_T"]=g[[v,T]].corr().iloc[0,1] if g[v].nunique()>1 else np.nan
    rows.append(r)
tab=pd.DataFrame(rows); tab.to_csv(OUT/"t168_operating_variables.csv",index=False)
pd.set_option("display.width",250); pd.set_option("display.max_columns",30); pd.set_option("display.float_format","{:.4g}".format)
print(tab[["var","2026-10-15_mean","2026-10-15_min","2026-10-15_max","2026-10-22_mean","2026-10-22_min","2026-10-22_max","2026-10-15_r_vs_T","2026-10-22_r_vs_T"]].to_string())
# hinge with covariates
GRID=np.arange(330.,571.,1.)
def ols(X,y):
    b=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X@b; return b,float(r@r)
def hinge(Tv,y,C,ms=4):
    best=None
    for tb in GRID:
        if (Tv<tb).sum()<ms or (Tv>=tb).sum()<ms: continue
        X=np.column_stack([np.ones(len(y)),np.minimum(Tv-tb,0),np.maximum(Tv-tb,0)]+([C] if C is not None else []))
        b,rss=ols(X,y)
        if best is None or rss<best[0]: best=(rss,tb,b[1],b[2])
    return best
def cov(g,cols): 
    if not cols: return None
    C=g[cols].to_numpy(float); return (C-C.mean(0))/C.std(0)
sets={"none":[],"phi":["phi_metered"],"t3":["t3_k"],"p4":["p4_pa"],"mdot_air":["mdot_air_kg_s"],"pilot_split":["pilot_fuel_split"],
      "dT_main_pilot":["dT_main_pilot"],"t4_ad":["t4_adiabatic_k"],"film":["mdot_film_kg_s"],"phi+t3+p4":["phi_metered","t3_k","p4_pa"],
      "phi+t3+p4+mdot_air":["phi_metered","t3_k","p4_pa","mdot_air_kg_s"]}
rng=np.random.default_rng(0); frows=[]
for name,cols in sets.items():
    r={"covariates":name}
    for dd,g in sw.groupby("test_date"):
        g=g.dropna(subset=cols); c=cov(g,cols); Tv=g[T].to_numpy(); y=g.ei_nox_g_kg.to_numpy()
        if c is not None and np.any(np.isnan(c)): r[f"{dd}_tb"]=np.nan; continue
        h=hinge(Tv,y,c); r[f"{dd}_tb"]=h[1]; r[f"{dd}_s1"]=h[2]; r[f"{dd}_s2"]=h[3]
        tbs=[]
        for _ in range(300):
            i=rng.integers(0,len(y),len(y)); hb=hinge(Tv[i],y[i],None if c is None else c[i])
            if hb: tbs.append(hb[1])
        r[f"{dd}_tb_p16"]=np.percentile(tbs,16); r[f"{dd}_tb_p84"]=np.percentile(tbs,84)
    r["shift"]=r.get("2026-10-22_tb",np.nan)-r.get("2026-10-15_tb",np.nan); frows.append(r)
ft=pd.DataFrame(frows); ft.to_csv(OUT/"t168_hinge_covariates.csv",index=False); print(ft.to_string())
# per-day joint: day offset in hinge location? pooled hinge with common tb and day FE, residual by day vs T
# (2) figure
show=["ei_nox_g_kg","phi_metered","t3_k","p4_pa","mdot_air_kg_s","pilot_fuel_split","dT_main_pilot","t_fuel_pilot_primary_k","t4_adiabatic_k","mdot_film_kg_s","exit_temperature_k","pilot_frac_mass"]
fig,ax=plt.subplots(len(show),2,figsize=(10,2.1*len(show)),sharex="col")
tbd=dict(zip(ft.iloc[0:1]["covariates"],[0])); 
for j,dd in enumerate(["2026-10-15","2026-10-22"]):
    g=sw[sw.test_date==dd]; tb=ft.loc[0,f"{dd}_tb"]
    for i,v in enumerate(show):
        ax[i,j].plot(g[T],g[v],"o",ms=3); ax[i,j].axvline(tb,color="r",lw=1); ax[i,j].set_ylabel(v,fontsize=7)
    ax[0,j].set_title(f"{dd} (break {tb:.0f} K)"); ax[-1,j].set_xlabel("t_fuel_avg_k")
fig.tight_layout(); fig.savefig(OUT/"t168_knee_diagnosis.png",dpi=110)
print(sw.groupby("test_date")[["case"]].count())
