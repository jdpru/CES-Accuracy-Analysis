"""Check 5b: candidate-level (surname within chamber-year) comparison with Klarner, to locate duplicated / extra / missing votes."""
import sys; sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from klarner import *
d=pd.read_pickle('/home/claude/audit_dupes/cache/sl_prep.pkl')
a=analysis_rows(d); L=a[a.office.isin(['State House','State Senate'])&(a.year%2==0)&(a.year<=2022)&(~a.wi)].copy()
L['sn']=L.cand.map(surname)
k=klarner(); k=k[k.partyz!='w']
key=['state','year','office','sn']
o=L.groupby(key).agg(our_v=('votes','sum'),our_n=('xrow','count'),rows=('xrow',lambda s:';'.join(map(str,s))),cands=('candidate',lambda s:'|'.join(map(str,s))),dists=('office_district',lambda s:'|'.join(map(str,s.unique()))),spec=('special_election',lambda s:s.eq(True).sum()),notes=('notes',lambda s:s.notna().sum()))
kc=k.groupby(['state','year','office','sn','ddez','cand']).vote.sum().reset_index()  # collapse county splits
kk=kc.groupby(key).agg(kl_v=('vote','sum'),kl_n=('vote','count'),kl_d=('ddez',lambda s:'|'.join(map(str,s))))
m=o.join(kk,how='outer').reset_index()
m['diff']=m.our_v.fillna(0)-m.kl_v.fillna(0)
m['ratio']=m.our_v/m.kl_v
um=used_map(); m['used']=[um.get((s,y,of)) for s,y,of in zip(m.state,m.year,m.office)]
m.to_csv('/home/claude/audit_dupes/out/sl_5b_candidate_match.csv',index=False)
dbl=m[(m.ratio>1.9)&(m.ratio<2.1)&(m.our_n>m.kl_n)]
dbl.to_csv('/home/claude/audit_dupes/out/sl_5b_doubled.csv',index=False)
print('surname groups',len(m),'doubled (ratio~2, more rows)',len(dbl))
pd.set_option('display.width',300); pd.set_option('display.max_colwidth',70)
print(dbl[['state','year','office','sn','our_v','our_n','kl_v','kl_n','rows','cands','dists','used']].to_string())
