"""T168b: break location vs temperature axis and sweep truncation. Imports the T168 frame by exec."""
import numpy as np, pandas as pd
src=open("/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/docs/analysis/reviewer_2026-12-16/t168_knee_diagnosis.py").read().split("# (2) figure")[0]
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(src)
rows=[]
def h(g,col,tmax=None,tmin=None):
    g=g.copy()
    if tmax: g=g[g[T]<=tmax]
    if tmin: g=g[g[T]>=tmin]
    r=hinge(g[col].to_numpy(),g.ei_nox_g_kg.to_numpy(),None); return len(g),r[1],r[2],r[3]
for dd,g in sw.groupby("test_date"):
    for col in ["t_fuel_avg_k","t_fuel_main_k","t_fuel_pilot_primary_k","t_fuel_pilot_secondary_k"]:
        n,tb,s1,s2=h(g,col); rows.append(dict(day=dd,axis=col,trunc="none",n=n,tb=tb,s1=s1,s2=s2))
    for tm in (478,450,420):
        n,tb,s1,s2=h(g,T,tmax=tm); rows.append(dict(day=dd,axis=T,trunc=f"<= {tm}",n=n,tb=tb,s1=s1,s2=s2))
    # overlap-only window
r=pd.DataFrame(rows); r.to_csv(OUT/"t168b_axis_truncation.csv",index=False); print(r.to_string())
# T-dependence: spread of case T_main - T_avg by day, and cases per 20 K bin
sw["bin"]=(sw[T]//25*25)
print(sw.groupby(["test_date","bin"]).ei_nox_g_kg.agg(["count","mean"]).unstack(0).round(3))
