import sys, pandas as pd
f, hx = sys.argv[1], sys.argv[2]
h = pd.read_csv(f, low_memory=False, keep_default_na=False)
h['line'] = h.index + 2
h24 = h[h.year == 2024]
multi = h24[h24.party.str.contains(',|/|-', regex=True) ]
print("2024 party strings with , / or - :")
print(multi.groupby('party').size().to_string())
mm = h24[h24.party.str.contains('REPUBLICAN|DEMOCRAT', regex=True) & ~h24.party.isin(['REPUBLICAN','DEMOCRAT'])]
pd.set_option('display.width',250,'display.max_rows',500)
print("\n2024 rows whose party contains REPUBLICAN/DEMOCRAT but is not exactly it:")
print(mm[['line','state','district','candidate','party','candidatevotes','totalvotes','fusion_ticket','writein']].to_string())
print("\nall 2024 distinct party strings:")
print(h24.party.value_counts().to_string())
# fusion_ticket TRUE in 2024
print("\nfusion_ticket TRUE 2024 count", (h24.fusion_ticket=='TRUE').sum())
# prior years combined labels
mmp = h[(h.year>=2006)&(h.year<2024)& h.party.str.contains('REPUBLICAN|DEMOCRAT', regex=True) & ~h.party.isin(['REPUBLICAN','DEMOCRAT'])]
print("\nprior 2006-2022 MEDSL combined labels:")
print(mmp.groupby(['year','party']).size().to_string())
# existing House xlsx
x = pd.read_excel(hx)
print(x.columns.tolist())
pc = [c for c in x.columns if 'party' in c.lower()]
print(x.groupby(pc, dropna=False).size().sort_values(ascending=False).head(60).to_string())
