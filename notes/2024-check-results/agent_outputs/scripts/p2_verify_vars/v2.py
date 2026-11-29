import re, json, sys
S=sys.argv[1]; ahq=open(sys.argv[2]).read()
m24=json.load(open(f"{S}/out/ces24_meta.json")); V24={v['name']:v for v in m24['vars']}
m22=json.load(open(f"{S}/out/ces22_meta.json")); V22={v['name']:v for v in m22['vars']}
blk=re.search(r'CES_22_subset_vars <- c\((.*?)\)\n',ahq,re.S).group(1)
v22=re.findall(r'"([^"]+)"',blk); print(len(v22),"2022 vars; all in 2022 file:",all(v in V22 for v in v22))
mapped=[v.replace("CC22_","CC24_") for v in v22]
miss=[v for v in mapped if v not in V24]; print(len(miss),"missing by CC22->CC24 rename:",miss)
summ=open(f"{S}/out/p1_1_vars/summary.txt").read()
prop=re.findall(r'"([^"]+)"',re.search(r'PROPOSED CES_24_subset_vars\n(c\(.*?\))',summ,re.S).group(1))
print(len(prop),"proposed; not in file:",[v for v in prop if v not in V24], "dups:",len(prop)-len(set(prop)))
cand=sorted(n for n in V24 if re.search(r'Cand\d+(Name|Party)',n))
print("Cand vars in file:",cand)
print("Cand Name/Party *_post or Att/Sec not in proposed:",[c for c in cand if c not in prop and (c.endswith('_post') or c.startswith(('Att','Sec')))])
print("in 2022 list (mapped) but dropped from proposed:",[v for v in mapped if v not in prop])
print("new in proposed vs mapped:",[v for v in prop if v not in mapped])
for n in ['cdid119_post','cdid119','cdid118_post','vvweight','vvweight_post','tookpost','CC24_410','immstat','birthyr','ownhome']:
    print(n, n in V24, n in prop, V24.get(n,{}).get('label'))
