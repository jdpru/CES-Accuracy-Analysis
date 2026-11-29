import sys, pandas as pd
src=open(sys.argv[1]).read()
pre=src.split("rows=[]")[0]
exec(pre.replace("fed, gov24, prior_dir, outdir = sys.argv[1:5]","fed, gov24, prior_dir, outdir = sys.argv[2:6]"))
prior=pd.read_csv(f'{outdir}/e6_all_matches.csv')  # not used
x=pd.read_excel(sys.argv[6]); x['row']=x.index+2
x=x[~x.candidate.str.match(NONCAND)]
k=x.candidate.map(parse); x['last']=k.str[0]; x['fc']=k.str[1].map(fcanon)
g=x.groupby(['state','special','last','fc']).agg(ps=('party_simplified',lambda s: 'DEM' if 'DEM' in set(s) else 'REP' if 'REP' in set(s) else 'OTHER'),det=('party_detailed',lambda s:'/'.join(s.astype(str))),rows=('row',lambda s: ','.join(map(str,s))),cand=('candidate','first')).reset_index()
c=pd.read_csv(f'{outdir}/e6_2024_candidates.csv')
c=c[c.office.str.startswith('US SENATE')].copy(); c['special']=c.office.str.contains('SPECIAL')
mm=g.merge(c,on=['state','special','last','fc'],how='outer',indicator=True,suffixes=('_file','_medsl'))
print(mm._merge.value_counts())
print(mm[mm._merge!='both'][['state','special','cand_file','cand_medsl','ps','psimp']].to_string())
b=mm[mm._merge=='both']
print('party mismatch file vs MEDSL:'); print(b[b.ps!=b.psimp.map(lambda v: v if v in ('DEM','REP') else 'OTHER')][['state','cand_file','det','ps','psimp','lines']].to_string())
print(x[x.state=='VERMONT'][['row','candidate','party_detailed','party_simplified']].to_string())
