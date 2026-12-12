"""Recirculation metrics from mean PIV fields (means/*.npz) vs fuel temperature.
Coordinates (Philo PIV_preparation.py / CropLog): x [mm] downstream of injector exit, y [mm] from combustor
centreline; D_j = 1.22 in = 30.99 mm (Stagnation_Lines_combined.py). Stereo PIV, Vx = axial.
rho assumed uniform across a station and across conditions -> volumetric flux stands in for mass flux."""
import glob, os, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D='/Users/timkayser/.claude/jobs/c4ca384d/tmp/piv/'; DJ=30.99
cases=pd.read_csv('/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/data/processed/cases.csv').set_index('test_name')
STA=[10,20,30,40,50]
def flux(U,y,j,ylim=38.0):
    """axisymmetric flux 2*pi*int r U dr, each half separately, then averaged; returns (Qrev,Qfwd) [m/s*mm^2]"""
    u=U[:,j]; yy=y[:,j]; dy=abs(yy[1]-yy[0]); ok=np.isfinite(u)&(abs(yy)<=ylim); r=abs(yy)
    qr=np.pi*np.nansum(np.where(ok&(u<0),u*r,0))*dy   # pi = 2*pi * (1/2 halves)
    qf=np.pi*np.nansum(np.where(ok&(u>0),u*r,0))*dy
    return -qr,qf
def metrics(U,x,y):
    U=np.where(U==0,np.nan,U); xv=x[0]; yv=y[:,0]; m={}
    for s in STA:
        j=np.argmin(abs(xv-s)); qr,qf=flux(U,y,j); m[f'Qrev_{s}']=qr; m[f'frac_{s}']=qr/qf
    j5=np.argmin(abs(xv-5)); _,qin=flux(U,y,j5)
    for s in STA: m[f'Qrev_in_{s}']=m[f'Qrev_{s}']/qin
    m['frac_mean']=np.mean([m[f'Qrev_in_{s}'] for s in [20,30,40]]); m['Qin']=qin
    sel=(xv>=2)&(xv<=52); dA=abs(xv[1]-xv[0])*abs(yv[1]-yv[0]); box=np.abs(y)<38
    m['A_rev']=np.nansum((U<0)&box&sel[None,:])*dA/DJ**2           # reverse area / Dj^2
    m['A_rev_x15']=np.nansum((U<0)&box&(xv>=15)[None,:]&sel[None,:])*dA/DJ**2
    m['Umin']=np.nanmin(np.where(box,U,np.nan))
    # centreline (|y|<1.5 mm)
    uc=np.nanmean(U[np.abs(yv)<1.5],0)
    neg=np.where((uc<0)&(xv>2)&(xv<52))[0]
    m['cl_rev_start']=xv[neg[0]] if len(neg) else np.nan; m['cl_rev_end']=xv[neg[-1]] if len(neg) else np.nan
    k=np.where((xv>xv[neg[-1]] if len(neg) else xv>2)&(uc>=5))[0]; m['cl_U5']=xv[k[0]] if len(k) else np.nan
    # CRZ border: outermost |y|<35 with U<0 per station & half, for x in 25..50 ; jet peak position per half
    rb=[];wid=[];pk={1:[],-1:[]}
    for j in np.where((xv>=5)&(xv<=50))[0]:
        w=0
        for sgn in (1,-1):
            h=(sgn*yv>0)&(sgn*yv<35); u=U[h,j]; r=abs(yv[h])
            rr=r[u<0]; ro=rr.max() if len(rr) else 0; w+=ro
            if xv[j]>=25: rb.append(ro)
            if np.any(np.isfinite(u)): pk[sgn].append((xv[j],r[np.nanargmax(u)]))
        wid.append(w)
    m['crz_rborder']=np.mean(rb)/DJ; m['crz_wmax']=np.max(wid)/DJ
    ang=[]
    for sgn in (1,-1):
        a=np.array(pk[sgn]); a=a[(a[:,0]<=30)]; ang.append(np.degrees(np.arctan(np.polyfit(a[:,0],a[:,1],1)[0])))
    m['jet_angle']=np.mean(ang)
    return m
rows=[]
for f in sorted(glob.glob(D+'means/*.npz')):
    t=os.path.basename(f)[:-4]; d=np.load(f); r={'test':t,'date':t[4:12]}
    c=cases.loc[t]; r.update(phi=c.phi_total,Tf=c.t_fuel_avg_k,p4=c.p4_pa/1e6,mdot=c.mdot_air_kg_s,cfg=c.config)
    mm=metrics(d['Vx'],d['x'],d['y']); m1=metrics(d['Vx_h1'],d['x'],d['y']); m2=metrics(d['Vx_h2'],d['x'],d['y'])
    for k,v in mm.items(): r[k]=v; r['conv_'+k]=abs(m1[k]-m2[k])/2
    rows.append(r)
