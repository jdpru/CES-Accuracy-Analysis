import sys, re, unicodedata, pandas as pd, numpy as np
fed, gov24, prior_dir, outdir = sys.argv[1:5]
NONCAND = re.compile(r'^(OTHER|WRITE-?IN.*|WRITEIN|UNDERVOTES?|OVERVOTES?|VOID|SPOILED|BLANK.*|SCATTER.*|WRITE-INS|NONE OF THESE CANDIDATES|ALL OTHERS|TOTAL.*)$', re.I)
SUFFIX = {'JR','SR','II','III','IV','V','DR','MD','PHD','ESQ'}
NICK = {'BOB':'ROBERT','ROB':'ROBERT','BOBBY':'ROBERT','BILL':'WILLIAM','WILL':'WILLIAM','BILLY':'WILLIAM','JIM':'JAMES','JIMMY':'JAMES','MIKE':'MICHAEL','TOM':'THOMAS','TOMMY':'THOMAS','DAVE':'DAVID','DAN':'DANIEL','DANNY':'DANIEL','JOE':'JOSEPH','CHRIS':'CHRISTOPHER','STEVE':'STEPHEN','STEVEN':'STEPHEN','TONY':'ANTHONY','DICK':'RICHARD','RICK':'RICHARD','RICH':'RICHARD','RICKY':'RICHARD','KEN':'KENNETH','KENNY':'KENNETH','LIZ':'ELIZABETH','BETH':'ELIZABETH','KATE':'KATHERINE','KATIE':'KATHERINE','KATHY':'KATHERINE','CATHY':'CATHERINE','PAT':'PATRICK','MATT':'MATTHEW','NICK':'NICHOLAS','ANDY':'ANDREW','DREW':'ANDREW','GREG':'GREGORY','JEFF':'JEFFREY','JON':'JONATHAN','JOHNNY':'JOHN','JACK':'JOHN','TED':'EDWARD','ED':'EDWARD','EDDIE':'EDWARD','SAM':'SAMUEL','BEN':'BENJAMIN','DON':'DONALD','RON':'RONALD','LARRY':'LAWRENCE','GERRY':'GERALD','JERRY':'GERALD','TIM':'TIMOTHY','CHUCK':'CHARLES','CHARLIE':'CHARLES','FRED':'FREDERICK','HANK':'HENRY','AL':'ALBERT','ALEX':'ALEXANDER','ABE':'ABRAHAM','DEB':'DEBORAH','DEBBIE':'DEBORAH','SUE':'SUSAN','SUSIE':'SUSAN','JENNY':'JENNIFER','JEN':'JENNIFER','VAL':'VALERIE','MEL':'MELVIN','NATE':'NATHAN','ZACH':'ZACHARY','JOSH':'JOSHUA','GABE':'GABRIEL','PETE':'PETER','PHIL':'PHILIP','PHILLIP':'PHILIP','RAY':'RAYMOND','DOUG':'DOUGLAS','MITCH':'MITCHELL','VINNY':'VINCENT','VINCE':'VINCENT','STAN':'STANLEY','TERRY':'TERRENCE','FRANK':'FRANCIS','BRAD':'BRADLEY','JAKE':'JACOB','LOU':'LOUIS','MANNY':'MANUEL','ROD':'RODNEY','WES':'WESLEY','JOEY':'JOSEPH','CINDY':'CYNTHIA','PEGGY':'MARGARET','MAGGIE':'MARGARET','MAJOR':'MAJOR','DEBRA':'DEBORAH'}
def strip_acc(s): return ''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c))
def parse(name):
    if not isinstance(name,str): return None
    n=strip_acc(name).upper()
    n=re.sub(r'"[^"]*"|\([^)]*\)|“[^”]*”',' ',n)  # drop nicknames in quotes/parens
    n=n.replace('#',' ').replace('*',' ')
    if ',' in n:
        parts=[p.strip() for p in n.split(',')]
        # "LAST, FIRST" or "FIRST LAST, JR"
        if len(parts)>=2 and re.sub(r'[^A-Z]','',parts[1]) in SUFFIX:
            n=parts[0]; toks=re.findall(r"[A-Z][A-Z'\-]*",n)
            toks=[t for t in toks if t.replace('.','') not in SUFFIX]
            if not toks: return None
            last=toks[-1]; first=toks[0]
        else:
            last_part=parts[0]; first_part=' '.join(parts[1:])
            lt=[t for t in re.findall(r"[A-Z][A-Z'\-]*",last_part) if t not in SUFFIX]
            ft=[t for t in re.findall(r"[A-Z][A-Z'\-]*",first_part) if t not in SUFFIX]
            if not lt: return None
            last=lt[-1]; first=ft[0] if ft else ''
    else:
        toks=[t for t in re.findall(r"[A-Z][A-Z'\-]*",n) if t not in SUFFIX]
        if not toks: return None
        last=toks[-1]; first=toks[0] if len(toks)>1 else ''
    last=last.replace("'",'')
    first=first.replace("'",'')
    if len(first)==1 and ',' not in name:  # e.g. "W. C. YOUNG"
        pass
    return last, first
