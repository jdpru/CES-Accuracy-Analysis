# Applies the verified AG/SoS 2006-2022 corrections (official canvasses; see README.md and ag_sos_comparison.csv here).
import openpyxl, csv, re
D='notes/agent_outputs/ag_sos_verification_2026-11-30/'
F="data/Benchmarks/Election Returns/State_Legislative_and_Constitutional_Offices_2006_2023.xlsx"
wb=openpyxl.load_workbook(F); ws=wb.active
H=[c.value for c in ws[1]]; ix={h:i for i,h in enumerate(H)}
rows=list(ws.iter_rows(min_row=2))
def yr(r):
    d=r[ix['election_date']].value; return d.year if hasattr(d,'year') else int(str(d)[:4])
def contest(st,y,of): return [r for r in rows if r[ix['state']].value==st and r[ix['office']].value==of and yr(r)==y]
def find(st,y,of,cand,votes=None):
    m=[r for r in contest(st,y,of) if r[ix['candidate']].value==cand and (votes is None or r[ix['votes']].value==votes)]
    assert len(m)==1,(st,y,of,cand,votes,len(m)); return m[0]
def note(r,t):
    n=r[ix['notes']].value; r[ix['notes']].value=(str(n)+' ' if n else '')+t
SRC='Official canvass per notes/agent_outputs/ag_sos_verification_2026-11-30/ (ag_sos_official_results.csv).'
touched=set(); todelete=[]
for e in csv.DictReader(open(D+'vote_edits.csv')):
    r=find(e['state'],int(e['year']),e['office'],e['candidate'],float(e['old']))
    r[ix['votes']].value=int(e['new']); note(r,f"Corrected 2026-11-30: {int(float(e['old']))} -> {e['new']}. {SRC}"); touched.add((e['state'],int(e['year']),e['office']))
# scattering
r=find('New York',2010,'Attorney General','Scattering',1200); r[ix['votes']].value=1159; note(r,'Corrected 2026-11-30 to the amended official return (Jan 27, 2011): 1,159.'); touched.add(('New York',2010,'Attorney General'))
# party / name fixes
def setp(st,y,of,cand,po,ps,newname=None):
    r=find(st,y,of,cand); r[ix['party_original']].value=po; r[ix['party_simplified']].value=ps
    if newname: r[ix['candidate']].value=newname
    note(r,f'Party corrected 2026-11-30 to the official label ({po}). {SRC}')
setp('Ohio',2010,'Attorney General','Robert Owens¬†','Constitution Party','Constitution','Robert Owens')
setp('Utah',2008,'Attorney General','Mark L Shurtleff R','Republican Party','Republican','Mark L Shurtleff')
setp('Utah',2008,'Attorney General','Jean Welch Hill','Democratic Party','Democrat')
setp('Iowa',2014,'Secretary of State','Spencer Highland,','New Independent Party Iowa','New Independent Party Iowa')
setp('Utah',2014,'Attorney General','Gregory G Hansen','Constitution Party','Constitution')
setp('New York',2014,'Attorney General','Eric T. Schneiderman',None,None) if False else None
r=[x for x in contest('New York',2014,'Attorney General') if x[ix['candidate']].value=='Eric T. Schneiderman' and x[ix['party_original']].value=='Independent + We the People']; assert len(r)==1
r[0][ix['party_original']].value="Independence + Women's Equality"; r[0][ix['party_simplified']].value="Independence Womens Equality"; note(r[0],'Label corrected 2026-11-30: WEP is Women\'s Equality (official canvass).')
# Washington 2022 SoS: the 129,933 is the published WRITE-IN aggregate, not Klippert's own total
r=find('Washington',2022,'Secretary of State','Brad Klippert',129933)
r[ix['candidate']].value='Write-in and scattering votes'; r[ix['party_original']].value='Write-in'; r[ix['party_simplified']].value='Write-In'
note(r,'Changed 2026-11-30: the official statewide canvass prints 129,933 as an undifferentiated WRITE-IN total (it includes Klippert, a Republican write-in, and other write-ins; no statewide split is published). Previously labeled Brad Klippert, Republican.')
touched.add(('Washington',2022,'Secretary of State'))
# Oklahoma 2010 AG deletions
for c,v in [('Richard Prawdzienski',35665),('Scott Pruit',100)]:
    todelete.append(find('Oklahoma',2010,'Attorney General',c,v)[0].row)
touched.add(('Oklahoma',2010,'Attorney General'))
# added candidates
def add(st,y,of,cand,po,ps,v,nt,src=None):
    t=contest(st,y,of)[0]; vals=[c.value for c in t]
    vals[ix['candidate']]=cand; vals[ix['party_original']]=po; vals[ix['party_simplified']]=ps; vals[ix['votes']]=v
    vals[ix['notes']]=nt; 
    if src: vals[ix['source_url']]=src
    ws.append(vals); touched.add((st,y,of))
add('Illinois',2014,'Attorney General','BEN KOYL','Libertarian Party','Libertarian',99903,'Added 2026-11-30 from the official canvass (missing). '+SRC)
add('Illinois',2014,'Secretary of State','CHRISTOPHER MICHEL','Libertarian Party','Libertarian',104498,'Added 2026-11-30 from the official canvass (missing). '+SRC)
add('Louisiana',2018,'Secretary of State','Kyle Ardoin','Republican Party','Republican',298657,'Added 2026-11-30 from the official November 6 results (missing). '+SRC)
add('Louisiana',2018,'Secretary of State','"Gwen" Collins-Greenup','Democratic Party','Democrat',289097,'Added 2026-11-30 from the official November 6 results (missing). '+SRC)
n=0
for p in csv.DictReader(open(D+'writein_plan.csv')):
    a=float(p['add'])
    if a<=0: continue
    st,y,of=p['state'],int(p['year']),p['office']
    add(st,y,of,'Write-in and scattering votes','Write-in','Write-In',int(a),
        f"Added 2026-11-30: published write-in and scattering votes for this contest ({int(float(p['published_total']))} published; {int(float(p['existing_in_file']))} already in the file as write-in rows). Evidence: notes/agent_outputs/ag_sos_verification_2026-11-30/ag_sos_writeins.csv.",p['source_url']); n+=1
print('writein rows',n)
for rr in sorted(todelete,reverse=True): ws.delete_rows(rr)
# recompute total_votes for touched contests where populated
rows=list(ws.iter_rows(min_row=2))
for st,y,of in touched:
    g=contest(st,y,of); s=sum((r[ix['votes']].value or 0) for r in g)
    for r in g:
        if r[ix['total_votes']].value is not None: r[ix['total_votes']].value=s
wb.save(F); print('saved', len(touched))