R=pd.DataFrame(rows); R.to_csv(D+'metrics.csv',index=False)
# Philo's own stagnation-line metric (Stagnation_Lines_combined.pkl, Vx=5 m/s contour, circled region)
import pickle
S=pd.DataFrame(pickle.load(open('/Volumes/projects/FAA-HFC/Testing/DataReduction/Processed/PIV/Stagnation_Lines/Stagnation_Lines_combined.pkl','rb'),encoding='latin1'))
S['test']=[f'FAA_20210730_Test{n:03d}' for n in range(4,16)]+[f'FAA_20210913_Test{n:03d}' for n in range(2,6)]
R=R.merge(S[['test','Xavg','Xmax']],on='test',how='left')
Q=['Qin','Qrev_30','Qrev_40','Qrev_in_20','Qrev_in_40','frac_20','frac_30','frac_40','frac_mean','Qrev_in_30','A_rev','A_rev_x15','Umin','cl_rev_end','cl_U5','crz_rborder','crz_wmax','jet_angle','Xavg']
out=[]
for name,g in [('0730 (10 bar, 4 phi x 3 Tf)',R[R.date=='20210730']),('0211 (10 bar, phi .38, 294-423 K)',R[R.date=='20220211']),('0425 (cfg 6, phi .37, 301-424 K)',R[R.date=='20220425']),('0615 (10 bar, 3 phi x 3 Tf, no GPOD)',R[R.date=='20210615'])]:
    if len(g)<3: continue
    for q in Q:
        gg=g[np.isfinite(g[q])]
        if len(gg)<3: continue
        X=np.c_[np.ones(len(gg)),(gg.Tf-470)/100]+0
        if gg.phi.std()>0.01: X=np.c_[X,(gg.phi-0.4)/0.05]
        b,res,_,_=np.linalg.lstsq(X,gg[q].values,rcond=None); dof=len(gg)-X.shape[1]
        s2=np.sum((gg[q].values-X@b)**2)/max(dof,1); se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
        out.append(dict(set=name,metric=q,n=len(gg),mean=gg[q].mean(),slope_per100K=b[1],se=se[1],t=b[1]/se[1],
                        slope_per_0p05phi=b[2] if len(b)>2 else np.nan,resid_sd=np.sqrt(s2),conv=g['conv_'+q].mean() if 'conv_'+q in g else np.nan))
T=pd.DataFrame(out); T.to_csv(D+'trends.csv',index=False)
pd.set_option('display.width',250); print(R[['test','phi','Tf','p4','frac_20','frac_30','frac_40','A_rev','Umin','cl_rev_end','cl_U5','crz_rborder','crz_wmax','jet_angle','Xavg']].round(3).to_string())
print(T.round(4).to_string())
# 20 bar vs 10 bar at ~577-590 K
hp=R[R.date=='20210913']; lp=R[(R.date=='20210730')&(R.Tf>560)]
for q in Q: print('P:',q, 'Tf~580 1MPa', round(lp[q].mean(),4),'+-',round(lp[q].std(),4),' 2MPa', round(hp[q].mean(),4),'+-',round(hp[q].std(),4))
# figures
fig,ax=plt.subplots(2,3,figsize=(13,7.5)); ax=ax.ravel()
for a,q,lab in zip(ax,['frac_mean','A_rev','crz_rborder','Umin','Xavg','Qin'],
  ['Q_rev(x)/Q_fwd(x=5 mm), mean x=20,30,40 mm','reverse-flow area / D_j^2','CRZ outer border r/D_j (x=25-50 mm)','peak reverse velocity [m/s]','Philo Xavg (V_x=5 iso-contour) [mm]','forward flux at x=5 mm [m/s mm2] (inflow proxy)']):
    for dt,mk,cl in [('20210730','o','C0'),('20220211','s','C1'),('20220425','^','C2'),('20210913','d','k')]:
        g=R[R.date==dt]
        if len(g)==0 or g[q].isna().all(): continue
        sc=a.scatter(g.Tf,g[q],c=g.phi,cmap='viridis',vmin=0.36,vmax=0.46,marker=mk,edgecolor=cl,s=45,label=f'{dt} ({g.p4.mean():.1f} MPa)')
        a.errorbar(g.Tf,g[q],yerr=g['conv_'+q] if 'conv_'+q in g else None,fmt='none',ecolor='gray',lw=0.8)
    a.set_xlabel('T_fuel [K]'); a.set_title(lab,fontsize=9)
ax[0].legend(fontsize=7); fig.colorbar(sc,ax=ax,label='phi_total',shrink=0.6); fig.savefig(D+'fig_metrics_vs_Tfuel.png',dpi=130)
fig,ax=plt.subplots(1,3,figsize=(13,3.8))
for a,q in zip(ax,['frac_mean','A_rev','Xavg']):
    for tf,cl in [(367,'C0'),(486,'C3'),(577,'C2')]:
        g=R[(R.date=='20210730')&(abs(R.Tf-tf)<15)]; a.plot(g.phi,g[q],'o-',color=cl,label=f'0730 {tf} K')
    g=R[R.date=='20210913']; a.plot(g.phi,g[q],'d--',color='k',label='0913 2 MPa 587 K'); a.set_xlabel('phi_total'); a.set_title(q)
ax[0].legend(fontsize=7); fig.tight_layout(); fig.savefig(D+'fig_metrics_vs_phi.png',dpi=130)
# mean-field overlay: U=0 contours, 0730 phi~0.37 three Tf
fig,a=plt.subplots(figsize=(7,5))
for t,cl in [('FAA_20210730_Test004','C0'),('FAA_20210730_Test008','C3'),('FAA_20210730_Test012','C2')]:
    f=D+f'means/{t}.npz'
    if not os.path.exists(f): continue
    d=np.load(f); U=np.where(d['Vx']==0,np.nan,d['Vx'])
    a.contour(d['x']/DJ,d['y']/DJ,U,[0],colors=cl,linewidths=1.2); a.contour(d['x']/DJ,d['y']/DJ,U,[5],colors=cl,linestyles='--',linewidths=0.8)
    a.plot([],[],color=cl,label=f"{t[13:]} Tf={cases.loc[t].t_fuel_avg_k:.0f} K")
a.set_xlabel('x/D_j'); a.set_ylabel('y/D_j'); a.set_aspect('equal'); a.legend(fontsize=8); a.set_title('mean U=0 (solid), U=5 m/s (dashed); 1 MPa, phi~0.37')
fig.savefig(D+'fig_contours_0730_phi037.png',dpi=130)
