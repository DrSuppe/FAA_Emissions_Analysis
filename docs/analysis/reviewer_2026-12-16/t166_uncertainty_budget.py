import pandas as pd, numpy as np
m=pd.read_csv('docs/analysis/reviewer_2026-12-15/case_manifest.csv')
e=pd.read_csv('data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv')
cols=['case','no_ppm_wet','no2_ppm_wet','co_ppm_wet','co2_pct_wet','ei_no_g_kg','ei_no2_g_kg']
d=m.merge(e[cols],on='case',how='left')
d['yr']=d.test_date.astype(str).str[:4]
d=d[d.set_all==True] if 'set_all' in d and d.set_all.dtype==bool else d
pm=d[(d['mode'].astype(str).str.contains('main'))&(d.p4_pa<1.3e6)]
print(pm.groupby(['fuel','yr']).agg(days=('test_date','nunique'),n=('case','size'),phi_lo=('phi_metered','min'),phi_hi=('phi_metered','max')))
print('ppm ranges P+M 1MPa:'); print(pm[['no_ppm_wet','no2_ppm_wet','co_ppm_wet','co2_pct_wet']].describe(percentiles=[.05,.5,.95]).round(2))
pm=pm.assign(no2frac=pm.ei_no2_g_kg/(pm.ei_no2_g_kg+pm.ei_no_g_kg*46/30))
print('NO2 share of NOx (mass as NO2):',pm.no2frac.describe(percentiles=[.05,.5,.95]).round(3).to_dict())
# ln EI_NOx vs phi, day FE, Jet A, P+M 1 MPa, by fuel
for f,g in pm.groupby('fuel'):
    g=g.dropna(subset=['ei_nox_g_kg','phi_metered'])
    X=pd.get_dummies(g.test_date.astype(str)+'_'+g.t_fuel_avg_k.round(-1).astype(str),drop_first=False).astype(float)
    X['phi']=g.phi_metered.values; 
    b=np.linalg.lstsq(X.values,np.log(g.ei_nox_g_kg.values),rcond=None)[0]
    bc=np.linalg.lstsq(X.values,np.log(g.ei_co_g_kg.values),rcond=None)[0]
    print(f,'dlnNOx/dphi',round(b[-1],2),'dlnCO/dphi',round(bc[-1],2),'n',len(g))
# CO ratio HEFA/JetA by year, matched phi bins 0.04 and tfuel level
pm2=pm.assign(pb=(pm.phi_metered/0.04).round(), tl=pm.t_fuel_avg_k.round(-1))
for yrs in [None]:
    pass
med=pm2.groupby(['fuel','yr','pb'])['ei_co_g_kg'].median().unstack(['fuel','yr'])
print(med.round(1))
print('\n=== matched ln ratios fuel/JetA (|dphi|<=0.02,|dT|<=15K, phi-adjusted with 4.9 / -21.8), P+M 1 MPa')
pm=pm.assign(era=np.where(pm.yr.astype(int)<=2022,'2020-22','2025-26'))
J=pm[pm.fuel=='Jet A']
rows=[]
for f in ['HEFA','GS190']:
    F=pm[pm.fuel==f]
    for _,r in F.iterrows():
        c=J[(abs(J.phi_metered-r.phi_metered)<=0.02)&(abs(J.t_fuel_avg_k-r.t_fuel_avg_k)<=15)]
        for _,q in c.iterrows():
            dphi=r.phi_metered-q.phi_metered
            rows.append(dict(fuel=f,fera=r.era,jera=q.era,case=r.case,
              lnox=np.log(r.ei_nox_g_kg/q.ei_nox_g_kg)-4.9*dphi,
              lco=np.log(r.ei_co_g_kg/q.ei_co_g_kg)+21.8*dphi))
R=pd.DataFrame(rows)
# per fuel case mean over partners, then median over cases
g=R.groupby(['fuel','fera','jera','case'])[['lnox','lco']].mean().reset_index()
s=g.groupby(['fuel','fera','jera']).agg(ncase=('case','size'),lnox_med=('lnox','median'),lnox_sd=('lnox','std'),lco_med=('lco','median'),lco_sd=('lco','std'))
s['nox_ratio']=np.exp(s.lnox_med); s['co_ratio']=np.exp(s.lco_med)
print(s.round(3))
pd.set_option('display.width',200)
print(s.round(3).to_string())
# number of distinct days per cell; and same-campaign HEFA vs Jet A by T level
g2=R.merge(pm[['case','test_date','t_fuel_avg_k']],on='case')
print(g2.groupby(['fuel','fera','jera']).test_date.nunique())
h=g[(g.fuel=='HEFA')&(g.jera=='2025-26')].merge(pm[['case','test_date','t_fuel_avg_k']],on='case')
print(h.groupby('test_date')[['lnox','lco']].median().round(3))
# Jet A same-era day-level CO and NOx scatter at matched point: day sd of day-mean residuals vs pooled fit
from numpy.linalg import lstsq
Jm=J[(J.phi_metered.between(0.47,0.51))]
X=np.column_stack([np.ones(len(Jm)),Jm.phi_metered,Jm.t_fuel_avg_k,Jm.t_fuel_avg_k**2])
for y in ['ei_nox_g_kg','ei_co_g_kg']:
    b=lstsq(X,np.log(Jm[y]),rcond=None)[0]; r=np.log(Jm[y])-X@b
    dm=r.groupby(Jm.test_date).mean()
    print(y,'day-mean residual sd',round(dm.std(),3),'ndays',len(dm), dm.round(3).to_dict())
