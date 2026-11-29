import sys, pandas as pd
sys.argv=sys.argv
exec(open(sys.argv[1]).read().split("# match on state + last")[0].replace("fed, gov24, prior_dir, outdir = sys.argv[1:5]","fed, gov24, prior_dir, outdir = sys.argv[2:6]"))
m=c24g.merge(prg,on=['state','last'],suffixes=('_24','_pr'))
m=m[(m.fc_24!=m.fc_pr)]
fedstate=m.office_pr.isin(['US HOUSE','US SENATE','GOVERNOR','US PRESIDENT','ATTORNEY GENERAL','SECRETARY OF STATE','TREASURER'])
cat=lambda v: v if v in ('DEM','REP','DEM+REP') else 'OTHER'
m['cat_24']=m.psimp_24.map(cat); m['cat_pr']=m.psimp_pr.map(cat)
x=m[fedstate & (m.fc_24.str[:1]!='') ]
pd.set_option('display.width',300)
print(x[['state','office_24','district_24','cand_24','cat_24','y','office_pr','district_pr','cand_pr','psimp_pr']].drop_duplicates().to_string(max_colwidth=40))
for st in ['ALASKA','MAINE','VERMONT','NEBRASKA']:
    a=c24g[c24g.state==st]
    mm=a.merge(prg,on=['state','last'],suffixes=('_24','_pr'))
    print('==',st); print(mm[['office_24','district_24','cand_24','psimp_24','lines_24','y','office_pr','district_pr','cand_pr','psimp_pr','lines_pr']].to_string(max_colwidth=40))
