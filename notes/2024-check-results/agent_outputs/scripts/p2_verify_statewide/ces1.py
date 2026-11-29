import sys, json, pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_rows',500)
S=sys.argv[1]
d=pd.read_parquet(f'{S}/out/ces24.parquet')
meta=json.load(open(f'{S}/out/ces24_meta.json'))
vl=meta['value_labels']
fips=vl['inputstate_post']
print('inputstate_post labels sample', list(fips.items())[:3])
post=d[d.tookpost==2].copy()
post['st']=post.inputstate_post.map(lambda x: fips.get(str(int(x))) if pd.notna(x) else None)
print('post n', len(post))
def sets(cols, states=None):
    g=post if states is None else post[post.st.isin(states)]
    return g.groupby('st')[cols].agg(lambda s: '|'.join(sorted(map(str,s.unique()))))
sen=['SenCand1Name_post','SenCand1Party_post','SenCand2Name_post','SenCand2Party_post','SenCand3Name_post','SenCand3Party_post']
print(sets(sen,['Maine','Vermont','Nebraska','California','Utah','Arizona']).T.to_string())
print(sets(['SenCand1Name2_post','SenCand1Party2_post','SenCand2Name2_post','SenCand2Party2_post'],['Nebraska','California']).T.to_string())
# 411b frequencies by state
print('411 labels', vl.get('CC24_411')); print('411b labels', vl.get('CC24_411b'))
x=post[post.CC24_411b.notna()]
print('CC24_411b non-missing by state:'); print(x.groupby('st').CC24_411b.value_counts().to_string())
print('all-rows CC24_411b nonNA by inputstate_post', d[d.CC24_411b.notna()].inputstate_post.value_counts().to_dict())
print('NE CC24_411 codes', post[post.st=='Nebraska'].CC24_411.value_counts(dropna=False).to_dict())
# NE weighted shares
ne=post[(post.st=='Nebraska')&(post.immstat!=2)]
for item in ['CC24_411','CC24_411b']:
    v=ne[ne[item].isin([1,2,3,4,5])] if item=='CC24_411' else ne[ne[item].isin([1,2,3,4,5,6,7])]
    print(item, (v.groupby(item).commonpostweight.sum()/v.commonpostweight.sum()).round(4).to_dict(), len(v))
gov=['GovCand1Name_post','GovCand1Party_post','GovCand2Name_post','GovCand2Party_post','GovCand3Name_post','GovCand3Party_post']
g=post.groupby('st')[gov].agg(lambda s: '|'.join(sorted(map(str,s.unique()))))
g=g[g.GovCand1Name_post!='__NA__']
print(g.to_string())
print('413 labels', vl.get('CC24_413'))
