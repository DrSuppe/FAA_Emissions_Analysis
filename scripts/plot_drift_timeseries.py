"""T107: carbon-closure drift time series (phi_cb/phi_metered, measured/predicted majors).
Inputs (read-only, from MAIN): U3 emissions_cases.csv, cases.csv, model_final.csv (predicted majors).
Predicted majors = model_final X_CO2/X_O2/X_H2O at the sampling plane (wet, metered flows, film as N2).
Measured = emissions_cases co2/o2/h2o_pct_wet; dry-basis ratios use co2/o2_pct_dry vs X/(1-X_H2O).
Outputs: docs/figures/analysis/drift_timeseries.png, docs/analysis/t51_drift_2026-12-11/drift_timeseries.md
and film_bias_numbers.csv (inputs to film_bias_era.md)."""
import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.dates as md, os
M='/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/'
WT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
e=pd.read_csv(M+'data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv')
c=pd.read_csv(M+'data/processed/cases.csv',usecols=['case','mdot_air_kg_s','mdot_film_kg_s','mdot_film_down_kg_s','mdot_fuel_main_kg_s','mdot_fuel_pilot_primary_kg_s','mdot_fuel_pilot_secondary_kg_s'])
m=pd.read_csv(M+'data/processed/calibration/2026-12-13_stageb_e1_lowS/model_final.csv',usecols=['case','X_CO2','X_O2','X_H2O'])
d=e.merge(c,on='case').merge(m,on='case'); d['date']=pd.to_datetime(d.test_date)
d['phi_ratio']=d.phi_cb/d.phi_metered
d['r_co2']=d.co2_pct_wet/100/d.X_CO2; d['r_o2']=d.o2_pct_wet/100/d.X_O2; d['r_h2o']=d.h2o_pct_wet/100/d.X_H2O
dry=1-d.X_H2O
d['r_co2d']=d.co2_pct_dry/100/(d.X_CO2/dry); d['r_o2d']=d.o2_pct_dry/100/(d.X_O2/dry)
d['era']=pd.cut(d.date,[pd.Timestamp('2000-01-01'),pd.Timestamp('2021-12-31'),pd.Timestamp('2022-12-31'),pd.Timestamp('2025-12-31'),pd.Timestamp('2030-01-01')],labels=['2020-21','2022','2025','2026'])
d['post']=d.date>=pd.Timestamp('2025-09-30')
d['cond']=d.h2o_ratio_meas_expected<0.9   # suspected condensation (SYNTHESIS: U3 flag 0.25 too low)
fuel_tot=d.mdot_fuel_main_kg_s+d.mdot_fuel_pilot_primary_kg_s.fillna(0)+d.mdot_fuel_pilot_secondary_kg_s.fillna(0)
d['film_frac']=(d.mdot_film_kg_s+d.mdot_film_down_kg_s)/(d.mdot_air_kg_s+d.mdot_film_kg_s+d.mdot_film_down_kg_s+fuel_tot)
d['film_over_air']=(d.mdot_film_kg_s+d.mdot_film_down_kg_s)/d.mdot_air_kg_s
d.to_pickle('/tmp/drift_d.pkl')
col={'Jet A':'#1f77b4','HEFA':'#2ca02c','GS190':'#d95f02'}
panels=[('phi_ratio','(a) carbon-balance phi / metered phi',None),
 ('r_co2d','(b) CO2 measured/predicted (dry basis)',None),
 ('r_o2d','(c) O2 measured/predicted (dry basis)',None),
 ('r_h2o','(d) H2O measured/predicted (wet; grey x = H2O ratio < 0.9, condensation suspected)',None)]
fig,ax=plt.subplots(4,1,figsize=(12,13),sharex=True)
for a,(k,t,_) in zip(ax,panels):
    for f,g in d.groupby('fuel'):
        gg=g[~g.cond] if k=='r_h2o' else g
        a.scatter(gg.date,gg[k],s=14,c=col[f],label=f,alpha=.7)
    if k=='r_h2o': a.scatter(d[d.cond].date,d[d.cond][k],s=18,marker='x',c='grey',label='cond.?')
    dm=d.groupby('date')[k].median(); 
    a.step(dm.index,dm.values,where='mid',c='k',lw=1.2,label='day median')
    for x in ['2022-01-01','2025-01-01','2026-01-01']: a.axvline(pd.Timestamp(x),c='grey',ls=':')
    a.axvline(pd.Timestamp('2025-09-30'),c='r',ls='--',label='2025-09-30'); a.axhline(1,c='grey',lw=.5)
    a.set_title(t,loc='left',fontsize=10); a.set_ylim(*np.nanpercentile(d[k],[0.5,99.5])*np.array([.97,1.03]))
