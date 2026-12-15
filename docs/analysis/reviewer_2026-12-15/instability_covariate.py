"""WP4: 100 Hz pressure-fluctuation proxy per case vs fuel temperature and EI_NOx (read-only on crank).
Jet A, pilot_and_main, phi_metered 0.47-0.51, days 2026-10-15, 2026-10-22, 2025-10-29 (LF files only; HF files carry no pressure)."""
import numpy as np, pandas as pd, os, sys, shutil
from nptdms import TdmsFile
from scipy import signal
R='/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/'
OUT=R+'docs/analysis/reviewer_2026-12-15/'
e=pd.read_csv(R+'data/processed/emissions/2026-12-08_0f94eda/emissions_cases.csv')
c=pd.read_csv(R+'data/processed/cases.csv')[['case','t_fuel_avg_k','lf_file']]
d=e.merge(c,on='case')
s=d[(d.fuel=='Jet A')&(d['mode']=='pilot_and_main')&d.phi_metered.between(.47,.51)&d.t_fuel_avg_k.notna()
    &d.test_date.isin(['2026-10-15','2026-10-22','2025-10-29'])].copy()
CH=['pt-ta-002','pt-ta-001','pt-ma-cd-001']
rows=[]
for _,r in s.iterrows():
    day=r.test_date.replace('-','')
    p=f'/Volumes/crank/data/FAA-HFC/{day}/LF/{r.lf_file}'
    p=p if p.endswith('.tdms') else p+'.tdms'
    if not os.path.exists(p): print('missing',p); continue
    shutil.copyfile(p,'/tmp/wp4_lf.tdms')   # sequential copy is ~10x faster than TdmsFile.open on the network volume
    f=TdmsFile.read('/tmp/wp4_lf.tdms')
    g=next(g for g in f.groups() if g.name.startswith('Data'))
    x={ch:g[ch][:].astype(float) for ch in CH}
    o={'case':r.case}
    for ch,v in x.items():
        n=len(v); t=np.arange(n)/100.
        gain=100. if ch!='pt-ma-cd-001' else 100.
        v=v[500:] if n>1500 else v   # drop first 5 s
        t=np.arange(len(v))/100.
        res=v-np.polyval(np.polyfit(t,v,1),t)
        o[ch+'_std_psi']=gain*res.std(ddof=1)
        o[ch+'_dstd_psi']=gain*np.diff(v).std(ddof=1)/np.sqrt(2)   # high-frequency (white-like) part
        fr,P=signal.welch(res*gain,fs=100,nperseg=min(512,len(res)))
        b=(fr>=10)&(fr<=50); o[ch+'_rms10_50_psi']=np.sqrt(np.trapezoid(P[b],fr[b]))
        if ch=='pt-ta-002': o['f_peak_Hz']=fr[(fr>=5)][np.argmax(P[fr>=5])]; o['n_s']=len(v)/100.
    rows.append(o); print(int(r.case),flush=True)
q=pd.DataFrame(rows).merge(s[['case','test_date','t_fuel_avg_k','phi_metered','ei_nox_g_kg','ei_nox_g_kg_metered','drift_flag']],on='case')
q.to_csv(OUT+'instability_proxy_table.csv',index=False)
