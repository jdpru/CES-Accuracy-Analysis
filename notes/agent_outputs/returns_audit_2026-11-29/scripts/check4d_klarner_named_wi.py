"""Check 4d: Klarner write-in (partyz w) named candidates matched by surname+exact votes to NON-write-in-labelled rows in our file,
in chamber-years where we added a write-in row; if plan 'existing' did not count them, the added row double counts them."""
import sys; sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from klarner import *
d=pd.read_pickle('/home/claude/audit_dupes/cache/sl_prep.pkl'); d['sn']=d.cand.map(surname)
p=pd.read_csv('/home/claude/audit_dupes/out/sl_4a_writein_plan_vs_file.csv')
k=klarner(); kw=k[(k.partyz=='w')&~k.cand.astype(str).str.contains('scatter|write|other',case=False)]
kw=kw.groupby(['state','year','office','ddez','cand','sn']).vote.sum().reset_index()
L=d[d.office.isin(['State House','State Senate'])&~d.wi]
idx=L.groupby(['state','year','office','sn','votes']).xrow.apply(list).to_dict()
rows=[]
for r in kw.itertuples():
    for xr in idx.get((r.state,r.year,r.office,r.sn,r.vote),[]):
        rows.append(dict(state=r.state,year=r.year,office=r.office,kl_cand=r.cand,votes=r.vote,xrow=xr))
H=pd.DataFrame(rows).merge(d[['xrow','candidate','party_simplified','office_district']],on='xrow')
H=H.merge(p[['state','year','office','writein_votes','existing','file_wi_existing','add','used','basis']],on=['state','year','office'],how='left')
H.to_csv('/home/claude/audit_dupes/out/sl_4d_klarner_named_wi_matches.csv',index=False)
a=H.groupby(['state','year','office']).agg(n=('xrow','count'),v=('votes','sum'),existing=('existing','first'),labelled=('file_wi_existing','first'),add=('add','first'),published=('writein_votes','first'),used=('used','first'),basis=('basis','first')).reset_index()
a['plan_counted_unlabelled']=(a.existing-a.labelled).clip(lower=0)
a['possible_double']=(a.v-a.plan_counted_unlabelled).clip(lower=0); a['possible_double']=a[['possible_double','add']].min(axis=1)
a.to_csv('/home/claude/audit_dupes/out/sl_4d_by_chamber.csv',index=False)
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',50)
print(a[a.possible_double>0].to_string()); print('total possible',a.possible_double.sum())
