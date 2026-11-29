import sys, pandas as pd, re
PQ = sys.argv[1]
pd.set_option('display.width',250)
import pyarrow.parquet as pq
cols = pq.read_schema(PQ).names
slots = [c for c in cols if re.match(r'^(Gov|Sen|House|Att|Sec)Cand\d(Name|Party)2?(_post)?$', c)]
d = pd.read_parquet(PQ, columns=slots+['inputstate_post','cdid119_post','CC24_411','CC24_411b','CC24_412','CC24_413','CC24_414a','CC24_414b','tookpost'])
def blank(s): 
    t = s.astype(str).str.strip()
    return s.isna() | t.isin(['', '-1', '__NA__', 'nan', 'None'])
print('name present, party blank (by slot):')
for c in slots:
    if 'Name' not in c: continue
    pc = c.replace('Name','Party')
    if pc not in d: continue
    m = ~blank(d[c]) & blank(d[pc])
    if m.sum():
        g = d[m].groupby(['inputstate_post', c]).size()
        print(' ', c, int(m.sum()), g.head(10).to_dict())
# vote code chosen whose slot name is blank
chk = {'CC24_411':('SenCand{}Name_post',[1,2,3]), 'CC24_411b':('SenCand{}Name2_post',[1,2]), 'CC24_412':('HouseCand{}Name_post',[1,2,3,4,5]),
       'CC24_413':('GovCand{}Name_post',[1,2,3]), 'CC24_414a':('AttCand{}Name',[1,2,3]), 'CC24_414b':('SecCand{}Name',[1,2,3])}
print('vote code chosen but slot name blank:')
for v,(pat,codes) in chk.items():
    for k in codes:
        n = pat.format(k)
        m = (d[v]==k) & blank(d[n])
        if m.sum(): print(' ', v, k, n, int(m.sum()), d[m].groupby('inputstate_post').size().to_dict())
# NE / CA Senate slot names
for st in [31, 6]:
    x = d[d.inputstate_post==st]
    print('state', st, 'SenCand1/2Name_post', x[['SenCand1Name_post','SenCand2Name_post','SenCand3Name_post']].drop_duplicates().values.tolist()[:4],
          '2nd race', x[['SenCand1Name2_post','SenCand2Name2_post']].drop_duplicates().values.tolist()[:4])
    print('  CC24_411 codes', x.CC24_411.value_counts().sort_index().to_dict(), 'CC24_411b', x.CC24_411b.value_counts().sort_index().to_dict())
print('CC24_411b answered by state:', d[d.CC24_411b.isin([1,2,7])].groupby('inputstate_post').size().to_dict())
# Wasserman Schultz label
for k in range(1,6):
    n=f'HouseCand{k}Name_post'; m=d[n].astype(str).str.contains('Wasserman', na=False)
    if m.sum(): print('DWS', n, d.loc[m, [n, n.replace('Name','Party'), 'cdid119_post']].drop_duplicates().values.tolist())
# same major party on 2+ House slots outside top-two states
