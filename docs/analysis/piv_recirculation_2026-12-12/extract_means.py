"""Extract time-mean PIV fields from Philo's GPOD gap-filled .mat files (read-only).
Out: means/<test>.npz with x,y [mm], U,V,W mean [m/s], half-split means, reverse-flow probability."""
import os, sys, gc, numpy as np, scipy.io as sio
SRC='/Volumes/projects/FAA-HFC/Testing/DataReduction/Processed/PIV/Gap_Filling/'
OUT='/Users/timkayser/.claude/jobs/c4ca384d/tmp/piv/means/'
tests=[f[:-4] for f in sorted(os.listdir(SRC)) if f.endswith('.mat') and '_old' not in f]
for t in tests:
    o=OUT+t+'.npz'
    if os.path.exists(o): continue
    r={}
    g=sio.loadmat(SRC+t+'.mat',variable_names=['x','y']); r['x']=g['x']; r['y']=g['y']
    for c in ['Vx','Vy','Vz']:
        a=sio.loadmat(SRC+t+'.mat',variable_names=[c+'_GPOD'])[c+'_GPOD']
        n=a.shape[2]
        r[c]=a.mean(2); r[c+'_h1']=a[:,:,:n//2].mean(2); r[c+'_h2']=a[:,:,n//2:].mean(2)
        r[c+'_rms']=a.std(2)
        if c=='Vx': r['p_rev']=(a<0).mean(2)
        del a; gc.collect()
    r['nframes']=n
    np.savez_compressed(o,**r); print(t,n,flush=True)
