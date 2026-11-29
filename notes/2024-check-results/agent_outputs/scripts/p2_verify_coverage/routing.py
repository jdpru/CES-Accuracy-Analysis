import sys, json, pandas as pd
S=sys.argv[1]
m=json.load(open(f'{S}/out/ces24_meta.json')); V={v['name']:v for v in m['vars']}
for n in ['CC24_410','CC24_411','CC24_411b','CC24_412','CC24_413','CC24_414a','CC24_414b','CC24_367_voted','CC24_365_voted']:
    if n in V: print(n,'|',V[n]['label'],'|',m['value_labels'].get(V[n]['vallab']))
st=m['value_labels'][V['inputstate_post']['vallab']]
cols=['inputstate_post','tookpost','immstat','CC24_412','CC24_413','CC24_414a','CC24_414b','CC24_411','CC24_411b','cdid119_post','CC24_410']
cols=[c for c in cols if c in V]
d=pd.read_parquet(f'{S}/out/ces24.parquet',columns=cols)
p=d[(d.tookpost==2)&(d.immstat!=2)].copy()
p['st']=p.inputstate_post.map(lambda x: st.get(str(int(x))) if pd.notna(x) else None)
out={}
for c in ['CC24_412','CC24_413','CC24_414a','CC24_414b','CC24_411','CC24_411b']:
    out[c]=p[p[c].notna()].groupby('st').size()
o=pd.DataFrame(out).fillna(0).astype(int)
pd.set_option('display.max_rows',100); print(o.to_string())
p.to_parquet(f'{S}/work/p2vc_post24.parquet')
