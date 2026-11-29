import json,sys,pandas as pd
S=sys.argv[1]
m24=json.load(open(f"{S}/out/ces24_meta.json")); V24={v['name']:v for v in m24['vars']}
st=m24['value_labels'][V24['inputstate_post']['vallab']]
d=pd.read_parquet(f"{S}/out/ces24.parquet"); p=d[d.tookpost==2].copy()
p['st']=p.inputstate_post.map(lambda x: st.get(str(int(x))) if pd.notna(x) else None)
bad=lambda s: s.isna()|s.isin(['','-1','__NA__'])
for off,pre,suf in [('Gov','GovCand','_post'),('Sen','SenCand','_post'),('AG','AttCand',''),('SoS','SecCand','')]:
    rows=[]
    for s,g in p.groupby('st'):
        n1=g[f'{pre}1Name{suf}']; 
        if bad(n1).all() and bad(g[f'{pre}2Name{suf}']).all(): continue
        def top(c): 
            x=g[c][~bad(g[c])]; vc=x.value_counts(); return (vc.index[0] if len(vc) else '', len(vc))
        rows.append((s,)+top(f'{pre}1Party{suf}')+top(f'{pre}2Party{suf}')+top(f'{pre}1Name{suf}')[:1]+top(f'{pre}2Name{suf}')[:1]+top(f'{pre}3Party{suf}')[:1])
    df=pd.DataFrame(rows,columns=['st','p1','np1','p2','np2','n1','n2','p3'])
    ok=(df.p1.str.contains('Democrat'))&(df.p2.str.contains('Republican'))
    print(off,len(df),"states; nonstandard:"); print(df[~ok|(df.np1>1)|(df.np2>1)].to_string())
    print(" states:",' '.join(df.st))
