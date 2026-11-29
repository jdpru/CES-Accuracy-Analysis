import sys, openpyxl
from collections import Counter
f=sys.argv[1]
wb=openpyxl.load_workbook(f)
ws=wb['Statewide']
# fills
fills=Counter()
grey={}
for r in ws.iter_rows(min_row=3,max_row=53,min_col=13,max_col=32):
    for c in r:
        fc=c.fill.fgColor
        key=(c.fill.fill_type, fc.rgb if fc.type=='rgb' else f'theme{fc.theme}/{fc.tint}' if fc.type=='theme' else fc.type)
        fills[key]+=1
        if c.fill.fill_type not in (None,'none'):
            grey.setdefault(ws.cell(2,c.column).value,[]).append((ws.cell(c.row,1).value,c.value,key))
print(fills)
for k,v in grey.items(): print('FILLED',k,v)
# comments
for r in ws.iter_rows():
    for c in r:
        if c.comment: print('COMMENT',c.coordinate,c.comment.text)
for r in ws.iter_rows(min_row=55,max_row=59):
    for c in r:
        if c.value is not None: print('TAIL',c.coordinate,c.value)
ws=wb['National']
for r in ws.iter_rows(values_only=True): print('NAT',r)
ws=wb['Sources & Notes']
for r in ws.iter_rows(values_only=True): print('SRC',r)
ws=wb['Felon Add-Back']
for r in ws.iter_rows(min_row=1,max_row=1,values_only=True): print('FAB hdr',r)
for r in ws.iter_rows(min_row=2):
    yr=r[0].value
    if yr in (2022,2024) and r[1].value in ('Alabama','Texas','United States','National','Total') or (yr==2024 and r[1].row<460) :
        pass
yrs=Counter(r[0] for r in ws.iter_rows(min_row=2,values_only=True))
print(yrs)
for r in ws.iter_rows(min_row=2):
    if r[0].value==2024 or (r[0].value==2022 and r[1].value in ('Alabama','Texas','Pennsylvania')):
        print('FAB',[c.value for c in r])
notes=Counter((r[0],r[15]) for r in ws.iter_rows(min_row=2,values_only=True) if r[15])
for k,v in notes.items(): print('FABNOTE',k,v)