def fcanon(f): return NICK.get(f,f)
def simp_medsl(p):
    if not isinstance(p,str): return 'OTHER'
    u=p.upper().strip()
    if u in ('DEMOCRAT','DEMOCRATIC','DEMOCRATIC-FARMER-LABOR','DEMOCRATIC-NONPARTISAN LEAGUE','DEMOCRATIC-NPL'): return 'DEM'
    if u in ('REPUBLICAN',): return 'REP'
    return 'OTHER'
def simp_prior(p):
    if not isinstance(p,str): return 'NA'
    u=p.strip().upper()
    if u in ('DEM','DEMOCRAT'): return 'DEM'
    if u in ('REP','REPUBLICAN'): return 'REP'
    return u if u in ('OTHER','IND') else 'OTHER(' + p.strip() + ')'
rows=[]
# ---------- 2024 ----------
h=pd.read_csv(f'{fed}/US_house_us_district_medsl.tab',low_memory=False)
h['srcrow']=h.index+2; h=h[h.year==2024]
for _,r in h.iterrows():
    rows.append(dict(y=2024,state=r.state,office='US HOUSE',district=str(r.district),cand=r.candidate,pdet=r.party,psimp=simp_medsl(r.party),writein=r.writein,votes=r.candidatevotes,src=f'US_house_us_district_medsl.tab:{r.srcrow}',special=r.special))
s=pd.read_csv(f'{fed}/US_senate_us_state_medsl.csv',low_memory=False); s['srcrow']=s.index+2; s=s[s.year==2024]
for _,r in s.iterrows():
    ps={'DEMOCRAT':'DEM','REPUBLICAN':'REP'}.get(r.party_simplified,'OTHER')
    rows.append(dict(y=2024,state=r.state,office='US SENATE'+(' SPECIAL' if r.special else ''),district='statewide',cand=r.candidate,pdet=r.party_detailed,psimp=ps,writein=r.writein,votes=r.candidatevotes,src=f'US_senate_us_state_medsl.csv:{r.srcrow}',special=r.special))
p=pd.read_csv(f'{fed}/US_president_state_medsl.csv'); p['srcrow']=p.index+2; p=p[p.year==2024]
for _,r in p.iterrows():
    ps={'DEMOCRAT':'DEM','REPUBLICAN':'REP'}.get(r.party_simplified,'OTHER')
    rows.append(dict(y=2024,state=r.state,office='US PRESIDENT',district='statewide',cand=r.candidate,pdet=r.party_detailed,psimp=ps,writein=r.writein,votes=r.candidatevotes,src=f'US_president_state_medsl.csv:{r.srcrow}',special=False))
g=pd.read_excel(gov24); g['srcrow']=g.index+2
for _,r in g.iterrows():
    rows.append(dict(y=2024,state=r.state,office='GOVERNOR',district='statewide',cand=r.candidate,pdet=r.party_detailed,psimp=str(r.party_simplified).upper(),writein=r.writein,votes=r.candidatevotes,src=f'Governor_Returns_2024.xlsx:{r.srcrow}',special=r.special))
c24=pd.DataFrame(rows)
# ---------- prior ----------
prow=[]
for f,off in [('US_House_Returns_2006_2022.xlsx',None),('US_Senate_Returns_2006_2022.xlsx',None),('Governor_Returns_2006_2022.xlsx',None)]:
    x=pd.read_excel(f'{prior_dir}/{f}'); x['srcrow']=x.index+2; x=x[x.year.between(2018,2022)]
    for _,r in x.iterrows():
        prow.append(dict(y=r.year,state=r.state,office=r.office,district=str(r.district),cand=r.candidate,pdet=r.party_detailed,psimp=simp_prior(r.party_simplified),writein=r.writein,votes=r.candidatevotes,src=f'{f}:{r.srcrow}',notes=r.get('notes',np.nan)))
