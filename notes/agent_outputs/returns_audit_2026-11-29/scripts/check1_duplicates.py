"""Check 1: exact / near duplicates in a state-legislative-format file."""
import sys; sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from common import *
k=sys.argv[1] if len(sys.argv)>1 else 'sl'
d=prep(k)
d['nn']=d.cand.map(normname); d['sn']=d.cand.map(surname)
d['dk']=[normdist(o,s) for o,s in zip(d.office_district,d.state)]
out='/home/claude/audit_dupes/out/'+k+'_'
cols=['xrow','state','year','office','office_district','district','candidate','party_original','party_simplified','votes','special_election','notes']
# 1a exact duplicate rows (all value columns)
key=['state','election_date','office','office_district','district','candidate','party_original','votes']
ex=d[d.duplicated(key,keep=False)].sort_values(key)
ex[cols].to_csv(out+'1a_exact_dups.csv',index=False); print('1a exact dup rows',len(ex))
# 1b same contest (office_district) + same normalized candidate, >1 rows
g=d[~d.wi].groupby(['state','year','office','office_district','nn'],dropna=False)
d2=d[~d.wi].copy(); d2['n']=g.xrow.transform('count'); d2['npo']=g.po.transform('nunique'); d2['nv']=g.votes.transform('nunique')
m=d2[d2.n>1].sort_values(['state','year','office_district','nn'])
same_party=m[m.npo<m.n]  # at least two rows with same party_original
fusion=m[m.npo==m.n]
same_party[cols].to_csv(out+'1b_same_cand_same_party.csv',index=False)
fusion[cols+['nv']].to_csv(out+'1b_fusion_lines.csv',index=False)
fus_ident=fusion[fusion.nv<fusion.n]
fus_ident[cols].to_csv(out+'1b_fusion_identical_votes.csv',index=False)
print('1b same cand same party rows',len(same_party),'fusion rows',len(fusion),'fusion w/ identical votes rows',len(fus_ident))
# 1c same normalized candidate + identical votes (>=10) in different contests, same state (any year)
x=d[(~d.wi)&(d.votes>=10)]
g=x.groupby(['state','nn','votes'])
x=x.assign(nc=g.office_district.transform('nunique'),ny=g.year.transform('nunique'),n=g.xrow.transform('count'))
c=x[(x.n>1)&((x.nc>1)|(x.ny>1))].sort_values(['state','nn','year'])
c[cols].to_csv(out+'1c_same_cand_votes_diff_contest.csv',index=False); print('1c rows',len(c))
# 1d same district key under two raw labels, same state/year/office
g=d.groupby(['state','year','office','dk']).office_district.nunique()
multi=g[g>1].reset_index()
rows=[]
for r in multi.itertuples():
    z=d[(d.state==r.state)&(d.year==r.year)&(d.office==r.office)&(d.dk==r.dk)]
    labs=z.office_district.unique()
    # candidate overlap across labels
    sets={l:set(z[z.office_district==l].sn) for l in labs}
    ov=set()
    for i,a in enumerate(labs):
        for b in labs[i+1:]:
            ov|=sets[a]&sets[b]
    rows.append(dict(state=r.state,year=r.year,office=r.office,dk=r.dk,labels=' || '.join(map(str,labs)),n_rows=len(z),overlap_surnames=';'.join(sorted(ov)),votes=z.votes.sum()))
dd=pd.DataFrame(rows); dd.to_csv(out+'1d_label_variants.csv',index=False)
print('1d label-variant district keys',len(dd),'with overlapping surnames',(dd.overlap_surnames.str.len()>0).sum() if len(dd) else 0)
# 1e same surname + identical votes (>=10) within same state/year/office, different contest label or same
x=d[(d.votes>=10)]
g=x.groupby(['state','year','office','sn','votes'])
e=x[g.xrow.transform('count')>1].sort_values(['state','year','office','sn'])
e[cols].to_csv(out+'1e_same_surname_votes_chamberyear.csv',index=False); print('1e rows',len(e))
# 1f same surname in same dk under different labels (old vs new rows), votes may differ
x=d[~d.wi]
g=x.groupby(['state','year','office','dk','sn'])
f=x[(g.office_district.transform('nunique')>1)].sort_values(['state','year','office','dk','sn'])
f[cols].to_csv(out+'1f_same_surname_district_two_labels.csv',index=False); print('1f rows',len(f))
