import sys, pandas as pd, json
S=sys.argv[1]; R=sys.argv[2]
d=pd.read_parquet(f'{S}/out/ces22.parquet')
gc=[c for c in d.columns if c.lower().startswith('govcand')]
print(gc)
st='inputstate_post' if 'inputstate_post' in d.columns else 'inputstate'
meta=json.load(open(f'{S}/out/ces22_meta.json'))
lab=meta['value_labels'].get(st,{})
c3=[c for c in gc if '3name' in c.lower()]
for c in c3:
    x=d[[st,c]].dropna(); x=x[x[c].astype(str).str.strip().isin(['','__NA__','-1'])==False]
    print(c, sorted(set((lab.get(str(int(a)),a),b) for a,b in zip(x[st],x[c]))))
