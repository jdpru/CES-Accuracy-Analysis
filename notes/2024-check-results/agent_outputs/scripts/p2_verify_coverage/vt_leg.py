import sys, csv, glob, os, pandas as pd
V=sys.argv[1]; out=sys.argv[2]
rows=[]
for ch in ['house','senate']:
    for f in sorted(glob.glob(f'{V}/{ch}/*.csv')):
        with open(f, newline='', encoding='utf-8-sig') as fh:
            r=list(csv.reader(fh))
        names=r[0]; parties=r[1]; tot=[x for x in r if x and x[0].startswith('State ')]
        assert len(tot)==1, (f, [x[0] for x in r[:4]])
        tot=tot[0]
        wi=names.index('Write-Ins')
        dist=tot[1]
        for j in range(2,wi):
            rows.append(dict(chamber=ch, district=dist, candidate=names[j], label=parties[j], votes=int(tot[j]), file=os.path.basename(f)))
        rows.append(dict(chamber=ch, district=dist, candidate='Write-Ins', label='', votes=int(tot[wi]), file=os.path.basename(f)))
        # check total
        tvc=int(tot[names.index('Total Votes Cast')])
        s=sum(int(tot[j]) for j in range(2,wi+1))
        if s!=tvc: print('TOTAL MISMATCH', f, s, tvc)
d=pd.DataFrame(rows); d.to_csv(out+'/vt_leg_2024_parsed.csv', index=False)
print(d.groupby(['chamber','label']).votes.agg(['size','sum']).to_string())
def cls(l):
    hasD='Democratic' in l; hasR='Republican' in l
    if hasD and hasR: return 'DR'
    if hasD: return 'D'   # includes Democratic/Progressive etc
    if hasR: return 'R'
    return 'O'
d['cls']=d.label.map(cls)
res=[]
for ch,g in d.groupby('chamber'):
    T=g.votes.sum(); D=g[g.cls=='D'].votes.sum(); R=g[g.cls=='R'].votes.sum(); X=g[g.cls=='DR'].votes.sum(); O=T-D-R-X
    for sc,(dd,rr,oo) in {'DR->D (pipeline Democrat-wins / contains-Democratic)':(D+X,R,O),'DR->R':(D,R+X,O),'DR->Other':(D,R,O+X)}.items():
        res.append(dict(chamber=ch, scenario=sc, D=dd/T, R=rr/T, Other=oo/T, total=T, DR_votes=X, DR_share=X/T))
    print(ch, 'DR candidates:', g[g.cls=='DR'][['district','candidate','label','votes']].to_string())
r=pd.DataFrame(res); r.to_csv(out+'/vt_rule10_test.csv', index=False)
pd.set_option('display.width',200); print(r.to_string())
# label strings containing D and R mixed
print(sorted(d.label.unique()))
