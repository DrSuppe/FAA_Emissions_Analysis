import pandas as pd, numpy as np, io, sys
import sys
O=(sys.argv[1] if len(sys.argv) > 1 else 'data/processed/analysis/pressure_exponent/').rstrip('/') + '/'  # output folder (scout 2026-12-09; was a tmp path)
import os; os.makedirs(O, exist_ok=True)
E=pd.read_csv('data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv',usecols=['case','ei_nox_g_kg','ei_co_g_kg','phi_metered'])
C=pd.read_csv('data/processed/cases.csv',usecols=['case','test_date','fuel','config','has_ftir','p4_pa','t3_k','t_fuel_avg_k','mdot_air_kg_s','mdot_fuel_main_kg_s'])
d=C.merge(E,on='case')
d=d[(d.has_ftir==True)&(d.ei_nox_g_kg>0)&np.isfinite(d.ei_nox_g_kg)&np.isfinite(d.phi_metered)&d.p4_pa.notna()].copy()
d['p_bar']=d.p4_pa/1e5; d['pl']=(d.p_bar*2).round()/2
d['mode']=np.where(d.mdot_fuel_main_kg_s>0,'pilot+main','pilot-only')
def tl(t):
    for l in (366,478,589):
        if abs(t-l)<=30: return l
    return -1
d['tfl']=d.t_fuel_avg_k.map(tl)
d['mdot_p']=d.mdot_air_kg_s/d.p_bar
out=io.StringIO()
def P(*a): print(*a,file=out)
inv=d.groupby(['pl','mode','fuel','tfl']).agg(n=('case','size'),phi_min=('phi_metered','min'),phi_max=('phi_metered','max'),t3_mean=('t3_k','mean'),tf_mean=('t_fuel_avg_k','mean')).round(3).reset_index()
inv.to_csv(O+'inventory.csv',index=False)
P('## 1 Inventory (has_ftir, valid NOx EI; N=%d)'%len(d));P(inv.to_string(index=False))
P('\nmdot_air/p4 (kg/s/bar) and T3 by pressure level & mode');
g=d.groupby(['pl','mode']).agg(n=('case','size'),mp_mean=('mdot_p','mean'),mp_min=('mdot_p','min'),mp_max=('mdot_p','max'),t3_mean=('t3_k','mean'),t3_min=('t3_k','min'),t3_max=('t3_k','max')).round(4)
P(g.to_string())
pm=d[d['mode']=='pilot+main']
P('\nPilot+main by T_fuel level x pressure level (counts):');P(pd.crosstab(pm.tfl,pm.pl).to_string())
P('\nHigh-P days:');P(pm[pm.pl>=15].groupby(['test_date','fuel','config']).agg(n=('case','size'),p=('p_bar','mean')).round(2).to_string())
S=0.05
def pairs(col,sig,dt3):
    hi=pm[(pm.pl>=15)&(pm.tfl==589)]; lo=pm[(pm.pl>=9)&(pm.pl<=11)&(pm.tfl==589)]
    rows=[]
    for _,h in hi.iterrows():
        c=lo[(lo.fuel==h.fuel)&((lo.phi_metered-h.phi_metered).abs()<=0.015)&((lo.t_fuel_avg_k-h.t_fuel_avg_k).abs()<=20)&((lo.t3_k-h.t3_k).abs()<=dt3)].copy()
        if len(c)==0: continue
        c['sc']=(c.config!=h.config)*1e4+(pd.to_datetime(c.test_date)-pd.to_datetime(h.test_date)).abs().dt.days
        l=c.sort_values('sc').iloc[0]
        r=np.log(h.p_bar/l.p_bar)
        rows.append(dict(case20=h.case,case10=l.case,fuel=h.fuel,cfg20=h.config,cfg10=l.config,date20=h.test_date,date10=l.test_date,
          phi20=h.phi_metered,phi10=l.phi_metered,tf20=h.t_fuel_avg_k,tf10=l.t_fuel_avg_k,t3_20=h.t3_k,t3_10=l.t3_k,p20=h.p_bar,p10=l.p_bar,
          ei20=h[col],ei10=l[col],n=np.log(h[col]/l[col])/r,sig=np.sqrt(2)*sig/r,dphi=h.phi_metered-l.phi_metered,dt3=h.t3_k-l.t3_k,phi=(h.phi_metered+l.phi_metered)/2))
    return pd.DataFrame(rows)
def summ(p,label):
    P('\n'+label)
    for f,q in p.groupby('fuel'):
        w=1/q.sig**2; m=(w*q.n).sum()/w.sum(); se=1/np.sqrt(w.sum())
        P(f'  {f}: pairs={len(q)} wmean n={m:.3f} +/-{se:.3f} (formal), scatter sd={q.n.std(ddof=1) if len(q)>1 else np.nan:.3f}, per-pair sigma={q.sig.mean():.3f}, unweighted mean={q.n.mean():.3f}')
    if len(p)>1:
        w=1/p.sig**2;m=(w*p.n).sum()/w.sum();P(f'  ALL: pairs={len(p)} wmean n={m:.3f} +/-{1/np.sqrt(w.sum()):.3f}, sd={p.n.std(ddof=1):.3f}')
