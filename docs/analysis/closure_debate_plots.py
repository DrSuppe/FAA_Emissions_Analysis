"""T153: figure set for the closure-step debate (metering vs analyzer/sampling).
Extends scripts/plot_drift_timeseries.py. Inputs (read-only): U3 emissions_cases.csv (run 2026-12-08_0f94eda),
data/processed/cases.csv, Stage B model_final.csv (2026-12-13_stageb_e1_lowS). No TDMS read; tdms-derived columns only as stored in cases.csv.
x axis = one slot per test day (ordinal), labelled by date, because the record has multi-year gaps.
Outputs: docs/figures/analysis/closure_debate/fig{1..4}*.png, docs/analysis/closure_debate_2026-12-16_tables.csv"""
import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, os
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
OUT=R+'docs/figures/analysis/closure_debate/'
e=pd.read_csv(R+'data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv')
c=pd.read_csv(R+'data/processed/cases.csv',low_memory=False)
cc=['case','test_date','fuel','config','test_type','mdot_air_kg_s','mdot_film_kg_s','mdot_film_down_kg_s','mdot_fuel_main_kg_s','mdot_fuel_pilot_primary_kg_s','mdot_fuel_pilot_secondary_kg_s','p4_pa','t3_k','p3_pa','phi_main','phi_pilot','phi_total','t_fuel_main_k','p_venturi_up_pa','t_line_up_k','t_line_down_k','p_ftir_pa','t_ftir_k','tdms_status']
c=c[cc]
m=pd.read_csv(R+'data/processed/calibration/2026-12-13_stageb_e1_lowS/model_final.csv',usecols=['case','X_CO2','X_O2','X_H2O','X_CO','X_NO','X_NO2'])
e=e.drop(columns=['test_date','fuel','config'])
d=c.merge(e,on='case',how='left').merge(m,on='case',how='left').copy(); d['date']=pd.to_datetime(d.test_date)
dry=1-d.X_H2O
d['phi_ratio']=d.phi_cb/d.phi_metered
d['r_co2d']=d.co2_pct_dry/100/(d.X_CO2/dry); d['r_o2d']=d.o2_pct_dry/100/(d.X_O2/dry)
d['r_h2o']=d.h2o_pct_wet/100/d.X_H2O
d['r_co']=d.co_ppm_wet/1e6/d.X_CO
d['r_nox']=d.nox_ppm_wet/1e6/(d.X_NO+d.X_NO2)
d['cond']=d.h2o_ratio_meas_expected<0.9
fuel_tot=d.mdot_fuel_main_kg_s+d.mdot_fuel_pilot_primary_kg_s.fillna(0)+d.mdot_fuel_pilot_secondary_kg_s.fillna(0)
d['film_frac']=(d.mdot_film_kg_s+d.mdot_film_down_kg_s)/(d.mdot_air_kg_s+d.mdot_film_kg_s+d.mdot_film_down_kg_s+fuel_tot)
d['air_p4']=d.mdot_air_kg_s/d.p4_pa*1e6               # kg/s per MPa
d['air_corr']=d.mdot_air_kg_s*np.sqrt(d.t3_k)/d.p4_pa*1e6
d['K_vent']=d.mdot_air_kg_s*np.sqrt(d.t_line_up_k)/d.p_venturi_up_pa*1e3
d['main_over_air_phi']=d.mdot_fuel_main_kg_s/(d.mdot_air_kg_s*d.phi_main)
d['pilot_fuel']=d.mdot_fuel_pilot_primary_kg_s.fillna(0)+d.mdot_fuel_pilot_secondary_kg_s.fillna(0)
d['pilot_over_air_phi']=d.pilot_fuel/(d.mdot_air_kg_s*d.phi_pilot)
d['phi_sheet_over_met']=d.phi_total_sheet_over_metered
days=sorted(d.date.unique()); xi={t:i for i,t in enumerate(days)}; d['x']=d.date.map(xi)
dl=[pd.Timestamp(t).strftime('%Y-%m-%d') for t in days]
# ---- known changes, as (x between days, label): boundary drawn between the two neighbouring days
def before(date): return min(i for i,t in enumerate(days) if t>=pd.Timestamp(date))-0.5
cfg=d.groupby('x').config.agg(lambda s:s.mode()[0]); EV=[]
for i in range(1,len(cfg)):
    if cfg.iloc[i]!=cfg.iloc[i-1]: EV.append((i-0.5,'cfg %d>%d'%(cfg.iloc[i-1],cfg.iloc[i]),'tab:purple'))
