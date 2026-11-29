import sys, json, re
import pandas as pd
m24 = json.load(open(sys.argv[1])); m22 = json.load(open(sys.argv[2]))
for m,y in [(m24,'24'),(m22,'22')]:
    vl = m['value_labels']
    print(y, 'tookpost', vl.get('tookpost'))
    v = {x['name']:x for x in m['vars']}
    print(y, 'tookpost var', v.get('tookpost'))
d22 = pd.read_parquet(sys.argv[3], columns=['tookpost','commonpostweight','commonweight','vvweight','vvweight_post'])
print('22 tookpost', d22.tookpost.value_counts().to_dict())
for w in ['commonweight','commonpostweight','vvweight','vvweight_post']:
    x=d22[w]; print('22',w,x.notna().sum(), round(x.mean(),6), round(x.std(),6), x.min(), round(x.max(),6))
# inputstate counts vs guide Table 2
d24 = pd.read_parquet(sys.argv[4], columns=['inputstate','inputstate_post','tookpost'])
c = d24.inputstate.value_counts().sort_index()
print(c.to_dict()); print('sum', c.sum())
# language-ish vars
names=[x['name'] for x in m24['vars']]
print([n for n in names if re.search(r'lang|span|mode|device|version', n, re.I)])
