import sys, pandas as pd
f=sys.argv[1]
it=pd.read_stata(f, iterator=True)
cols=[c for c in list(it.variable_labels().keys()) if c.lower().startswith('govcand') and ('3' in c or '4' in c)]+['inputstate']
cols+= [c for c in list(it.variable_labels().keys()) if c=='inputstate_post']
print(cols)
d=pd.read_stata(f, columns=cols, convert_categoricals=True)
for c in cols:
    if 'cand' in c.lower() and 'name' in c.lower():
        x=d[d[c].astype(str).str.strip().isin(['','__NA__','-1','nan'])==False]
        print(c, x.groupby('inputstate',observed=True)[c].agg(lambda s: sorted(set(s))).to_dict())
