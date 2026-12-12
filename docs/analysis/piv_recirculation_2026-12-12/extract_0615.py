"""Mean fields for 20210615 from Philo's Python/Vectors pkl (no gap filling; exact-0 / NaN vectors treated invalid)."""
import os, gc, pickle, numpy as np
SRC='/Volumes/projects/FAA-HFC/Testing/DataReduction/Processed/PIV/Python/Vectors/'
OUT='/Users/timkayser/.claude/jobs/c4ca384d/tmp/piv/means/'
for t in [f'FAA_20210615_Test{n:03d}' for n in [2,4,5,6,7,8,9,10,11,12]]:
    o=OUT+t+'.npz'
    if os.path.exists(o): continue
    d=pickle.load(open(SRC+t+'.pkl','rb'),encoding='latin1')
    if t.endswith('002'): print({k:(np.shape(v)) for k,v in d.items()},flush=True)
    r={'x':np.asarray(d['x']),'y':np.asarray(d['y'])}
    for c,k in [('Vx','Velocity u'),('Vy','Velocity v'),('Vz','Velocity w')]:
        if k not in d: continue
        a=np.asarray(d[k],dtype=float); a[a==0]=np.nan; n=a.shape[0]
        r[c]=np.nanmean(a,0); r[c+'_h1']=np.nanmean(a[:n//2],0); r[c+'_h2']=np.nanmean(a[n//2:],0); r[c+'_rms']=np.nanstd(a,0)
        r[c+'_valid']=np.isfinite(a).mean(0)
        if c=='Vx': r['p_rev']=np.nanmean(np.where(np.isfinite(a),a<0,np.nan),0)
    r['nframes']=n; del d,a; gc.collect()
    for k in list(r):
        if k.startswith('V') and not k.endswith('valid'): r[k]=np.where(r.get(k[:2]+'_valid',np.ones(1))>0.3,r[k],np.nan) if False else r[k]
    np.savez_compressed(o,**r); print(t,n,flush=True)
