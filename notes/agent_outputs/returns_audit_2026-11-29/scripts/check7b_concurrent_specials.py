"""Check 7b: same-day special (unexpired-term) contests counted in the general.
Classify each special-matched contest: (a) the same district ALSO has a regular contest counted (voters counted twice),
(b) the special is the district's only contest that year."""
import sys; sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from klarner import *
d=pd.read_pickle('/home/claude/audit_dupes/cache/sl_prep.pkl')
h=pd.read_csv('/home/claude/audit_dupes/out/sl_7_specials_counted.csv',low_memory=False)
h=h[h.office.isin(['State House','State Senate'])]
a=analysis_rows(d); L=a[a.office.isin(['State House','State Senate'])&~a.wi]
L=primary_party(L)
spec_rows=set(h.xrow)
L['is_spec']=L.xrow.isin(spec_rows)
# contest = office_district; district number from 'district'
c=L.groupby(['state','year','office','district','office_district']).agg(spec=('is_spec','any'),v=('votes','sum'),n=('xrow','count'),rows=('xrow',lambda s:';'.join(map(str,s)))).reset_index()
# Texas/other off-cycle specials share district labels with nothing else typically; for same label (one contest) with both special and non-special rows
mix=L.groupby(['state','year','office','office_district']).is_spec.agg(['any','all']).reset_index()
mixed_label=mix[mix['any']&~mix['all']]
out=[]
for r in c[c.spec].itertuples():
    others=c[(c.state==r.state)&(c.year==r.year)&(c.office==r.office)&(c.district==r.district)&(~c.spec)]
    same=L[(L.office_district==r.office_district)&(L.state==r.state)&(L.year==r.year)&(L.office==r.office)]
    nonspec_same=same[~same.is_spec]
    cls='a_regular_contest_also_counted' if (len(others)>0 or len(nonspec_same)>0) else 'b_only_contest_in_district'
    sp=L[L.xrow.isin([int(x) for x in r.rows.split(';')])&L.is_spec]
    out.append(dict(state=r.state,year=r.year,office=r.office,district=r.district,office_district=r.office_district,cls=cls,spec_votes=sp.votes.sum(),spec_D=sp[sp.PP=='D'].votes.sum(),spec_R=sp[sp.PP=='R'].votes.sum(),rows=';'.join(map(str,sp.xrow)),other_contest=';'.join(others.office_district.astype(str))+('|same-label regular rows' if len(nonspec_same) else '')))
o=pd.DataFrame(out)
# off-cycle flag: source url evidence or Texas manual
off=h[h.url_special].xrow
o['off_cycle_evidence']=[any(int(x) in set(off) for x in r.split(';')) for r in o.rows]
o['kl_special']=[any(int(x) in set(h[h.kl_special].xrow) for x in r.split(';')) for r in o.rows]
um=used_map(); o['used']=[um.get((s,y,f)) for s,y,f in zip(o.state,o.year,o.office)]
# share effect of removing these rows from the chamber
t=chamber_shares(L).set_index(['state','year','office'])
def eff(g):
    s,y,f=g.name; T=t.loc[(s,y,f)]
    v=g.spec_votes.sum(); D=g.spec_D.sum(); R=g.spec_R.sum()
    nd=100*(T.D-D)/(T['T']-v); nr=100*(T.R-R)/(T['T']-v)
    return pd.Series(dict(spec_votes=v,pct_of_chamber=100*v/T['T'],d_pct_now=T.d_pct,d_pct_without=nd,r_pct_now=T.r_pct,r_pct_without=nr))
e=o.groupby(['state','year','office']).apply(eff,include_groups=False).reset_index()
o.to_csv('/home/claude/audit_dupes/out/sl_7b_special_contests.csv',index=False)
e['used']=[um.get((s,y,f)) for s,y,f in zip(e.state,e.year,e.office)]
e.to_csv('/home/claude/audit_dupes/out/sl_7b_special_share_effects.csv',index=False)
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',50)
print(o[['state','year','office','office_district','cls','spec_votes','off_cycle_evidence','kl_special','used','other_contest']].to_string())
print(e.round(2).to_string())
