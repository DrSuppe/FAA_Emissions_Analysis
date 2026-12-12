import json,numpy as np,pandas as pd,re
R='/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/data/processed/calibration/2026-12-11_stageb/'
f=json.load(open(R+'fit.json'))
names=['S_366','S_589','L_e','r_m']; lo=np.array([.02,.02,.1,0]); hi=np.array([.6,.6,2,.3])
C=np.array(f['covariance']['physical']); sig=np.sqrt(np.diag(C)); print('sig recomputed',sig, [f['sigma_theta'][n] for n in names])
Cu=np.array(f['covariance']['unit_box']); print('phys==unit*w^2', np.allclose(C,Cu*np.outer(hi-lo,hi-lo)))
print('cond(cov)^.5', np.sqrt(np.linalg.cond(Cu)), 'sv ratio',f['jacobian_diagnostics']['singular_values'][0]/f['jacobian_diagnostics']['singular_values'][-1])
T=np.array([[e['theta'][n] for n in names] for e in f['ends']]); best=T[0]
print('ends J',[e['J'] for e in f['ends']]); print('max |dtheta|/sig per param', (np.abs(T-best)/sig).max(0)); print('max pairwise', max((np.abs(T[i]-T[j])/sig).max() for i in range(4) for j in range(4)))
print('dist to bounds (sig units): low',(T-lo).min(0)/sig,' high',(hi-T).min(0)/sig)
# correlation
D=np.sqrt(np.diag(C)); print('corr\n',np.round(C/np.outer(D,D),2))
# fit.log
L=open(R+'fit.log').read().splitlines(); ev=[l for l in L if ' start=' in l]
st={}
for l in ev:
    m=re.search(r'eval (\d+) J=([\d.]+) theta=\[([^\]]+)\].* start=(\d+)',l); s=int(m.group(4)); st.setdefault(s,[]).append((int(m.group(1)),float(m.group(2)),[float(x) for x in m.group(3).split(',')]))
for s,v in st.items():
    b=min(v,key=lambda x:x[1]); print('start',s,'n',len(v),'min J',b[1],'theta',b[2],'first',v[0][2])
print([l for l in L if 'start=' not in l][-15:])
# J
r=pd.read_csv(R+'residuals_cal_fit.csv'); print('n',len(r))
def rho(x,d=2.): a=np.abs(x); return np.where(a<=d,a*a,2*d*a-d*d)
rn=np.where(r.failed_nox,4.,r.r_nox_raw); rc=np.where(r.failed_co,4.,r.r_co_raw)
print('J recomputed',np.mean((rho(rn)+rho(rc))/2),'fit',f['J'], 'cols',np.mean((r.rho_nox+r.rho_co)/2))
print('beyond delta nox',(np.abs(rn)>2).sum(),'co',(np.abs(rc)>2).sum(),'failed',r.failed_nox.sum(),r.failed_co.sum())
print('share of J from linear-branch residuals', (r.rho_co[np.abs(rc)>2].sum()+r.rho_nox[np.abs(rn)>2].sum())/(r.rho_nox.sum()+r.rho_co.sum()))
print('rms r nox',np.sqrt(np.mean(rn**2)),'co',np.sqrt(np.mean(rc**2)), 'chi2/dof raw',(np.sum(rn**2)+np.sum(rc**2))/100)
print('sets: levels',r.level.value_counts().to_dict(),'fuel',r.fuel.value_counts().to_dict(),'phi min',r.phi_metered.min(),'mode',r['mode'].unique(), sorted(r.case)==sorted(f['cal_case_ids']))
