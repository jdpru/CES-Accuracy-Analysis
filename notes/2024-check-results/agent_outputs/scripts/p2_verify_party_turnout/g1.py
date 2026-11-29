import sys, openpyxl, pandas as pd
vep, fec, medsl = sys.argv[1:4]
wbv = openpyxl.load_workbook(vep, data_only=True)
wbf = openpyxl.load_workbook(vep, data_only=False)
ws = wbv['Statewide']; wsf = wbf['Statewide']
print([c.value for c in ws[2]][:33])
print('A1:', ws['A1'].value)
rows = {}
for r in range(3, 60):
    st = ws.cell(r,1).value
    if st is None: continue
    rows[st] = r
# column letters for 2024
hdr = {ws.cell(2,c).value: c for c in range(1, 40)}
print(hdr)
print('formula K3', wsf['K3'].value, 'AE3', wsf['AE3'].value, 'AF3', wsf['AF3'].value)
# FEC
f = pd.read_excel(fec, sheet_name=None)
for k,v in f.items(): print(k, v.shape, v.columns.tolist()[:12])