EV+= [(before('2021-04-21'),'FTIR hdr 151>154 cols','tab:brown'),
      (before('2022-01-14'),'VN-VF 0.240>0.250 in','tab:olive'),
      (before('2024-03-29'),'VN-VF 0.250>0.242 in; 2024 block','tab:olive'),
      (before('2025-09-30'),'2025-09-30 (step onset)','red'),
      (before('2025-10-22')+0.0,'2025-10-22 HPW venturi 0.065>0.077 in','tab:orange'),
      (before('2026-10-12'),'2026 block','tab:gray')]
ERA=[before('2022-01-01'),before('2025-01-01'),before('2026-01-01')]
col={'Jet A':'#1f77b4','HEFA':'#2ca02c','GS190':'#d95f02','UNMAPPED':'#7f7f7f'}
def frame(ax,ev=True,ylab=None,hl=None):
    if ev:
        for x,l,cl in EV: ax.axvline(x,c=cl,ls='--',lw=.9,alpha=.8)
    for x in ERA: ax.axvline(x,c='grey',ls=':',lw=.8)
    if hl is not None: ax.axhline(hl,c='grey',lw=.6)
    if ylab: ax.set_ylabel(ylab,fontsize=8)
def labels(ax):
    ax.set_xticks(range(len(days))); ax.set_xticklabels(dl,rotation=75,ha='right',fontsize=6)
    ax.set_xlim(-.7,len(days)-.3)
def legend_events(ax):
    from matplotlib.lines import Line2D
    h=[Line2D([0],[0],c=cl,ls='--',label=l) for _,l,cl in EV]+[Line2D([0],[0],c='grey',ls=':',label='era boundaries 2022/2025/2026')]
    ax.figure.legend(handles=h,fontsize=6.5,ncol=4,loc='upper left')
def series(ax,df,k,logy=False,jit=True,maskcond=False):
    for f,g in df.groupby('fuel'):
        gg=g[~g.cond] if maskcond else g
        ax.scatter(gg.x+(np.random.RandomState(0).uniform(-.25,.25,len(gg)) if jit else 0),gg[k],s=6,c=col.get(f,'k'),alpha=.35,label=f)
    if maskcond: ax.scatter(df[df.cond].x,df[df.cond][k],s=9,marker='x',c='k',alpha=.4,label='cond.? (H2O<0.9)')
    q=(df[~df.cond] if maskcond else df).groupby('x')[k].quantile([.25,.5,.75]).unstack()
    ax.vlines(q.index,q[.25],q[.75],color='k',lw=2.2); ax.plot(q.index,q[.5],'k_',ms=9,mew=1.8)
    if logy: ax.set_yscale('log')
    lo,hi=np.nanpercentile(df[k],[1,99]); 
    if not logy: ax.set_ylim(lo-.05*(hi-lo),hi+.05*(hi-lo))
def fig(n,rows,h,name):
    f,ax=plt.subplots(rows,1,figsize=(13,h),sharex=True); return f,np.atleast_1d(ax)
# ---------- Fig 1 species ratios
f,ax=fig(1,5,15,'')
P=[('r_co2d','(a) CO2 meas/pred, dry',1,False,False),('r_o2d','(b) O2 meas/pred, dry',1,False,False),('r_h2o','(c) H2O meas/pred, wet (x: condensation suspected, excluded from IQR)',1,False,True),
   ('r_co','(d) CO meas/pred (wet ppm / model X_CO; log)',1,True,False),('r_nox','(e) NOx meas/pred (wet ppm / model X_NO+X_NO2; log)',1,True,False)]
