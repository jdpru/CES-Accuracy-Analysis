import sys, pandas as pd
p = sys.argv[1]
hc = [f'HouseCand{i}{s}{q}' for i in range(1,6) for s in ('Name','Party') for q in ('','_post')]
gc = [f'GovCand{i}{s}{q}' for i in range(1,4) for s in ('Name','Party') for q in ('','_post')]
d = pd.read_parquet(p, columns=['inputstate','inputstate_post','tookpost','immstat','commonpostweight','CC24_412','CC24_413','CC24_413_t','cdid119','cdid118']+hc+gc) if False else None
import pyarrow.parquet as pq
cols = pq.read_schema(p).names
want = [c for c in ['inputstate','inputstate_post','tookpost','immstat','commonpostweight','CC24_412','CC24_413','CC24_413_t','cdid119','cdid118','cdid119_post']+hc+gc if c in cols]
d = pd.read_parquet(p, columns=want)
def vc(s): return s.fillna('<NA>').replace('', '<blank>').value_counts(dropna=False).to_dict()
for name, st in [('VT',50),('UT',49)]:
    for wave, mask in [('post (tookpost==2, inputstate_post)', (d.tookpost==2)&(d.inputstate_post==st)),
                       ('all respondents inputstate', d.inputstate==st),
                       ('post by inputstate', (d.tookpost==2)&(d.inputstate==st))]:
        sub = d[mask]
        print(f'\n== {name} {wave}: n={len(sub)}')
        cs = hc if name=='VT' else gc
        for c in cs:
            print(' ', c, vc(sub[c]))
# MN/ND house party labels
for st,nm in [(27,'MN'),(38,'ND')]:
    sub = d[(d.tookpost==2)&(d.inputstate_post==st)]
    print(f'\n== {nm} post n={len(sub)}')
    for c in ['HouseCand1Name_post','HouseCand1Party_post','HouseCand2Name_post','HouseCand2Party_post']:
        print(' ',c, vc(sub[c]))
# UT CC24_413
ut = d[(d.tookpost==2)&(d.inputstate_post==49)]
print('\nUT CC24_413', ut.CC24_413.value_counts(dropna=False).to_dict())
utc = ut[ut.immstat!=2]
print('UT citizens CC24_413', utc.CC24_413.value_counts(dropna=False).to_dict())
w = utc[utc.CC24_413.isin([1,2,4])]
print('weighted other share', (w.commonpostweight*(w.CC24_413==4)).sum()/w.commonpostweight.sum())
print(ut.CC24_413_t.str.upper().str.strip().value_counts().head(15).to_dict())
