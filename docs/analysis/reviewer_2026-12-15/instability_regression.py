import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
O='docs/analysis/reviewer_2026-12-15/'
q=pd.read_csv(O+'instability_proxy_table.csv')
def fit(cols,sub):
    X=np.column_stack([np.ones(len(sub))]+[sub[c].values for c in cols]); y=sub.ei_nox_g_kg.values
    b=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X@b; n,k=X.shape; s2=r@r/(n-k); se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
    return n,b,se,1-r@r/((y-y.mean())**2).sum(),np.sqrt(s2)
for name,sub in [('all 67',q),('2026 only',q[q.test_date.str.startswith('2026')]),('2026, A<0.6 psi',q[q.test_date.str.startswith('2026')&(q['pt-ta-002_std_psi']<0.6)])]:
    sub=sub.copy(); sub['A']=sub['pt-ta-002_std_psi']; sub['Tc']=sub.t_fuel_avg_k
    print('==',name,'corr(A,T)=%.3f'%sub[['A','Tc']].corr().iloc[0,1],'corr(A,EI)=%.3f'%sub[['A','ei_nox_g_kg']].corr().iloc[0,1])
    for cols in (['Tc'],['A'],['Tc','A']):
        n,b,se,r2,s=fit(cols,sub); print(cols,'n',n,'b',b.round(4),'se',se.round(4),'R2 %.3f rmse %.3f'%(r2,s))
fig,ax=plt.subplots(1,2,figsize=(9,3.6))
for d,m in [('2026-10-15','o'),('2026-10-22','s'),('2025-10-29','^')]:
    s=q[q.test_date==d]; ax[0].scatter(s.t_fuel_avg_k,s['pt-ta-002_std_psi'],marker=m,label=d); ax[1].scatter(s['pt-ta-002_std_psi'],s.ei_nox_g_kg,marker=m,label=d)
ax[0].set_xlabel('T_fuel,avg (K)'); ax[0].set_ylabel('std of P4 at 100 Hz (psi)'); ax[0].set_ylim(0,1); ax[0].legend(fontsize=7)
ax[1].set_xlabel('std of P4 at 100 Hz (psi)'); ax[1].set_ylabel('EI_NOx (g/kg)')
fig.suptitle('Jet A pilot_and_main, phi_metered 0.47-0.51: 100 Hz P4 scatter is a noise floor',fontsize=9); fig.tight_layout(); fig.savefig(O+'instability_proxy.png',dpi=130)
