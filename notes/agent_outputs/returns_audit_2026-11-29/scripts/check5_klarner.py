"""Check 5: chamber totals vs Klarner (2006-2022), with and without write-ins / specials."""
import sys; sys.path.insert(0,'/home/claude/audit_dupes/scripts')
from klarner import *
d=pd.read_pickle('/home/claude/audit_dupes/cache/sl_prep.pkl')
a=analysis_rows(d); L=a[a.office.isin(['State House','State Senate'])&(a.year%2==0)&(a.year<=2022)]
L=primary_party(L)
L['spec']=L.special_election.eq(True)
g=L.groupby(['state','year','office'])
o=pd.DataFrame({'our_T':g.votes.sum(),
 'our_D':L[L.PP=='D'].groupby(['state','year','office']).votes.sum(),
 'our_R':L[L.PP=='R'].groupby(['state','year','office']).votes.sum(),
 'our_WI':L[L.wi].groupby(['state','year','office']).votes.sum(),
 'our_added':L[L.added_wi].groupby(['state','year','office']).votes.sum(),
 'our_spec':L[L.spec].groupby(['state','year','office']).votes.sum(),
 'our_ndist':g.office_district.nunique()}).fillna(0)
k=klarner().copy()
# fusion rule on Klarner too: candidate (candid within district) with any d line -> D, else any r -> R
gk=k.groupby(['state','year','office','ddez','candid']).partyz
anyd=gk.transform(lambda s:(s=='d').any()); anyr=gk.transform(lambda s:(s=='r').any())
k['PZ']=k.partyz.where(k.partyz=='w', 'o'); k.loc[anyr,'PZ']='r'; k.loc[anyd,'PZ']='d'; k.loc[anyd&anyr,'PZ']='b'
kg=k.groupby(['state','year','office'])
kk=pd.DataFrame({'kl_T':kg.vote.sum(),'kl_D':k[k.PZ=='d'].groupby(['state','year','office']).vote.sum(),
 'kl_R':k[k.PZ=='r'].groupby(['state','year','office']).vote.sum(),'kl_W':k[k.partyz=='w'].groupby(['state','year','office']).vote.sum(),
 'kl_B':k[k.PZ=='b'].groupby(['state','year','office']).vote.sum(),
 'kl_ndist':kg.ddez.nunique()}).fillna(0)
m=o.join(kk,how='left').reset_index()
um=used_map(); m['used']=[um.get((s,y,of)) for s,y,of in zip(m.state,m.year,m.office)]
m['our_T_xwi']=m.our_T-m.our_WI
m['dT_pct']=100*(m.our_T-m.kl_T)/m.kl_T
m['dTx_pct']=100*(m.our_T_xwi-(m.kl_T-m.kl_W))/(m.kl_T-m.kl_W)
m['dD_pct']=100*(m.our_D-m.kl_D)/m.kl_T; m['dR_pct']=100*(m.our_R-m.kl_R)/m.kl_T
m['our_dpct']=100*m.our_D/m.our_T; m['kl_dpct']=100*m.kl_D/m.kl_T
m['our_rpct']=100*m.our_R/m.our_T; m['kl_rpct']=100*m.kl_R/m.kl_T
m['flag']=(m.dT_pct>0.5)|(m.dTx_pct>0.5)|(m.dD_pct.abs()>0.5)|(m.dR_pct.abs()>0.5)
m.round(3).to_csv('/home/claude/audit_dupes/out/sl_5_klarner_chamber.csv',index=False)
f=m[(m.used==True)&m.flag]
print('chamber-years',len(m),'used',(m.used==True).sum(),'flagged used',len(f), 'no klarner',m.kl_T.isna().sum())
pd.set_option('display.width',300)
print(f[['state','year','office','our_T','kl_T','our_WI','kl_W','our_spec','dT_pct','dTx_pct','dD_pct','dR_pct','our_ndist','kl_ndist']].round(2).to_string())
