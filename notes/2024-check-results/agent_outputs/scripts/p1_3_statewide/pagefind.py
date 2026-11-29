import sys,re
f=sys.argv[1]; pats=sys.argv[2:]
pages=open(f,encoding='utf-8',errors='replace').read().split('\f')
for pt in pats:
    for i,pg in enumerate(pages):
        if re.search(pt,pg): print(f.split('/')[-1], repr(pt), 'page', i+1)
