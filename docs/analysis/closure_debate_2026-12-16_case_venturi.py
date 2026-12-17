import warnings; warnings.filterwarnings("ignore")
"""D40 r2 advocate A (air venturi heating): within-day closure vs time since first case, vs T3, per day; era compare.
Inputs read-only: data/processed/cases.csv, emissions/2026-12-08_0f94eda/emissions_cases.csv. No TDMS."""
import pandas as pd, numpy as np, re
R='/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/'
c=pd.read_csv(R+'data/processed/cases.csv',low_memory=False)
e=pd.read_csv(R+'data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv')
m=pd.read_csv(R+'data/processed/calibration/2026-12-13_stageb_e1_lowS/model_final.csv',usecols=['case','X_CO2','X_H2O'])
e=e.drop(columns=['test_date','fuel','config'],errors='ignore')
d=c.merge(e,on='case').merge(m,on='case'); d['date']=pd.to_datetime(d.test_date)
d['r_co2d']=d.co2_pct_dry/100/(d.X_CO2/(1-d.X_H2O)); d['phi_ratio']=d.phi_cb/d.phi_metered
d['cond']=d.h2o_ratio_meas_expected<0.9
def tod(s):
    mm=re.search(r'(\d{4})-(\d{2})(\d{2})-(\d{2})(\d{2})',str(s)); 
    return int(mm.group(4))*60+int(mm.group(5)) if mm else np.nan
d['tmin']=d.lf_file.map(tod)
# time since first case of the day over ALL cases of that day (incl non-FTIR)
c['tmin']=c.lf_file.map(tod); first=c.groupby('test_date').tmin.min()
d['t_since']=d.tmin-d.test_date.map(first)
print('lf_file time parse ok:',d.tmin.notna().mean())
d['era']=np.where(d.date<'2023-01-01','2022','2025-26')
g=d[(d.date>='2022-01-01')&(~d.cond)&(d.mdot_air_kg_s>0.55)&(d.mdot_air_kg_s<0.62)&d.t_since.notna()].copy()  # nominal-air 0.585 points
rows=[]
for dt,x in g.groupby('test_date'):
    if len(x)<6 or x.t_since.std()<20: continue
    for y in ('r_co2d','phi_ratio'):
        b=np.polyfit(x.t_since/60,x[y],1); rows.append((dt,len(x),x.t_since.max()/60,y,b[0]*100,np.corrcoef(x.t_since,x[y])[0,1]))
r=pd.DataFrame(rows,columns=['day','n','span_h','metric','slope_pct_per_h','r']); r['era']=np.where(r.day<'2023','2022','2025-26')
print(r.round(2).to_string())
print(r.groupby(['era','metric']).slope_pct_per_h.agg(['count','mean','median','std']).round(2))
# pooled with day fixed effects
for era,x in g.groupby('era'):
    for y in ('r_co2d','phi_ratio'):
        z=x.copy(); z['yy']=z[y]-z.groupby('test_date')[y].transform('mean'); z['tt']=(z.t_since-z.groupby('test_date').t_since.transform('mean'))/60
        b=np.polyfit(z.tt,z.yy,1); n=len(z); res=z.yy-np.polyval(b,z.tt); se=res.std()/ (z.tt.std()*np.sqrt(n))
        print('FE slope',era,y,'n',n,'slope pct/h %.2f +- %.2f'%(b[0]*100,se*100))
    for y in ('r_co2d','phi_ratio'):
        z=x.copy(); z['yy']=z[y]-z.groupby('test_date')[y].transform('mean'); z['tt']=z.t3_k-z.groupby('test_date').t3_k.transform('mean')
        b=np.polyfit(z.tt,z.yy,1); n=len(z); res=z.yy-np.polyval(b,z.tt); se=res.std()/(z.tt.std()*np.sqrt(n))
        print('FE slope vs T3',era,y,'n',n,'pct/100K %.2f +- %.2f  (T3 sd within-day %.1f K)'%(b[0]*1e4,se*1e4,z.tt.std()))
    z=x.copy(); 
# first-case-of-day effect: early (<1h) vs late
for era,x in g.groupby('era'):
    for y in ('r_co2d','phi_ratio'):
        z=x.copy(); z['yy']=z[y]-z.groupby('test_date')[y].transform('median')
        print('early(<45min) vs later',era,y,'%.4f vs %.4f n %d/%d'%(z[z.t_since<45].yy.median(),z[z.t_since>=45].yy.median(),(z.t_since<45).sum(),(z.t_since>=45).sum()))
# tamb dependence, day medians
dm=g.groupby('test_date').agg(r=('r_co2d','median'),ph=('phi_ratio','median'),tamb=('tamb_k','median'),t3=('t3_k','median'),era=('era','first'),n=('r_co2d','size'))
for era,x in dm.groupby('era'): print(era,'day-median r vs tamb: r=%.2f slope %.2f pct/10K n=%d'%(np.corrcoef(x.tamb,x.r)[0,1],np.polyfit(x.tamb,x.r,1)[0]*1000,len(x)))
print(dm.round(3).to_string())
# air-flow constancy
print(g.groupby('era').mdot_air_kg_s.agg(['median','std']))

# ---- independent check: effective-area index from P3/T3/dP/P (PT-TA channels) vs metered main air (PT-MA/TC-MA chain)
x=c[(c.mdot_air_kg_s>0.55)&(c.mdot_air_kg_s<0.65)&(c.dp_over_p_pct>2)&(c.p3_pa>8e5)&(c.t3_k>735)&(c.t3_k<790)].copy()
x['ae']=x.mdot_air_kg_s*np.sqrt(x.t3_k)/(x.p3_pa*np.sqrt(x.dp_over_p_pct/100))*1e4
x['aef']=(x.mdot_air_kg_s+x.mdot_film_kg_s.fillna(0)+x.mdot_film_down_kg_s.fillna(0))*np.sqrt(x.t3_k)/(x.p3_pa*np.sqrt(x.dp_over_p_pct/100))*1e4
x['yr']=x.test_date.str[:4]
dd=x.groupby(['config','test_date']).agg(n=('ae','size'),ae=('ae','median'),aef=('aef','median')).reset_index()
print(dd.round(4).to_string())
for cfg in (7,8):
    for y in ('ae','aef'):
        z=dd[dd.config==cfg]; z=z.assign(era=np.where(z.test_date<'2025','2024','2025-26'))
        print('cfg',cfg,y,z.groupby('era')[y].agg(['count','mean','std']).round(4).to_dict('index'))
