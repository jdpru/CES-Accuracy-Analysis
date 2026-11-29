"""Check 6: current file vs 2026-11-27 backup per chamber-year; row-level adds/removes; explanation via notes."""
import sys; sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from common import *
cur=pd.read_pickle('/home/claude/audit_dupes/cache/sl_prep.pkl')
bak=load('sl_bak').copy(); bak['year']=pd.to_datetime(bak.election_date).dt.year
key=['state','year','office','office_district','candidate','party_original','votes']
for x in (cur,bak):
    x['k']=list(zip(*[x[c].astype(str) for c in key]))
ck=pd.Series(cur.k).value_counts(); bk=pd.Series(bak.k).value_counts()
cur['in_bak']=cur.k.map(bk).fillna(0); bak['in_cur']=bak.k.map(ck).fillna(0)
new=cur[cur.in_bak==0]; gone=bak[bak.in_cur==0]
print('rows: current',len(cur),'backup',len(bak),'| rows new/changed',len(new),'| rows removed/changed',len(gone))
print('new rows without notes:',new.notes.isna().sum())
new[new.notes.isna()][['xrow','state','year','office','office_district','candidate','party_original','votes']].to_csv('/home/claude/audit_dupes/out/sl_6_new_rows_without_notes.csv',index=False)
g=['state','year','office']
c=cur.groupby(g).votes.sum().rename('cur'); b=bak.groupby(g).votes.sum().rename('bak')
nn=new.groupby(g).agg(new_n=('xrow','count'),new_v=('votes','sum'),new_nonote=('notes',lambda s:s.isna().sum()))
gg=gone.groupby(g).agg(gone_n=('xrow','count'),gone_v=('votes','sum'))
addwi=cur[cur.added_wi].groupby(g).votes.sum().rename('added_wi')
m=pd.concat([c,b,nn,gg,addwi],axis=1).fillna(0).reset_index()
m['chg']=m.cur-m.bak; m['chg_pct']=100*m.chg/m.bak.replace(0,np.nan); m['chg_ex_wi_pct']=100*(m.chg-m.added_wi)/m.bak.replace(0,np.nan)
um=used_map(); m['used']=[um.get((s,y,o)) for s,y,o in zip(m.state,m.year,m.office)]
m.to_csv('/home/claude/audit_dupes/out/sl_6_before_after_chamber.csv',index=False)
big=m[(m.chg_pct.abs()>5)|(m.bak==0)&(m.cur>0)|(m.cur==0)&(m.bak>0)]
pd.set_option('display.width',250)
print(big.round(2).to_string())
# within-week duplicates: same (state,year,office,surname) present in both new rows and untouched old rows of the same contest-district number
cur['sn']=cur.cand.map(surname)
old_untouched=cur[cur.in_bak>0]
nk=new[~new.added_wi].assign(sn=lambda z:z.cand.map(surname))
j=nk.merge(old_untouched[['state','year','office','district','sn','xrow','office_district','candidate','votes','notes']],on=['state','year','office','district','sn'],suffixes=('_new','_old'))
j=j[j.xrow_new!=j.xrow_old]
j.to_csv('/home/claude/audit_dupes/out/sl_6_new_row_beside_old_same_surname.csv',index=False)
print('new rows sharing district+surname with an untouched old row:',len(j))
print(j[['state','year','office','district','office_district_new','candidate_new','votes_new','office_district_old','candidate_old','votes_old']].head(40).to_string())
