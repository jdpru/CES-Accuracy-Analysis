"""Check 5d: row-level matching of our legislative rows to Klarner by exact votes (any district) within state/year/office;
then surname+near votes; list unmatched rows and whether the same surname+votes appears elsewhere in our file."""
import sys; sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from klarner import *
d=pd.read_pickle('/home/claude/audit_dupes/cache/sl_prep.pkl')
d['sn']=d.cand.map(surname)
a=analysis_rows(d)
L=a[a.office.isin(['State House','State Senate'])&(a.year%2==0)&(a.year<=2022)&(~a.wi)&(a.votes>0)].copy()
k=klarner(); k=k[(k.partyz!='w')]
kc=k.groupby(['state','year','office','ddez','cand','sn','partyz']).vote.sum().reset_index()
kc=kc[kc.vote>0]
ex=set(zip(kc.state,kc.year,kc.office,kc.vote))
exs=set(zip(kc.state,kc.year,kc.sn,kc.vote))  # either chamber
L['m_exact']=[(s,y,o,v) in ex for s,y,o,v in zip(L.state,L.year,L.office,L.votes)]
L['m_exact_otherchamber']=[(s,y,n,v) in exs for s,y,n,v in zip(L.state,L.year,L.sn,L.votes)]
ksn=kc.groupby(['state','year','office','sn']).vote.apply(list).to_dict()
def near(r):
    vs=ksn.get((r.state,r.year,r.office,r.sn),[])
    return any(abs(v-r.votes)<=max(0.02*v,5) for v in vs)
L['m_near']=[near(r) for r in L.itertuples()]
kst=set(zip(kc.state,kc.year,kc.office))
L['kl_has_chamber']=[(s,y,o) in kst for s,y,o in zip(L.state,L.year,L.office)]
# same surname + votes elsewhere in our file (different office or year or district)
allk=d[~d.wi].groupby(['state','sn','votes']).apply(lambda g:list(zip(g.xrow,g.year,g.office,g.office_district)),include_groups=False).to_dict()
L['elsewhere']=[';'.join(f'{x[0]}:{x[1]}:{x[2]}:{x[3]}' for x in allk.get((r.state,r.sn,r.votes),[]) if x[0]!=r.xrow) for r in L.itertuples()]
um=used_map(); L['used']=[um.get((s,y,o)) for s,y,o in zip(L.state,L.year,L.office)]
un=L[L.kl_has_chamber&~L.m_exact&~L.m_near]
un.to_csv('/home/claude/audit_dupes/out/sl_5d_unmatched_rows.csv',index=False)
cp=L[(L.elsewhere!='')&~L.m_exact]
cp.to_csv('/home/claude/audit_dupes/out/sl_5d_unmatched_with_copy_elsewhere.csv',index=False)
# rows matched exactly only in the OTHER chamber (e.g. Senate votes in House)
oc=L[~L.m_exact&L.m_exact_otherchamber]
oc.to_csv('/home/claude/audit_dupes/out/sl_5d_matches_other_chamber.csv',index=False)
s=un.groupby(['state','year','office','used']).agg(n=('xrow','count'),v=('votes','sum')).reset_index()
s.to_csv('/home/claude/audit_dupes/out/sl_5d_unmatched_by_chamber.csv',index=False)
print('rows',len(L),'unmatched',len(un),'votes',un.votes.sum(),'| unmatched w/ copy elsewhere',len(cp),'| other-chamber exact',len(oc))
pd.set_option('display.width',300); pd.set_option('display.max_colwidth',90)
print(cp[['xrow','state','year','office','office_district','candidate','votes','elsewhere','used']].to_string())
print(oc[['xrow','state','year','office','office_district','candidate','votes','used']].to_string())
