"""Small network experiments: python exp.py <tag> <cases comma> <json list of [label, S0,S1,q,Le, stage]>"""
import sys, json, os, time
P='/Users/timkayser/Documents/ProgrammSupport/PyCharm/EMISSIONS/FAA/FAA_Emissions_Analysis'
sys.path.insert(0,P+'/src')
import pandas as pd
from faa_emissions_analysis.calibration import morris_setup as ms
def main():
    tag, cases, pts = sys.argv[1], [float(c) for c in sys.argv[2].split(',')], json.loads(sys.argv[3])
    solver={'fit':{'rtol':1e-7,'atol':1e-12},'final':{'rtol':1e-9,'atol':1e-15}}
    cdf=pd.read_csv(P+'/data/processed/cases.csv')
    out=[]; runners={}
    for lab,s0,s1,q,le,stage in pts:
        if stage not in runners: runners[stage]=ms.ModelRunner(cdf,2,stage=stage,solver=solver)
        t0=time.time(); m=runners[stage].run([s0,s1,q,le],cases,10)
        m['label']=lab; m['S0']=s0; m['S1']=s1; m['q']=q; m['L_e']=le; m['stage']=stage; out.append(m)
        print(lab,stage,round(time.time()-t0,1),'s',flush=True)
    for r in runners.values(): r.close()
    df=pd.concat(out); f=os.path.dirname(__file__)+f'/exp_{tag}.csv'; df.to_csv(f,index=False)
    tcols=[c for c in df.columns if c.startswith('T_') and ('M' in c[2:4] or c in('T_sample_k','T_M3'))]
    show=['label','stage','case','EI_NOx_model','EI_CO_model','T_sample_k']+[c for c in tcols if c!='T_sample_k'][:8]+['error']
    print(df[[c for c in show if c in df.columns]].to_string(index=False))

if __name__=='__main__':
    main()
