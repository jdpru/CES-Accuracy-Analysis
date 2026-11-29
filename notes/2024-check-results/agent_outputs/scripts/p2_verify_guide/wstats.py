import pandas as pd, sys, re
p24, p22 = sys.argv[1], sys.argv[2]
import pyarrow.parquet as pq
cols = pq.ParquetFile(p24).schema.names
print('ncols', len(cols))
print('time/date-like:', [c for c in cols if re.search('time|date|start|end', c, re.I)])
print('TS_ vars:', [c for c in cols if c.startswith('TS_')])
print('gvm-like:', [c for c in cols if 'gvm' in c.lower()])
print('CC24_41x:', [c for c in cols if re.match(r'CC24_41', c)])
print('weights:', [c for c in cols if 'weight' in c.lower()])
w = ['commonweight','commonpostweight','vvweight','vvweight_post']
d = pd.read_parquet(p24, columns=w+['tookpost','TS_g2024','TS_voterstatus']+[c for c in cols if re.search('starttime|endtime', c)])
print('N rows', len(d))
for c in w:
    s=d[c]
    print(c, 'n',s.notna().sum(),'mean %.6f sd %.6f min %.9g max %.6f sum %.3f'%(s.mean(),s.std(),s.min(),s.max(),s.sum()), '>15:',(s>15).sum(), '>14.69:',(s>14.69).sum())
print(d.tookpost.value_counts(dropna=False))
print('cpw nonmiss by tookpost', d.groupby('tookpost').commonpostweight.apply(lambda s:s.notna().sum()).to_dict())
print('cpw nonmiss == tookpost==2 :', (d.commonpostweight.notna()==(d.tookpost==2)).all())
print('vvw nonmiss == TSvs nonmiss:', (d.vvweight.notna()==d.TS_voterstatus.notna()).all())
print('vvwp nonmiss == TSvs&post:', (d.vvweight_post.notna()==(d.TS_voterstatus.notna()&(d.tookpost==2))).all())
print('TS_g2024 counts', d.TS_g2024.value_counts(dropna=False).sort_index().to_dict())
for c in [c for c in d.columns if 'time' in c]:
    print(c, d[c].dtype, d[c].min(), d[c].max(), d[c].notna().sum())
d22 = pd.read_parquet(p22, columns=['vvweight','vvweight_post','commonpostweight','tookpost'])
print('2022 N',len(d22),'vvweight missing',d22.vvweight.isna().sum(),'vvw max',d22.vvweight.max(),'vvwp max',d22.vvweight_post.max(),'cpw max',d22.commonpostweight.max())
