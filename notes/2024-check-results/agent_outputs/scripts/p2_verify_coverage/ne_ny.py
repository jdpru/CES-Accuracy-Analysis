import sys, pandas as pd, numpy as np
S=sys.argv[1]
for y in ['22','24']:
    cols=['inputstate_post','inputstate','tookpost','immstat',f'CC{y}_415c',f'CC{y}_415d','commonpostweight','LegName','LowerChamberName','UpperChamberName','LegName_post','LowerChamberName_post',f'CC{y}_401']
    d=pd.read_parquet(f'{S}/out/ces{y}.parquet',columns=cols)
    post=d[(d.tookpost==2)&(d.immstat!=2)]
    print('==20'+y,'post citizens',len(post))
    for st,code in [('NE',31),('NY',36),('VT',50)]:
        x=post[post.inputstate_post==code]
        print(st,'n',len(x))
        for it in [f'CC{y}_415c',f'CC{y}_415d']:
            vc=x[it].value_counts(dropna=False).sort_index()
            sub=x[x[it].isin([1,2,3])]
            w=sub.commonpostweight
            dr=sub[it].isin([1,2])
            print('  ',it,dict(vc),'substantive',len(sub), 'DR share unw %.3f w %.3f'%(dr.mean() if len(sub) else np.nan, (w*dr).sum()/w.sum() if len(sub) else np.nan))
        for c in ['LegName','LowerChamberName','UpperChamberName','LegName_post','LowerChamberName_post']:
            print('  ',c,dict(x[c].value_counts(dropna=False).head(3)))
    # states answering each item
    for it in [f'CC{y}_415c',f'CC{y}_415d']:
        s=post[post[it].isin([1,2,3])].groupby('inputstate_post').size()
        print(it,'n states with substantive',len(s), 'min',s.min())
