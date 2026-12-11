import re, numpy as np, itertools
R='/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis/data/processed/calibration/'
lo=np.array([0,-8e-3,0,0.1]); hi_=dict(d21=np.array([0.5,2e-3,3.0,2.0]), d27=np.array([0.5,2e-3,8.0,2.0]))
# use D27 box for both to compare in common coordinates
hi=np.array([0.5,2e-3,8.0,2.0])
def parse(run):
    rows=[]
    for l in open(R+run+'/fit.log'):
        m=re.match(r'eval (\d+) J=([\d.]+) theta=\[([^\]]+)\].*?(restart)?\s*$',l.strip())
        if m: rows.append((int(m.group(1)),float(m.group(2)),[float(x) for x in m.group(3).split(',')],bool(m.group(4))))
    return rows
for run in ['2026-12-09_d21','2026-12-10_d27']:
    rows=parse(run); print('=====',run,len(rows))
    for tag in [False,True]:
        rr=[r for r in rows if r[3]==tag]
        if not rr: continue
        J=np.array([r[1] for r in rr]); T=np.array([r[2] for r in rr]); U=(T-lo)/(hi-lo)
        print('--- restart' if tag else '--- main', 'n',len(rr),'Jmin',J.min(),'at',T[J.argmin()],'eval',rr[J.argmin()][0])
        # best-so-far path
        b=np.inf
        for r in rr:
            if r[1]<b-1e-4: b=r[1]; print('  best',r[0],round(r[1],4),r[2])
        # last 5 best of the last 25 evals ~ final simplex
        last=np.arange(len(rr))[-25:]; idx=last[np.argsort(J[last])[:5]]
        S=U[idx]; print('  final-simplex proxy (unit box) spread per coord', np.ptp(S,axis=0).round(4),'J spread',np.ptp(J[idx]).round(5))
        # pair noise: |dJ| vs |du|
        d=[];dj=[]
        for i,j in itertools.combinations(range(len(rr)),2):
            du=np.linalg.norm(U[i]-U[j]); d.append(du); dj.append(abs(J[i]-J[j]))
        d=np.array(d);dj=np.array(dj)
        for a,bb in [(0,1e-3),(1e-3,3e-3),(3e-3,1e-2),(1e-2,3e-2),(3e-2,0.1)]:
            m=(d>=a)&(d<bb)
            if m.sum(): print(f'  |du| in [{a},{bb}): n={m.sum()} median|dJ|={np.median(dj[m]):.4f} max={dj[m].max():.4f}')
        close=np.argsort(d)[:6]
    # local quadratic on all evals (main+restart) within radius of best
    J=np.array([r[1] for r in rows]); U=(np.array([r[2] for r in rows])-lo)/(hi-lo)
    for rad in [0.08,0.15]:
        u0=U[J.argmin()]; m=(np.linalg.norm(U-u0,axis=1)<rad)&(J<2.2)
        X=U[m]-u0; n=m.sum()
        cols=[np.ones(n)]+[X[:,i] for i in range(4)]+[X[:,i]*X[:,j]*(1 if i==j else 1) for i in range(4) for j in range(i,4)]
        A=np.column_stack(cols); c,res,rk,_=np.linalg.lstsq(A,J[m],rcond=None)
        H=np.zeros((4,4)); k=5
        for i in range(4):
            for j in range(i,4):
                if i==j: H[i,i]=2*c[k]
                else: H[i,j]=H[j,i]=c[k]
                k+=1
        w,V=np.linalg.eigh(H); pred=A@c; rms=np.sqrt(np.mean((pred-J[m])**2))
        print(f' quad fit rad {rad}: n={n} rank={rk} rms resid={rms:.4f} grad={c[1:5].round(3)}')
        for e,v in zip(w,V.T): print('   eig',round(e,3),'vec(S0,S1,q,Le)',v.round(3))
print('\n===== jump pairs (|du|<3e-3, |dJ|>0.1) and D27-main local quadratic')
for run in ['2026-12-09_d21','2026-12-10_d27']:
    rows=parse(run); J=np.array([r[1] for r in rows]); T=np.array([r[2] for r in rows]); U=(T-lo)/(hi-lo)
    nj=0
    for i,j in itertools.combinations(range(len(rows)),2):
        du=np.linalg.norm(U[i]-U[j])
        if du<3e-3 and abs(J[i]-J[j])>0.1:
            nj+=1
            if nj<=6: print(run,rows[i][0],rows[i][3],round(J[i],4),rows[j][0],rows[j][3],round(J[j],4),'du',round(du,5),'dtheta',(T[j]-T[i]))
    print(run,'n jump pairs',nj)
    # high-J outliers in tight clusters: for each eval, J minus median J of neighbours within 3e-3
    out=[]
    for i in range(len(rows)):
        nb=np.linalg.norm(U-U[i],axis=1)<3e-3
        if nb.sum()>=4: out.append(J[i]-np.median(J[nb]))
    out=np.array(out); print(run,'J - local median: n',len(out),'frac >0.05:',np.mean(out>0.05).round(3),'values>0.05:',np.sort(out[out>0.05]).round(3))
rows=[r for r in parse('2026-12-10_d27') if not r[3]]+[r for r in parse('2026-12-10_d27') if r[3]][:60]
J=np.array([r[1] for r in rows]); U=(np.array([r[2] for r in rows])-lo)/(hi-lo)
u0=U[J.argmin()]
for rad in [0.06,0.1]:
    m=(np.linalg.norm(U-u0,axis=1)<rad)&(J<J.min()+0.15)  # drop jump outliers
    X=U[m]-u0;n=m.sum()
    A=np.column_stack([np.ones(n)]+[X[:,i] for i in range(4)]+[X[:,i]*X[:,j] for i in range(4) for j in range(i,4)])
    c,*_=np.linalg.lstsq(A,J[m],rcond=None);H=np.zeros((4,4));k=5
    for i in range(4):
        for j in range(i,4):
            H[i,j]=H[j,i]=(2*c[k] if i==j else c[k]);k+=1
    w,V=np.linalg.eigh(H);print(f'D27 local quad rad {rad} n={n} rms={np.sqrt(np.mean((A@c-J[m])**2)):.4f} grad={c[1:5].round(3)}')
    for e,v in zip(w,V.T): print('   eig',round(e,2),'vec',v.round(3),' dJ for 0.1 step',round(0.5*e*0.01,4))
