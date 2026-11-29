import sys, openpyxl, pandas as pd
vep, fec, medsl, presx = sys.argv[1:5]
wb = openpyxl.load_workbook(vep, data_only=True)
ws = wb['Statewide']
V = {}
for r in range(3, 56):
    st = ws.cell(r,1).value
    if not st: continue
    V[st] = dict(row=r, **{f'num{y}': ws.cell(r, 13+2*i).value for i,y in enumerate(range(2006,2026,2))},
                 **{f'den{y}': ws.cell(r, 14+2*i).value for i,y in enumerate(range(2006,2026,2))})
V = pd.DataFrame(V).T
f = pd.read_excel(fec)
print(f.columns.tolist())
f['STATE'] = f['STATE'].astype(str).str.strip()
tot = f[['STATE','TOTAL VOTES']] if 'TOTAL VOTES' in f.columns else None
print(f[['STATE','TOTAL VOTES']].head(55).to_string())
