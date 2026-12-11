# Abstract number check (writer B, 2026-12-08): recomputes the accepted abstract's quantitative claims from the U3 run; results in docs/paper_ideal/abstract_number_check.md.
import pandas as pd, numpy as np
R='/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/'
e=pd.read_csv(R+'data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv')
c=pd.read_csv(R+'data/processed/cases.csv')[['case','t_fuel_avg_k','t3_k','p4_pa']]
d=e.merge(c,on='case',how='left')
print('n',len(d),'missing Tf',d.t_fuel_avg_k.isna().sum())
L=np.array([366,478,589])
def lev(t):
    i=np.argmin(abs(L-t)); return L[i] if abs(L[i]-t)<=30 else np.nan
d['lev']=d.t_fuel_avg_k.apply(lev)
d['p4_bar']=d.p4_pa/1e5
print('Tf missing cases',d[d.t_fuel_avg_k.isna()][['case','fuel','mode']].to_dict('records'))
print('P4 off 1MPa (outside 8.5-11 bar):',d[(d.p4_bar<8.5)|(d.p4_bar>11)].groupby(['fuel','mode']).size().to_dict())
d=d.dropna(subset=['t_fuel_avg_k']).copy()
import sys
ONE=len(sys.argv)>1
if ONE: d=d[(d.p4_bar>=8.5)&(d.p4_bar<=11)].copy(); print('== 1 MPa subset n',len(d))
print(d.groupby(['fuel','mode','lev'],dropna=False).size().unstack())
print('P4 bar', d.p4_bar.describe().round(2).to_dict()); print('T3', d.t3_k.describe().round(0).to_dict())
print('Tf range', d.t_fuel_avg_k.min(), d.t_fuel_avg_k.max(), 'phi', d.phi_metered.min(), d.phi_metered.max())
print('flags: drift',d.drift_flag.sum(),'short',d.short_window.sum(),'closure_out',d.carbon_closure_out.sum())
st=d[~d.drift_flag.astype(bool)]; print('non-drift n',len(st))
def ols(x,y):
    X=np.column_stack([np.ones_like(x),x]); b,res,_,_=np.linalg.lstsq(X,y,rcond=None)
    r=y-X@b; n=len(y); s2=r@r/(n-2); cov=s2*np.linalg.inv(X.T@X); return b[1],np.sqrt(cov[1,1]),n
pm=d[d['mode']=='pilot_and_main'].copy()
print('\n(a1) NOx EI slope per 0.1 phi, pilot_and_main, within fuel x level')
for (f,l),g in pm.dropna(subset=['lev']).groupby(['fuel','lev']):
    if len(g)>=4 and g.phi_metered.std()>0.02:
        s,se,n=ols(g.phi_metered.values,g.ei_nox_g_kg.values); print(f,l,'n',n,'phi %.2f-%.2f'%(g.phi_metered.min(),g.phi_metered.max()),'slope/0.1 %.2f +- %.2f'%(s/10,se/10), 'P4 %.1f-%.1f'%(g.p4_bar.min(),g.p4_bar.max()))
# per fuel and pooled: common slope with group intercepts
def common(g,grp,x,y):
    D=pd.get_dummies(g[grp].astype(str).agg('|'.join,axis=1)).astype(float)
    X=np.column_stack([g[x].values,D.values]); yy=g[y].values
    b=np.linalg.lstsq(X,yy,rcond=None)[0]; r=yy-X@b; n,k=X.shape; s2=r@r/(n-k); cov=s2*np.linalg.inv(X.T@X)
    return b[0],np.sqrt(cov[0,0]),n
g0=pm.dropna(subset=['lev'])
for f,g in g0.groupby('fuel'):
    s,se,n=common(g,['lev'],'phi_metered','ei_nox_g_kg'); print('per-fuel common slope',f,n,'%.2f +- %.2f per 0.1'%(s/10,se/10))
s,se,n=common(g0,['fuel','lev'],'phi_metered','ei_nox_g_kg'); print('pooled common slope',n,'%.2f +- %.2f per 0.1'%(s/10,se/10))
print('\n(a2) NOx slope per K at |phi-0.49|<=0.02, pilot_and_main')
m=pm[(pm.phi_metered-0.49).abs()<=0.02]
for f,g in m.groupby('fuel'):
    s,se,n=ols(g.t_fuel_avg_k.values,g.ei_nox_g_kg.values); print(f,'n',n,'Tf %.0f-%.0f'%(g.t_fuel_avg_k.min(),g.t_fuel_avg_k.max()),'slope %.4f +- %.4f g/kg/K'%(s,se),'P4 %.1f-%.1f T3 %.0f-%.0f'%(g.p4_bar.min(),g.p4_bar.max(),g.t3_k.min(),g.t3_k.max()),'medNOx %.2f'%g.ei_nox_g_kg.median())
    # partial: control phi linearly
    X=np.column_stack([np.ones(len(g)),g.t_fuel_avg_k,g.phi_metered]); b=np.linalg.lstsq(X,g.ei_nox_g_kg.values,rcond=None)[0]; print('   with phi covariate: %.4f'%b[1])
