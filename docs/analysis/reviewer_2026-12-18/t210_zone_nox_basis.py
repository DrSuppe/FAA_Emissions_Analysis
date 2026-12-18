import pandas as pd
R='docs/analysis/reviewer_2026-12-15/'; J='/Users/timkayser/.claude/jobs/c4ca384d/tmp/d37a_zone/'; S='docs/analysis/reviewer_2026-12-17/'
def from_el(el, cs):
    el=el.copy(); out=[]
    for (t,c),g in el.groupby(['tag','case']):
        nox=(g.NO_formed+g.NO2_formed).sum(); no=g.NO_formed.sum()
        z=g.groupby('zone')[['NO_formed','NO2_formed']].sum()
        for zn,r in z.iterrows():
            out.append(dict(tag=t,case=c,zone=zn,share=r.NO_formed/no,share_NOx=(r.NO_formed+r.NO2_formed)/nox))
    return pd.DataFrame(out)
zb=pd.read_csv(R+'zone_budget_zones.csv'); cb=pd.read_csv(R+'zone_budget_cases.csv')
# check element method reproduces zones.csv
eb=pd.read_csv(R+'zone_budget_elements.csv')
chk=from_el(eb[eb.tag=='StageB'],None).merge(zb,on=['tag','case','zone'])
print('check max diff share',(chk.share_x-chk.share_y).abs().max(),'NOx',(chk.share_NOx_x-chk.share_NOx_y).abs().max())
zr=from_el(pd.read_csv(J+'elements_rmfix.csv'),None); cr=pd.read_csv(J+'cases_rmfix.csv')
es=pd.read_csv(S+'t207_zone_elements.csv'); zs=from_el(es,None)
rs=pd.read_csv(S+'t207_spilot_runs.csv'); cs=rs[rs.kind=='budget']
Z=pd.concat([zb[['tag','case','zone','share','share_NOx']],zr,zs]); C=pd.concat([cb[['tag','case','EI_NOx']],cr[['tag','case','EI_NOx']],cs[['tag','case','EI_NOx']]])
D=Z.merge(C,on=['tag','case']); D['c_NO']=D.share*D.EI_NOx; D['c_NOx']=D.share_NOx*D.EI_NOx
rows=[]
for t,g in D[D.case.isin([244,245])].groupby('tag'):
    p=g.pivot_table(index='zone',columns='case',values=['c_NO','c_NOx','share','share_NOx'])
    ei=C[C.tag==t].set_index('case').EI_NOx; rise=ei[245]-ei[244]
    print(f'\n{t}: EI {ei[244]:.2f}->{ei[245]:.2f} rise {rise:+.2f}')
    for zn in p.index:
        dno=p.c_NO[245][zn]-p.c_NO[244][zn]; dnx=p.c_NOx[245][zn]-p.c_NOx[244][zn]
        print(f'  {zn:16s} NOshare {p.share[244][zn]:+.3f}/{p.share[245][zn]:+.3f} NOxshare {p.share_NOx[244][zn]:+.4f}/{p.share_NOx[245][zn]:+.4f}  dNO-basis {dno:+.2f}  dNOx-basis {dnx:+.2f} ({dnx/rise*100:+.0f} %)')
    print('  sum NO-basis',round((p.c_NO[245]-p.c_NO[244]).sum(),3),' sum NOx-basis',round((p.c_NOx[245]-p.c_NOx[244]).sum(),3))
print()
order=['pilot','main_D','main_burning','main_unburnt','recirculation','post_flame_core','film_stream']
tab={}
for t in ['StageB','E1rmfix','spilot','E1']:
    g=D[(D.tag==t)&D.case.isin([244,245])]
    a=g.pivot_table(index='zone',columns='case',values='c_NOx'); b=g.pivot_table(index='zone',columns='case',values='c_NO')
    tab[t]=((a[245]-a[244]).reindex(order).fillna(0),(b[245]-b[244]).reindex(order).fillna(0))
    print(t, ' '.join(f'{z}:{tab[t][0][z]:+.3f}' for z in order))
g=tab['E1rmfix'][0]-tab['StageB'][0]; print('gain NOx', g.round(3).to_dict(), g.sum())
g=tab['E1rmfix'][1]-tab['StageB'][1]; print('gain NO', g.round(3).to_dict(), g.sum())
