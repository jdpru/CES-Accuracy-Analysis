import openpyxl, pandas as pd, re, csv, sys
P="data/misc./skip_conditions_final.xlsx"; r=pd.read_csv(sys.argv[1]); out=[]
rt={(x.State,int(x.Year),x.office):x for x in r.itertuples()}
wb=openpyxl.load_workbook(P); ws=wb.worksheets[0]
for row in range(2,ws.max_row+1):
    st,yr,race,skip,reason=[ws.cell(row,c).value for c in range(1,6)]
    if not isinstance(race,str) or not race.startswith(('ST_REP','ST_SENATOR')) or not isinstance(reason,str): continue
    if "nominated by both the Democratic and Republican parties (" not in reason and "cross-nominated candidate holds only" not in reason: continue
    off='State House' if race.startswith('ST_REP') else 'State Senate'; x=rt.get((st,int(yr),off))
    if x is None: continue
    cs=f"{100*x.cross_share:.2f}"; n=int(x.n_cross); new=reason
    new=re.sub(r"\(([\d.]+)% of the chamber vote\)", f"({cs}% of the chamber vote)", new, count=1)
    new=re.sub(r"^Party-level benchmark ambiguous: (\d+) (candidates?) (were )?nominated", lambda m: f"Party-level benchmark ambiguous: {n} {'candidate' if n==1 else 'candidates'} {m.group(3) or ''}nominated", new, count=1)
    if new!=reason:
        ws.cell(row,5).value=new; out.append((row,st,yr,race,reason,new))
wb.save(P)
with open(sys.argv[2],"w",newline="") as f: w=csv.writer(f); w.writerow(["row","State","Year","Race","before","after"]); w.writerows(out)
print(len(out),"reasons updated")
for o in out: 
    a=re.search(r": (\d+ candidates?).*?\(([\d.]+)%",o[4]); b=re.search(r": (\d+ candidates?).*?\(([\d.]+)%",o[5])
    print(o[1],o[2],o[3], a.groups() if a else None,'->', b.groups() if b else None)
