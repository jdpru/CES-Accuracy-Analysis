import json,sys,pandas as pd,numpy as np
S=sys.argv[1]
m24=json.load(open(f"{S}/out/ces24_meta.json")); V24={v['name']:v for v in m24['vars']}
st=m24['value_labels'][V24['inputstate_post']['vallab']]
d=pd.read_parquet(f"{S}/out/ces24.parquet"); p=d[d.tookpost==2].copy(); np_=d[d.tookpost==1]
p['st']=p.inputstate_post.map(lambda x: st.get(str(int(x))) if pd.notna(x) else None)
# row 8
print("401 miss post",p.CC24_401.isna().sum(), round(p.CC24_401.isna().mean()*100,2), "votereg_post in vars:", 'votereg_post' in V24)
if 'votereg_post' in V24: print(" votereg_post==2 & 401 NaN", ((p.votereg_post==2)&p.CC24_401.isna()).sum(), "votereg_post==2", (p.votereg_post==2).sum())
print("410 miss among 401==5", p.loc[p.CC24_401==5,'CC24_410'].isna().sum(), (p.CC24_401==5).sum())
hn=~p.HouseCand1Name_post.isin(['','-1','__NA__'])|~p.HouseCand2Name_post.isin(['','-1','__NA__'])
print("412 miss among w/ names", p.loc[hn,'CC24_412'].isna().sum(), hn.sum())
# row 9
o=d[d.caseid==1870928502]
print("OH case", o[['tookpost','inputstate_post','cdid119_post','commonpostweight','CC24_411','CC24_412','HouseCand1Name_post','SenCand1Name_post','GovCand1Name_post']].to_dict('records'))
allna=p[[c for c in p.columns if 'Cand' in c and c.endswith('_post') and 'Name2' not in c and 'Party2' not in c]].eq('__NA__').all(axis=1)
print("post rows all __NA__ cand:", allna.sum(), p.loc[allna,'caseid'].tolist()[:5])
# row 10
for c in ['HouseCand1Name_post','AttCand1Name','SecCand1Name','SenCand1Name2_post']:
    print(c, "nonpost values:", np_[c].value_counts(dropna=False).head(3).to_dict())
ne=p.st=='Nebraska'
print("Name2_post non-NE", p.loc[~ne,'SenCand1Name2_post'].value_counts(dropna=False).head(3).to_dict(), (~ne).sum(), "NE:", p.loc[ne,['SenCand1Name2_post','SenCand1Party2_post','SenCand2Name2_post','SenCand2Party2_post']].drop_duplicates().to_dict('records'))
# observed 8/9/98/99 in numeric vote items
for c in ['CC24_401','CC24_410','CC24_411','CC24_412','CC24_413','CC24_414a','CC24_414b','CC24_415c','CC24_415d','CC24_368','immstat','cit1','gender4','educ','faminc_new','employ','union','votereg','CC24_403','milstat_1','milstat_3','hispanic']:
    vc=d[c].value_counts(); print(c, {k:int(vc.get(k,0)) for k in [8,9,98,99] if vc.get(k,0)})
# row 11 MENA
print("mena", d.mena.value_counts(dropna=False).to_dict(), m24['value_labels'][V24['race']['vallab']].get('8'))
# row 16
nv=(p.CC24_401!=5)|p.CC24_401.isna()
for c in ['CC24_414a','CC24_414b']: print(c, "answers", p[c].notna().sum(), "from nonvoters", (p[c].notna()&nv).sum())
# row 24 house R-only districts slot1 blank
p['cd']=p.cdid119_post
b1=p.HouseCand1Name_post.isin(['','-1','__NA__'])|p.HouseCand1Name_post.isna()
g=p.groupby(['st','cd']).agg(b1=('HouseCand1Name_post',lambda s:(s.isin(['','-1','__NA__'])|s.isna()).all()),p2=('HouseCand2Party_post',lambda s:s.mode().iloc[0] if len(s.mode()) else ''),n=('caseid','size'))
r=g[g.b1]; print("slot1-blank districts", len(r), r.n.sum(), r.p2.value_counts().to_dict()); print(r.index.tolist())
# row 25 NE state senate
print("NE 415c", p.loc[ne,'CC24_415c'].value_counts(dropna=False).to_dict(), "415d", p.loc[ne,'CC24_415d'].notna().sum())
