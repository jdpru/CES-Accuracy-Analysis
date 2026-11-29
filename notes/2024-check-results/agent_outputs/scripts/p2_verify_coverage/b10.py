import sys, json, pandas as pd
S=sys.argv[1]
spec={'24':{'sen':('CC24_411',[1,2,3,5]),'house':('CC24_412',[1,2,3,4,5,10]),'ag':('CC24_414a',[1,2,3,4])},
      '22':{'sen':('CC22_411',[1,2,3,4,5]),'house':('CC22_412',None),'ag':('CC22_414a',None)}}
m22=json.load(open(f'{S}/out/ces22_meta.json')); V22={v['name']:v for v in m22['vars']}
for n in ['CC22_412','CC22_414a']: print(n, m22['value_labels'][V22[n]['vallab']])
for y in ['24','22']:
    m=json.load(open(f'{S}/out/ces{y}_meta.json')); V={v['name']:v for v in m['vars']}
    st=m['value_labels'][V['inputstate_post']['vallab']]
    cols=['inputstate_post','tookpost','immstat',f'CC{y}_401']+[v[0] for v in spec[y].values()]
    d=pd.read_parquet(f'{S}/out/ces{y}.parquet',columns=cols)
    p=d[(d.tookpost==2)&(d.immstat!=2)&(d[f'CC{y}_401']==5)].copy()
    p['st']=p.inputstate_post.map(lambda x: st[str(int(x))])
    for stt,k in [('Hawaii','sen'),('Alaska','house'),('Vermont','ag')]:
        c=spec[y][k][0]; x=p[p.st==stt]
        vc=x[c].value_counts(dropna=False).sort_index()
        print(y,stt,k,'n voters',len(x),dict(vc))
