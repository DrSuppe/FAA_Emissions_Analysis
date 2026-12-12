import numpy as np,pandas as pd
R='/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/data/processed/calibration/2026-12-11_stageb/'
x=pd.read_csv(R+'residuals_final.csv'); m=pd.read_csv(R+'model_final.csv',low_memory=False)
x['set']=x['set'].fillna('NONE'); x=x.merge(m[['case','p4_pa','closure_passes_used','mode']].rename(columns={'mode':'mmode'}),on='case'); x['p4bar']=x.p4_pa/1e5
print('passes NaN cases by set/mode', x[x.closure_passes_used.isna()].groupby(['set','mode']).size().to_dict())
n0=x[x.set=='NONE']; print('no-set',len(n0),n0.groupby(['fuel','level','mode']).size().to_dict(),'phi',n0.phi_metered.min(),n0.p4_pa.max()/1e5)
h=pd.read_csv(R+'holdout.csv'); sl={'nox':0.05,'co':0.1}
def rho(v,d=2.): a=np.abs(v); return np.where(a<=d,a*a,2*d*a-d*d)
for s in ['CAL','H-T','H-ERA']:
    g=x[x.set.str.split(';').apply(lambda L:s in L)]; row=h[(h.set==s)&(h.config=='all')].iloc[0]; out=[s,len(g),int(row.n)]
    for sp,M,E in [('nox','EI_NOx_model','ei_nox_meas'),('co','EI_CO_model','ei_co_meas')]:
        lr=np.log(g[M]/g[E]); out+=[round(np.exp(np.median(lr)),3),round(row['median_ratio_'+sp],3),round((np.abs(lr)<=np.log(2)).mean(),3),round(row['frac_inside_factor2_'+sp],3),round((np.abs(lr)<=2*sl[sp]).mean(),3),round(row['frac_inside_'+sp],3)]
    print(out)
    if s=='CAL':
        print(' CAL max p4',g.p4bar.max(),'phi min',g.phi_metered.min(),g.level.value_counts().to_dict(),'J20',np.mean((rho(g.r_nox)+rho(g.r_co))/2), 'n beyond delta co',(g.r_co.abs()>2).sum(),'nox',(g.r_nox.abs()>2).sum())
        for lv in ['366','589']:
            q=g[g.level==lv]; print('  final lvl',lv,len(q),np.exp(np.median(np.log(q.EI_NOx_model/q.ei_nox_meas))))
for fu,lo,hi in [('Jet A',.47,.51),('HEFA',.47,.51),('GS190',.51,.56),('GS190',.47,.51)]:
    for pf in [False,True]:
        g=x[(x.fuel==fu)&(x.phi_metered.between(lo,hi))&(x['mode']=='pilot_and_main')]
        if pf: g=g[g.p4bar<15]
        bm=np.polyfit(g.t_fuel_k,g.ei_nox_meas,1)[0]; bo=np.polyfit(g.t_fuel_k,g.EI_NOx_model,1)[0]
        print(fu,lo,hi,'p<15' if pf else 'allP','n',len(g),'meas',round(bm,4),'model',round(bo,4),'ratio',round(bo/bm,3))