ax[0].legend(ncol=6,fontsize=8); ax[-1].set_xlabel('test date (dotted: era boundaries 2022 / 2025 / 2026)')
ax[-1].xaxis.set_major_locator(md.MonthLocator(bymonth=[1,4,7,10])); ax[-1].xaxis.set_major_formatter(md.DateFormatter('%Y-%m'))
plt.setp(ax[-1].get_xticklabels(),rotation=60,ha='right',fontsize=7)
plt.tight_layout(); plt.savefig(WT+'docs/figures/analysis/drift_timeseries.png',dpi=130)
# tables
q=lambda s:s.quantile([.25,.75])
g=d.groupby('date').agg(n=('case','size'),fuels=('fuel',lambda s:'/'.join(sorted(set(s)))),med=('phi_ratio','median'),q1=('phi_ratio',lambda s:s.quantile(.25)),q3=('phi_ratio',lambda s:s.quantile(.75)),co2d=('r_co2d','median'),o2d=('r_o2d','median'),h2o=('r_h2o','median'))
L=['| day | n | fuels | phi_cb/phi_met median | IQR (Q1-Q3) | CO2 dry m/p | O2 dry m/p | H2O wet m/p |','|---|---|---|---|---|---|---|---|']
for t,r in g.iterrows(): L.append(f"| {t.date()} | {r.n} | {r.fuels} | {r.med:.3f} | {r.q1:.3f}-{r.q3:.3f} | {r.co2d:.3f} | {r.o2d:.3f} | {r.h2o:.3f} |")
open(WT+'docs/analysis/t51_drift_2026-12-11/drift_timeseries.md','w').write("# T107 drift time series (per-day table)\n\nFigure: `docs/figures/analysis/drift_timeseries.png`, script `scripts/plot_drift_timeseries.py`. phi ratio = `phi_cb`/`phi_metered` (emissions_cases.csv, U3 run 2026-12-08_0f94eda). m/p = measured (`co2/o2_pct_dry`, `h2o_pct_wet`) over predicted (`X_CO2`, `X_O2`, `X_H2O` of model_final.csv 2026-12-13_stageb_e1_lowS; predicted dry = X/(1-X_H2O)). Dry basis for CO2/O2 is used because it is condensation-immune.\n\n"+'\n'.join(L)+'\n')
print('\n'.join(L))
# era tables
def med(gp,cols): return gp[cols].median().round(3)
for keys in (['era'],['era','fuel']):
    print(d.groupby(keys,observed=True).agg(n=('case','size'),phi=('phi_ratio','median'),co2w=('r_co2','median'),o2w=('r_o2','median'),h2ow=('r_h2o','median'),co2d=('r_co2d','median'),o2d=('r_o2d','median'),ff=('film_frac','median'),fa=('film_over_air','median'),beta=('beta_n2','median')).round(3))
nc=d[~d.cond]; print(nc.groupby(['era'],observed=True).agg(n=('case','size'),h2ow=('r_h2o','median'),co2w=('r_co2','median'),o2w=('r_o2','median')).round(3))
pre=d[d.era=='2022'];post=d[d.post]
print('2022 vs post(>=2025-09-30) medians'); 
for k in ['phi_ratio','r_co2d','r_o2d','r_co2','r_o2','r_h2o']: print(k,round(pre[k].median(),4),round(post[k].median(),4),round(post[k].median()/pre[k].median(),4))
print(post.groupby('fuel')[['phi_ratio','r_co2d','r_o2d']].median().round(3))
print('Xmodel post medians',post[['X_CO2','X_O2','X_H2O']].median().round(4).to_dict(),'N2 est',(1-post.X_CO2-post.X_O2-post.X_H2O).median())