s,se,n=common(m,['fuel'],'t_fuel_avg_k','ei_nox_g_kg'); print('pooled (fuel intercepts)',n,'%.4f +- %.4f'%(s,se))
print('\n(a3) CO: ln EI_CO slope per 100 K, same matched set')
m=m[m.ei_co_g_kg>0].copy(); m['lnco']=np.log(m.ei_co_g_kg)
for f,g in m.groupby('fuel'):
    s,se,n=ols(g.t_fuel_avg_k.values,g.lnco.values); print(f,n,'%.1f %% per 100 K (+-%.1f in log pts)'%(100*(np.exp(100*s)-1),100*100*se), 'absolute slope %.3f g/kg per 100K'%(100*ols(g.t_fuel_avg_k.values,g.ei_co_g_kg.values)[0]))
s,se,n=common(m,['fuel'],'t_fuel_avg_k','lnco'); print('pooled',n,'%.1f %% per 100 K, se %.1f log-pts'%(100*(np.exp(100*s)-1),1e4*se))
# all pilot_and_main with phi covariate and fuel dummies
g=pm[pm.ei_co_g_kg>0].copy(); D=pd.get_dummies(g.fuel).astype(float)
X=np.column_stack([g.t_fuel_avg_k,g.phi_metered,D.values]); y=np.log(g.ei_co_g_kg.values); b=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X@b; cov=(r@r/(len(y)-X.shape[1]))*np.linalg.inv(X.T@X)
print('all PM ln CO ~ Tf + phi + fuel:', len(y),'%.1f %%/100K se %.1f'%(100*(np.exp(100*b[0])-1),1e4*np.sqrt(cov[0,0])),'fuel effects rel. ', dict(zip(D.columns,np.round(b[2:],3))))
X=np.column_stack([g.t_fuel_avg_k,g.phi_metered,g.t3_k,g.p4_bar,D.values]); b=np.linalg.lstsq(X,y,rcond=None)[0]; print('  + T3,P4 covariates: %.1f %%/100K; fuel intercepts'%(100*(np.exp(100*b[0])-1)), dict(zip(D.columns,np.round(b[4:],3))))
print('\n(a4) eta_b'); print('min %.3f'%d.eta_b_pct.min(),'share>=99.8 %.3f'%(d.eta_b_pct>=99.8).mean(),'n<99.8',(d.eta_b_pct<99.8).sum())
print(d[d.eta_b_pct<99.8][['case','fuel','mode','phi_metered','t_fuel_avg_k','eta_b_pct']].sort_values('eta_b_pct').head(15).to_string())
print('by mode min', d.groupby('mode').eta_b_pct.agg(['min','median']).to_dict())
print('\n(a5) CO fuel ordering at matched level & phi bin (pilot_and_main)')
pm2=pm.dropna(subset=['lev']).copy(); pm2['pb']=(pm2.phi_metered/0.04).round()*0.04
t=pm2.groupby(['lev','pb','fuel']).ei_co_g_kg.median().unstack(); print(t.dropna(thresh=2).round(2).to_string())
for a,bb in [('HEFA','Jet A'),('GS190','Jet A'),('HEFA','GS190')]:
    tt=t[[a,bb]].dropna(); print(a,'/',bb,'n cells',len(tt),'median ratio %.2f'%(tt[a]/tt[bb]).median(), 'cells lower', (tt[a]<tt[bb]).sum())
print('\n(a6) NOx drivers: ln NOx ~ phi + T3 + Tf + P4 (PM), standardized')
g=pm.copy(); Z=lambda s:(s-s.mean())/s.std()
X=np.column_stack([np.ones(len(g)),Z(g.phi_metered),Z(g.t3_k),Z(g.t_fuel_avg_k),Z(g.p4_bar)]); y=np.log(g.ei_nox_g_kg); b=np.linalg.lstsq(X,y,rcond=None)[0]; print('std betas phi,T3,Tf,P4',np.round(b[1:],3),'R2 %.2f'%(1-((y-X@b)**2).sum()/((y-y.mean())**2).sum()))
print(g[['phi_metered','t3_k','t_fuel_avg_k','p4_bar']].corr().round(2))
print('\n(b) medians PM by fuel x level')
print(pm2.groupby(['fuel','lev'])[['ei_nox_g_kg','ei_co_g_kg','ei_uhc_g_kg','phi_metered','p4_bar','t3_k']].agg(['median','count']).round(2).to_string())
po=d[d['mode']=='pilot_only']
print('\npilot only'); print(po.groupby(['fuel','config'])[['t_fuel_avg_k','phi_metered','p4_bar','t3_k']].agg(['min','max']).round(2).to_string())
for f,g in po.groupby('fuel'):
    for col in ['ei_nox_g_kg','ei_co_g_kg','ei_uhc_g_kg']:
        s,se,n=ols(g.t_fuel_avg_k.values,g[col].values); print(f,col,n,'per 100K %.2f +- %.2f'%(100*s,100*se),'median %.2f range %.2f-%.2f'%(g[col].median(),g[col].min(),g[col].max()))
    print(f,'pilot-only medians by level',g.groupby('lev')[['ei_nox_g_kg','ei_co_g_kg','ei_uhc_g_kg']].median().round(2).to_dict())
print('\n(c) era metered/cb'); print(e.groupby('fuel').ei_nox_ratio_metered_cb.median().round(3).to_dict())
print('NOx EI range PM', pm.ei_nox_g_kg.min(), pm.ei_nox_g_kg.max(), 'CO range', pm.ei_co_g_kg.min(), pm.ei_co_g_kg.max())
print('NO2/NOx ppm median', (d.no2_ppm_wet/d.nox_ppm_wet).groupby(d['mode']).median().round(3).to_dict())
