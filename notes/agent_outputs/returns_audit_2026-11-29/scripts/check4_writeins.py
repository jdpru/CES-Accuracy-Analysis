"""Check 4: re-derive the write-in double-count check from raw rows.
(a) per chamber-year: file write-in-like rows (regex) + added row vs published total (plan writein_votes);
(b) named write-in components in round 1-3 audit files matched by surname+exact votes to file rows that are NOT write-in labelled."""
import sys; sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from common import *
d=pd.read_pickle('/home/claude/audit_dupes/cache/sl_prep.pkl')
L=d[d.office.isin(['State House','State Senate'])].copy()
p=pd.read_csv(B+'notes/verify_writeins_2026-11-29/writein_apply_plan.csv')
um=used_map()
g=L.groupby(['state','year','office'])
wi_ex=L[L.wi&~L.added_wi].groupby(['state','year','office']).votes.sum()
wi_add=L[L.added_wi].groupby(['state','year','office']).votes.sum()
wi_addn=L[L.added_wi].groupby(['state','year','office']).size()
p=p.set_index(['state','year','office'])
p['file_wi_existing']=wi_ex.reindex(p.index).fillna(0); p['file_added']=wi_add.reindex(p.index).fillna(0); p['n_added_rows']=wi_addn.reindex(p.index).fillna(0)
p['file_wi_total']=p.file_wi_existing+p.file_added
p['excess_over_published']=p.file_wi_total-p.writein_votes
p['added_vs_plan']=p.file_added-p['add']
p['existing_vs_plan']=p.file_wi_existing-p.existing
p=p.reset_index(); p['used']=[um.get((s,y,o)) for s,y,o in zip(p.state,p.year,p.office)]
p.drop(columns=['existing_rows']).to_csv('/home/claude/audit_dupes/out/sl_4a_writein_plan_vs_file.csv',index=False)
print('plan rows',len(p),'| file WI total > published (+1):',(p.excess_over_published>1).sum(),'| added row != plan add:',(p.added_vs_plan.abs()>0.5).sum(),'| >1 added row:',(p.n_added_rows>1).sum(),'| plan add>0 but no added row:',((p['add']>0)&(p.n_added_rows==0)).sum())
pd.set_option('display.width',250)
print(p[(p.excess_over_published>1)|(p.added_vs_plan.abs()>0.5)][['state','year','office','writein_votes','existing','file_wi_existing','add','file_added','excess_over_published','used','basis']].to_string())
# added rows for chamber-years not in plan
ad=L[L.added_wi]; pk=set(zip(p.state,p.year,p.office))
print('added rows not in plan:',sum((s,y,o) not in pk for s,y,o in zip(ad.state,ad.year,ad.office)))
# (b) named components
GEN=re.compile(r"write|scatter|other|no published|no separate|missing|unreported|derived|misc|blank|total|inclusive|county|precinct|^w/i|none|unassigned|not assigned|void|registered|^\d",re.I)
r1=pd.read_csv('/home/claude/wa/writein_audit/district_details.csv'); r2=pd.read_csv('/home/claude/r2/round2_verification/verified_district_details.csv'); r3=pd.read_csv('/home/claude/r3/round3_verification/round3_districts.csv')
comps=[]
for r in r1.itertuples():
    for txt in [r.candidate,r.component]:
        if isinstance(txt,str) and txt.strip() and not GEN.search(txt): comps.append((r.state,int(r.year),r.office,str(r.district),txt,r.official_writein_votes,'R1'))
for r in r2.itertuples():
    if isinstance(r.component,str) and not GEN.search(r.component): comps.append((r.state,int(r.year),r.office,str(r.district),r.component,r.verified_votes,'R2'))
for r in r3.itertuples():
    if isinstance(r.component,str) and not GEN.search(r.component): comps.append((r.state,int(r.year),r.office,str(r.district),r.component,r.votes,'R3'))
C=pd.DataFrame(comps,columns=['state','year','office','district','component','votes','round'])
C['votes']=pd.to_numeric(C.votes,errors='coerce'); C=C[C.votes>0]
C['sn']=C.component.map(lambda t:surname(re.sub(r'\(.*?\)','',t)))
C.to_csv('/home/claude/audit_dupes/out/sl_4b_named_components.csv',index=False)
L['sn']=L.cand.map(surname)
idx=L.groupby(['state','year','office','votes']).apply(lambda g:list(zip(g.xrow,g.cand,g.sn,g.wi,g.party_simplified,g.office_district)),include_groups=False).to_dict()
hits=[]
for r in C.itertuples():
    for xr,cand,sn,wi,ps,od in idx.get((r.state,r.year,r.office,r.votes),[]):
        if sn and (sn==r.sn or sn in r.component.lower() or r.sn in cand.lower()):
            hits.append(dict(state=r.state,year=r.year,office=r.office,comp_district=r.district,component=r.component,comp_votes=r.votes,round=r.round,xrow=xr,candidate=cand,party_simplified=ps,office_district=od,file_row_is_wi_labelled=wi))
H=pd.DataFrame(hits).drop_duplicates(['state','year','office','xrow'])
H=H.merge(p[['state','year','office','existing','file_wi_existing','writein_votes','add','file_added','used']],on=['state','year','office'],how='left')
H.to_csv('/home/claude/audit_dupes/out/sl_4b_named_component_matches.csv',index=False)
nl=H[~H.file_row_is_wi_labelled]
# a non-labelled match is counted in plan 'existing' only if existing exceeds the regex-labelled rows by at least its votes
nl=nl.assign(existing_minus_labelled=nl.existing-nl.file_wi_existing)
nl.to_csv('/home/claude/audit_dupes/out/sl_4b_unlabelled_matches.csv',index=False)
print('named components',len(C),'| matched file rows',len(H),'| of which not write-in labelled',len(nl))
print(nl[['state','year','office','component','comp_votes','round','xrow','candidate','party_simplified','existing','file_wi_existing','add','file_added','writein_votes','used']].to_string())
# per chamber-year: named write-ins present as ordinary rows vs what the plan counted as existing
agg=nl.groupby(['state','year','office']).agg(unlab_sum=('comp_votes','sum'),unlab_n=('xrow','count'),rows=('xrow',lambda s:';'.join(map(str,s))),
    existing=('existing','first'),labelled=('file_wi_existing','first'),add=('add','first'),published=('writein_votes','first'),used=('used','first')).reset_index()
agg['plan_counted_unlabelled']=(agg.existing-agg.labelled).clip(lower=0)
agg['double_counted']=(agg.unlab_sum-agg.plan_counted_unlabelled).clip(lower=0)
agg['double_counted']=agg[['double_counted','add']].min(axis=1)
agg.to_csv('/home/claude/audit_dupes/out/sl_4c_writein_double_count_by_chamber.csv',index=False)
print(agg[agg.double_counted>0].to_string())
print('TOTAL double counted',agg.double_counted.sum(),'in used',agg[agg.used==True].double_counted.sum())
