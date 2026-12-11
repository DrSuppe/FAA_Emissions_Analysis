import json,glob
for f in sorted(glob.glob('/Users/timkayser/.claude/jobs/c4ca384d/tmp/v_p3/r*.json')):
    try: d=json.load(open(f))
    except Exception: print(f,'EMPTY'); continue
    s=d['states'];g=lambda n,i: s[n][i] if n in s else None
    print(d['case'],d['kap'],d['phid'],round(d['f'] or 0,4),'NOx',round(d['NOx'],3),'CO',round(d['CO'],3),'phx',round(d['phi_ext'],4),'p',d['passes'],'M1',g('M1',0),g('M1',3),'M4',g('M4',0),g('M4',3),'M5',g('M5',0),g('M5',1),g('M5',3),'R',g('R',0), d['err'])
