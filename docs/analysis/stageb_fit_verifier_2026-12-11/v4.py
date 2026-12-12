import numpy as np,pandas as pd,json
R='/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/data/processed/calibration/2026-12-11_stageb/'
x=pd.read_csv(R+'residuals_final.csv'); g=x[x.set=='H-LEAN']
for fu,q in g.groupby('fuel'):
    X=np.c_[np.ones(len(q)),q.t_fuel_k/100,q.phi_metered]
    bm=np.linalg.lstsq(X,np.log(q.ei_co_meas),rcond=None)[0][1]; bo=np.linalg.lstsq(X,np.log(q.EI_CO_model),rcond=None)[0][1]
    print('H-LEAN CO dln/100K (phi-adjusted)',fu,len(q),round(bm,3),round(bo,3))
X=np.c_[np.ones(len(g)),g.t_fuel_k/100,g.phi_metered]; print('all',np.linalg.lstsq(X,np.log(g.ei_co_meas),rcond=None)[0][1],np.linalg.lstsq(X,np.log(g.EI_CO_model),rcond=None)[0][1])
f=json.load(open(R+'fit.json')); s=np.array(list(f['sigma_theta'].values())); r=pd.read_csv(R+'residuals_cal_fit.csv')
chi_h=(r.rho_nox.sum()+r.rho_co.sum())/(104-4); chi_r=((r.r_nox_raw**2).sum()+(r.r_co_raw**2).sum())/100
print('scale huber',np.sqrt(chi_h),'raw',np.sqrt(chi_r)); print('sig*scale',s*np.sqrt(chi_h)); print('CO beyond delta cases',r.loc[r.r_co_raw.abs()>2,['case','level','phi_metered','r_co_raw']].round(2).values.tolist())
