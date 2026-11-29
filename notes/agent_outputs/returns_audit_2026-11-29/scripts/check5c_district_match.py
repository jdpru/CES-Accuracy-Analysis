"""Check 5c: district-level totals vs Klarner (integer district number), excluding write-in rows on both sides."""
import sys; sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from klarner import *
d=pd.read_pickle('/home/claude/audit_dupes/cache/sl_prep.pkl')
a=analysis_rows(d); L=a[a.office.isin(['State House','State Senate'])&(a.year%2==0)&(a.year<=2022)&(~a.wi)].copy()
L['dn']=L.district
k=klarner(); k=k[k.partyz!='w'].copy(); k['dn']=k.dno
key=['state','year','office','dn']
o=L.groupby(key).agg(our_v=('votes','sum'),our_n=('xrow','count'),rows=('xrow',lambda s:';'.join(map(str,s))),labels=('office_district',lambda s:'|'.join(map(str,s.unique()))),spec_v=('votes',lambda s:s[L.loc[s.index,'special_election'].eq(True)].sum()),noted=('notes',lambda s:s.notna().sum()))
kk=k.groupby(key).agg(kl_v=('vote','sum'),kl_n=('cand','nunique'),kl_specpost=('specpost',lambda s:'|'.join(map(str,s.dropna().unique()))))
m=o.join(kk,how='outer').reset_index()
m['diff']=m.our_v.fillna(0)-m.kl_v.fillna(0); m['ratio']=m.our_v/m.kl_v
um=used_map(); m['used']=[um.get((s,y,of)) for s,y,of in zip(m.state,m.year,m.office)]
m=m[~m.state.isin(['New Hampshire','Vermont','Massachusetts'])]
m.to_csv('/home/claude/audit_dupes/out/sl_5c_district_match.csv',index=False)
dbl=m[(m.ratio>1.8)&(m.ratio<2.2)]
extra=m[m.kl_v.isna()&(m.our_v>0)]
miss=m[m.our_v.isna()&(m.kl_v>0)]
big=m[(m['diff'].abs()>1000)&~m.index.isin(dbl.index)&m.kl_v.notna()&m.our_v.notna()]
for n,x in [('doubled',dbl),('extra_in_ours',extra),('missing_in_ours',miss),('big_diff',big)]:
    x.to_csv(f'/home/claude/audit_dupes/out/sl_5c_{n}.csv',index=False); print(n,len(x),'used',(x.used==True).sum(),'votes',x['diff'].sum())
pd.set_option('display.width',300); pd.set_option('display.max_colwidth',80)
print(dbl[dbl.used==True][['state','year','office','dn','our_v','our_n','kl_v','kl_n','labels','rows','spec_v','noted']].to_string())
