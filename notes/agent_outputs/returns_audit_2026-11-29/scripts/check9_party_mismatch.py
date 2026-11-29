"""Check 9: party coding vs Klarner for rows matched by surname+exact votes (D/R/Other under fusion rule both sides)."""
import sys; sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from klarner import *
d=pd.read_pickle('/home/claude/audit_dupes/cache/sl_prep.pkl'); d['sn']=d.cand.map(surname)
a=analysis_rows(d); L=a[a.office.isin(['State House','State Senate'])&(a.year%2==0)&(a.year<=2022)&~a.wi]
L=primary_party(L)
k=klarner().copy()
gk=k.groupby(['state','year','office','ddez','candid']).partyz
anyd=gk.transform(lambda s:(s=='d').any()); anyr=gk.transform(lambda s:(s=='r').any())
k['PZ']='O'; k.loc[anyr,'PZ']='R'; k.loc[anyd,'PZ']='D'; k.loc[anyd&anyr,'PZ']='B'
kc=k[k.partyz!='w'].groupby(['state','year','office','sn','vote']).PZ.agg(lambda s:'|'.join(sorted(set(s)))).to_dict()
L['klPZ']=[kc.get((s,y,o,n,v)) for s,y,o,n,v in zip(L.state,L.year,L.office,L.sn,L.votes)]
mm=L[L.klPZ.notna()&(L.klPZ.str.len()==1)&(L.klPZ!='B')&(L.klPZ!=L.PP)]
T=L.groupby(['state','year','office']).votes.sum()
um=used_map()
s=mm.groupby(['state','year','office']).agg(n=('xrow','count'),v=('votes','sum')).reset_index()
s['pct']=[100*v/T.loc[(a,b,c)] for a,b,c,v in zip(s.state,s.year,s.office,s.v)]
s['used']=[um.get((a,b,c)) for a,b,c in zip(s.state,s.year,s.office)]
mm[['xrow','state','year','office','office_district','candidate','party_original','party_simplified','PP','klPZ','votes']].to_csv('/home/claude/audit_dupes/out/sl_9_party_mismatch_rows.csv',index=False)
s.to_csv('/home/claude/audit_dupes/out/sl_9_party_mismatch_by_chamber.csv',index=False)
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',40)
print(s[(s.used==True)&(s.pct>0.3)].sort_values('pct',ascending=False).round(2).to_string())
print(mm[mm.votes>3000].merge(s[(s.used==True)&(s.pct>0.3)][['state','year','office']])[['xrow','state','year','office','office_district','candidate','party_original','PP','klPZ','votes']].to_string())