x=pd.read_excel(f'{prior_dir}/President_Returns_2008_2020.xlsx'); x['srcrow']=x.index+2; x=x[x.year.between(2018,2022)]
for _,r in x.iterrows():
    prow.append(dict(y=r.year,state=r.state,office='US PRESIDENT',district='statewide',cand=r.candidate,pdet=r.party_detailed,psimp=simp_prior(r.party_simplified),writein=r.writein,votes=r.candidatevotes,src=f'President_Returns_2008_2020.xlsx:{r.srcrow}',notes=np.nan))
x=pd.read_excel(f'{prior_dir}/State_Legislative_and_Constitutional_Offices_2006_2023.xlsx'); x['srcrow']=x.index+2
x['y']=pd.to_datetime(x.election_date).dt.year; x=x[x.y.between(2018,2022)]
for _,r in x.iterrows():
    prow.append(dict(y=r.y,state=str(r.state).upper(),office=str(r.office).upper(),district=str(r.district),cand=r.candidate,pdet=r.party_original,psimp=simp_prior(r.party_simplified),writein=np.nan,votes=r.votes,src=f'State_Legislative_and_Constitutional_Offices_2006_2023.xlsx:{r.srcrow}',notes=r.notes))
pr=pd.DataFrame(prow)
for d in (c24,pr):
    d['isnon']=d.cand.astype(str).str.strip().str.match(NONCAND)
    pk=d.cand.map(parse)
    d['last']=pk.map(lambda t: t[0] if t else None); d['first']=pk.map(lambda t: t[1] if t else None)
    d['fc']=d['first'].map(lambda f: fcanon(f) if f else f)
c24=c24[~c24.isnon & c24['last'].notna()]; pr=pr[~pr.isnon & pr['last'].notna()]
# collapse 2024 to candidate x contest
def agg(d):
    ps=set(d.psimp)
    simp='DEM+REP' if {'DEM','REP'}<=ps else 'DEM' if 'DEM' in ps else 'REP' if 'REP' in ps else sorted(ps)[0]
    return pd.Series(dict(psimp=simp, lines='; '.join(f"{a}={b}" for a,b in zip(d.pdet.astype(str),d.psimp)), votes=d.votes.sum(), src='; '.join(d.src), cand=d.cand.iloc[0], writein=d.writein.any()))
c24g=c24.groupby(['state','office','district','last','fc'],dropna=False)[['psimp','pdet','votes','src','cand','writein']].apply(agg).reset_index()
prg=pr.groupby(['y','state','office','district','last','fc'],dropna=False)[['psimp','pdet','votes','src','cand','writein']].apply(agg).reset_index()
c24g.to_csv(f'{outdir}/e6_2024_candidates.csv',index=False)
# match on state + last; then first-name quality
m=c24g.merge(prg,on=['state','last'],suffixes=('_24','_pr'))
def fq(a,b):
    if not a or not b: return 'nofirst'
    if a==b: return 'exact'
    if a[0]!=b[0]: return 'diff'
    if a.startswith(b) or b.startswith(a): return 'prefix'
    if len(a)==1 or len(b)==1: return 'initial'
    return 'sameinitial'
m['fq']=[fq(a,b) for a,b in zip(m.fc_24,m.fc_pr)]
m=m[m.fq.isin(['exact','prefix','initial'])]
cat=lambda v: v if v in ('DEM','REP','DEM+REP') else 'OTHER'
m['cat_24']=m.psimp_24.map(cat); m['cat_pr']=m.psimp_pr.map(cat)
m['party_diff']=m.cat_24!=m.cat_pr
m.to_csv(f'{outdir}/e6_all_matches.csv',index=False)
print('2024 candidates', len(c24g), 'matched to prior', m[['state','office_24','district_24','last','fc_24']].drop_duplicates().shape[0])
print('match quality', m.fq.value_counts().to_dict())
diff=m[m.party_diff]
print('party differences rows', len(diff), 'distinct 2024 cands', diff[['state','office_24','district_24','last','fc_24']].drop_duplicates().shape[0])
diff=diff.sort_values(['state','last','y'])
pd.set_option('display.width',300); pd.set_option('display.max_colwidth',70)
print(diff[['state','office_24','district_24','cand_24','cat_24','lines_24','y','office_pr','district_pr','cand_pr','psimp_pr','lines_pr','fq']].to_string(max_colwidth=45))
diff.to_csv(f'{outdir}/e6_party_diffs.csv',index=False)
