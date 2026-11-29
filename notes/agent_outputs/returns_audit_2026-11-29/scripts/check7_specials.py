"""Check 7: special elections counted in the general: rows whose source_url/notes/office_district indicate a special election,
rows flagged special_election=True, versus the mixed-in removal list; also Klarner 'gs'/'s' matches."""
import sys; sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from klarner import *
d=pd.read_pickle('/home/claude/audit_dupes/cache/sl_prep.pkl'); d['sn']=d.cand.map(surname)
mx=mixed(); mkey=set(zip(mx.office_district,mx.candidate,mx.year.astype(int)))
d['in_mixed']=[(a,b,c) in mkey for a,b,c in zip(d.office_district,d.candidate,d.year)]
L=d[d.office.isin(['State House','State Senate','Attorney General','Secretary of State'])&(d.year%2==0)].copy()
um=used_map(); L['used']=[um.get((s,y,o)) for s,y,o in zip(L.state,L.year,L.office)]
sk=skips(); L['skipped']=[(s.upper(),y,RACE.get(o)) in sk for s,y,o in zip(L.state,L.year,L.office)]
spec_re=re.compile(r'special|unexpired|vacan|Specials\.asp|ElectionType=S|/\d{4}-sd\d|20180213|recall',re.I)
# Texas 2018 SD6 (Dec 11 special) and SD19 (Jul 31 special) identified manually from source/candidates
tx=((d.state=='Texas')&(d.year==2018)&(d.office=='State Senate')&d.office_district.isin(['Texas State Senate District 6','Texas State Senate District 19']))
L['url_special']=L.source_url.astype(str).str.contains(spec_re)|L.office_district.astype(str).str.contains(spec_re)|tx.reindex(L.index)
# Klarner special match (same surname & votes in Klarner gs/s rows)
K=pd.read_csv(KP,low_memory=False,usecols=['year','month','sab','sen','cand','vote','etype'])
K=K[(K.year>=2006)]; K['state']=K.sab.map(AB); K['office']=K.sen.map({0:'State House',1:'State Senate'}); K['sn']=K.cand.astype(str).map(surname)
ks=K[K.etype.isin(['gs','s','ssg','sf','sfunsettled','srunoff'])]
kset=set(zip(ks.state,ks.year,ks.office,ks.sn,ks.vote))
L['kl_special']=[(s,y,o,n,v) in kset for s,y,o,n,v in zip(L.state,L.year,L.office,L.sn,L.votes)]
L['flag_special']=L.special_election.eq(True)
L['counted']=~L.in_mixed
hit=L[(L.url_special|L.kl_special|L.flag_special)&L.counted]
hit.to_csv('/home/claude/audit_dupes/out/sl_7_specials_counted.csv',index=False)
s=hit.groupby(['state','year','office','used','skipped']).agg(rows=('xrow','count'),votes=('votes','sum'),flagged=('flag_special','sum'),url=('url_special','sum'),kl=('kl_special','sum'),contests=('office_district',lambda s:'|'.join(map(str,s.unique())))).reset_index()
s.to_csv('/home/claude/audit_dupes/out/sl_7_specials_by_chamber.csv',index=False)
print('rows counted that look special:',len(hit),'votes',hit.votes.sum(),'in used chamber-years:',hit[hit.used==True].shape[0],hit[hit.used==True].votes.sum())
print('flagged special_election=True but counted:',L[L.flag_special&L.counted].shape[0],'; in mixed list but flagged False/NaN:',L[L.in_mixed&~L.flag_special].shape[0])
# mixed-in anti-join drops rows in other states? (join ignores state)
mst=set(zip(mx.state,mx.office_district,mx.candidate,mx.year.astype(int)))
wrong=d[d.in_mixed&~pd.Series([(a,b,c,e) in mst for a,b,c,e in zip(d.state,d.office_district,d.candidate,d.year)],index=d.index)]
print('rows removed by mixed-in anti-join that belong to a different state than the list entry:',len(wrong))
# mixed-in entries that match no row
dk=set(zip(d.office_district,d.candidate,d.year))
nm=mx[[ (a,b,int(c)) not in dk for a,b,c in zip(mx.office_district,mx.candidate,mx.year)]]
nm.to_csv('/home/claude/audit_dupes/out/sl_7_mixed_entries_unmatched.csv',index=False); print('mixed-in entries matching no row:',len(nm))
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',80)
print(s[s.used==True].drop(columns=['contests']).to_string())