for a,(k,t,h,lg,mc) in zip(ax,P):
    series(a,d,k,lg,maskcond=mc); frame(a,hl=1); a.set_title(t,loc='left',fontsize=9)
    if lg: a.set_ylim(.1,10)
ax[0].legend(fontsize=6,ncol=5,loc='lower right'); legend_events(ax[0]); labels(ax[-1])
plt.tight_layout(rect=(0,0,1,.93)); plt.savefig(OUT+'fig1_species_ratios.png',dpi=130); plt.close()
# ---------- Fig 2 closure + beta
f,ax=fig(2,4,10,'')
for a,(k,t,h) in zip(ax,[('phi_ratio','(a) phi_cb / phi_metered',1),('beta_n2','(b) film-nitrogen share beta (U3, as stored)',1),('carbon_balance_pct_sheet','(c) facility carbon balance, sheet value (%)',100),('film_frac','(d) film mass fraction of total flow (metering input to beta)',None)]):
    series(a,d,k); frame(a,hl=h); a.set_title(t,loc='left',fontsize=9)
ax[0].legend(fontsize=6,ncol=4,loc='lower right'); legend_events(ax[0]); labels(ax[-1])
plt.tight_layout(rect=(0,0,1,.93)); plt.savefig(OUT+'fig2_closure_beta.png',dpi=130); plt.close()
nm=d[(d.p4_pa.between(9e5,10.5e5))&(d.t3_k.between(740,780))&(d.phi_total.between(.45,.55))]
# ---------- Fig 3 metering side
f,ax=fig(3,6,17,'')
mm=[('air_p4','(a) metered air / p4 (kg/s per MPa), NOMINAL setpoint only (p4 9-10.5 bar, T3 740-780 K, phi_total 0.45-0.55)'),
    ('air_corr','(b) metered air * sqrt(T3) / p4, nominal setpoint'),
    ('K_vent','(c) mdot_air*sqrt(T_line_up)/p_venturi_up (x1e3), nominal setpoint; p_venturi_up stored only from 2025-09-30'),
    ('mdot_fuel_main_kg_s','(d) main fuel flow (kg/s), nominal setpoint'),
    ('pilot_fuel','(e) pilot fuel flow, primary+secondary (kg/s), nominal setpoint'),
    ('t3_k','(f) T3 (K), nominal setpoint')]
for a,(k,t) in zip(ax,mm):
    s_=nm.dropna(subset=[k]); series(a,s_,k); frame(a); a.set_title(t,loc='left',fontsize=8)
legend_events(ax[0]); labels(ax[-1])
plt.tight_layout(rect=(0,0,1,.93)); plt.savefig(OUT+'fig3_metering_side.png',dpi=130); plt.close()
# fixed-setpoint comparison: config 7 and 8 only, grouped by rounded phi_total and p4 (bar)
s=d[d.config.isin([7,8])].copy(); s['sp']=s.phi_total.round(1).astype(str)+'|'+(s.p4_pa/1e5).round(0).astype(str)
top=s.groupby('sp').x.nunique().sort_values(ascending=False).head(6).index.tolist()
f,ax=plt.subplots(3,1,figsize=(13,10),sharex=True)
for a,(k,t) in zip(ax,[('air_p4','metered air / p4'),('mdot_fuel_main_kg_s','main fuel flow (kg/s)'),('pilot_fuel','pilot fuel flow, primary+secondary (kg/s)')]):
    for sp in top:
        g=s[s.sp==sp].groupby('x')[k].median(); a.plot(g.index,g.values,'o-',ms=4,lw=.8,label='phi_tot|p4(bar) = '+sp)
    frame(a); a.set_title('(%s) %s per day at the %d most-visited config 7/8 setpoints'%('abc'[ax.tolist().index(a)],t,len(top)),loc='left',fontsize=9)
