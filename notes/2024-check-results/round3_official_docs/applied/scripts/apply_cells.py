import openpyxl, pandas as pd, csv, copy, sys
REPO="/Users/jdpruett/Repos/CES Accuracy Analysis/.claude/worktrees/2024-ces-data-validation-d84163"
P=pd.read_csv(f"{REPO}/notes/2024-check-results/round3_official_docs/proposed_changes.csv")
out=[]
NC_FIX={ # verifier: proposer's SD47 notes swapped; HD85 wording kept, with differences stated
 5380:"Votes from the Nov 26, 2024 State Board certification (final; not part of the Dec 11 supplemental canvass); the NCSBE results site (last county upload Dec 4, 2024) shows 36,145, 2 fewer",
 5381:"Votes from the Nov 26, 2024 State Board certification (final; not part of the Dec 11 supplemental canvass); the NCSBE results site (last county upload Dec 4, 2024) shows 12,574, 2 fewer",
 5499:"Votes from the Nov 26, 2024 State Board certification (final; not part of the Dec 11 supplemental canvass); the NCSBE results site (last county upload Dec 4, 2024) shows 42,247, 3 fewer",
 5500:"Votes from the Nov 26, 2024 State Board certification (final; not part of the Dec 11 supplemental canvass); the NCSBE results site (last county upload Dec 4, 2024) shows 75,607, 1 fewer"}
def apply(path, items, extra=lambda ws,hdr:None):
    wb=openpyxl.load_workbook(path); ws=wb.worksheets[0]; hdr=[c.value for c in ws[1]]
    for _,r in items.iterrows():
        row=int(r.row_key.split('|')[0].replace('row','').strip()); col=hdr.index(r['column'])+1
        cell=ws.cell(row,col); old=cell.value
        exp=r.old_value
        same = (str(old) if old is not None else 'nan')==str(exp) or (isinstance(old,(int,float)) and str(exp).replace('.0','')==str(old))
        assert same, (path,row,r['column'],old,exp)
        new=r.new_value
        if r['column'] in('votes','total_votes','candidatevotes','totalvotes'): new=int(new)
        if row in NC_FIX and r['column']=='notes' and 'North Carolina' in r.row_key: new=NC_FIX[row]
        cell.value=new; out.append((path.split('/')[-1],ws.title,f"row {row}",r['column'],old,new))
    extra(ws,hdr)
    wb.save(path)
ER=f"{REPO}/data/Benchmarks/Election Returns"
def sd17(ws,hdr):
    row=11165; v=dict(zip(hdr,[c.value for c in ws[row]]))
    assert v['candidate']=='Sydney Davis' and v['votes']==5997 and v['total_votes']==5997
    changes={'votes':7796,'total_votes':7796,
      'source_url':v['source_url']+"; https://sdsos.gov/elections-voting/assets/Archive/2024%20Assets/2024GeneralCanvass.pdf",
      'notes':"Votes from the SD SoS certified state canvass (Nov 12, 2024, p. 10: Clay 3,094 + Union 4,702 = 7,796); the Feb 2025 Election Returns booklet prints 5,997 (JD decision, Nov 28, 2026: use the certified canvass)"}
    for k,nv in changes.items():
        c=ws.cell(row,hdr.index(k)+1); out.append(('State_Legislative_and_Constitutional_Offices_2024.xlsx',ws.title,f"row {row}",k,c.value,nv)); c.value=nv
apply(f"{ER}/State_Legislative_and_Constitutional_Offices_2024.xlsx", P[P['item'].isin(['A2','A3','A7'])], sd17)
apply(f"{ER}/Governor_Returns_2024.xlsx", P[P['item'].isin(['A5','A6'])])
# BLS
b=f"{REPO}/data/misc./bls_cps_response_rates.xlsx"; wb=openpyxl.load_workbook(b); ws=wb.worksheets[0]
assert ws['B10'].value=='2006 to 2022' and ws.max_row==29 and ws['A29'].value==2022
ws['B10'].value='2006 to 2024'; out.append(('bls_cps_response_rates.xlsx',ws.title,'B10','B','2006 to 2022','2006 to 2024'))
A=P[P['item']=='A1']
for yr,rw in ((2023,30),(2024,31)):
    vals=[float(yr)]
    for m in ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec','Annual']:
        x=A[(A['column']==m)&(A.row_key.str.contains(f"Year {yr}"))]; assert len(x)==1; vals.append(float(x.new_value.iloc[0]))
    for j,vv in enumerate(vals,1):
        src=ws.cell(29,j); c=ws.cell(rw,j,vv)
        if src.has_style: c._style=copy.copy(src._style)
        out.append(('bls_cps_response_rates.xlsx',ws.title,c.coordinate,ws.cell(12,j).value,None,vv))
wb.save(b)
with open(sys.argv[1],'w',newline='') as f:
    w=csv.writer(f); w.writerow(['file','sheet','cell','column','before','after']); w.writerows(out)
print(len(out),'cells changed')
