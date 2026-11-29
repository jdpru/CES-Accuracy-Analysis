import pandas as pd, sys
d=pd.read_csv(sys.argv[1],dtype=str).fillna('')
cols=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] else list(d.columns)
filt=sys.argv[3] if len(sys.argv)>3 else None
for i,r in d.iterrows():
    if filt and filt not in ' '.join(r.values): continue
    print(f"--- r{i+1}: "+" | ".join(f"{c}={r[c]}" for c in cols if r[c]!=''))
