import sys, json, pandas as pd
S=sys.argv[1]
df=pd.read_parquet(f'{S}/out/ces24.parquet')
m=json.load(open(f'{S}/out/ces24_meta.json'))
st=m['value_labels']['inputstate_post']; st0=m['value_labels']['inputstate']
df['ST']=df.inputstate_post.map(lambda x: st.get(str(int(x))) if pd.notna(x) else None)
df['ST_pre']=df.inputstate.map(lambda x: st0.get(str(int(x))) if pd.notna(x) else None)
print('tookpost', df.tookpost.value_counts(dropna=False).to_dict())
print('ST null among tookpost', df[df.tookpost==2].ST.isna().sum())
print('pre!=post state among tookpost', ((df.ST!=df.ST_pre)&(df.tookpost==2)).sum())
def show(cols, statecol='ST', sub=None):
    d=df if sub is None else df[sub]
    g=d.fillna({c:'<NA>' for c in cols}).groupby([statecol]+cols).size().reset_index(name='n')
    return g
offices={
 'SEN_pre':['SenCand1Name','SenCand1Party','SenCand2Name','SenCand2Party','SenCand3Name','SenCand3Party'],
 'SEN_post':['SenCand1Name_post','SenCand1Party_post','SenCand2Name_post','SenCand2Party_post','SenCand3Name_post','SenCand3Party_post'],
 'SEN2_pre':['SenCand1Name2','SenCand1Party2','SenCand2Name2','SenCand2Party2'],
 'SEN2_post':['SenCand1Name2_post','SenCand1Party2_post','SenCand2Name2_post','SenCand2Party2_post'],
 'GOV_pre':['GovCand1Name','GovCand1Party','GovCand2Name','GovCand2Party','GovCand3Name','GovCand3Party'],
 'GOV_post':['GovCand1Name_post','GovCand1Party_post','GovCand2Name_post','GovCand2Party_post','GovCand3Name_post','GovCand3Party_post'],
 'AG':['AttCand1Name','AttCand1Party','AttCand2Name','AttCand2Party','AttCand3Name','AttCand3Party'],
 'SOS':['SecCand1Name','SecCand1Party','SecCand2Name','SecCand2Party','SecCand3Name','SecCand3Party'],
}
# check dtypes / empty strings
for k,cols in offices.items():
    for c in cols:
        vc=df[c].astype(object)
        print(k,c,'dtype',df[c].dtype,'n_empty_str',(vc=='').sum(),'n_na',vc.isna().sum())
    break
out=[]
for k,cols in offices.items():
    sc='ST_pre' if k.endswith('_pre') else 'ST'
    d=df.copy()
    for c in cols: d[c]=d[c].astype(object).where(d[c].notna(),'<NA>').replace('', '<BLANK>')
    g=d.groupby([sc]+cols).size().reset_index(name='n')
    g.insert(0,'set',k); g=g.rename(columns={sc:'state'})
    g.columns=['set','state']+[f'c{i}' for i in range(len(cols))]+['n']
    out.append(g)
o=pd.concat(out)
o.to_csv(f'{S}/out/p1_3_statewide/ces_namesets_all.csv',index=False)
df.to_pickle(f'{S}/out/p1_3_statewide/_tmp.pkl') if False else None
