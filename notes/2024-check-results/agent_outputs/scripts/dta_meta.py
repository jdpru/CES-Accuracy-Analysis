import sys, json, pandas as pd, time
path, out = sys.argv[1], sys.argv[2]
t=time.time()
r = pd.io.stata.StataReader(path)
with r:
    vl = r.variable_labels()
    vlab = r.value_labels()
    # read one row to get dtypes/count
    nobs = r.nobs if hasattr(r,'nobs') else None
    lblmap = r._lbllist if hasattr(r,'_lbllist') else None
    varlist = r._varlist
    dtyplist = [str(d) for d in r._dtyplist]
meta = {'nobs': nobs, 'vars': [{'name':v,'label':vl.get(v,''),'vallab':(lblmap[i] if lblmap else ''),'dtype':dtyplist[i]} for i,v in enumerate(varlist)],
        'value_labels': {k:{str(kk):vv for kk,vv in d.items()} for k,d in vlab.items()}}
json.dump(meta, open(out,'w'), indent=0)
print(nobs, len(varlist), round(time.time()-t,1),'s')
