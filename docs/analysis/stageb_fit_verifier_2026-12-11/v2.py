import json,numpy as np,pandas as pd
R='/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/data/processed/calibration/2026-12-11_stageb/'
A='/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/data/processed/analysis/2026-12-09_pexp/'
rf=pd.read_csv(R+'residuals_final.csv'); m=pd.read_csv(R+'model_final.csv',low_memory=False)
print('final n',len(rf),'sets',rf.set.value_counts().to_dict(), 'dup cases',rf.case.duplicated().sum())
m['p4bar']=m.p4_pa/1e5
print('err nonnull',m.error.notna().sum(), m.error.dropna().unique()[:5]); print('conv',m.closure_converged.value_counts(dropna=False).to_dict())
print('passes',m.closure_passes_used.value_counts(dropna=False).to_dict()); print('recovered',m.closure_recovered_from_pass.value_counts(dropna=False).to_dict())
x=rf.merge(m[['case','p4bar']],on='case',how='left')
cal=x[x.set=='CAL']; print('CAL n',len(cal),'max p4',cal.p4bar.max(),'phi min',cal.phi_metered.min(),'levels',cal.level.unique(), 'fuels',cal.fuel.unique())
hp=x[x.set=='H-P20']; print('H-P20',hp[['case','fuel','level','p4bar','phi_metered']].values.tolist())
print('Jet A P4>15 not in H-P20:', x[(x.fuel=='Jet A')&(x.p4bar>15)&(x.set!='H-P20')][['case','set','p4bar']].values.tolist())
hl=x[x.set=='H-LEAN']; print('H-LEAN n',len(hl),'max phi',hl.phi_metered.max(),'modes',hl['mode'].unique(),hl.fuel.value_counts().to_dict())
print('lean pilot_and_main outside H-LEAN',len(x[(x.phi_metered<0.42)&(x['mode']=='pilot_and_main')&(x.set!='H-LEAN')]))
h=pd.read_csv(R+'holdout.csv'); sl={'nox':0.05,'co':0.1}
for s in ['CAL','H-LEAN','H-P20','H-PO','H-T','H-HEFA','H-GS190']:
    g=x[x.set==s]; row=h[(h.set==s)&(h.config=='all')].iloc[0]; out=[s,len(g),int(row.n)]
    for sp,M,E in [('nox','EI_NOx_model','ei_nox_meas'),('co','EI_CO_model','ei_co_meas')]:
        lr=np.log(g[M]/g[E]); out+= [round(np.exp(np.median(lr)),3),round(row['median_ratio_'+sp],3), round((np.abs(lr)<=np.log(2)).mean(),3),round(row['frac_inside_factor2_'+sp],3), round((np.abs(lr)<=2*sl[sp]).mean(),3),round(row['frac_inside_'+sp],3)]
    print(out)
print('H-ERA overlaps? sets are exclusive in residuals_final; H-ERA in holdout n', h[(h.set=='H-ERA')&(h.config=='all')].n.values)
# J 20 cells
def rho(v,d=2.): a=np.abs(v); return np.where(a<=d,a*a,2*d*a-d*d)
print('J cal 20 cells', np.mean((rho(cal.r_nox)+rho(cal.r_co))/2))
# level medians
for lv in [366,589]:
    g=cal[cal.level==lv]; print('CAL lvl',lv,len(g),'NOx med ratio',np.exp(np.median(np.log(g.EI_NOx_model/g.ei_nox_meas))))
g=pd.read_csv(R+'residuals_cal_fit.csv')
for lv in [366,589]:
    q=g[g.level==lv]; print(' (fit10) lvl',lv,np.exp(np.median(np.log(q.EI_NOx_model/q.ei_nox_meas))))
# T slope
for fu in ['Jet A','HEFA','GS190']:
    g=x[(x.fuel.str.contains(fu.split()[0]))&(x.phi_metered.between(.47,.51))&(x['mode']=='pilot_and_main')&(x.p4bar<15)]
    if len(g)<3: print(fu,'n',len(g)); continue
    bm=np.polyfit(g.t_fuel_k,g.ei_nox_meas,1)[0]; bo=np.polyfit(g.t_fuel_k,g.EI_NOx_model,1)[0]
    print(fu,'n',len(g),'levels',g.level.value_counts().to_dict(),'meas',round(bm,4),'model',round(bo,4),'ratio',round(bo/bm,3))
print(x.fuel.unique())
# pressure exponent
p=pd.read_csv(A+'pairs_nox.csv'); mod=x.set_index('case')
meas_ei=mod.ei_nox_meas; me=mod.EI_NOx_model
res=[]
for _,q in p.iterrows():
    los=[float(c) for c in str(q.case_lo).split(';')]
    lp=np.log(q.p_hi/q.p_lo)
    nm=np.log(me[q.case_hi]/np.exp(np.mean(np.log(me[los]))))/lp
    nmeas=np.log(meas_ei[q.case_hi]/np.exp(np.mean(np.log(meas_ei[los]))))/lp
    res.append((q.fuel,q.n,nmeas,nm,q.sigma_n, q.ei_lo, np.exp(np.mean(np.log(meas_ei[los]))), np.mean(meas_ei[los])))
r=pd.DataFrame(res,columns=['fuel','n_file','n_meas','n_mod','s','eilo_file','eilo_geo','eilo_ar'])
print(r.round(4).to_string())
for fu,g in r.groupby('fuel'):
    w=1/g.s**2; print(fu,'meas wmean',np.sum(w*g.n_meas)/w.sum(),'file wmean',np.sum(w*g.n_file)/w.sum(),'model wmean',np.sum(w*g.n_mod)/w.sum(),'model mean',g.n_mod.mean())
