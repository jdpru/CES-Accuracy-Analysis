import sys, json, pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_rows',500); pd.set_option('display.max_colwidth',60)
S=sys.argv[1]
d=pd.read_parquet(f'{S}/out/ces24.parquet')
meta=json.load(open(f'{S}/out/ces24_meta.json')); vl=meta['value_labels']; fips=vl['inputstate_post']
post=d[d.tookpost==2].copy()
post['st']=post.inputstate_post.map(lambda x: fips.get(str(int(x))) if pd.notna(x) else None)
for pre in ['Att','Sec']:
    cols=[f'{pre}Cand{i}{k}' for i in (1,2,3) for k in ('Name','Party')]
    g=post.groupby('st')[cols].agg(lambda s: '|'.join(sorted(map(str,s.unique()))))
    g=g[(g[cols[0]]!='')&(g[cols[0]]!='__NA__')]
    print(g.to_string())
print('414a', vl.get('CC24_414a')); print('414b', vl.get('CC24_414b'))
# Liam Keel
orr=post[post.st=='Oregon']
print('OR 414b', orr.CC24_414b.value_counts(dropna=False).to_dict())
v=orr[(orr.immstat!=2)&orr.CC24_414b.isin([1,2,3,4])]
print('OR 414b valid citizen counts', v.CC24_414b.value_counts().to_dict(), (v.groupby('CC24_414b').commonpostweight.sum()/v.commonpostweight.sum()).round(4).to_dict())
# item asked vs office up: nonmissing counts by state for each item (excluding 98/99?)
for item in ['CC24_411','CC24_411b','CC24_413','CC24_414a','CC24_414b']:
    x=post[post[item].notna()]
    vc=x.groupby('st')[item].apply(lambda s: ((s!=98)&(s!=99)).sum())
    print(item, 'states with any answer (non-98/99):', len(vc[vc>0]), sorted(vc[vc>0].index.tolist()))
    vals=x[item].value_counts().to_dict(); print('   codes', vals)
