"""Check 2: aggregate rows next to components; Check 3: non-vote rows counted as votes. Works on SL-format files."""
import sys; sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from common import *
k=sys.argv[1] if len(sys.argv)>1 else 'sl'
d=prep(k); out='/home/claude/audit_dupes/out/'+k+'_'
cols=['xrow','state','year','office','office_district','district','candidate','party_original','party_simplified','votes','total_votes','notes']
# 3. non-vote labels
NV=re.compile(r"blank|under ?votes?|over ?votes?|spoil|\bvoid\b|none of th|over/under|exhaust|reject|^total|total votes|ballots cast|times (counted|cast)|registered|turnout|precinct|^votes$|invalid|\bnull\b|^empty|no candidate|no vote|^nota$|not qualified|defective|cancel|uncounted|provisional|absentee|early vot|mail|election day",re.I)
h3=d[d.cand.str.contains(NV)|d.po.str.contains(NV)]
h3[cols].to_csv(out+'3_nonvote_labels.csv',index=False); print('3 non-vote label rows',len(h3)); print(h3[cols[:10]].to_string()[:6000])
# 2a. a row equal to the sum of the other rows in its contest (n>=3 rows, sum>0)
g=d.groupby(['state','year','office','office_district'],dropna=False)
d['csum']=g.votes.transform('sum'); d['cn']=g.votes.transform('count')
a=d[(d.cn>=3)&(d.votes>0)&(np.isclose(d.votes*2,d.csum))]
a[cols].to_csv(out+'2a_row_equals_sum_of_rest_contest.csv',index=False); print('2a contest aggregate rows',len(a)); print(a[cols[:10]].to_string())
# 2b. a row equal to sum of the rest of its chamber-year (minus itself)
g=d.groupby(['state','year','office']); d['tsum']=g.votes.transform('sum')
b=d[(d.votes>0)&np.isclose(d.votes*2,d.tsum)]
b[cols].to_csv(out+'2b_row_equals_rest_chamber.csv',index=False); print('2b chamber aggregate rows',len(b))
# 2c. generic write-in row equal to the sum of named write-in rows in same contest
wi=d[d.wi]
gen=wi[wi.cand.str.fullmatch(r'(?i)\s*(write[- ]?ins?|scattering|write-in votes|all others|others?|miscellaneous|w/i)\s*\.?')]
named=wi[~wi.index.isin(gen.index)]
ns=named.groupby(['state','year','office','office_district']).votes.agg(['sum','count'])
c=gen.join(ns,on=['state','year','office','office_district'],how='inner')
c=c[(c['count']>=1)&np.isclose(c.votes,c['sum'])&(c.votes>0)]
c[cols+['sum','count']].to_csv(out+'2c_generic_writein_equals_named.csv',index=False); print('2c generic WI = sum named WI',len(c)); print(c[cols[:10]+['sum','count']].to_string())
# 2c'. in the same contest, named write-in rows AND a generic write-in row (possible overlap even if not equal)
both=gen.join(ns,on=['state','year','office','office_district'],how='inner')
both[cols+['sum','count']].to_csv(out+'2c_generic_and_named_writein_same_contest.csv',index=False); print("2c' contests with generic + named WI rows",len(both))
# 2d. county-level rows coexisting with district rows: candidate appearing >1 time in a contest with same party (already in 1b) or office_district containing 'county' with numeric votes summing to another row
cty=d[d.office_district.astype(str).str.contains(r'(?i)county|parish')&~d.state.isin(['New Hampshire','Vermont','Massachusetts','Maryland'])]
cty[cols].to_csv(out+'2d_county_labelled_rows.csv',index=False); print('2d county-labelled rows (outside NH/VT/MA/MD)',len(cty), cty.state.value_counts().to_dict())
# 2e. recount rows
rc=d[d.cand.str.contains(r'(?i)recount')|d.po.str.contains(r'(?i)recount')|d.office_district.astype(str).str.contains(r'(?i)recount')]
rc[cols].to_csv(out+'2e_recount_rows.csv',index=False); print('2e recount-labelled rows',len(rc))
# 2f. votes > total_votes, or row votes == total_votes in contest with >1 row
tv=d[d.total_votes.notna()]
f=tv[(tv.votes>tv.total_votes*1.0001)]
f[cols].to_csv(out+'2f_votes_gt_total.csv',index=False); print('2f votes>total_votes',len(f))
g2=tv[(tv.votes==tv.total_votes)&(tv.cn>1)&(tv.votes>0)]
g2[cols].to_csv(out+'2f_votes_eq_total_multi.csv',index=False); print('2f votes==total_votes in multi-row contest',len(g2))
# 2g. contest total > total_votes when total_votes present & consistent within contest
ct=tv.groupby(['state','year','office','office_district']).agg(s=('votes','sum'),t=('total_votes','max'),tn=('total_votes','nunique'))
ct=ct[(ct.tn==1)&(ct.s>ct.t*1.005)]
ct.reset_index().to_csv(out+'2g_contest_sum_gt_total.csv',index=False); print('2g contests where sum(votes)>total_votes',len(ct))
# 3b. NaN votes
nv=d[d.votes.isna()]; nv[cols].to_csv(out+'3b_nan_votes.csv',index=False); print('3b NaN votes rows',len(nv), nv.groupby(['office']).size().to_dict())