def trend(p,x,lab):
    if len(p)<3: return
    A=np.c_[np.ones(len(p)),p[x]-p[x].mean()]; w=1/p.sig.values
    b,res,_,_=np.linalg.lstsq(A*w[:,None],p.n.values*w,rcond=None)
    cov=np.linalg.inv((A*w[:,None]).T@(A*w[:,None])); r=(p.n.values-A@b)*w; chi=(r**2).sum()/(len(p)-2)
    P(f'  n vs {lab}: slope={b[1]:.3f} +/-{np.sqrt(cov[1,1]):.3f} (formal), +/-{np.sqrt(cov[1,1]*chi):.3f} (scaled by chi2/dof={chi:.2f}); n at mean={b[0]:.3f}; mean {lab}={p[x].mean():.3f}')
for dt3 in (25,40):
    p=pairs('ei_nox_g_kg',S,dt3); P(f'\n## 2 NOx pairs, |dT3|<={dt3} K ({len(p)} pairs)')
    if dt3==25: p.round(4).to_csv(O+'pairs.csv',index=False)
    else: p.round(4).to_csv(O+'pairs_dT3_40.csv',index=False)
    pr=p[['case20','case10','fuel','cfg20','cfg10','date20','date10','phi20','phi10','tf20','tf10','t3_20','t3_10','p20','p10','ei20','ei10','n','sig']].round(3)
    if dt3==25: P(pr.to_string(index=False))
    summ(p,f'per fuel (dT3<={dt3})'); trend(p,'phi','phi'); trend(p,'dt3','dT3(K)')
    for f,q in p.groupby('fuel'): trend(q,'phi','phi ['+f+']')
    P('  pairs per (date20,cfg20,date10,cfg10):');P(p.groupby(['fuel','date20','cfg20','date10','cfg10']).size().to_string())
    P('  distinct 20-bar cases unmatched: %d of %d'%(len(pm[(pm.pl>=15)&(pm.tfl==589)])-p.case20.nunique(),len(pm[(pm.pl>=15)&(pm.tfl==589)])))
# CO
d_co=d[d.ei_co_g_kg>0]; pm_save=pm
pm=pm[pm.ei_co_g_kg>0]
for dt3 in (25,):
    p=pairs('ei_co_g_kg',0.10,dt3); P(f'\n## 4 CO pairs (sigma 0.10), dT3<={dt3}: {len(p)}'); 
    P(p[['case20','case10','fuel','phi20','phi10','ei20','ei10','n','sig']].round(3).to_string(index=False))
    summ(p,'CO per fuel'); trend(p,'phi','phi')
    p.round(4).to_csv(O+'pairs_co.csv',index=False)
pm=pm_save
# pooled
r=pm[(pm.tfl==589)&(pm.fuel.isin(['Jet A','GS190']))].copy()
def reg(r,inter):
    y=np.log(r.ei_nox_g_kg).values; lp=np.log(r.p_bar/10).values; ph=(r.phi_metered-0.45).values
    X=[np.ones(len(r)),lp,ph,((r.t3_k-760)/100).values,(r.fuel=='GS190').values.astype(float)]; nm=['a','n(lnP)','b(phi)','c(T3/100)','GS190']
    if inter: X.append(lp*ph); nm.append('phi*lnP')
    X=np.c_[tuple(X)]; b=np.linalg.lstsq(X,y,rcond=None)[0]; res=y-X@b; s2=res@res/(len(y)-np.linalg.matrix_rank(X)); cov=s2*np.linalg.pinv(X.T@X)
    P(f'  N={len(y)}, resid sd={np.sqrt(s2):.4f}, dof={len(y)-np.linalg.matrix_rank(X)}')
    for k,v,e in zip(nm,b,np.sqrt(np.diag(cov))): P(f'    {k:9s} {v:8.4f} +/- {e:.4f}')
P('\n## 3 Pooled regression, pilot+main, T_fuel 589 K, Jet A+GS190');P(r.groupby(['fuel','pl']).size().to_string())
P(' Model A (no interaction):');reg(r,False);P(' Model B (phi x lnP):');reg(r,True)
P(' Per-fuel check:')
for f,q in r.groupby('fuel'): 
    P(' ',f); reg(q.assign(fuel='x'),False) if q.pl.nunique()>1 else P('   single pressure')
open(O+'pexp_summary.md','w').write('# Pressure exponent of NOx/CO (generated by pexp.py)\n```\n'+out.getvalue()+'\n```\n')
print(out.getvalue())
