import pandas as pd,sys,re
S=sys.argv[1]
import pyarrow.parquet as pq
cols=pq.ParquetFile(S+'/out/ces24.parquet').schema.names
slot=[c for c in cols if re.match(r'(Gov|House|Sen|Att|Sec)Cand\d(Name|Party)\d?(_post)?$',c)]
d=pd.read_parquet(S+'/out/ces24.parquet',columns=slot+['tookpost','CC24_410','CC24_411','CC24_411b','CC24_412','CC24_413','CC24_414a','CC24_414b','inputstate_post'])
p=d[d.tookpost==2]
def blank(s): return s.isna()|(s.astype(str).str.strip().isin(['','nan','__NA__']))
tot=0
for c in slot:
  if 'Name' in c:
    pc=c.replace('Name','Party')
    if pc in p:
      n=(~blank(p[c]) & blank(p[pc])).sum(); tot+=n
      if n: print('name present party blank',c,n, p.loc[~blank(p[c]) & blank(p[pc]),c].value_counts().head(5).to_dict())
print('total name-without-party (post wave)',tot)
# chosen code -> blank slot
mp={'CC24_411':('SenCand{}Name_post',3),'CC24_411b':('SenCand{}Name2_post',2),'CC24_412':('HouseCand{}Name_post',5),'CC24_413':('GovCand{}Name_post',3),'CC24_414a':('AttCand{}Name',3),'CC24_414b':('SecCand{}Name',3)}
for item,(pat,k) in mp.items():
  for i in range(1,k+1):
    c=pat.format(i)
    if c not in p: 
      alt=[x for x in cols if x.startswith(pat.split('{')[0]+str(i)+'Name')]; print(item,'missing',c,'alts',alt); continue
    n=((p[item]==i)&blank(p[c])).sum()
    print(item,i,c,'chosen',int((p[item]==i).sum()),'blank-slot chosen',int(n))
print(p[slot[:2]].head(3))