ax[0].legend(fontsize=6,ncol=3); legend_events(ax[0]); labels(ax[-1])
plt.tight_layout(rect=(0,0,1,.93)); plt.savefig(OUT+'fig3b_fixed_setpoints.png',dpi=130); plt.close()
# ---------- Fig 4 analyzer side
f,ax=fig(4,5,13,'')
for a,(k,t) in zip(ax,[('snr_2500_mean','(a) FTIR SNR @2500 (mean per case)'),('cell_t_c_mean','(b) FTIR cell T (C)'),('cell_p_atm_mean','(c) FTIR cell P (atm)'),('bad_scans_mean','(d) bad-scan counter (mean)'),('x_h2o_amb','(e) ambient H2O seen by FTIR (x_h2o_amb)')]):
    s=d.dropna(subset=[k]); series(a,s,k); frame(a); a.set_title(t,loc='left',fontsize=9)
legend_events(ax[0]); labels(ax[-1])
plt.tight_layout(rect=(0,0,1,.93)); plt.savefig(OUT+'fig4_analyzer_side.png',dpi=130); plt.close()
# ---------- tables
agg=dict(n=('case','size'),nem=('co2_pct_dry','count'),ttype=('test_type',lambda s:'/'.join(sorted(set(map(str,s))))),fuels=('fuel',lambda s:'/'.join(sorted(set(s)))),cfg=('config',lambda s:'/'.join(str(int(x)) for x in sorted(set(s)))),
 phi=('phi_ratio','median'),beta=('beta_n2','median'),co2=('r_co2d','median'),o2=('r_o2d','median'),co=('r_co','median'),nox=('r_nox','median'),
 airp4=('air_p4','median'),aircorr=('air_corr','median'),Kv=('K_vent','median'),t3=('t3_k','median'),snr=('snr_2500_mean','median'),cellT=('cell_t_c_mean','median'),cellP=('cell_p_atm_mean','median'))
g=d.groupby('date').agg(**agg)
g['h2o']=d[~d.cond].groupby('date').r_h2o.median()
g['mainfuel']=d.groupby('date').mdot_fuel_main_kg_s.median();g['p4bar']=d.groupby('date').p4_pa.median()/1e5;g['air']=d.groupby('date').mdot_air_kg_s.median()
g.to_csv(R+'docs/analysis/closure_debate_2026-12-16_tables.csv')
pd.set_option('display.width',300,'display.max_columns',40); print(g.round(3).to_string())
for k in ['r_co2d','r_o2d','r_co','r_nox','air_p4','air_corr','K_vent','t3_k','main_over_air_phi','pilot_over_air_phi','phi_ratio','beta_n2','snr_2500_mean']:
    pre=d[(d.config==7)&(d.date<'2025-09-30')][k].median(); post=d[(d.date>='2025-09-30')&(d.config==7)][k].median(); p8=d[d.config==8][k].median()
    print(k,'cfg7 pre %.4g | cfg7 post %.4g | cfg8 %.4g'%(pre,post,p8))
print(top)
h=nm.groupby('date').agg(n=('case','size'),cfg=('config',lambda s:'/'.join(str(int(x)) for x in sorted(set(s)))),air=('mdot_air_kg_s','median'),air_p4=('air_p4','median'),air_corr=('air_corr','median'),Kv=('K_vent','median'),main=('mdot_fuel_main_kg_s','median'),pilot=('pilot_fuel','median'),t3=('t3_k','median'),p4=('p4_pa',lambda s:s.median()/1e5),mfa=('main_over_air_phi','median'),pfa=('pilot_over_air_phi','median'),phi_ratio=('phi_ratio','median'))
h.to_csv(R+'docs/analysis/closure_debate_2026-12-16_nominal_setpoint.csv'); print(h.round(4).to_string())
